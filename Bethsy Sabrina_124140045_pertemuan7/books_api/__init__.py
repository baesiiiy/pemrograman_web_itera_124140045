from pyramid.config import Configurator
from pyramid.events import NewResponse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import zope.sqlalchemy

from .database import get_database_url


def add_cors(event):
    event.response.headers.update({
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
    })


def main(global_config, **settings):
    engine = create_engine(settings.get("sqlalchemy.url") or get_database_url())
    factory = sessionmaker(bind=engine)

    def dbsession(request):
        session = factory()
        zope.sqlalchemy.register(session, transaction_manager=request.tm)
        request.add_finished_callback(lambda r: session.close())
        return session

    with Configurator(settings=settings) as config:
        config.include("pyramid_tm")
        config.add_request_method(dbsession, "dbsession", reify=True)
        config.add_subscriber(add_cors, NewResponse)
        config.add_route("cors", "/{path:.*}", request_method="OPTIONS")
        config.add_route("categories", "/api/v1/categories")
        config.add_route("category", r"/api/v1/categories/{id:\d+}")
        config.add_route("books", "/api/v1/books")
        config.add_route("book", r"/api/v1/books/{id:\d+}")
        config.scan(".views")
    return config.make_wsgi_app()
