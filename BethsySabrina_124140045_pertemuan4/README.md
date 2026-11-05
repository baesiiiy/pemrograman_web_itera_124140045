# Tugas Pertemuan 4 - Dasar Pemrograman Python

## Identitas
- **Nama** : [ Bethsy Sabrina ]
- **NIM**  : [ 124140045 ]
- **Kelas**: [ RA ]

## Deskripsi Program

### 1. `tugas1_bmi.py` - Penghitung BMI
Meminta input berat (kg) dan tinggi (m), menghitung `BMI = berat / (tinggi * tinggi)`, lalu menentukan kategori dengan `if-elif-else`:
- `< 18.5` Berat badan kurang
- `18.5 - < 25` Berat badan normal
- `25 - < 30` Berat badan berlebih
- `>= 30` Obesitas

Fungsi: `hitung_bmi()`, `tentukan_kategori()`, `baca_angka_positif()` (validasi input).

### 2. `tugas2_nilai_mahasiswa.py` - Pengelolaan Nilai Mahasiswa
Menyimpan 6 data mahasiswa dalam list of dictionary (`nama`, `nim`, `nilai_uts`, `nilai_uas`, `nilai_tugas`). Nilai akhir = 30% UTS + 40% UAS + 30% Tugas, grade A-E, ditampilkan dalam tabel rapi, serta menampilkan mahasiswa dengan nilai akhir tertinggi dan terendah.

### 3. `math_operations.py` & `main.py` - Modul Matematika
- `math_operations.py`: konstanta `PI`, luas & keliling persegi, persegi panjang, lingkaran, serta konversi Celsius ke Fahrenheit dan Kelvin.
- `main.py`: mengimpor modul dengan 3 cara (`import math_operations`, `from math_operations import ...`, `import ... as mo`) dan menguji seluruh fungsi.

## Cara Menjalankan
Buka terminal di VS Code pada folder ini, lalu jalankan:

```bash
python tugas1_bmi.py
python tugas2_nilai_mahasiswa.py
python main.py
```

## Screenshot Hasil Eksekusi

- Soal 1: `![BMI](screenshots/soal1.png)`
- Soal 2: `![Nilai](screenshots/soal2.png)`
- Soal 3: `![Modul](screenshots/soal3.png)`
