"""Praktik 3 - Fungsi convert_csv_to_json() yang membaca file CSV dan
mengkonversinya ke format JSON. Header CSV menjadi key dan setiap baris
data menjadi satu dictionary di dalam list.

Jalankan dari direktori repositori ini:
    python praktik3_convert_csv_json.py
"""

import csv
import json
from pathlib import Path

FILE_CSV = Path("produk.csv")
FILE_JSON = Path("produk.json")

DATA_DEMO = [
    ("PRD001", "Laptop ASUS Vivobook", "Elektronik", 8500000, 12),
    ("PRD002", "Mouse Wireless Logitech", "Elektronik", 250000, 45),
    ("PRD003", "Meja Kerja Kayu Jati", "Furnitur", 1750000, 8),
    ("PRD004", "Kursi Ergonomis", "Furnitur", 1250000, 15),
]


def buat_data_demo(path):
    """Buat file CSV demo jika belum ada."""
    if path.exists():
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        penulis = csv.writer(f)
        penulis.writerow(["Kode", "Nama", "Kategori", "Harga", "Stok"])
        penulis.writerows(DATA_DEMO)


def _konversi_nilai(nilai):
    """Ubah string angka menjadi int/float agar JSON tidak serba string."""
    try:
        return int(nilai)
    except ValueError:
        try:
            return float(nilai)
        except ValueError:
            return nilai


def convert_csv_to_json(csv_path, json_path):
    """Konversi file CSV ke JSON.

    Header CSV menjadi key; setiap baris data menjadi satu dictionary
    di dalam list. Nilai yang berupa angka dikonversi ke int/float.
    Mengembalikan list of dictionary hasil konversi.
    """
    with open(csv_path, newline="", encoding="utf-8") as f:
        pembaca = csv.DictReader(f)
        data = [
            {key: _konversi_nilai(value) for key, value in baris.items()}
            for baris in pembaca
        ]

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return data


def main():
    buat_data_demo(FILE_CSV)

    print("=== Konversi CSV ke JSON ===")
    print(f"File sumber : {FILE_CSV}")
    data = convert_csv_to_json(FILE_CSV, FILE_JSON)
    print(f"File tujuan : {FILE_JSON}")
    print(f"Berhasil mengkonversi {len(data)} baris data.")
    print()
    print("Isi JSON (data pertama sebagai contoh):")
    print(json.dumps(data[0], indent=2, ensure_ascii=False))
    print(f"... dan {len(data) - 1} produk lainnya di {FILE_JSON}")


if __name__ == "__main__":
    main()
