import psycopg
from psycopg.rows import tuple_row

from app.config import DATABASE_URL

def connect() -> psycopg.Connection:
    return psycopg.connect(DATABASE_URL, row_factory=tuple_row)