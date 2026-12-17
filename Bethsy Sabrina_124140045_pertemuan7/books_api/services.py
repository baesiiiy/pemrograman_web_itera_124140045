from .models import Book, Category


class ApiError(Exception):
    def __init__(self, status, errors):
        self.status = status
        self.errors = errors


def get_all(db, model):
    return db.query(model).order_by(model.id).all()


def get_or_404(db, model, item_id):
    item = db.get(model, item_id)
    if item is None:
        raise ApiError(404, {"id": ["Data tidak ditemukan"]})
    return item


def save(db, model, data, item=None):
    """Buat data baru, atau ubah item yang sudah ada, setelah cek aturan bisnis."""
    if model is Category and "name" in data:
        found = db.query(Category).filter_by(name=data["name"]).first()
        if found and found is not item:
            raise ApiError(400, {"name": ["Nama kategori sudah dipakai"]})
    if model is Book and "category_id" in data:
        if db.get(Category, data["category_id"]) is None:
            raise ApiError(400, {"category_id": ["Kategori tidak ditemukan"]})
    if item is None:
        item = model()
        db.add(item)
    for key, value in data.items():
        setattr(item, key, value)
    db.flush()
    db.refresh(item)
    return item


def delete(db, item):
    if isinstance(item, Category) and item.books:
        raise ApiError(409, {"category": ["Kategori masih memiliki buku"]})
    db.delete(item)
    db.flush()
