from marshmallow import ValidationError
from pyramid.response import Response
from pyramid.view import view_config

from . import services
from .models import Book, Category
from .schemas import BookSchema, CategorySchema
from .services import ApiError

RESOURCES = {
    "categories": (Category, CategorySchema), "category": (Category, CategorySchema),
    "books": (Book, BookSchema), "book": (Book, BookSchema),
}


def resource(request):
    return RESOURCES[request.matched_route.name]


def find(request):
    model, _ = resource(request)
    return services.get_or_404(request.dbsession, model, int(request.matchdict["id"]))


def load(request, partial=False):
    try:
        return resource(request)[1]().load(request.json_body, partial=partial)
    except ValidationError as err:
        raise ApiError(400, err.messages)
    except ValueError:
        raise ApiError(400, {"body": ["JSON tidak valid"]})


@view_config(route_name="categories", request_method="GET", renderer="json")
@view_config(route_name="books", request_method="GET", renderer="json")
def read_all(request):
    model, schema = resource(request)
    return schema(many=True).dump(services.get_all(request.dbsession, model))


@view_config(route_name="category", request_method="GET", renderer="json")
@view_config(route_name="book", request_method="GET", renderer="json")
def read_one(request):
    return resource(request)[1]().dump(find(request))


@view_config(route_name="categories", request_method="POST", renderer="json")
@view_config(route_name="books", request_method="POST", renderer="json")
def create(request):
    model, schema = resource(request)
    item = services.save(request.dbsession, model, load(request))
    request.response.status_int = 201
    return schema().dump(item)


@view_config(route_name="category", request_method="PUT", renderer="json")
@view_config(route_name="book", request_method="PUT", renderer="json")
def update(request):
    model, schema = resource(request)
    item = find(request)
    data = load(request, partial=True)
    return schema().dump(services.save(request.dbsession, model, data, item))


@view_config(route_name="category", request_method="DELETE")
@view_config(route_name="book", request_method="DELETE")
def remove(request):
    services.delete(request.dbsession, find(request))
    return Response(status=204)


@view_config(route_name="cors")
def preflight(request):
    return Response()


@view_config(context=ApiError, renderer="json")
def api_error(exc, request):
    request.response.status_int = exc.status
    return {"errors": exc.errors}
