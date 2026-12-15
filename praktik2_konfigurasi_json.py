"""Praktik 2 - Membaca file JSON konfigurasi sistem, memodifikasi nilai
konfigurasi, lalu menyimpannya kembali ke file. Error handling diterapkan
untuk FileNotFoundError dan json.JSONDecodeError.

Jalankan dari direktori repositori ini:
    python praktik2_konfigurasi_json.py
"""

import json
from pathlib import Path

FILE_KONFIG = Path("konfigurasi.json")
FILE_RUSAK = Path("konfigurasi_rusak.json")

KONFIG_AWAL = {
    "aplikasi": "SI Akademik",
    "versi": "1.0.0",
    "debug": True,
    "database": {"host": "localhost", "port": 5432, "nama": "si_akademik"},
    "maks_koneksi": 50,
}


def baca_konfigurasi(path):
    """Baca file JSON konfigurasi. Kembalikan dict atau None jika gagal."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[ERROR] File konfigurasi tidak ditemukan: {path}")
        return None
    except json.JSONDecodeError as e:
        print(f"[ERROR] Format JSON rusak pada {path}: {e}")
        return None


def simpan_konfigurasi(path, konfigurasi):
    """Simpan dict konfigurasi ke file JSON (indentasi 2, UTF-8)."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(konfigurasi, f, indent=2, ensure_ascii=False)


def tampilkan(konfigurasi, judul):
    print(judul)
    print(f"  aplikasi     : {konfigurasi['aplikasi']}")
    print(f"  versi        : {konfigurasi['versi']}")
    print(f"  debug        : {konfigurasi['debug']}")
    print(f"  maks_koneksi : {konfigurasi['maks_koneksi']}")


def main():
    # Siapkan konfigurasi awal agar demo selalu mulai dari keadaan sama
    simpan_konfigurasi(FILE_KONFIG, KONFIG_AWAL)

    print("=== Baca dan Modifikasi Konfigurasi JSON ===")
    konfigurasi = baca_konfigurasi(FILE_KONFIG)
    tampilkan(konfigurasi, "Konfigurasi sebelum diubah:")

    # Modifikasi: naik versi, matikan debug (siap produksi), tambah koneksi
    konfigurasi["versi"] = "1.1.0"
    konfigurasi["debug"] = False
    konfigurasi["maks_koneksi"] = 100
    simpan_konfigurasi(FILE_KONFIG, konfigurasi)
    print(f"\nPerubahan disimpan ke {FILE_KONFIG}")

    # Baca ulang dari file untuk membuktikan perubahan benar-benar tersimpan
    konfigurasi_baru = baca_konfigurasi(FILE_KONFIG)
    tampilkan(konfigurasi_baru, "Konfigurasi sesudah diubah (dibaca ulang):")

    print("\n=== Uji Error Handling ===")
    baca_konfigurasi(Path("tidak_ada.json"))          # FileNotFoundError
    FILE_RUSAK.write_text('{"versi": "1.0.0",}', encoding="utf-8")
    baca_konfigurasi(FILE_RUSAK)                      # JSONDecodeError


if __name__ == "__main__":
    main()
