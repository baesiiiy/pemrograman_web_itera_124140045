# Tugas Pertemuan 5 - Sistem Manajemen Perpustakaan Sederhana

## Identitas Mahasiswa
- **Nama Lengkap** : Bethsy Sabrina
- **NIM**          : 124140045
- **Kelas**        : RA 

## Deskripsi Program
Program mengelola koleksi perpustakaan berisi buku dan majalah. Alurnya: `main.py`
membuat objek `Library`, menambahkan beberapa `Book`, `Magazine`, dan `DVD`, menampilkan
katalog, mencari item berdasarkan judul/ID, lalu mendemonstrasikan peminjaman,
pengembalian (denda dihitung otomatis dari tanggal jatuh tempo), dan penghapusan item.

Penerapan konsep OOP:

| Pilar | Penerapan |
|-------|-----------|
| **Class & Object** | `LibraryItem`, `Book`, `Magazine`, `Member`, dan `Library` masing-masing memodelkan satu entitas. |
| **Inheritance** | `Book`, `Magazine`, dan `DVD` mewarisi `LibraryItem` dan memakai `super().__init__()`. |
| **Abstract Class** | `LibraryItem(ABC)` memiliki abstract method `get_detail()`, `hitung_denda()`, dan abstract property `masa_pinjam_hari`. Class ini tidak bisa diinstansiasi langsung. |
| **Encapsulation** | Atribut private `__judul`, `__dipinjam`, `__peminjam` (LibraryItem), `__koleksi` (Library), serta `__daftar_pinjaman` dan `__total_denda` (Member). Atribut protected: `_item_id`, `_tahun_terbit`. |
| **Property Decorator** | `judul` (getter + setter berisi validasi), `is_dipinjam` (read-only), `item_id`, `peminjam`, dan properti pada `Member`. |
| **Polymorphism** | `Library.tampilkan_katalog()` memanggil `get_detail()` pada tiap item tanpa `if-elif`; `hitung_denda()` menghasilkan tarif berbeda (buku Rp 1.000/hari, majalah Rp 500/hari, DVD Rp 2.000/hari). |

## Fitur Tambahan
- **Subclass `DVD`**: masa pinjam 3 hari, denda Rp 2.000/hari.
- **`Library.hapus_item(item_id)`**: item yang sedang dipinjam tidak dapat dihapus.
- **Jatuh tempo otomatis** (`datetime`): tanggal jatuh tempo dihitung saat meminjam, dan hari keterlambatan dihitung otomatis saat mengembalikan.

## Struktur Berkas
```
tugas_perpustakaan/
├── library_item.py   # LibraryItem (abstract), Book, Magazine, DVD
├── member.py         # Member
├── library.py        # Library
└── main.py           # Program uji
```

## Panduan Menjalankan Program
```bash
cd tugas_perpustakaan
python main.py
```
Membutuhkan Python 3.10+ (tidak ada library tambahan).

## Screenshot Output
> Tempelkan screenshot terminal saat `python main.py` dijalankan (fitur tambah item, pencarian, dan katalog).

![Output](Screenshot_1.png)

![Output](Screenshot_2.png)

![Output](Screenshot_3.png)
