import re
import subprocess

def detect_hash(hash_value):
    """Utilise hashid pour détecter le hash."""
    try:
        output = subprocess.check_output(["hashid", hash_value], text=True)
        return output
    except Exception:
        return "Impossible d'analyser le hash."

def suggest_mode(hash_value):
    """Propose un mode Hashcat selon le type détecté."""
    
    if re.fullmatch(r"[a-fA-F0-9]{32}", hash_value):
        return 0  # MD5

    if re.fullmatch(r"[a-fA-F0-9]{40}", hash_value):
        return 100  # SHA1

    if re.fullmatch(r"[a-fA-F0-9]{64}", hash_value):
        return 1400  # SHA-256

    return 0
