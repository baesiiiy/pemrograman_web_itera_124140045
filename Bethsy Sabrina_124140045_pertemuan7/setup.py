from setuptools import setup, find_packages

setup(
    name="books_api",
    version="1.0",
    packages=find_packages(),
    install_requires=[
        "setuptools<81", "pyramid>=2.0.2", "pyramid-tm", "zope.sqlalchemy",
        "transaction", "waitress", "sqlalchemy>=2.0.31", "psycopg2-binary",
        "alembic>=1.13", "marshmallow>=3.19,<4", "python-dotenv",
    ],
    extras_require={"testing": ["pytest", "webtest"]},
    entry_points={"paste.app_factory": ["main = books_api:main"]},
)
