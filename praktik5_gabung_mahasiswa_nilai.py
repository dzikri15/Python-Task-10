"""Praktik 5 - Membaca dua file CSV (data mahasiswa dan data nilai),
menggabungkan data berdasarkan NIM, lalu menyimpan hasil penggabungan ke
file JSON. Dilengkapi validasi data dan error handling yang lengkap:
NIM tidak dikenal, nilai bukan angka, dan nilai di luar rentang 0-100
dilewati dengan peringatan (fail-fast di pintu masuk data).

Jalankan dari direktori repositori ini:
    python praktik5_gabung_mahasiswa_nilai.py
"""

import csv
import json
from pathlib import Path

FILE_MAHASISWA = Path("data_mahasiswa.csv")
FILE_NILAI = Path("data_nilai.csv")
FILE_HASIL = Path("hasil_gabungan.json")

DATA_MAHASISWA = [
    ("20241320004", "Muhammad Dzikri Sagara", "Sistem Informasi"),
    ("20241320030", "Muhammad Alamsyah", "Sistem Informasi"),
    ("20241320038", "Fakhry Ahmad Fauzan", "Teknik Informatika"),
    ("20241320039", "Jilan Jalilah", "Sistem Informasi"),
    ("20241320034", "Keysha Aprilya Salsabila", "Manajemen Informatika"),
]

DATA_NILAI = [
    ("20241320004", "SI501", "90"),
    ("20241320004", "SI502", "85"),
    ("20241320004", "SI503", "88"),
    ("20241320030", "SI501", "82"),
    ("20241320030", "SI502", "78"),
    ("20241320030", "SI503", "85"),
    ("20241320038", "SI501", "88"),
    ("20241320038", "SI502", "92"),
    ("20241320038", "SI503", "84"),
    ("20241320039", "SI501", "95"),
    ("20241320039", "SI502", "90"),
    ("20241320039", "SI503", "93"),
    ("20241320034", "SI501", "80"),
    ("20241320034", "SI502", "84"),
    ("20241320034", "SI503", "79"),
    # Tiga baris bermasalah untuk menguji validasi:
    ("20241320999", "SI501", "75"),               # NIM tidak dikenal
    ("20241320004", "SI504", "delapan puluh"),    # nilai bukan angka
    ("20241320030", "SI504", "105"),              # nilai di luar rentang
]


def buat_data_demo():
    """Buat kedua file CSV demo jika belum ada."""
    if not FILE_MAHASISWA.exists():
        with open(FILE_MAHASISWA, "w", newline="", encoding="utf-8") as f:
            penulis = csv.writer(f)
            penulis.writerow(["NIM", "Nama", "Prodi"])
            penulis.writerows(DATA_MAHASISWA)
    if not FILE_NILAI.exists():
        with open(FILE_NILAI, "w", newline="", encoding="utf-8") as f:
            penulis = csv.writer(f)
            penulis.writerow(["NIM", "Kode_MK", "Nilai"])
            penulis.writerows(DATA_NILAI)


def gabung_mahasiswa_nilai(file_mahasiswa, file_nilai, file_hasil):
    """Gabungkan data mahasiswa + nilai berdasarkan NIM, simpan ke JSON.

    Baris nilai yang tidak valid dilewati dengan peringatan.
    Mengembalikan list hasil penggabungan.
    """
    mahasiswa = {}
    with open(file_mahasiswa, newline="", encoding="utf-8") as f:
        for baris in csv.DictReader(f):
            mahasiswa[baris["NIM"]] = {
                "nim": baris["NIM"],
                "nama": baris["Nama"],
                "prodi": baris["Prodi"],
                "nilai": [],
            }

    total_baris_nilai = 0
    with open(file_nilai, newline="", encoding="utf-8") as f:
        for baris in csv.DictReader(f):
            total_baris_nilai += 1
            nim = baris["NIM"]
            if nim not in mahasiswa:
                print(f"[PERINGATAN] NIM {nim} tidak ditemukan, "
                      "baris dilewati")
                continue
            try:
                nilai = float(baris["Nilai"])
            except ValueError:
                print(f"[PERINGATAN] Nilai {baris['Nilai']!r} bukan angka, "
                      "baris dilewati")
                continue
            if not 0 <= nilai <= 100:
                print(f"[PERINGATAN] Nilai {nilai:.0f} di luar rentang "
                      "0-100, baris dilewati")
                continue
            mahasiswa[nim]["nilai"].append(
                {"kode_mk": baris["Kode_MK"], "nilai": nilai}
            )

    hasil = []
    for data in mahasiswa.values():
        daftar_nilai = [n["nilai"] for n in data["nilai"]]
        data["rata_rata"] = (
            round(sum(daftar_nilai) / len(daftar_nilai), 2)
            if daftar_nilai else 0
        )
        hasil.append(data)

    with open(file_hasil, "w", encoding="utf-8") as f:
        json.dump(hasil, f, indent=2, ensure_ascii=False)

    return hasil, total_baris_nilai


def main():
    buat_data_demo()

    print("=== Gabung Data Mahasiswa + Nilai ===")
    try:
        hasil, total_nilai = gabung_mahasiswa_nilai(
            FILE_MAHASISWA, FILE_NILAI, FILE_HASIL
        )
    except FileNotFoundError as e:
        print(f"[ERROR] File tidak ditemukan: {e.filename}")
        return

    print(f"Membaca {len(hasil)} data mahasiswa, {total_nilai} baris nilai")
    print(f"Hasil penggabungan disimpan ke {FILE_HASIL}")
    print()
    print(f"{'NIM':<13}{'Nama':<27}{'MK':>3}  {'Rata-rata':>9}")
    print("-" * 54)
    for data in hasil:
        print(f"{data['nim']:<13}{data['nama']:<27}"
              f"{len(data['nilai']):>3}  {data['rata_rata']:>9.2f}")


if __name__ == "__main__":
    main()
