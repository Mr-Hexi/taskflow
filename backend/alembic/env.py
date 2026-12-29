from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine

from app.core.config import get_settings
from app.db import models  # noqa: F401  (registers the models)
from app.db.base import Base

if context.config.config_file_name:
    fileConfig(context.config.config_file_name)

# A separate engine: SQLite table rebuilds are unsafe with foreign keys switched on.
engine = create_engine(get_settings().database_url)

with engine.connect() as connection:
    context.configure(
        connection=connection,
        target_metadata=Base.metadata,
        render_as_batch=True,
    )
    with context.begin_transaction():
        context.run_migrations()