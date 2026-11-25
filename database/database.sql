CREATE DATABASE IF NOT EXISTS malicious_file_detector;
USE malicious_file_detector;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    username VARCHAR(60) NOT NULL UNIQUE,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS scanned_files (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    file_type VARCHAR(80),
    file_size BIGINT,
    prediction ENUM('SAFE','SUSPICIOUS','HARMFUL') NOT NULL,
    confidence DECIMAL(6,2) NOT NULL,
    risk_level ENUM('LOW','MEDIUM','HIGH') NOT NULL,
    scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_scan_user FOREIGN KEY (user_id) REFERENCES users(id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS file_features (
    id INT AUTO_INCREMENT PRIMARY KEY,
    scan_id INT NOT NULL UNIQUE,
    entropy DECIMAL(10,5),
    byte_count BIGINT,
    printable_ratio DECIMAL(10,6),
    ascii_ratio DECIMAL(10,6),
    digit_ratio DECIMAL(10,6),
    uppercase_ratio DECIMAL(10,6),
    extension_risk DECIMAL(6,3),
    has_mz_header TINYINT(1),
    pe_section_count INT,
    pe_import_count INT,
    CONSTRAINT fk_features_scan FOREIGN KEY (scan_id) REFERENCES scanned_files(id)
        ON DELETE CASCADE
);

-- Optional demo user:
-- Password is: Demo@123
-- INSERT INTO users(full_name,username,email,password_hash)
-- VALUES ('Demo User','demo','demo@example.com',
-- 'scrypt:32768:8:1$...'); 
-- It is safer to create users through the Register page.
