import pytest
from sqlalchemy import create_engine
from webtest import TestApp

from books_api import main
from books_api.models import Base


@pytest.fixture
def app(tmp_path):
    url = f"sqlite:///{tmp_path / 'test.db'}"
    Base.metadata.create_all(create_engine(url))
    return TestApp(main({}, **{"sqlalchemy.url": url}))


def test_categories_endpoint(app):
    app.post_json("/api/v1/categories", {"name": "Novel"}, status=201)
    app.post_json("/api/v1/categories", {"name": "Novel"}, status=400)
    assert app.get("/api/v1/categories").json[0]["name"] == "Novel"


def test_books_endpoint(app):
    cat = app.post_json("/api/v1/categories", {"name": "Sains"}, status=201).json
    data = {"title": "Kosmos", "author": "Carl Sagan", "price": 90000, "category_id": cat["id"]}
    book = app.post_json("/api/v1/books", data, status=201).json
    assert book["category"]["name"] == "Sains"
    url = f"/api/v1/books/{book['id']}"
    assert app.put_json(url, {"price": 80000}).json["price"] == 80000
    app.delete(f"/api/v1/categories/{cat['id']}", status=409)
    app.delete(url, status=204)
    app.get(url, status=404)
