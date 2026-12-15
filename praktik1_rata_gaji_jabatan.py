"""Praktik 1 - Membaca file CSV data karyawan (NIP, Nama, Jabatan, Gaji)
dengan csv.DictReader, lalu menghitung dan menampilkan rata-rata gaji
per jabatan.

Jalankan dari direktori repositori ini:
    python praktik1_rata_gaji_jabatan.py
"""

import csv
from collections import defaultdict
from pathlib import Path

FILE_KARYAWAN = Path("karyawan.csv")

DATA_DEMO = [
    ("198501012010011001", "Andi Pratama", "Manager", 16000000),
    ("198703152012012002", "Budi Santoso", "Manager", 14000000),
    ("199002202015011003", "Citra Lestari", "Supervisor", 10000000),
    ("199105102016012004", "Dedi Kurniawan", "Supervisor", 9500000),
    ("199208302017011005", "Eka Wijaya", "Supervisor", 9000000),
    ("199504122019012006", "Fitri Rahmawati", "Staff", 6500000),
    ("199606252020011007", "Gilang Ramadhan", "Staff", 6000000),
    ("199711082021012008", "Hana Pertiwi", "Staff", 6200000),
    ("199803192022011009", "Irfan Hakim", "Staff", 5800000),
    ("199909272023012010", "Joko Susilo", "Staff", 6500000),
    ("200001152024011011", "Kiki Amelia", "Admin", 4800000),
    ("200102282024012012", "Lukman Nulhakim", "Admin", 4700000),
]


def buat_data_demo(path):
    """Buat file CSV demo jika belum ada."""
    if path.exists():
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        penulis = csv.writer(f)
        penulis.writerow(["NIP", "Nama", "Jabatan", "Gaji"])
        penulis.writerows(DATA_DEMO)


def rata_rata_gaji_per_jabatan(path):
    """Baca CSV karyawan dengan DictReader, hitung rata-rata gaji per jabatan.

    Mengembalikan dict {jabatan: (jumlah_karyawan, rata_rata_gaji)}.
    """
    total_gaji = defaultdict(int)
    jumlah = defaultdict(int)

    with open(path, newline="", encoding="utf-8") as f:
        pembaca = csv.DictReader(f)
        for baris in pembaca:
            jabatan = baris["Jabatan"]
            gaji = int(baris["Gaji"])
            total_gaji[jabatan] += gaji
            jumlah[jabatan] += 1

    return {
        jabatan: (jumlah[jabatan], total_gaji[jabatan] / jumlah[jabatan])
        for jabatan in total_gaji
    }


def format_rupiah(nilai):
    return f"Rp {nilai:,.0f}".replace(",", ".")


def main():
    buat_data_demo(FILE_KARYAWAN)
    hasil = rata_rata_gaji_per_jabatan(FILE_KARYAWAN)

    total_karyawan = sum(jumlah for jumlah, _ in hasil.values())
    total_gaji = sum(jumlah * rata for jumlah, rata in hasil.values())

    print("=== Rata-rata Gaji per Jabatan ===")
    print(f"Membaca {total_karyawan} data karyawan dari {FILE_KARYAWAN}")
    print()
    print(f"{'Jabatan':<14}{'Jumlah':>7}   {'Rata-rata Gaji':>15}")
    print("-" * 41)
    for jabatan, (jumlah, rata) in hasil.items():
        print(f"{jabatan:<14}{jumlah:>7}   {format_rupiah(rata):>15}")
    print("-" * 41)
    print(f"{'TOTAL':<14}{total_karyawan:>7}   "
          f"{format_rupiah(total_gaji / total_karyawan):>15}")


if __name__ == "__main__":
    main()
