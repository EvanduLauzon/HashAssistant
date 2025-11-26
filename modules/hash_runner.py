import subprocess
import os
from modules.logger import log_result

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
POTFILE = os.path.join(BASE_DIR, "potfile", "hashcat.potfile")

os.makedirs(os.path.dirname(POTFILE), exist_ok=True)

def extract_result(hash_value):
    """Récupération du mot de passe depuis le potfile."""
    if not os.path.exists(POTFILE):
        return None

    with open(POTFILE, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith(hash_value + ":"):
                return line.split(":", 1)[1].strip()
    return None

def run_hashcat_wordlist(hash_value, mode, wordlist):
    print(f"\n[INFO] Attaque dictionnaire avec mode {mode}")

    cmd = [
        "hashcat",
        "-m", str(mode),
        hash_value,
        wordlist,
        "--potfile-path", POTFILE,
        "--logfile-disable"
    ]

    subprocess.run(cmd)

    res = extract_result(hash_value)
    if res:
        print(f"\n[✔] Mot de passe trouvé : {res}")
        log_result(f"{hash_value} = {res}")
    else:
        print("\n[✖] Aucun mot de passe trouvé.")
        log_result(f"{hash_value} = NON TROUVÉ")


def run_hashcat_auto(hash_value):
    print("\n[INFO] Mode automatique…")

    cmd = [
        "hashcat",
        "-a", "0",
        hash_value,
        "/usr/share/wordlists/rockyou.txt",
        "--potfile-path", POTFILE,
        "--logfile-disable"
    ]

    subprocess.run(cmd)

    res = extract_result(hash_value)
    if res:
        print(f"\n[✔] Mot de passe trouvé : {res}")
        log_result(f"{hash_value} = {res}")
    else:
        print("\n[✖] Aucun mot de passe trouvé.")
        log_result(f"{hash_value} = NON TROUVÉ")
