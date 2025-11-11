import os
import dotenv

# Load from .env file if present
dotenv.load_dotenv()

# Strong secret key: prefer from env, else fallback to a hardcoded string
SECRET_KEY = os.environ.get("SUPERSET_SECRET_KEY", "CHANGE_ME_TO_A_SECURE_RANDOM_VALUE")

# Optional: configure metadata DB via env (works with Postgres/MySQL)
SQLALCHEMY_DATABASE_URI = os.environ.get(
    "SQLALCHEMY_DATABASE_URI",
    "sqlite:////app/superset_home/superset.db",  # default fallback to SQLite
)

# Example tuning (optional)
# SUPERSET_WEBSERVER_TIMEOUT = 300
# ENABLE_PROXY_FIX = True
