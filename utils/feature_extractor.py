import math
import os
import re
from collections import Counter
import nltk

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab', quiet=True)

RISKY_EXTENSIONS = {
    ".exe": 1.0, ".dll": 0.95, ".scr": 0.95, ".sys": 0.9,
    ".bat": 0.8, ".cmd": 0.8, ".ps1": 0.85, ".msi": 0.75,
    ".js": 0.55, ".vbs": 0.6, ".jar": 0.55, ".zip": 0.25,
    ".pdf": 0.10, ".doc": 0.10, ".docx": 0.10, ".xls": 0.10, ".xlsx": 0.10, ".txt": 0.0
}

def shannon_entropy(data):
    if not data:
        return 0.0
    counts = Counter(data)
    n = len(data)
    return -sum((c/n) * math.log2(c/n) for c in counts.values())

def extract_strings_features(data):
    # Extract sequences of 4+ printable ASCII chars
    strings = re.findall(b'[ -~]{4,}', data)
    text = b" ".join(strings).decode('ascii', errors='ignore')
    
    # Use NLTK to tokenize and get lexical diversity
    tokens = nltk.word_tokenize(text)
    if not tokens:
        return 0, 0.0
    
    token_count = len(tokens)
    lexical_diversity = len(set(tokens)) / token_count if token_count > 0 else 0.0
    return token_count, lexical_diversity

def extract_features(target, filename=None, file_size=None):
    if isinstance(target, (bytes, bytearray)):
        data = bytes(target[: 5 * 1024 * 1024])
        total_size = len(target) if file_size is None else file_size
        ext = os.path.splitext(filename or "")[1].lower()
    else:
        path = str(target)
        ext = os.path.splitext(filename or path)[1].lower()
        total_size = file_size if file_size is not None else (os.path.getsize(path) if os.path.exists(path) else 0)
        try:
            with open(path, "rb") as f:
                data = f.read(5 * 1024 * 1024)
        except Exception:
            data = b""

    n = len(data)
    if n == 0:
        printable = 1.0
        ascii_ratio = 1.0
        digit_ratio = 0.0
        uppercase_ratio = 0.0
    else:
        printable = sum(32 <= b <= 126 for b in data) / n
        ascii_ratio = sum(b < 128 for b in data) / n
        digit_ratio = sum(48 <= b <= 57 for b in data) / n
        uppercase_ratio = sum(65 <= b <= 90 for b in data) / n

    has_mz = int(data[:2] == b"MZ")
    section_count = 0
    import_count = 0

    # NLTK features
    token_count, lexical_diversity = extract_strings_features(data)

    # PE parsing is optional. If pefile is unavailable or parsing fails,
    # the generic byte features are still calculated.
    if has_mz:
        try:
            import pefile
            pe = pefile.PE(data=data, fast_load=True)
            section_count = len(pe.sections)
            try:
                pe.parse_data_directories(
                    directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]]
                )
                if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
                    import_count = sum(len(x.imports) for x in pe.DIRECTORY_ENTRY_IMPORT)
            except Exception:
                pass
            pe.close()
        except Exception:
            pass

    return {
        "file_type": ext.lstrip(".").upper() or "UNKNOWN",
        "file_size": total_size,
        "file_size_kb": total_size / 1024,
        "entropy": shannon_entropy(data),
        "byte_count": len(data),
        "printable_ratio": printable,
        "ascii_ratio": ascii_ratio,
        "digit_ratio": digit_ratio,
        "uppercase_ratio": uppercase_ratio,
        "extension_risk": RISKY_EXTENSIONS.get(ext, 0.2),
        "has_mz_header": has_mz,
        "pe_section_count": section_count,
        "pe_import_count": import_count,
        "string_token_count": token_count,
        "lexical_diversity": lexical_diversity
    }
