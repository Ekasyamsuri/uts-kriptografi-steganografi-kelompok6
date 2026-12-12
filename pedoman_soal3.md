# Pedoman Lengkap Kode Soal 3 — Steganografi Citra (LSB)

File kode: [`soal3_steganografi.py`](file:///d:/Kuliah/UTS/SEMESTER%203/KRIPTOGRAFI%20DAN%20STEGANOGRAFI%20-%20SMT%205/soal3_steganografi.py)

## Cara Menjalankan
```powershell
python soal3_steganografi.py
```

---

## Penjelasan Baris demi Baris

### 1. Header & Import (Baris 1–11)
- **Baris 1–7:** *Docstring* yang menjelaskan 4 tahapan program (sisip LSB, hitung PSNR, uji ketahanan JPEG/resize, dan uji *chi-square*).
- **Baris 9 (`import math`):** Untuk menghitung logaritma basis 10 (`math.log10`) pada rumus PSNR.
- **Baris 10 (`import numpy as np`):** Untuk memproses array piksel gambar dengan cepat.
- **Baris 11 (`from PIL import Image`):** Untuk membuka, mengubah ukuran, dan menyimpan gambar (PNG/JPEG).

### 2. Fungsi Bantu `_bytes_to_bits` & `_bits_to_bytes` (Baris 14–25)
- **Baris 14–15 (`_bytes_to_bits`):** Mengubah setiap *byte* pada `data` menjadi 8 bit (`0` atau `1`) dengan menggeser bit ke kanan (`>> (7 - i)`) lalu mengambil bit terakhir (`& 1`).
- **Baris 18–25 (`_bits_to_bytes`):** Mengambil setiap potongan 8 bit, menggesernya ke kiri (`<< 1`), dan menggabungkannya kembali menjadi `bytes`.

### 3. Fungsi `embed_lsb(cover_path, secret_text, output_path)` (Baris 28–43)
- **Baris 30 (`img = Image.open(cover_path).convert("RGB")`):** Membuka gambar asli dan memastikan formatnya 3 kanal warna (Red, Green, Blue).
- **Baris 31 (`arr = np.array(img, dtype=np.uint8)`):** Mengubah gambar menjadi array NumPy bertipe integer 8-bit tak bertanda (0–255).
- **Baris 32 (`flat = arr.flatten()`):** Meratakan array 3D menjadi array 1D agar mudah diisi bit satu per satu.
- **Baris 34 (`payload = secret_text.encode("utf-8")`):** Mengubah pesan teks menjadi `bytes` UTF-8.
- **Baris 35 (`header = len(payload).to_bytes(4, byteorder="big")`):** Membuat *header* 4 byte berisi panjang pesan agar fungsi ekstraksi tahu jumlah byte yang harus dibaca.
- **Baris 36 (`bits = _bytes_to_bits(header + payload)`):** Menggabungkan *header* dan *payload*, lalu mengubahnya menjadi deretan bit.
- **Baris 38–39:** Mengecek apakah jumlah bit pesan melebihi jumlah kanal piksel yang tersedia; jika ya, memunculkan `ValueError`.
- **Baris 41 (`flat[: len(bits)] = (flat[: len(bits)] & 0xFE) | np.array(bits, dtype=np.uint8)`):** Mengosongkan bit paling akhir (LSB) tiap nilai piksel dengan `& 0xFE` (`11111110` biner), lalu menimpanya dengan bit pesan (`| bits`).
- **Baris 42 (`stego_arr = flat.reshape(arr.shape)`):** Mengembalikan array 1D ke bentuk dimensi gambar semula.
- **Baris 43:** Menyimpan gambar hasil ke `output_path` dalam format PNG (*lossless*).

### 4. Fungsi `extract_lsb(stego_path)` (Baris 46–58)
- **Baris 48–49:** Membuka gambar stego sebagai RGB dan meratakannya menjadi array 1D `flat`.
- **Baris 51 (`header_bits = [int(b & 1) for b in flat[:32]]`):** Mengambil bit LSB dari 32 nilai piksel pertama (4 byte *header*).
- **Baris 52 (`msg_len = int.from_bytes(_bits_to_bytes(header_bits), byteorder="big")`):** Mengubah 32 bit *header* menjadi angka panjang pesan (`msg_len`).
- **Baris 54–56:** Memvalidasi apakah `msg_len` masuk akal (tidak `<= 0` dan tidak melebihi kapasitas gambar). Jika gambar rusak karena kompresi/resize, baris ini akan memicu `ValueError`.
- **Baris 58 (`msg_bits = [int(b & 1) for b in flat[32 : 32 + msg_len * 8]]`):** Mengambil bit LSB sebanyak `msg_len * 8` setelah *header*.
- **Baris 59:** Mengubah bit pesan kembali menjadi `bytes` lalu mendekodekannya ke string UTF-8.

### 5. Fungsi `calculate_psnr(orig_path, stego_path)` (Baris 61–68)
- **Baris 63–64:** Membaca gambar asli dan gambar stego sebagai array `float64` agar perhitungan kuadrat akurat.
- **Baris 65 (`mse = float(np.mean((orig - stego) ** 2))`):** Menghitung *Mean Squared Error* (rata-rata kuadrat selisih piksel).
- **Baris 66–67:** Jika `mse == 0`, citra identik sempurna (PSNR tak hingga).
- **Baris 68 (`psnr = 10.0 * math.log10((255.0**2) / mse)`):** Menghitung PSNR dalam satuan desibel (dB).

### 6. Fungsi `chi_square_lsb(image_path)` (Baris 71–79)
- **Baris 73–74:** Mengambil seluruh nilai LSB (`flat & 1`) dari gambar.
- **Baris 75–76:** Menghitung jumlah bit `1` (`ones`) dan bit `0` (`zeros`).
- **Baris 77 (`expected = len(lsb) / 2.0`):** Nilai harapan ideal jika distribusi bit `0` dan `1` seimbang (50:50).
- **Baris 78 (`chi2 = ((zeros - expected) ** 2 + (ones - expected) ** 2) / expected`):** Rumus uji statistik *chi-square* sederhana.
- **Baris 79:** Mengembalikan nilai `chi2`, `zeros`, dan `ones`.

### 7. Fungsi `main()` (Baris 82–128)
- **Baris 83–89:** Menentukan nama file input/output dan membaca `data_dummy.txt`.
- **Baris 91–97:** Menjalankan `embed_lsb` ke `stego_hasil.png`, mengekstraknya kembali, dan mengecek kecocokan pesan.
- **Baris 99–103:** Menghitung dan mencetak **MSE** serta **PSNR**.
- **Baris 105–119:** Menguji ketahanan dengan menyimpan `stego_hasil.png` menjadi JPEG (`quality=85`) dan memperkecil ukuran 50% (`resize`), lalu mencoba mengekstrak pesan (keduanya gagal karena bit LSB rusak).
- **Baris 121–126:** Menjalankan `chi_square_lsb` pada citra asli dan citra stego lalu mencetak perbandingannya.
- **Baris 129–130:** Menjalankan `main()` saat skrip dieksekusi langsung.
