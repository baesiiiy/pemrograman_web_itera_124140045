# ==============================================================================
# Berkas: main.py
# Deskripsi: Skrip uji sistem manajemen perpustakaan sederhana
# ==============================================================================

from datetime import date, timedelta

from library_item import Book, Magazine, DVD, LibraryItem
from library import Library
from member import Member


def cetak_hasil(hasil):
    if not hasil:
        print("  (tidak ditemukan)")
    for item in hasil:
        print("  ", item)


def main():
    hari_ini = date.today()
    perpus = Library("Perpustakaan ITERA")

    print("--- 1. MENAMBAHKAN ITEM ---")
    perpus.tambah_item(Book("B001", "Pemrograman Python", 2022, "Budi Raharjo", "978-602-1", 320))
    perpus.tambah_item(Book("B002", "Basis Data Lanjut", 2021, "Siti Aminah", "978-602-2", 280))
    perpus.tambah_item(Book("B003", "Algoritma dan Struktur Data", 2020, "Andi Wijaya", "978-602-3", 410))
    perpus.tambah_item(Magazine("M001", "Tech Today", 2026, "Media Digital", "Edisi 11/2026"))
    perpus.tambah_item(Magazine("M002", "Sains Populer", 2026, "Ilmu Press", "Edisi 10/2026"))
    perpus.tambah_item(DVD("D001", "Dokumenter Dunia Digital", 2024, "Rina Kusuma", 95))
    perpus.tambah_item(Book("B001", "Buku Duplikat", 2023, "-", "-", 1))  # ID kembar -> ditolak

    perpus.tampilkan_katalog()

    print("\n--- 2. PENCARIAN ---")
    print("Cari ID 'M001':")
    cetak_hasil([i for i in [perpus.cari_berdasarkan_id("M001")] if i])
    print("Cari judul 'python':")
    cetak_hasil(perpus.cari_berdasarkan_judul("python"))
    print("Cari judul 'xyz':")
    cetak_hasil(perpus.cari_berdasarkan_judul("xyz"))

    print("\n--- 3. PEMINJAMAN & STATUS KETERSEDIAAN ---")
    anggota = Member("A001", "Ahmad Fadhil")
    # Tanggal pinjam disimulasikan di masa lalu agar keterlambatan bisa didemonstrasikan
    anggota.pinjam(perpus.cari_berdasarkan_id("B001"), hari_ini - timedelta(days=19))  # jatuh tempo 14 hari
    anggota.pinjam(perpus.cari_berdasarkan_id("M001"), hari_ini - timedelta(days=12))  # jatuh tempo 7 hari
    anggota.pinjam(perpus.cari_berdasarkan_id("D001"), hari_ini - timedelta(days=5))   # jatuh tempo 3 hari
    Member("A002", "Nabila Putri").pinjam(perpus.cari_berdasarkan_id("B001"))  # gagal

    perpus.tampilkan_katalog(hanya_tersedia=True)

    print("\n--- 4. PENGEMBALIAN & DENDA OTOMATIS (POLIMORFISME) ---")
    # Semua terlambat 5 hari, tetapi tarif denda berbeda tiap jenis item
    anggota.kembalikan(perpus.cari_berdasarkan_id("B001"))  # 5 x 1.000
    anggota.kembalikan(perpus.cari_berdasarkan_id("M001"))  # 5 x   500
    anggota.kembalikan(perpus.cari_berdasarkan_id("D001"))  # 2 x 2.000
    print(anggota)

    print("\n--- 5. MENGHAPUS ITEM ---")
    Member("A003", "Citra Dewi").pinjam(perpus.cari_berdasarkan_id("B003"))
    perpus.hapus_item("B003")   # gagal: sedang dipinjam
    perpus.hapus_item("M002")   # berhasil
    perpus.hapus_item("Z999")   # gagal: tidak ada
    print("Jumlah item sekarang:", len(perpus))

    print("\n--- 6. BUKTI ENCAPSULATION & ABSTRACT CLASS ---")
    buku = perpus.cari_berdasarkan_id("B002")
    try:
        buku.is_dipinjam = True  # property read-only
    except AttributeError:
        print("is_dipinjam bersifat read-only (AttributeError)")
    try:
        buku.judul = "   "  # setter menolak judul kosong
    except ValueError as err:
        print("Validasi judul:", err)
    try:
        LibraryItem("X", "Abstrak", 2026)
    except TypeError as err:
        print("Abstract class:", err)


if __name__ == "__main__":
    main()
