import os

from dotenv import load_dotenv
from sqlalchemy.engine import URL


def get_database_url():
    load_dotenv()
    return URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME", "books_api_db"),
    ).render_as_string(hide_password=False)
