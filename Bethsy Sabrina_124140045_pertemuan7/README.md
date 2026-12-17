# Tugas Pertemuan 7: Books API

Nama: Bethsy Sabrina
NIM: 124140045 
Kelas: RA

## Relasi
Satu `Category` memiliki banyak `Book` (`books.category_id` adalah foreign key ke `categories.id`).

## Menjalankan
1. `python -m venv venv`, lalu aktifkan (`source venv/bin/activate` atau `venv\Scripts\activate`)
2. `pip install -e ".[testing]"`
3. Salin `.env.example` menjadi `.env`, sesuaikan isinya
4. `psql -U postgres -h localhost -c "CREATE DATABASE books_api_db;"`
5. `alembic -c development.ini upgrade head`
6. `pserve development.ini`

## Test
`pytest tests` (memakai SQLite sementara, tidak menyentuh PostgreSQL)

## Frontend
`cd frontend && npm install && npm run dev`, buka http://localhost:5173

## Endpoint
GET, POST `/api/v1/categories` dan `/api/v1/books`; GET, PUT, DELETE `/api/v1/categories/{id}` dan `/api/v1/books/{id}`
