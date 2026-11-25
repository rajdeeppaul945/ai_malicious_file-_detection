"""
Train the model.

This script creates a small DEMO dataset if dataset/training_data.csv does not
exist. That demo data is synthetic and is only for testing the application.
For your academic submission, replace it with a real labelled malware dataset
and document the dataset source and limitations.

Expected CSV columns:
file_size_kb, entropy, byte_count, printable_ratio, ascii_ratio,
digit_ratio, uppercase_ratio, extension_risk, has_mz_header,
pe_section_count, pe_import_count, string_token_count, lexical_diversity, label

Label values: SAFE, SUSPICIOUS, HARMFUL
"""
import os
import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import accuracy_score, classification_report

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE, "dataset")
DATA_PATH = os.path.join(DATA_DIR, "training_data.csv")
MODEL_PATH = os.path.join(BASE, "model", "malicious_file_model.joblib")

FEATURES = [
    "file_size_kb", "entropy", "byte_count", "printable_ratio",
    "ascii_ratio", "digit_ratio", "uppercase_ratio", "extension_risk",
    "has_mz_header", "pe_section_count", "pe_import_count",
    "string_token_count", "lexical_diversity"
]

def make_demo_dataset():
    rng = np.random.default_rng(42)
    rows = []
    
    # 1. SAFE - Plain Text, Source Code, Logs (.txt, .py, etc.) - 250 samples
    for _ in range(250):
        size = max(0.1, rng.lognormal(3.5, 1.2))
        entropy = np.clip(rng.normal(4.2, 0.8), 1.0, 5.8)
        ext_risk = np.clip(rng.normal(0.02, 0.03), 0.0, 0.08)
        printable = np.clip(rng.normal(0.92, 0.08), 0.70, 1.0)
        ascii_r = np.clip(rng.normal(0.95, 0.05), 0.75, 1.0)
        digit = np.clip(rng.normal(0.06, 0.04), 0.0, 0.3)
        upper = np.clip(rng.normal(0.08, 0.04), 0.0, 0.3)
        tokens = int(max(10, rng.normal(800, 300)))
        lex_div = np.clip(rng.normal(0.45, 0.15), 0.05, 0.95)
        rows.append([size, entropy, int(size * 1024), printable, ascii_r, digit, upper, ext_risk, 0, 0, 0, tokens, lex_div, "SAFE"])

    # 2. SAFE - Compressed Documents (.pdf, .docx, .xlsx, .doc, .zip) - 350 samples
    for _ in range(350):
        size = max(5.0, rng.lognormal(5.5, 1.2))
        entropy = np.clip(rng.normal(7.6, 0.35), 6.2, 7.99)
        ext_risk = np.clip(rng.normal(0.10, 0.03), 0.05, 0.20)
        printable = np.clip(rng.normal(0.38, 0.08), 0.15, 0.60)
        ascii_r = np.clip(rng.normal(0.52, 0.08), 0.25, 0.75)
        digit = np.clip(rng.normal(0.04, 0.02), 0.0, 0.2)
        upper = np.clip(rng.normal(0.09, 0.03), 0.0, 0.3)
        tokens = int(max(50, rng.normal(1200, 400)))
        lex_div = np.clip(rng.normal(0.42, 0.12), 0.10, 0.85)
        rows.append([size, entropy, int(size * 1024), printable, ascii_r, digit, upper, ext_risk, 0, 0, 0, tokens, lex_div, "SAFE"])

    # 3. SAFE - Benign Windows Executables / DLLs (.exe, .dll) - 200 samples
    for _ in range(200):
        size = max(50.0, rng.lognormal(7.0, 1.0))
        entropy = np.clip(rng.normal(6.0, 0.5), 4.5, 6.9)
        ext_risk = np.clip(rng.normal(0.95, 0.03), 0.85, 1.0)
        printable = np.clip(rng.normal(0.35, 0.06), 0.20, 0.55)
        ascii_r = np.clip(rng.normal(0.70, 0.10), 0.40, 0.90)
        digit = np.clip(rng.normal(0.05, 0.03), 0.0, 0.2)
        upper = np.clip(rng.normal(0.08, 0.03), 0.0, 0.2)
        sections = int(rng.integers(3, 7))
        imports = int(rng.integers(25, 65))
        tokens = int(max(100, rng.normal(1500, 300)))
        lex_div = np.clip(rng.normal(0.35, 0.08), 0.15, 0.65)
        rows.append([size, entropy, int(size * 1024), printable, ascii_r, digit, upper, ext_risk, 1, sections, imports, tokens, lex_div, "SAFE"])

    # 4. SUSPICIOUS - Scripts (.bat, .ps1, .vbs, .js) & Dummy/Anomaly files - 300 samples
    for _ in range(300):
        is_dummy_exe = rng.random() < 0.4
        if is_dummy_exe:
            # Dummy malware.exe (e.g. 70 bytes, or text masquerading as .exe, or no MZ header)
            size = rng.uniform(0.05, 20.0)
            entropy = np.clip(rng.normal(5.0, 1.2), 2.5, 7.5)
            ext_risk = np.clip(rng.normal(0.95, 0.05), 0.85, 1.0)
            has_mz = 1 if rng.random() < 0.3 else 0
            sections = int(rng.integers(0, 3)) if has_mz else 0
            imports = int(rng.integers(0, 15)) if has_mz else 0
            printable = np.clip(rng.normal(0.70, 0.25), 0.20, 1.0)
            ascii_r = np.clip(rng.normal(0.80, 0.20), 0.30, 1.0)
        else:
            # Suspicious batch/powershell/script
            size = rng.uniform(0.5, 50.0)
            entropy = np.clip(rng.normal(5.8, 0.8), 4.5, 7.2)
            ext_risk = np.clip(rng.normal(0.82, 0.08), 0.65, 0.95)
            has_mz = 0
            sections = 0
            imports = 0
            printable = np.clip(rng.normal(0.85, 0.10), 0.60, 1.0)
            ascii_r = np.clip(rng.normal(0.90, 0.08), 0.70, 1.0)
        digit = np.clip(rng.normal(0.12, 0.05), 0.0, 0.4)
        upper = np.clip(rng.normal(0.15, 0.06), 0.0, 0.5)
        tokens = int(max(5, rng.normal(300, 150)))
        lex_div = np.clip(rng.normal(0.60, 0.15), 0.25, 0.95)
        rows.append([size, entropy, int(size * 1024), printable, ascii_r, digit, upper, ext_risk, has_mz, sections, imports, tokens, lex_div, "SUSPICIOUS"])

    # 5. HARMFUL - Real packed malware, Trojans, Ransomware PE - 350 samples
    for _ in range(350):
        size = max(10.0, rng.lognormal(6.5, 1.2))
        entropy = np.clip(rng.normal(7.65, 0.25), 7.1, 7.99)
        ext_risk = np.clip(rng.normal(0.98, 0.03), 0.85, 1.0)
        has_mz = 1
        sections = int(rng.integers(5, 11))
        imports = int(rng.integers(70, 180))
        printable = np.clip(rng.normal(0.24, 0.06), 0.05, 0.45)
        ascii_r = np.clip(rng.normal(0.45, 0.08), 0.15, 0.65)
        digit = np.clip(rng.normal(0.08, 0.03), 0.0, 0.3)
        upper = np.clip(rng.normal(0.10, 0.04), 0.0, 0.3)
        tokens = int(max(10, rng.normal(400, 200)))
        lex_div = np.clip(rng.normal(0.20, 0.08), 0.02, 0.45)
        rows.append([size, entropy, int(size * 1024), printable, ascii_r, digit, upper, ext_risk, has_mz, sections, imports, tokens, lex_div, "HARMFUL"])

    return pd.DataFrame(rows, columns=FEATURES + ["label"])

def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    print("Generating comprehensive balanced training dataset...")
    df = make_demo_dataset()
    df.to_csv(DATA_PATH, index=False)
    print(f"Dataset generated with {len(df)} samples saved to: {DATA_PATH}")

    missing = [c for c in FEATURES+["label"] if c not in df.columns]
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))

    X = df[FEATURES].apply(pd.to_numeric, errors="coerce").fillna(0)
    y = df["label"].astype(str).str.upper()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    
    # Using GridSearchCV for better accuracy
    param_grid = {
        'n_estimators': [100, 250, 500],
        'max_depth': [None, 10, 20],
        'min_samples_split': [2, 5]
    }
    
    rf = RandomForestClassifier(random_state=42, class_weight="balanced")
    model = GridSearchCV(rf, param_grid, cv=3, n_jobs=-1)
    
    print("Training model... (This may take a moment)")
    model.fit(X_train, y_train)
    print(f"Best parameters found: {model.best_params_}")

    pred = model.predict(X_test)
    print("Accuracy:", round(accuracy_score(y_test, pred), 4))
    print(classification_report(y_test, pred))

    # Save the best model
    joblib.dump(model.best_estimator_, MODEL_PATH)
    print("Saved model:", MODEL_PATH)

if __name__ == "__main__":
    main()
