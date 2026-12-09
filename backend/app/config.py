import os

from dotenv import load_dotenv

load_dotenv()

# DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@server:port/dbname")
# domeny z których dostęp do naszego serwera jest dozwolony
# CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:4200").split(",")

# domeny z których dostęp do naszego serwera jest dozwolony
DATABASE_HOST = os.environ["DATABASE_HOST"]
DATABASE_PORT = int(os.environ["DATABASE_PORT"])
DATABASE_NAME = os.environ["DATABASE_NAME"]
DATABASE_USER = os.environ["DATABASE_USER"]
DATABASE_PASSWORD = os.environ["DATABASE_PASSWORD"]

CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:4200",
).split(",")