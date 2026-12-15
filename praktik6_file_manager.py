"""Praktik 6 - Kelas FileManager yang menyediakan metode utilitas operasi
file: read_csv(), write_csv(), read_json(), write_json(), backup(), dan
restore(). Menggunakan pathlib, context manager, encoding UTF-8 eksplisit,
dan error handling yang jelas (best practice Pertemuan 10).

Jalankan dari direktori repositori ini:
    python praktik6_file_manager.py
"""

import csv
import json
import shutil
from pathlib import Path


class FileManager:
    """Utilitas operasi file CSV/JSON berbasis pathlib."""

    def __init__(self, folder_dasar="."):
        self.folder_dasar = Path(folder_dasar)
        self.folder_dasar.mkdir(parents=True, exist_ok=True)

    def _path(self, nama_file):
        return self.folder_dasar / nama_file

    def write_csv(self, nama_file, data, fieldnames):
        """Tulis list of dict ke file CSV. Mengembalikan Path file."""
        path = self._path(nama_file)
        with open(path, "w", newline="", encoding="utf-8") as f:
            penulis = csv.DictWriter(f, fieldnames=fieldnames)
            penulis.writeheader()
            penulis.writerows(data)
        return path

    def read_csv(self, nama_file):
        """Baca file CSV menjadi list of dict (header sebagai key)."""
        path = self._path(nama_file)
        if not path.exists():
            raise FileNotFoundError(f"File CSV tidak ditemukan: {path}")
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def write_json(self, nama_file, data):
        """Tulis data ke file JSON (indentasi 2, UTF-8)."""
        path = self._path(nama_file)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return path

    def read_json(self, nama_file):
        """Baca file JSON menjadi objek Python."""
        path = self._path(nama_file)
        if not path.exists():
            raise FileNotFoundError(f"File JSON tidak ditemukan: {path}")
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    def backup(self, nama_file):
        """Salin file ke <nama_file>.bak. Mengembalikan Path backup."""
        path = self._path(nama_file)
        if not path.exists():
            raise FileNotFoundError(f"File yang di-backup tidak ada: {path}")
        path_backup = path.with_suffix(path.suffix + ".bak")
        shutil.copy2(path, path_backup)
        return path_backup

    def restore(self, nama_file):
        """Kembalikan file dari backup <nama_file>.bak."""
        path = self._path(nama_file)
        path_backup = path.with_suffix(path.suffix + ".bak")
        if not path_backup.exists():
            raise FileNotFoundError(f"File backup tidak ditemukan: "
                                    f"{path_backup}")
        shutil.copy2(path_backup, path)
        return path


def main():
    fm = FileManager()
    print("=== Demo Kelas FileManager ===")

    buku = [
        {"kode": "BK001", "judul": "Pemrograman Python", "stok": 10},
        {"kode": "BK002", "judul": "Basis Data", "stok": 7},
        {"kode": "BK003", "judul": "Sistem Informasi", "stok": 5},
    ]
    fm.write_csv("buku.csv", buku, fieldnames=["kode", "judul", "stok"])
    print("[OK] write_csv  : buku.csv ditulis (3 baris)")

    hasil_baca = fm.read_csv("buku.csv")
    print(f"[OK] read_csv   : terbaca {len(hasil_baca)} baris, "
          f"contoh: {hasil_baca[0]}")

    ringkasan = {"total_judul": len(buku),
                 "total_stok": sum(b["stok"] for b in buku)}
    fm.write_json("ringkasan_buku.json", ringkasan)
    print("[OK] write_json : ringkasan_buku.json ditulis")

    hasil_json = fm.read_json("ringkasan_buku.json")
    print(f"[OK] read_json  : {hasil_json}")

    path_backup = fm.backup("buku.csv")
    print(f"[OK] backup     : buku.csv -> {path_backup.name}")

    # Simulasikan file asli berubah/rusak, lalu pulihkan dari backup
    fm.write_csv("buku.csv", [], fieldnames=["kode", "judul", "stok"])
    print("[!]  buku.csv dikosongkan (simulasi data rusak), "
          f"sisa {len(fm.read_csv('buku.csv'))} baris")

    fm.restore("buku.csv")
    pulih = fm.read_csv("buku.csv")
    print(f"[OK] restore    : buku.csv pulih, kembali {len(pulih)} baris")


if __name__ == "__main__":
    main()
