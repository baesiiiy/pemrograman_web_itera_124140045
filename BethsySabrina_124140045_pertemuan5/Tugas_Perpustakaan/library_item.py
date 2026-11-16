# ==============================================================================
# Berkas: library_item.py
# Deskripsi: Abstract class LibraryItem beserta subclass Book, Magazine, dan DVD
# ==============================================================================

from abc import ABC, abstractmethod
from datetime import date, timedelta


class LibraryItem(ABC):
    """
    Abstract base class untuk semua item perpustakaan.
    Class ini tidak dapat diinstansiasi langsung; subclass wajib
    mengimplementasikan get_detail(), hitung_denda(), dan masa_pinjam_hari.
    """

    def __init__(self, item_id: str, judul: str, tahun_terbit: int):
        # Protected: boleh diakses subclass, tidak disarankan dari luar
        self._item_id = item_id
        self._tahun_terbit = tahun_terbit

        # Private: dilindungi name mangling (_LibraryItem__...)
        self.__judul = None
        self.__dipinjam = False
        self.__peminjam = None
        self.__jatuh_tempo = None

        # Memakai setter agar validasi judul langsung berjalan
        self.judul = judul

    # ----------------------------- PROPERTIES -------------------------------
    @property
    def item_id(self) -> str:
        """ID item (read-only)."""
        return self._item_id

    @property
    def judul(self) -> str:
        """Getter judul item."""
        return self.__judul

    @judul.setter
    def judul(self, nilai: str):
        """Setter judul dengan validasi: tidak boleh kosong."""
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Judul tidak boleh kosong!")
        self.__judul = nilai.strip()

    @property
    def is_dipinjam(self) -> bool:
        """Status peminjaman (read-only, hanya berubah via pinjam/kembalikan)."""
        return self.__dipinjam

    @property
    def peminjam(self):
        """Nama peminjam saat ini (None jika tersedia)."""
        return self.__peminjam

    @property
    def jatuh_tempo(self):
        """Tanggal jatuh tempo pengembalian (None jika tersedia)."""
        return self.__jatuh_tempo

    # ------------------------- ABSTRACT METHODS -----------------------------
    @property
    @abstractmethod
    def masa_pinjam_hari(self) -> int:
        """Lama masa peminjaman (hari) untuk jenis item ini."""

    @abstractmethod
    def get_detail(self) -> str:
        """Mengembalikan detail lengkap item sesuai jenisnya."""

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> float:
        """Menghitung denda keterlambatan sesuai tarif jenis item."""

    # -------------------------- CONCRETE METHODS ----------------------------
    def pinjam(self, nama_peminjam: str, tanggal_pinjam: date = None) -> bool:
        """
        Meminjam item. Jatuh tempo dihitung otomatis dari masa_pinjam_hari.
        tanggal_pinjam bersifat opsional (default: hari ini), berguna untuk simulasi.
        """
        if self.__dipinjam:
            print(f"  [GAGAL] '{self.judul}' sedang dipinjam oleh {self.__peminjam}.")
            return False
        tanggal_pinjam = tanggal_pinjam or date.today()
        self.__dipinjam = True
        self.__peminjam = nama_peminjam
        self.__jatuh_tempo = tanggal_pinjam + timedelta(days=self.masa_pinjam_hari)
        print(f"  [OK] '{self.judul}' dipinjam oleh {nama_peminjam}. "
              f"Jatuh tempo: {self.__jatuh_tempo.strftime('%d-%m-%Y')}.")
        return True

    def hitung_keterlambatan(self, tanggal_kembali: date = None) -> int:
        """Menghitung jumlah hari terlambat berdasarkan jatuh tempo."""
        if self.__jatuh_tempo is None:
            return 0
        tanggal_kembali = tanggal_kembali or date.today()
        return max(0, (tanggal_kembali - self.__jatuh_tempo).days)

    def kembalikan(self, tanggal_kembali: date = None) -> float:
        """
        Mengembalikan item. Hari terlambat dihitung otomatis dari jatuh tempo,
        lalu denda dihitung lewat hitung_denda() milik subclass (polimorfisme).
        """
        if not self.__dipinjam:
            print(f"  [GAGAL] '{self.judul}' tidak sedang dipinjam.")
            return 0.0
        terlambat = self.hitung_keterlambatan(tanggal_kembali)
        denda = self.hitung_denda(terlambat)
        print(f"  [OK] '{self.judul}' dikembalikan oleh {self.__peminjam}. "
              f"Terlambat {terlambat} hari, denda: Rp {denda:,.0f}")
        self.__dipinjam = False
        self.__peminjam = None
        self.__jatuh_tempo = None
        return denda

    def __str__(self) -> str:
        if self.__dipinjam:
            status = (f"Dipinjam ({self.__peminjam}, jatuh tempo "
                      f"{self.__jatuh_tempo.strftime('%d-%m-%Y')})")
        else:
            status = "Tersedia"
        return f"[{self._item_id}] {self.judul} ({self._tahun_terbit}) - {status}"


class Book(LibraryItem):
    """Buku: masa pinjam 14 hari, denda Rp 1.000 per hari."""

    DENDA_PER_HARI = 1000

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 penulis: str, isbn: str, jumlah_halaman: int):
        super().__init__(item_id, judul, tahun_terbit)
        self.penulis = penulis
        self.isbn = isbn
        self.jumlah_halaman = jumlah_halaman

    @property
    def masa_pinjam_hari(self) -> int:
        return 14

    def get_detail(self) -> str:
        return (f"BUKU     | {self}\n"
                f"           Penulis: {self.penulis} | ISBN: {self.isbn} | "
                f"{self.jumlah_halaman} halaman")

    def hitung_denda(self, hari_terlambat: int) -> float:
        return max(0, hari_terlambat) * self.DENDA_PER_HARI


class Magazine(LibraryItem):
    """Majalah: masa pinjam 7 hari, denda Rp 500 per hari."""

    DENDA_PER_HARI = 500

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 penerbit: str, edisi: str):
        super().__init__(item_id, judul, tahun_terbit)
        self.penerbit = penerbit
        self.edisi = edisi

    @property
    def masa_pinjam_hari(self) -> int:
        return 7

    def get_detail(self) -> str:
        return (f"MAJALAH  | {self}\n"
                f"           Penerbit: {self.penerbit} | Edisi: {self.edisi}")

    def hitung_denda(self, hari_terlambat: int) -> float:
        return max(0, hari_terlambat) * self.DENDA_PER_HARI


class DVD(LibraryItem):
    """DVD: masa pinjam 3 hari, denda Rp 2.000 per hari."""

    DENDA_PER_HARI = 2000

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 sutradara: str, durasi_menit: int):
        super().__init__(item_id, judul, tahun_terbit)
        self.sutradara = sutradara
        self.durasi_menit = durasi_menit

    @property
    def masa_pinjam_hari(self) -> int:
        return 3

    def get_detail(self) -> str:
        return (f"DVD      | {self}\n"
                f"           Sutradara: {self.sutradara} | Durasi: {self.durasi_menit} menit")

    def hitung_denda(self, hari_terlambat: int) -> float:
        return max(0, hari_terlambat) * self.DENDA_PER_HARI
