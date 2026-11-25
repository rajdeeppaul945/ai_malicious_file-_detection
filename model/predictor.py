import os
import joblib
import numpy as np
import pandas as pd

# Exact feature order expected by the model
FEATURE_ORDER = [
    "file_size_kb", "entropy", "byte_count", "printable_ratio",
    "ascii_ratio", "digit_ratio", "uppercase_ratio", "extension_risk",
    "has_mz_header", "pe_section_count", "pe_import_count",
    "string_token_count", "lexical_diversity"
]

def load_model(path):
    """
    Loads the trained model from the given path.
    """
    if not os.path.exists(path):
        return None
    return joblib.load(path)

def predict_file(model, features):
    """
    Predicts whether a file is SAFE, SUSPICIOUS, or HARMFUL using
    calibrated probability decision boundaries and domain heuristics.
    """
    # 0-byte or empty file heuristic: An empty file cannot harm a system
    if features.get("file_size", 0) == 0:
        return "SAFE", 100.0, "LOW"

    # Construct feature DataFrame strictly following FEATURE_ORDER
    x = pd.DataFrame([[features[k] for k in FEATURE_ORDER]], columns=FEATURE_ORDER)
    
    ext_risk = float(features.get("extension_risk", 0.1))
    has_mz = int(features.get("has_mz_header", 0))
    is_executable = (ext_risk >= 0.70 or has_mz == 1)

    # Check if the model supports probability estimation
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(x)[0]
        
        # Binary classification case (Class 0: SAFE, Class 1: HARMFUL)
        if len(probs) == 2:
            malicious_prob = float(probs[1])
            if malicious_prob >= 0.75:
                pred, risk = "HARMFUL", "HIGH"
                confidence = malicious_prob * 100
            elif malicious_prob >= 0.50 or (is_executable and malicious_prob >= 0.35):
                pred, risk = "SUSPICIOUS", "MEDIUM"
                confidence = malicious_prob * 100
            else:
                pred, risk = "SAFE", "LOW"
                confidence = float(probs[0]) * 100
        else:
            # Multi-class case (SAFE, SUSPICIOUS, HARMFUL)
            classes = list(getattr(model, "classes_", ["SAFE", "SUSPICIOUS", "HARMFUL"]))
            prob_map = {str(c).upper(): float(p) for c, p in zip(classes, probs)}
            
            safe_prob = prob_map.get("SAFE", 0.0)
            suspicious_prob = prob_map.get("SUSPICIOUS", 0.0)
            harmful_prob = prob_map.get("HARMFUL", 0.0)
            malicious_score = suspicious_prob + harmful_prob

            # High-threat criteria:
            if harmful_prob >= 0.50 or (harmful_prob >= 0.35 and harmful_prob > safe_prob) or (is_executable and malicious_score >= 0.65):
                pred = "HARMFUL"
                risk = "HIGH"
                confidence = max(harmful_prob, malicious_score) * 100
            # Suspicious criteria:
            elif (suspicious_prob > safe_prob and suspicious_prob >= harmful_prob) or (is_executable and malicious_score >= 0.40):
                pred = "SUSPICIOUS"
                risk = "MEDIUM"
                confidence = max(suspicious_prob, malicious_score) * 100
            # Safe criteria (default when safe_prob is majority/highest or clean documents):
            else:
                pred = "SAFE"
                risk = "LOW"
                confidence = safe_prob * 100

            confidence = min(100.0, max(0.0, confidence))
    else:
        raw_pred = str(model.predict(x)[0]).upper()
        if raw_pred in {"1", "MALICIOUS", "BAD", "HARMFUL"}:
            pred, risk = "HARMFUL", "HIGH"
        elif raw_pred in {"SUSPICIOUS"}:
            pred, risk = "SUSPICIOUS", "MEDIUM"
        else:
            pred, risk = "SAFE", "LOW"
        confidence = 85.0

    return pred, round(confidence, 2), risk