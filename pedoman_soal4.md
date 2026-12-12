# Pedoman Lengkap Kode Soal 4 — Manajemen Kunci & Integritas Pesan

File kode: [`soal4_manajemen_kunci.py`](file:///d:/Kuliah/UTS/SEMESTER%203/KRIPTOGRAFI%20DAN%20STEGANOGRAFI%20-%20SMT%205/soal4_manajemen_kunci.py)

## Cara Menjalankan
```powershell
$env:UTS_DUMMY_PASSPHRASE="contoh-passphrase-dummy"
python soal4_manajemen_kunci.py
```

---

## Penjelasan Baris demi Baris

### 1. Header & Import (Baris 1–15)
- **Baris 1–8:** *Docstring* yang menjelaskan tujuan skrip (PBKDF2, HMAC-SHA-256, dan aturan tanpa *hardcode* kunci).
- **Baris 10 (`import getpass`):** Untuk membaca input kata sandi secara tersembunyi di terminal.
- **Baris 11–12 (`import hashlib`, `import hmac`):** Modul standar Python untuk menghitung dan memverifikasi **HMAC-SHA-256**.
- **Baris 13 (`import os`):** Untuk membaca *environment variable* (`os.environ.get`) dan membuat *salt* acak (`os.urandom`).
- **Baris 14–15:** Mengimpor `hashes` dan `PBKDF2HMAC` dari library `cryptography`.

### 2. Fungsi `derive_key_pbkdf2(passphrase, salt, iterations=200_000)` (Baris 18–26)
- **Baris 18:** Mendefinisikan fungsi penurun kunci dari *passphrase* dengan *salt* acak dan `200.000` iterasi.
- **Baris 20–25:** Menginisialisasi objek `PBKDF2HMAC` menggunakan hash `SHA256`, panjang kunci keluaran `32` byte (256-bit), `salt`, dan `iterations`.
- **Baris 26 (`return kdf.derive(passphrase.encode("utf-8"))`):** Menurunkan kunci 32-byte dari *passphrase* yang sudah diubah ke `bytes`.

### 3. Fungsi `compute_hmac_sha256(key, message)` (Baris 29–31)
- **Baris 31 (`return hmac.new(key, message, hashlib.sha256).digest()`):** Menghitung *tag* autentikasi pesan sepanjang 32 byte menggunakan kunci dan algoritma SHA-256.

### 4. Fungsi `verify_hmac_sha256(key, message, tag)` (Baris 34–37)
- **Baris 36 (`expected_tag = compute_hmac_sha256(key, message)`):** Menghitung ulang *tag* HMAC dari pesan yang diterima.
- **Baris 37 (`return hmac.compare_digest(expected_tag, tag)`):** Membandingkan `expected_tag` dengan `tag` menggunakan perbandingan *constant-time* agar aman dari *timing attack*.

### 5. Fungsi `main()` (Baris 40–70)
- **Baris 42 (`passphrase = os.environ.get("UTS_DUMMY_PASSPHRASE")`):** Mengambil *passphrase* dari *environment variable* agar tidak ada rahasia yang ditulis di dalam kode.
- **Baris 43–44:** Jika *environment variable* tidak disetel, program meminta input tersembunyi via `getpass.getpass(...)`.
- **Baris 46–47:** Membaca `data_dummy.txt` dalam mode biner (`"rb"`) ke variabel `message`.
- **Baris 49–51:** Mencetak judul bagian 1 (KDF).
- **Baris 52 (`salt = os.urandom(16)`):** Menghasilkan *salt* acak sepanjang 16 byte.
- **Baris 53 (`derived_key = derive_key_pbkdf2(passphrase, salt)`):** Menurunkan kunci 256-bit dari *passphrase* dan *salt*.
- **Baris 54–56:** Mencetak nilai *salt* (hex), panjang kunci (32 byte), dan catatan bahwa kunci hanya ada di memori runtime.
- **Baris 58–60:** Mencetak judul bagian 2 (Pengujian Integritas HMAC-SHA-256).
- **Baris 61–62:** Menghitung `tag` HMAC untuk pesan asli dan mencetaknya dalam format hex.
- **Baris 65–66 (Uji 1 — Pesan Asli):** Memverifikasi `message` asli dengan `tag` → hasilnya `True` (**DITERIMA**).
- **Baris 69–71 (Uji 2 — Pesan Dimodifikasi):** Membuat `tampered_message` dengan mengubah 1 byte terakhir, lalu memverifikasinya dengan `tag` lama → hasilnya `False` (**DITOLAK**).
- **Baris 74–75:** Menjalankan `main()` saat skrip dieksekusi langsung.
