"""Praktik 4 - Sistem logging sederhana yang menulis log aktivitas ke file
dengan format [timestamp] [LEVEL] pesan. Rotasi file log dilakukan per
hari: file log baru dibuat setiap tanggal berganti (log_YYYY-MM-DD.txt).

Jalankan dari direktori repositori ini:
    python praktik4_logging_harian.py
"""

from datetime import datetime, timedelta
from pathlib import Path

FOLDER_LOG = Path("logs")
LEVEL_VALID = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}


def nama_file_log(tanggal=None):
    """Nama file log untuk tanggal tertentu (default: hari ini).

    Rotasi harian terjadi otomatis karena nama file memuat tanggal:
    begitu tanggal berganti, log ditulis ke file baru.
    """
    tanggal = tanggal or datetime.now().date()
    return FOLDER_LOG / f"log_{tanggal:%Y-%m-%d}.txt"


def tulis_log(level, pesan):
    """Tulis satu baris log berformat [timestamp] [LEVEL] pesan."""
    level = level.upper()
    if level not in LEVEL_VALID:
        raise ValueError(f"Level log tidak dikenal: {level}")

    FOLDER_LOG.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    baris = f"[{timestamp}] [{level}] {pesan}"

    with open(nama_file_log(), "a", encoding="utf-8") as f:
        f.write(baris + "\n")
    return baris


def main():
    print("=== Sistem Logging Harian ===")
    hari_ini = datetime.now().date()
    print("Rotasi file log berdasarkan tanggal:")
    print(f"  kemarin : {nama_file_log(hari_ini - timedelta(days=1))}")
    print(f"  hari ini: {nama_file_log(hari_ini)}")
    print(f"  besok   : {nama_file_log(hari_ini + timedelta(days=1))}")
    print()
    print("Menulis log aktivitas hari ini:")

    aktivitas = [
        ("INFO", "Aplikasi SI Akademik dimulai"),
        ("INFO", "User dzikri15 berhasil login"),
        ("DEBUG", "Query data mahasiswa: 5 baris ditemukan"),
        ("WARNING", "Stok produk PRD003 tersisa 8 unit"),
        ("ERROR", "Gagal terhubung ke server email"),
        ("INFO", "Backup database selesai"),
    ]
    for level, pesan in aktivitas:
        print(" ", tulis_log(level, pesan))

    print()
    print(f"Isi file {nama_file_log()}:")
    isi = nama_file_log().read_text(encoding="utf-8").strip().split("\n")
    for baris in isi[-len(aktivitas):]:
        print(" ", baris)


if __name__ == "__main__":
    main()
