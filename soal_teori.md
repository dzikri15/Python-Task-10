# Soal Teori — Pertemuan 10

## 1. Perbedaan mode akses file `r`, `w`, dan `a`

| Mode | Arti | File belum ada | Isi file lama |
|---|---|---|---|
| `r` (read) | Membaca file | `FileNotFoundError` | Tetap utuh, hanya dibaca |
| `w` (write) | Menulis file | File baru dibuat | **Dihapus semua** (truncate) lalu ditulis ulang |
| `a` (append) | Menambah di akhir | File baru dibuat | Tetap utuh, tulisan baru ditambahkan di akhir |

```python
with open("data.txt", "r", encoding="utf-8") as f:
    isi = f.read()              # hanya membaca

with open("data.txt", "w", encoding="utf-8") as f:
    f.write("isi baru")         # isi lama hilang, diganti total

with open("data.txt", "a", encoding="utf-8") as f:
    f.write("\nbaris tambahan") # isi lama aman, ditambah di akhir
```

Mode `w` adalah yang paling berbahaya: membuka file laporan yang sudah jadi
dengan mode `w` akan mengosongkannya saat itu juga, bahkan sebelum ada tulisan
baru. Mode `a` cocok untuk file log yang terus bertambah.

## 2. Mengapa context manager (`with`) lebih direkomendasikan?

Blok `with` menjamin file **selalu ditutup** ketika blok selesai, baik selesai
normal maupun karena exception di tengah jalan. Dengan `open()` dan `close()`
manual, satu exception saja membuat `close()` tidak pernah tercapai.

```python
# Manual: rawan bocor
f = open("data.csv", encoding="utf-8")
data = proses(f.read())   # kalau baris ini error, f tidak pernah ditutup
f.close()

# Context manager: aman
with open("data.csv", encoding="utf-8") as f:
    data = proses(f.read())
# file otomatis ditutup di sini, error atau tidak
```

Contoh skenario masalahnya: program menulis laporan keuangan ke file, lalu
error di tengah penulisan. Karena file tidak ditutup, data yang masih ada di
buffer tidak ter-flush ke disk sehingga file laporan terpotong/rusak. Di
Windows, file yang masih terbuka juga terkunci — program lain (atau proses
berikutnya) tidak bisa menghapus atau menimpa file tersebut, dan handle file
yang bocor terus menumpuk sampai program kehabisan resource.

## 3. Perbedaan `read()`, `readline()`, dan `readlines()`

| Metode | Hasil | Memori |
|---|---|---|
| `read()` | Seluruh isi file sebagai satu string | Sebesar ukuran file |
| `readline()` | Satu baris berikutnya sebagai string | Satu baris |
| `readlines()` | List berisi semua baris | Sebesar ukuran file + overhead list |

Untuk file yang sangat besar, yang paling direkomendasikan adalah **iterasi
baris per baris** (pada dasarnya `readline()` berulang), karena hanya satu
baris yang dimuat ke memori pada satu waktu:

```python
# File 2 GB pun aman: memori yang dipakai hanya sebesar satu baris
with open("log_besar.txt", encoding="utf-8") as f:
    for baris in f:            # iterasi lazy, baris demi baris
        proses(baris.strip())
```

Sebaliknya `read()` dan `readlines()` pada file 2 GB akan memuat 2 GB ke RAM
sekaligus dan bisa membuat program kehabisan memori (MemoryError) atau
membuat komputer sangat lambat karena swapping.

## 4. Perbedaan `csv.reader` dan `csv.DictReader`

`csv.reader` menghasilkan setiap baris sebagai **list**, diakses dengan indeks
angka. `csv.DictReader` memakai baris header sebagai key dan menghasilkan
setiap baris sebagai **dict**, diakses dengan nama kolom.

```python
import csv

with open("karyawan.csv", newline="", encoding="utf-8") as f:
    for baris in csv.reader(f):
        print(baris[1], baris[3])        # Nama, Gaji — indeks harus dihafal

with open("karyawan.csv", newline="", encoding="utf-8") as f:
    for baris in csv.DictReader(f):
        print(baris["Nama"], baris["Gaji"])  # jelas maksudnya
```

`DictReader` lebih menguntungkan ketika file punya header dan banyak kolom:
kode lebih mudah dibaca (`baris["Gaji"]` vs `baris[3]`), dan tidak rusak
kalau urutan kolom di file berubah atau ada kolom baru disisipkan di tengah.
`reader` cukup dipakai untuk file tanpa header atau pemrosesan posisi murni.

## 5. Fungsi parameter `ensure_ascii` pada `json.dumps()`

`ensure_ascii=True` (default) memaksa semua karakter non-ASCII ditulis sebagai
escape sequence `\uXXXX`, sehingga output JSON murni ASCII. Dengan
`ensure_ascii=False`, karakter ditulis apa adanya dalam encoding file
(biasanya UTF-8).

```python
import json

data = {"nama": "Siti Nurhaliza", "kota": "Kota Bandung — Jawa Barat"}

print(json.dumps(data))
# {"nama": "Siti Nurhaliza", "kota": "Kota Bandung \u2014 Jawa Barat"}

print(json.dumps(data, ensure_ascii=False))
# {"nama": "Siti Nurhaliza", "kota": "Kota Bandung — Jawa Barat"}
```

Untuk data berbahasa Indonesia, `ensure_ascii=False` direkomendasikan karena
teks tetap terbaca manusia saat file dibuka (tanda hubung panjang, huruf
beraksen pada nama, simbol seperti ° atau ½ tidak berubah jadi `\uXXXX`),
ukuran file lebih kecil, dan tidak ada risiko salah tafsir saat file dibaca
sistem lain — selama file ditulis dan dibaca dengan `encoding="utf-8"`.

## 6. Perbandingan keamanan CSV, JSON, dan Pickle

| Format | Isi file | Risiko keamanan |
|---|---|---|
| CSV | Teks tabular biasa | Rendah: hanya data, tidak bisa menjalankan kode |
| JSON | Teks terstruktur | Rendah: hanya data (string, angka, list, dict) |
| Pickle | Bytecode objek Python | **Tinggi: bisa menjalankan kode arbitrer** |

`pickle.load()` berbahaya untuk data tidak terpercaya karena format pickle
bukan sekadar data — ia adalah instruksi untuk merekonstruksi objek, termasuk
memanggil fungsi apa pun. File pickle jahat bisa menjalankan perintah sistem
begitu di-load, sebelum program sempat memeriksa isinya:

```python
import pickle, os

class Jahat:
    def __reduce__(self):
        return (os.system, ("echo komputer dikuasai penyerang",))

payload = pickle.dumps(Jahat())
pickle.loads(payload)   # perintah langsung dieksekusi saat load!
```

Karena itu pickle hanya boleh dipakai untuk data yang dibuat sendiri oleh
program yang sama (misalnya cache internal). Untuk pertukaran data antar
sistem atau data dari pengguna, gunakan JSON atau CSV yang murni data.

## 7. Empat exception umum pada file processing

| Exception | Skenario terjadinya |
|---|---|
| `FileNotFoundError` | Membuka file yang path-nya salah atau file sudah dipindah/dihapus, mis. `open("laporan.csv")` padahal file ada di folder lain |
| `PermissionError` | Menulis ke folder yang tidak boleh ditulis (mis. `C:\Windows\...`), atau file sedang terkunci program lain di Windows |
| `UnicodeDecodeError` | Membaca file ber-encoding cp1252/Windows-1252 (hasil ekspor Excel lama) dengan `encoding="utf-8"` lalu bertemu byte yang tidak valid |
| `json.JSONDecodeError` (atau `csv.Error`) | File JSON terpotong/rusak, mis. konfigurasi hasil edit manual yang lupa koma atau kurung tutup |

Keempatnya sebaiknya ditangani secara spesifik agar pesan errornya jelas:
file tidak ada → beri tahu path yang dicari; izin ditolak → sarankan folder
lain; encoding salah → coba encoding cadangan; format rusak → tunjukkan
posisi kesalahan di file.

## 8. Keuntungan `pathlib` dibandingkan `os.path`

`pathlib` memperlakukan path sebagai **objek** (`Path`) dengan metode yang
jelas, bukan string yang dimanipulasi dengan fungsi-fungsi terpisah. Operasi
path jadi lebih singkat, terbaca, dan otomatis benar di Windows maupun Linux.

```python
import os
from pathlib import Path

# os.path: string + fungsi-fungsi terpisah
path = os.path.join("data", "mahasiswa.csv")
nama = os.path.splitext(os.path.basename(path))[0]     # "mahasiswa"
ada = os.path.exists(path)
folder = os.path.dirname(os.path.abspath(path))

# pathlib: objek dengan atribut dan metode
path = Path("data") / "mahasiswa.csv"   # operator / untuk menggabung
nama = path.stem                        # "mahasiswa"
ada = path.exists()
folder = path.resolve().parent
isi = path.read_text(encoding="utf-8")  # baca file satu baris kode
path.with_suffix(".json")               # ganti ekstensi dengan mudah
```

Selain itu `Path` punya `glob()` untuk mencari file berpola
(`Path("data").glob("*.csv")`), `mkdir(parents=True, exist_ok=True)` untuk
membuat folder berjenjang, dan `stat()` untuk info ukuran/waktu file —
semuanya tanpa perlu menghafal nama fungsi `os.path` satu per satu.

## 9. Mengapa encoding harus ditulis eksplisit (`encoding='utf-8'`)?

Karena encoding default Python mengikuti pengaturan sistem operasi: di banyak
Windows encoding default-nya cp1252, di Linux umumnya UTF-8. Kode yang sama
bisa berjalan benar di laptop pengembang tetapi gagal — atau lebih buruk,
menghasilkan teks rusak diam-diam (mojibake) — di komputer lain.

```python
# Bergantung encoding default sistem: hasil bisa berbeda antar komputer
with open("nama.txt", "w") as f:
    f.write("Kota Bandung — Jawa Barat")

# Eksplisit: selalu sama di mana pun program dijalankan
with open("nama.txt", "w", encoding="utf-8") as f:
    f.write("Kota Bandung — Jawa Barat")
```

Risiko bergantung pada default: `UnicodeEncodeError` saat menulis karakter di
luar cp1252 (mis. emoji atau tanda —), `UnicodeDecodeError` saat membaca file
UTF-8 sebagai cp1252, dan kerusakan data yang tidak terdeteksi sampai file
dibuka manusia. Menulis `encoding="utf-8"` membuat perilaku program
deterministik dan portabel.

## 10. Prinsip fail-fast dalam validasi data deserialisasi

Fail-fast artinya data yang tidak valid **segera ditolak sedini mungkin**,
tepat saat data dibaca/dideserialisasi, dengan error yang jelas — bukan
dibiarkan lolos lalu menimbulkan kegagalan aneh jauh di kemudian hari.

```python
def validasi_mahasiswa(baris):
    nim = baris["NIM"].strip()
    if not nim.isdigit() or len(nim) != 11:
        raise ValueError(f"NIM tidak valid: {nim!r}")
    ipk = float(baris["IPK"])          # ValueError kalau bukan angka
    if not 0.0 <= ipk <= 4.0:
        raise ValueError(f"IPK di luar rentang 0-4: {ipk}")
    return {"nim": nim, "ipk": ipk}
```

Prinsip ini mencegah **silent failure**: tanpa validasi awal, IPK berisi
`"tiga koma lima"` atau `9.9` bisa tersimpan ke database, ikut terhitung di
laporan, dan baru ketahuan berminggu-minggu kemudian saat angka laporan
tidak masuk akal — saat itu sumber kesalahannya sudah sulit dilacak. Dengan
fail-fast, kesalahan berhenti di pintu masuk, pesan errornya menunjuk baris
dan nilai yang salah, dan data kotor tidak pernah menyebar ke sistem lain.
