import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "secureshare.log"

LOG_DIR.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("SecureShare")
logger.setLevel(logging.INFO)

if not logger.handlers:
    handler = logging.FileHandler(LOG_FILE, encoding="utf-8")

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    handler.setFormatter(formatter)
    logger.addHandler(handler)


def log_activity(username, action, details):
    logger.info(
        "User: %s | Action: %s | Details: %s",
        username,
        action,
        details
    )


def log_security_event(username, action, details):
    logger.warning(
        "User: %s | Security Event: %s | Details: %s",
        username,
        action,
        details
    )