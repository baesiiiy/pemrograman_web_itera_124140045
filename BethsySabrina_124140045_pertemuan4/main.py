# ===================================================
# Berkas: main.py
# Deskripsi: Program utama yang memakai modul math_operations
# ===================================================

# Cara impor 1: impor seluruh modul
import math_operations

# Cara impor 2: impor fungsi/konstanta spesifik
from math_operations import luas_lingkaran, keliling_lingkaran, PI

# Cara impor 3: impor dengan alias
import math_operations as mo


def tampilkan_geometri() -> None:
    """Menguji seluruh fungsi geometri dengan beberapa nilai input."""
    print("=" * 50)
    print(" GEOMETRI")
    print("=" * 50)
    print(f"Konstanta PI = {PI}\n")

    print("-- Persegi --")
    for sisi in [4, 7.5, 10]:
        luas = math_operations.luas_persegi(sisi)
        keliling = math_operations.keliling_persegi(sisi)
        print(f"Sisi {sisi:>5}: luas = {luas:>8.2f} | keliling = {keliling:>8.2f}")

    print("\n-- Persegi Panjang --")
    for p, l in [(5, 3), (10, 4.5), (12, 8)]:
        luas = math_operations.luas_persegi_panjang(p, l)
        keliling = math_operations.keliling_persegi_panjang(p, l)
        print(f"{p:>4} x {l:<4}: luas = {luas:>8.2f} | keliling = {keliling:>8.2f}")

    print("\n-- Lingkaran --")
    for r in [3, 7, 10.5]:
        print(f"r = {r:>5}: luas = {luas_lingkaran(r):>8.2f} | keliling = {keliling_lingkaran(r):>8.2f}")


def tampilkan_suhu() -> None:
    """Menguji seluruh fungsi konversi suhu dengan beberapa nilai input."""
    print("\n" + "=" * 50)
    print(" KONVERSI SUHU")
    print("=" * 50)
    print(f"{'Celsius':>10}{'Fahrenheit':>14}{'Kelvin':>12}")
    for c in [-10, 0, 25, 37, 100]:
        f = mo.celsius_ke_fahrenheit(c)
        k = mo.celsius_ke_kelvin(c)
        print(f"{c:>10.2f}{f:>14.2f}{k:>12.2f}")


def main() -> None:
    tampilkan_geometri()
    tampilkan_suhu()


if __name__ == "__main__":
    main()
