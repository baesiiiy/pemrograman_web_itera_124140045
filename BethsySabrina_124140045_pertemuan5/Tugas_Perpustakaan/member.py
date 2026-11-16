# ==============================================================================
# Berkas: member.py
# Deskripsi: Class Member (anggota perpustakaan)
# ==============================================================================

from datetime import date
from library_item import LibraryItem


class Member:
    """Anggota perpustakaan yang dapat meminjam item (maksimal 3 item)."""

    MAKS_PINJAM = 3

    def __init__(self, member_id: str, nama: str):
        self._member_id = member_id          # protected
        self.__nama = nama                   # private
        self.__daftar_pinjaman = []          # private: item yang sedang dipinjam
        self.__total_denda = 0.0             # private

    @property
    def member_id(self) -> str:
        return self._member_id

    @property
    def nama(self) -> str:
        return self.__nama

    @property
    def daftar_pinjaman(self) -> list:
        """Mengembalikan salinan list agar data asli tidak bisa diubah dari luar."""
        return list(self.__daftar_pinjaman)

    @property
    def total_denda(self) -> float:
        return self.__total_denda

    def pinjam(self, item: LibraryItem, tanggal_pinjam: date = None) -> bool:
        """Meminjam item jika kuota belum penuh dan item tersedia."""
        if len(self.__daftar_pinjaman) >= self.MAKS_PINJAM:
            print(f"  [GAGAL] {self.__nama} sudah mencapai batas {self.MAKS_PINJAM} pinjaman.")
            return False
        if item.pinjam(self.__nama, tanggal_pinjam):
            self.__daftar_pinjaman.append(item)
            return True
        return False

    def kembalikan(self, item: LibraryItem, tanggal_kembali: date = None) -> bool:
        """Mengembalikan item dan mencatat denda (dihitung otomatis dari jatuh tempo)."""
        if item not in self.__daftar_pinjaman:
            print(f"  [GAGAL] {self.__nama} tidak meminjam '{item.judul}'.")
            return False
        self.__total_denda += item.kembalikan(tanggal_kembali)
        self.__daftar_pinjaman.remove(item)
        return True

    def __str__(self) -> str:
        return (f"Member {self._member_id}: {self.__nama} | "
                f"Pinjaman: {len(self.__daftar_pinjaman)}/{self.MAKS_PINJAM} | "
                f"Total denda: Rp {self.__total_denda:,.0f}")
