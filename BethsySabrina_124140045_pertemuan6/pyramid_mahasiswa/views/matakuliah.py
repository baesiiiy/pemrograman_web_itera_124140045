from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPNotFound,
)

from ..models import Matakuliah

REQUIRED_FIELDS = ['kode_mk', 'nama_mk', 'sks', 'semester']


def _bad_request(message):
    return HTTPBadRequest(json_body={'error': message})


def _not_found(mk_id):
    return HTTPNotFound(
        json_body={'error': f'Matakuliah dengan ID {mk_id} tidak ditemukan'}
    )


def _to_positive_int(value, field):
    """Pastikan nilai berupa bilangan bulat > 0, selain itu raise ValueError"""
    if isinstance(value, str) and value.strip().isdigit():
        value = int(value)
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f'Field {field} harus berupa bilangan bulat')
    if value <= 0:
        raise ValueError(f'Field {field} harus lebih besar dari 0')
    return value


def _get_json_dict(request):
    """Ambil body JSON; raise ValueError jika tidak valid / bukan object"""
    try:
        data = request.json_body
    except ValueError:
        raise ValueError('Body request harus berupa JSON yang valid')
    if not isinstance(data, dict):
        raise ValueError('Body request harus berupa JSON object')
    return data


def _clean_text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'Field {field} harus berupa teks dan tidak boleh kosong')
    return value.strip()


# 1. READ ALL
@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    items = (
        request.dbsession.query(Matakuliah)
        .order_by(Matakuliah.id.asc())
        .all()
    )
    return {'matakuliahs': [m.to_dict() for m in items]}


# 2. READ ONE
@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    mk_id = request.matchdict['id']
    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        return _not_found(mk_id)
    return {'matakuliah': mk.to_dict()}


# 3. CREATE
@view_config(route_name='matakuliah_add', renderer='json')
def matakuliah_add(request):
    try:
        data = _get_json_dict(request)
    except ValueError as e:
        return _bad_request(str(e))

    for field in REQUIRED_FIELDS:
        if data.get(field) in (None, ''):
            return _bad_request(f'Field {field} wajib diisi!')

    try:
        kode_mk = _clean_text(data['kode_mk'], 'kode_mk')
        nama_mk = _clean_text(data['nama_mk'], 'nama_mk')
        sks = _to_positive_int(data['sks'], 'sks')
        semester = _to_positive_int(data['semester'], 'semester')
    except ValueError as e:
        return _bad_request(str(e))

    dbsession = request.dbsession
    if dbsession.query(Matakuliah).filter_by(kode_mk=kode_mk).first():
        return _bad_request(f'kode_mk {kode_mk} sudah digunakan')

    mk = Matakuliah(kode_mk=kode_mk, nama_mk=nama_mk, sks=sks, semester=semester)
    dbsession.add(mk)
    dbsession.flush()  # agar id hasil autoincrement langsung terisi

    return {'success': True, 'matakuliah': mk.to_dict()}


# 4. UPDATE
@view_config(route_name='matakuliah_update', renderer='json')
def matakuliah_update(request):
    dbsession = request.dbsession
    mk_id = request.matchdict['id']

    mk = dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        return _not_found(mk_id)

    try:
        data = _get_json_dict(request)

        if 'kode_mk' in data:
            kode_mk = _clean_text(data['kode_mk'], 'kode_mk')
            duplikat = (
                dbsession.query(Matakuliah)
                .filter(Matakuliah.kode_mk == kode_mk, Matakuliah.id != mk.id)
                .first()
            )
            if duplikat:
                raise ValueError(f'kode_mk {kode_mk} sudah digunakan')
            mk.kode_mk = kode_mk
        if 'nama_mk' in data:
            mk.nama_mk = _clean_text(data['nama_mk'], 'nama_mk')
        if 'sks' in data:
            mk.sks = _to_positive_int(data['sks'], 'sks')
        if 'semester' in data:
            mk.semester = _to_positive_int(data['semester'], 'semester')
    except ValueError as e:
        return _bad_request(str(e))

    dbsession.flush()
    return {'success': True, 'matakuliah': mk.to_dict()}


# 5. DELETE
@view_config(route_name='matakuliah_delete', renderer='json')
def matakuliah_delete(request):
    dbsession = request.dbsession
    mk_id = request.matchdict['id']

    mk = dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        return _not_found(mk_id)

    dbsession.delete(mk)
    return {
        'success': True,
        'message': f'Matakuliah dengan ID {mk_id} berhasil dihapus',
    }