# Pemrograman Web - Pertemuan 6: RESTful API Mahasiswa & Matakuliah (Pyramid)

## Identitas
- Nama Lengkap : [ISI NAMA]
- NIM          : [ISI NIM]
- Kelas        : [RA / RB]

## Deskripsi
Aplikasi RESTful API berbasis Pyramid + SQLAlchemy + PostgreSQL untuk
mengelola data Mahasiswa dan Matakuliah (CRUD), dengan migrasi
skema menggunakan Alembic.

## Instalasi
```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install --upgrade pip setuptools
pip install -e ".[testing]"
pip install psycopg2-binary
```

## Konfigurasi Database
```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
```
Pastikan `sqlalchemy.url` di `development.ini`:
`postgresql://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa`

## Migrasi & Seeding
```bash
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

## Menjalankan Server
```bash
pserve development.ini --reload
```
Server berjalan di http://localhost:6543

## Endpoint
| Method | URL | Keterangan |
|--------|-----|------------|
| GET | /api/mahasiswa | Daftar mahasiswa |
| GET | /api/mahasiswa/{id} | Detail mahasiswa |
| POST | /api/mahasiswa | Tambah mahasiswa |
| PUT | /api/mahasiswa/{id} | Ubah mahasiswa |
| DELETE | /api/mahasiswa/{id} | Hapus mahasiswa |
| GET | /api/matakuliah | Daftar matakuliah |
| GET | /api/matakuliah/{id} | Detail matakuliah (404 jika tidak ada) |
| POST | /api/matakuliah | Tambah matakuliah (400 jika tidak valid) |
| PUT | /api/matakuliah/{id} | Ubah matakuliah |
| DELETE | /api/matakuliah/{id} | Hapus matakuliah |

## Contoh Pengujian cURL
```bash
curl http://localhost:6543/api/matakuliah
curl http://localhost:6543/api/matakuliah/1
curl -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF4001","nama_mk":"Kecerdasan Buatan","sks":3,"semester":7}'
curl -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" \
  -d '{"nama_mk":"Tanpa Kode","sks":3,"semester":3}'
curl -X PUT http://localhost:6543/api/matakuliah/1 -H "Content-Type: application/json" \
  -d '{"sks":4}'
curl -X DELETE http://localhost:6543/api/matakuliah/4
curl http://localhost:6543/api/matakuliah/4
```

## Screenshot Pengujian
## Screenshot Pengujian

### 1. GET (Matakuliah dan Mahasiswa)
![GET semua dan GET satu](screenshots/01_get.png)

### 2. Matakuliah: POST, Validasi 400, PUT
![POST, validasi 400, dan PUT matakuliah](screenshots/02_matakuliah_post_validasi_put.png)

### 3. Matakuliah: DELETE dan 404
![DELETE dan 404 matakuliah](screenshots/03_matakuliah_delete_404.png)

### 4. Mahasiswa: POST, Validasi 400, PUT, DELETE, 404
![CRUD mahasiswa](screenshots/04_mahasiswa_crud.png)