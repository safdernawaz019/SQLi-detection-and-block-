"""Project settings (all configuration in one place)."""
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "security_log.txt"

HOST = "127.0.0.1"   # localhost only
PORT = 5000
DEBUG = False
APP_TITLE = "SQL Injection Detection Lab"
SECRET_KEY = secrets.token_hex(16)   # session signing key (new on every restart)

# ---- Input validation rules (whitelist) ----
USERNAME_MIN, USERNAME_MAX = 3, 20
PASSWORD_MIN, PASSWORD_MAX = 4, 30
USERNAME_ALLOWED = r"A-Za-z0-9_"              # letters, numbers, underscore
PASSWORD_ALLOWED = r"A-Za-z0-9@#$%^&*!_.\-"   # quotes, spaces, semicolons NOT allowed
