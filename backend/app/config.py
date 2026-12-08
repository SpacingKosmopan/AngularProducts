import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/sklep")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:4200").split(",")