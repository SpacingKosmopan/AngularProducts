from typing import Any, cast

import psycopg
from psycopg.rows import dict_row

from app.config import DATABASE_URL

def connect() -> psycopg.Connection[dict[str, Any]]:
    return cast(
        psycopg.Connection[dict[str, Any]],
        psycopg.connect(DATABASE_URL, row_factory=cast(Any, dict_row)),
    )