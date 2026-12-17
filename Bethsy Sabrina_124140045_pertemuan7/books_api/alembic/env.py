from alembic import context
from sqlalchemy import create_engine

from books_api.database import get_database_url
from books_api.models import Base

with create_engine(get_database_url()).connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
