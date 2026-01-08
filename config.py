import os
from dotenv import load_dotenv

load_dotenv()

# ======================
# Configuration Database
# ======================
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "database": os.getenv("DB_NAME", "gestion_commerciale"),
    "user": os.getenv("DB_USER", "gestion"),
    "password": os.getenv("DB_PASSWORD", "password"),
}

# ======================
# Application
# ======================
APP_NAME = os.getenv("APP_NAME", "Gestion Commerciale")
APP_VERSION = os.getenv("APP_VERSION", "1.0")

# ======================
# Business
# ======================
TVA = 0.18
DEVISE = "FCFA"
