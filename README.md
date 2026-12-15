# Python Task 10 — File Processing dan Serialisasi Data (CSV, JSON)

## Identitas

| | |
|---|---|
| Nama | Muhammad Dzikri Sagara |
| NPM | 20241320004 |
| Program Studi | Sistem Informasi A1 |
| Mata Kuliah | Pemrograman Python — Pertemuan 10 |
| Modul | Modul Bahan Ajar Python: File Processing dan Serialisasi Data (CSV, JSON) untuk Data Operasional Sistem Informasi |

## Deskripsi

Repositori ini berisi penyelesaian **Latihan Soal Pertemuan 10** dari modul bahan ajar
Pemrograman Python. Modul ini membahas cara program membaca, menulis, dan
mengkonversi data operasional Sistem Informasi: operasi dasar file dan mode akses
(`r`, `w`, `a`), context manager (`with`), format CSV (`csv.reader`/`csv.DictReader`),
format JSON (`json.dump`/`json.load`, `ensure_ascii`), serialisasi (termasuk bahaya
`pickle`), penanganan exception file, `pathlib`, encoding UTF-8, dan validasi
fail-fast saat deserialisasi.

Soal teori dijawab pada [`soal_teori.md`](soal_teori.md), sedangkan enam soal praktik
diimplementasikan sebagai program Python yang semuanya sudah dijalankan dan hasilnya
diverifikasi:

| Soal | Program | Konsep Utama | Ringkasan |
|---|---|---|---|
| Praktik 1 | `praktik1_rata_gaji_jabatan.py` | `csv.DictReader`, agregasi | Baca CSV karyawan, hitung rata-rata gaji per jabatan |
| Praktik 2 | `praktik2_konfigurasi_json.py` | `json.load`/`json.dump`, error handling | Modifikasi konfigurasi JSON; uji `FileNotFoundError` & `JSONDecodeError` |
| Praktik 3 | `praktik3_convert_csv_json.py` | Konversi format | Fungsi `convert_csv_to_json()`: header jadi key, baris jadi dict |
| Praktik 4 | `praktik4_logging_harian.py` | Logging, rotasi file | Log `[timestamp] [LEVEL] pesan`, file baru setiap hari |
| Praktik 5 | `praktik5_gabung_mahasiswa_nilai.py` | Join CSV, validasi fail-fast | Gabung mahasiswa + nilai berdasarkan NIM ke JSON |
| Praktik 6 | `praktik6_file_manager.py` | `pathlib`, kelas utilitas | `FileManager`: read/write CSV & JSON, backup, restore |

## Cara Menjalankan

```bash
python praktik1_rata_gaji_jabatan.py
python praktik2_konfigurasi_json.py
python praktik3_convert_csv_json.py
python praktik4_logging_harian.py
python praktik5_gabung_mahasiswa_nilai.py
python praktik6_file_manager.py
```

Tidak ada dependensi eksternal — semua program hanya memakai standard library
Python. File data demo (`karyawan.csv`, `produk.csv`, `data_mahasiswa.csv`,
`data_nilai.csv`) dibuat otomatis jika belum ada, dan file hasil
(`konfigurasi.json`, `produk.json`, `hasil_gabungan.json`, `logs/`, `buku.csv`)
ditulis ke direktori yang sama.

## Hasil Eksekusi

Screenshot di bawah ini adalah hasil eksekusi program yang sesungguhnya di
Command Prompt Windows. Output terminal yang sama juga tersimpan sebagai teks
di folder `outputs/`.

### Praktik 1 — Rata-rata Gaji per Jabatan

![Hasil Praktik 1](screenshots/hasil_praktik1_cmd.png)

### Praktik 2 — Modifikasi Konfigurasi JSON

![Hasil Praktik 2](screenshots/hasil_praktik2_cmd.png)

### Praktik 3 — Konversi CSV ke JSON

![Hasil Praktik 3](screenshots/hasil_praktik3_cmd.png)

### Praktik 4 — Logging Harian

![Hasil Praktik 4](screenshots/hasil_praktik4_cmd.png)

### Praktik 5 — Gabung Data Mahasiswa + Nilai

![Hasil Praktik 5](screenshots/hasil_praktik5_cmd.png)

### Praktik 6 — Kelas FileManager

![Hasil Praktik 6](screenshots/hasil_praktik6_cmd.png)
