from typing import Any

from sqlalchemy import text
from sqlmodel import Session

from app.utils.database import engine


def execute_query(sql: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    with Session(engine) as session:
        result = session.execute(text(sql), params or {})
        columns = result.keys()
        return [dict(zip(columns, row)) for row in result.fetchall()]


def execute_query_single(sql: str, params: dict[str, Any] | None = None) -> dict[str, Any] | None:
    results = execute_query(sql, params)
    return results[0] if results else None
