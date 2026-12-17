from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))


class BookSchema(Schema):
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=1, max=150))
    author = fields.String(required=True, validate=validate.Length(min=2, max=100))
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    category_id = fields.Integer(required=True)
    category = fields.Nested(CategorySchema, dump_only=True)
