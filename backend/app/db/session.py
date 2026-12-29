"""Database engine and the per-request session."""


from collections.abc import Iterator
from typing import Annotated, Any

from fastapi import Depends
from sqlalchemy import create_engine, event

from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings

database_url = get_settings().database_url

is_sqlite = database_url.startswith("sqlite")


# The engine manages connections. There is one for the whole app.

engine = create_engine(

    database_url,
    connect_args={"check_same_thread":False} if is_sqlite else {}
)


if is_sqlite:

    @event.listens_for(engine,"connect")
    def enable_foreign_keys(dbapi_connection: Any, _:Any) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()


SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


def get_db() -> Iterator[Session]:
    """Open a session for one request and always close it afterwards."""

    with SessionLocal() as session:
        yield session

# Routes write `db: DbSession` instead of repeating Depends(get_db).
DbSession = Annotated[Session, Depends(get_db)]

