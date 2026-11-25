import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import mysql.connector
from mysql.connector import Error

from utils.feature_extractor import extract_features
from model.predictor import load_model, predict_file

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "change-this-secret-key")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024  # 20 MB

ALLOWED_EXTENSIONS = {
    "exe", "dll", "sys", "scr", "msi", "bat", "cmd", "ps1", "vbs", "js", "jar",
    "pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "zip", "rar", "7z", "tar", "gz",
    "txt", "log", "py", "c", "cpp", "java", "csv", "json", "xml", "dat", "bin"
}

MODEL_PATH = os.path.join(BASE_DIR, "model", "malicious_file_model.joblib")
MODEL = load_model(MODEL_PATH)

def db_config():
    return {
        "host": os.environ.get("MYSQL_HOST", "localhost"),
        "user": os.environ.get("MYSQL_USER", "root"),
        "password": os.environ.get("MYSQL_PASSWORD", "root@123"),  # Set default password here or pass via environment variable
        "database": os.environ.get("MYSQL_DATABASE", "malicious_file_detector"),
        "port": int(os.environ.get("MYSQL_PORT", 3306))
    }

def get_db():
    return mysql.connector.connect(**db_config())

def allowed_file(filename):
    if not filename:
        return False
    if "." not in filename:
        return True
    return filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def current_user():
    return session.get("user")

@app.route("/")
def index():
    return render_template("index.html", user=current_user())

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        if not all([full_name, username, email, password, confirm]):
            flash("Please fill in all fields.", "error")
            return render_template("register.html")
        if password != confirm:
            flash("Passwords do not match.", "error")
            return render_template("register.html")

        conn = get_db()
        cur = conn.cursor()
        try:
            cur.execute("SELECT id FROM users WHERE username=%s OR email=%s", (username, email))
            if cur.fetchone():
                flash("Username or email already exists.", "error")
                return render_template("register.html")

            cur.execute(
                """INSERT INTO users (full_name, username, email, password_hash)
                   VALUES (%s,%s,%s,%s)""",
                (full_name, username, email, generate_password_hash(password))
            )
            conn.commit()
            flash("Account created successfully. Please log in.", "success")
            return redirect(url_for("login"))
        finally:
            cur.close()
            conn.close()

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        identity = request.form.get("identity", "").strip()
        password = request.form.get("password", "")

        conn = get_db()
        cur = conn.cursor(dictionary=True)
        try:
            cur.execute(
                "SELECT * FROM users WHERE username=%s OR email=%s LIMIT 1",
                (identity, identity.lower())
            )
            user = cur.fetchone()
        finally:
            cur.close()
            conn.close()

        if user and check_password_hash(user["password_hash"], password):
            session["user"] = {
                "id": user["id"],
                "full_name": user["full_name"],
                "username": user["username"],
                "email": user["email"]
            }
            return redirect(url_for("dashboard"))

        flash("Incorrect username/email or password.", "error")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    uid = session["user"]["id"]
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT COUNT(*) AS total FROM scanned_files WHERE user_id=%s", (uid,))
        total = cur.fetchone()["total"]
        cur.execute("SELECT COUNT(*) AS c FROM scanned_files WHERE user_id=%s AND prediction='SAFE'", (uid,))
        safe = cur.fetchone()["c"]
        cur.execute("SELECT COUNT(*) AS c FROM scanned_files WHERE user_id=%s AND prediction='SUSPICIOUS'", (uid,))
        suspicious = cur.fetchone()["c"]
        cur.execute("SELECT COUNT(*) AS c FROM scanned_files WHERE user_id=%s AND prediction='HARMFUL'", (uid,))
        harmful = cur.fetchone()["c"]
        cur.execute(
            """SELECT file_name, prediction, confidence, risk_level, scan_date
               FROM scanned_files WHERE user_id=%s
               ORDER BY scan_date DESC LIMIT 8""", (uid,)
        )
        recent = cur.fetchall()
    finally:
        cur.close()
        conn.close()

    return render_template("dashboard.html", total=total, safe=safe,
                           suspicious=suspicious, harmful=harmful, recent=recent)

@app.route("/scan", methods=["GET", "POST"])
def scan():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        file = request.files.get("file")
        if not file or not file.filename:
            flash("Please choose a file.", "error")
            return render_template("scan.html")
        if not allowed_file(file.filename):
            flash("This file type is not enabled for this demo.", "error")
            return render_template("scan.html")

        filename = secure_filename(file.filename) or "uploaded_file"

        try:
            # Read file bytes directly into memory - immune to Windows file locking & antivirus quarantine
            raw_bytes = file.read()
            file_size = len(raw_bytes)

            global MODEL
            if MODEL is None:
                MODEL = load_model(MODEL_PATH)
            if MODEL is None:
                flash("ML model not found. Run: python model/train_model.py", "error")
                return redirect(url_for("scan"))

            features = extract_features(raw_bytes, filename=filename, file_size=file_size)
            prediction, confidence, risk = predict_file(MODEL, features)

            conn = get_db()
            cur = conn.cursor()
            cur.execute(
                """INSERT INTO scanned_files
                (user_id,file_name,file_type,file_size,prediction,confidence,risk_level)
                VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                (session["user"]["id"], filename, features["file_type"],
                 features["file_size"], prediction, confidence, risk)
            )
            scan_id = cur.lastrowid
            cur.execute(
                """INSERT INTO file_features
                (scan_id,entropy,byte_count,printable_ratio,ascii_ratio,
                 digit_ratio,uppercase_ratio,extension_risk,has_mz_header,
                 pe_section_count,pe_import_count)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (scan_id, features["entropy"], features["byte_count"],
                 features["printable_ratio"], features["ascii_ratio"],
                 features["digit_ratio"], features["uppercase_ratio"],
                 features["extension_risk"], features["has_mz_header"],
                 features["pe_section_count"], features["pe_import_count"])
            )
            conn.commit()
            cur.close()
            conn.close()
            return redirect(url_for("result", scan_id=scan_id))
        except Exception as e:
            flash(f"Scanning failed: {str(e)}", "error")
            return render_template("scan.html")

    return render_template("scan.html")

@app.route("/result/<int:scan_id>")
def result(scan_id):
    if "user" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute(
            """SELECT s.*, f.entropy, f.byte_count, f.printable_ratio,
                      f.ascii_ratio, f.digit_ratio, f.uppercase_ratio,
                      f.extension_risk, f.has_mz_header, f.pe_section_count,
                      f.pe_import_count
               FROM scanned_files s
               LEFT JOIN file_features f ON f.scan_id=s.id
               WHERE s.id=%s AND s.user_id=%s""",
            (scan_id, session["user"]["id"])
        )
        scan_data = cur.fetchone()
    finally:
        cur.close()
        conn.close()

    if not scan_data:
        flash("Scan not found.", "error")
        return redirect(url_for("dashboard"))
    return render_template("result.html", scan=scan_data)

@app.route("/history")
def history():
    if "user" not in session:
        return redirect(url_for("login"))
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute(
            """SELECT id,file_name,file_type,file_size,prediction,
                      confidence,risk_level,scan_date
               FROM scanned_files WHERE user_id=%s
               ORDER BY scan_date DESC""",
            (session["user"]["id"],)
        )
        rows = cur.fetchall()
    finally:
        cur.close()
        conn.close()
    return render_template("history.html", rows=rows)

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    message = data.get("message", "").lower()
    
    # Simple rule-based logic for the chatbot
    if "hello" in message or "hi" in message:
        reply = "Hello! I am the Security Assistant. How can I help you today?"
    elif "scan" in message:
        reply = "You can scan a file by clicking 'Scan File' in the navigation menu. We analyze file structure and byte patterns to find threats."
    elif "history" in message or "previous" in message:
        reply = "You can view your past scans in the 'History' tab to keep track of the files you have checked."
    elif "malware" in message or "virus" in message:
        reply = "Our system uses an AI Random Forest model to statically analyze files (like PE headers, entropy, string tokens) to detect malware without executing it."
    elif "risk" in message or "safe" in message:
        reply = "We categorize risks into LOW (Safe), MEDIUM (Suspicious), and HIGH (Harmful). If a file is HIGH risk, delete it immediately!"
    else:
        reply = "I'm your security assistant. Try asking me about 'scanning', 'malware', 'risk levels', or 'history'."
        
    return {"reply": reply}

@app.errorhandler(413)
def too_large(_):
    flash("File is too large. Maximum size is 20 MB.", "error")
    return redirect(url_for("scan"))

if __name__ == "__main__":
    app.run(debug=True)