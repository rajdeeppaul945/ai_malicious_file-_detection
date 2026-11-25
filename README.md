# AI Malicious File Detection System

MCA 2nd-semester mini project using Flask, MySQL and a Random Forest classifier.

## Features
- Informational landing page; no scan option before login
- Register/login with password show/hide eye buttons
- Protected dashboard
- File upload and static feature extraction
- Safe / Suspicious / Harmful ML classification
- MySQL user, scan and feature records
- Scan history
- Google/Microsoft-inspired light UI

## Important academic note
The included training script creates synthetic demo data only when no dataset is present. This makes the application runnable for UI/demo testing, but it is NOT a real malware-detection benchmark. For your final project, train using a legitimate labelled dataset, document its source, feature mapping, class distribution, train/test split, and limitations. Never execute untrusted files.

## Windows setup
1. Install Python 3.11+ and MySQL.
2. Open MySQL Workbench and run `database/database.sql`.
3. Open this project in VS Code.
4. Create a virtual environment:
   `python -m venv venv`
5. Activate it:
   `venv\Scripts\activate`
6. Install packages:
   `pip install -r requirements.txt`
7. If your MySQL root password is not `root`, set environment variables:
   `set MYSQL_PASSWORD=your_password`
   `set MYSQL_DATABASE=malicious_file_detector`
8. Train the demo model:
   `python model/train_model.py`
9. Start:
   `python app.py`
10. Open http://127.0.0.1:5000

Create the first user from Register. Do not store plaintext passwords.

## Replacing the demo dataset
Put a real labelled CSV at `dataset/training_data.csv` with these columns:
file_size_kb, entropy, byte_count, printable_ratio, ascii_ratio,
digit_ratio, uppercase_ratio, extension_risk, has_mz_header,
pe_section_count, pe_import_count, label

Allowed labels: SAFE, SUSPICIOUS, HARMFUL.

The model is a static classifier. It does not execute files and should not be presented as a commercial antivirus.
