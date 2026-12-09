from typing import Any, cast

import psycopg
from psycopg.rows import dict_row

from app.config import (
    DATABASE_HOST,
    DATABASE_NAME,
    DATABASE_PASSWORD,
    DATABASE_PORT,
    DATABASE_USER,
)

def connect() -> psycopg.Connection[dict[str, Any]]:
    return cast(
        psycopg.Connection[dict[str, Any]],
        psycopg.connect( 
            host=DATABASE_HOST,
            port=DATABASE_PORT,
            dbname=DATABASE_NAME,
            user=DATABASE_USER,
            password=DATABASE_PASSWORD,
            row_factory=cast(Any, dict_row)
        )
    )