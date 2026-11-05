# ===================================================
# Berkas: tugas2_nilai_mahasiswa.py
# Deskripsi: Program pengelolaan data nilai mahasiswa
# ===================================================

BOBOT_UTS = 0.30
BOBOT_UAS = 0.40
BOBOT_TUGAS = 0.30

data_mahasiswa = [
    {"nama": "Bethsy Sabrina", "nim": "124140045", "nilai_uts": 85, "nilai_uas": 90, "nilai_tugas": 88},
    {"nama": "Salsabila Afra Gunas", "nim": "124140069", "nilai_uts": 75, "nilai_uas": 70, "nilai_tugas": 80},
    {"nama": "Tarisa Menova", "nim": "124140039", "nilai_uts": 60, "nilai_uas": 65, "nilai_tugas": 70},
    {"nama": "Dina Olivia", "nim": "124140213", "nilai_uts": 55, "nilai_uas": 50, "nilai_tugas": 60},
    {"nama": "Yoga Aditomo", "nim": "124140081", "nilai_uts": 40, "nilai_uas": 45, "nilai_tugas": 50},
    {"nama": "Guntur Anggoro", "nim": "124140105", "nilai_uts": 78, "nilai_uas": 82, "nilai_tugas": 75},
]


def hitung_nilai_akhir(uts: float, uas: float, tugas: float) -> float:
    """
    Menghitung nilai akhir berbobot.

    Parameter:
        uts (float): nilai UTS.
        uas (float): nilai UAS.
        tugas (float): nilai tugas.

    Return:
        float: (30% * UTS) + (40% * UAS) + (30% * Tugas).
    """
    return (BOBOT_UTS * uts) + (BOBOT_UAS * uas) + (BOBOT_TUGAS * tugas)


def tentukan_grade(nilai_akhir: float) -> str:
    """
    Menentukan grade berdasarkan nilai akhir.

    Parameter:
        nilai_akhir (float): nilai akhir mahasiswa.

    Return:
        str: grade A, B, C, D, atau E.
    """
    if nilai_akhir >= 80:
        return "A"
    elif nilai_akhir >= 70:
        return "B"
    elif nilai_akhir >= 60:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


def proses_data(daftar: list) -> None:
    """
    Menambahkan kunci 'nilai_akhir' dan 'grade' ke setiap dictionary mahasiswa.

    Parameter:
        daftar (list): list of dictionary data mahasiswa.

    Return:
        None (list dimodifikasi langsung).
    """
    for mhs in daftar:
        mhs["nilai_akhir"] = hitung_nilai_akhir(
            mhs["nilai_uts"], mhs["nilai_uas"], mhs["nilai_tugas"]
        )
        mhs["grade"] = tentukan_grade(mhs["nilai_akhir"])


def tampilkan_tabel(daftar: list) -> None:
    """
    Menampilkan data mahasiswa dalam format tabel di terminal.

    Parameter:
        daftar (list): list of dictionary data mahasiswa (sudah diproses).

    Return:
        None.
    """
    garis = "=" * 66
    print(garis)
    print(f"{'No':<4}{'Nama':<22}{'NIM':<14}{'Nilai Akhir':>12}{'Grade':>8}")
    print(garis)
    for no, mhs in enumerate(daftar, start=1):
        print(
            f"{no:<4}{mhs['nama']:<22}{mhs['nim']:<14}"
            f"{mhs['nilai_akhir']:>12.2f}{mhs['grade']:>8}"
        )
    print(garis)


def tampilkan_info(judul: str, mhs: dict) -> None:
    """
    Menampilkan informasi lengkap satu mahasiswa.

    Parameter:
        judul (str): judul yang ditampilkan.
        mhs (dict): data mahasiswa.

    Return:
        None.
    """
    print(f"\n{judul}")
    print(f"  Nama        : {mhs['nama']}")
    print(f"  NIM         : {mhs['nim']}")
    print(f"  UTS/UAS/Tgs : {mhs['nilai_uts']} / {mhs['nilai_uas']} / {mhs['nilai_tugas']}")
    print(f"  Nilai Akhir : {mhs['nilai_akhir']:.2f}")
    print(f"  Grade       : {mhs['grade']}")


def main():
    proses_data(data_mahasiswa)

    print("\n DATA NILAI MAHASISWA")
    tampilkan_tabel(data_mahasiswa)

    tertinggi = max(data_mahasiswa, key=lambda m: m["nilai_akhir"])
    terendah = min(data_mahasiswa, key=lambda m: m["nilai_akhir"])

    tampilkan_info("Mahasiswa dengan nilai akhir TERTINGGI:", tertinggi)
    tampilkan_info("Mahasiswa dengan nilai akhir TERENDAH:", terendah)


if __name__ == "__main__":
    main()
