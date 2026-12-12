# Pedoman Kode Soal 2 — Kriptografi Klasik & Modern

File: [`soal2_kriptografi.py`](file:///d:/Kuliah/UTS/SEMESTER%203/KRIPTOGRAFI%20DAN%20STEGANOGRAFI%20-%20SMT%205/soal2_kriptografi.py)

## 1. Cara Menjalankan
```powershell
python soal2_kriptografi.py
```

## 2. Penjelasan Kode Baris demi Baris

- **Baris 1–6:** *Docstring* modul yang menjelaskan tujuan skrip (Vigenère + analisis frekuensi dan AES-256-GCM).
- **Baris 8–10:** Mengimpor `os` (untuk membuat *nonce* acak), `Counter` (untuk menghitung frekuensi huruf), dan `AESGCM` dari library `cryptography`.
- **Baris 13–24 (`vigenere_encrypt`):**
  - `result = []` dan `key = key.upper()`: Menyiapkan list hasil dan menyeragamkan kunci ke huruf kapital.
  - `key_idx = 0`: Indeks posisi huruf kunci yang sedang dipakai.
  - `for char in plaintext:`: Memeriksa tiap karakter pada *plaintext*.
  - `if char.isalpha():`: Hanya huruf alfabet yang digeser; spasi, angka, dan tanda baca dibiarkan apa adanya.
  - `shift = ord(key[key_idx % len(key)]) - ord("A")`: Menghitung nilai pergeseran (0–25) dari huruf kunci secara berulang.
  - `base = ord("A") if char.isupper() else ord("a")`: Menjaga huruf besar tetap besar dan huruf kecil tetap kecil.
  - `chr((ord(char) - base + shift) % 26 + base)`: Rumus enkripsi Vigenère modulo 26, lalu `key_idx += 1`.
- **Baris 27–38 (`vigenere_decrypt`):**
  - Logikanya sama persis dengan enkripsi, hanya tandanya dibalik menjadi `- shift` untuk mengembalikan huruf ke *plaintext* asli.
- **Baris 41–50 (`frequency_analysis`):**
  - `letters = [c.upper() for c in text if c.isalpha()]`: Mengambil semua huruf saja dan mengubahnya ke huruf kapital.
  - `counts = Counter(letters)`: Menghitung jumlah kemunculan tiap huruf.
  - `counts.most_common(top_n)`: Mengembalikan `top_n` (10) huruf terbanyak beserta persentasenya.
- **Baris 53–68 (`main` — Bagian 1 Vigenère):**
  - Membaca isi `data_dummy.txt` sebagai `plaintext`.
  - Mengenkripsi dengan kunci `"KAMPUS"`, mendekripsi kembali, dan mengecek apakah hasilnya sama (`v_plain == plaintext`).
  - Mencetak 10 huruf dengan frekuensi tertinggi pada *ciphertext* Vigenère.
- **Baris 70–86 (`main` — Bagian 2 AES-256-GCM):**
  - `aes_key = AESGCM.generate_key(bit_length=256)`: Membuat kunci acak 256-bit (32 byte).
  - `nonce = os.urandom(12)`: Membuat *nonce* acak 96-bit (12 byte).
  - `aesgcm = AESGCM(aes_key)`: Menginisialisasi objek AES-GCM dengan kunci tersebut.
  - `aesgcm.encrypt(nonce, plaintext_bytes, associated_data=None)`: Mengenkripsi *plaintext* menjadi *ciphertext* + 16-byte *authentication tag*.
  - `aesgcm.decrypt(...)`: Mendekripsi kembali dan memverifikasi hasilnya sama dengan `plaintext` asli.
