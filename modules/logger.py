import os
import logging

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOGFILE = os.path.join(BASE_DIR, "logs", "hashassistant.log")

os.makedirs(os.path.dirname(LOGFILE), exist_ok=True)

logging.basicConfig(
    filename=LOGFILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger("HashAssistant")


def log_result(message):
    logger.info(message)


def show_logs():
    if not os.path.exists(LOGFILE):
        return "[INFO] Aucun log pour le moment."

    with open(LOGFILE, "r", encoding="utf-8") as f:
        content = f.read().strip()
        return content if content else "[INFO] Log vide."
