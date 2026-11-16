# ==============================================================================
# Berkas: library.py
# Deskripsi: Class Library untuk mengelola koleksi item perpustakaan
# ==============================================================================

from library_item import LibraryItem


class Library:
    """Mengelola koleksi LibraryItem (tambah, tampil, dan cari)."""

    def __init__(self, nama: str):
        self.nama = nama
        # Private: koleksi hanya boleh diubah lewat method Library
        self.__koleksi = {}  # key: item_id, value: LibraryItem

    def tambah_item(self, item: LibraryItem) -> bool:
        """Menambahkan item ke koleksi. Menolak ID duplikat dan tipe yang salah."""
        if not isinstance(item, LibraryItem):
            print("  [GAGAL] Hanya objek LibraryItem yang dapat ditambahkan.")
            return False
        if item.item_id in self.__koleksi:
            print(f"  [GAGAL] ID '{item.item_id}' sudah terdaftar.")
            return False
        self.__koleksi[item.item_id] = item
        print(f"  [OK] '{item.judul}' ditambahkan ke {self.nama}.")
        return True

    def hapus_item(self, item_id: str) -> bool:
        """Menghapus item dari koleksi. Item yang sedang dipinjam tidak boleh dihapus."""
        item = self.__koleksi.get(item_id)
        if item is None:
            print(f"  [GAGAL] ID '{item_id}' tidak ditemukan.")
            return False
        if item.is_dipinjam:
            print(f"  [GAGAL] '{item.judul}' sedang dipinjam dan tidak dapat dihapus.")
            return False
        del self.__koleksi[item_id]
        print(f"  [OK] '{item.judul}' dihapus dari koleksi.")
        return True

    def tampilkan_katalog(self, hanya_tersedia: bool = False):
        """Menampilkan katalog. Polimorfisme: get_detail() beda tiap jenis item."""
        judul = "ITEM TERSEDIA" if hanya_tersedia else "SELURUH KATALOG"
        print(f"\n===== {judul} - {self.nama} =====")
        ditampilkan = 0
        for item in self.__koleksi.values():
            if hanya_tersedia and item.is_dipinjam:
                continue
            print(item.get_detail())
            ditampilkan += 1
        if ditampilkan == 0:
            print("(tidak ada item)")

    def cari_berdasarkan_id(self, item_id: str):
        """Mencari item berdasarkan ID. Mengembalikan None jika tidak ada."""
        return self.__koleksi.get(item_id)

    def cari_berdasarkan_judul(self, kata_kunci: str) -> list:
        """Mencari item yang judulnya mengandung kata kunci (tidak case-sensitive)."""
        kata_kunci = kata_kunci.lower()
        return [i for i in self.__koleksi.values() if kata_kunci in i.judul.lower()]

    def jumlah_item(self) -> int:
        return len(self.__koleksi)

    def __len__(self) -> int:
        return len(self.__koleksi)
