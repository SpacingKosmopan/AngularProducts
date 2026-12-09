import os

from dotenv import load_dotenv

load_dotenv()

# %40 to @
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:zaq1%40WSX@localhost:5432/shopappdb")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:4200").split(",")