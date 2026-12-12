# Soal 6 — Laporan, Refleksi, dan Pembagian Peran

## 1. Identitas Kelompok & Tabel Kontribusi Anggota
**Kelompok 6 — Kriptografi dan Steganografi (IF504)**

| No | Nama Lengkap | NIM | Kelas | Peran & Kontribusi Utama |
|----|--------------|-----|-------|--------------------------|
| 1 | Eka Syamsuri Nasution | 250401010106 | IF504 | *(Sesuaikan: misal Koordinator, Soal 1 & Soal 3 Steganografi + Pengujian PSNR)* |
| 2 | Ahmad Vije Ahsan | 250401010099 | IF504 | *(Sesuaikan: misal Soal 2 Kriptografi Klasik & AES-256-GCM + Analisis Frekuensi)* |
| 3 | Septiambodo Haryo Wratsongko | 250401010207 | IF504 | *(Sesuaikan: misal Soal 4 Manajemen Kunci & HMAC, Soal 5 Kajian Terkini, & Editor Laporan)* |

---

## 2. Jadwal Pengerjaan (7–20 Desember 2026)

| Tanggal | Kegiatan | Penanggung Jawab |
|---------|----------|------------------|
| 7–9 Des 2026 | Pembagian peran, penyiapan data dummy & citra dummy, analisis Soal 1 | Seluruh Anggota |
| 10–12 Des 2026 | Implementasi & pengujian kode Python (Soal 2, Soal 3, Soal 4) | Eka, Ahmad Vije, Septiambodo |
| 13–15 Des 2026 | Penyusunan kajian terkini (Soal 5) & pengumpulan *screenshot* bukti | Seluruh Anggota |
| 16–18 Des 2026 | Finalisasi laporan PDF, pembuatan slide, & rekaman video presentasi (10–15 menit) | Seluruh Anggota |
| 19–20 Des 2026 | Pengecekan akhir & pengumpulan ke LMS | Koordinator Kelompok |

---

## 3. Pernyataan Penggunaan AI
- **Alat AI yang Digunakan:** Asisten AI (Antigravity / Gemini) sebagai alat bantu belajar dan penyusunan prototipe.
- **Bagian yang Dibantu:** Penjelasan struktur kode Python (Vigenère, AES-256-GCM, LSB, PBKDF2, HMAC-SHA-256), *debugging* penanganan kanal Alpha pada gambar PNG, serta penyusunan kerangka draf laporan.
- **Cara Kelompok Memverifikasi:** Seluruh skrip dijalankan langsung di komputer lokal kelompok menggunakan `data_dummy.txt` dan `media-stego.png` untuk memastikan output sesuai (dekripsi cocok, PSNR terhitung, uji kompresi/resize gagal diekstrak, dan HMAC menolak pesan yang dimodifikasi). Setiap anggota juga mempelajari pedoman baris demi baris agar mampu menjelaskan kode saat presentasi.

---

## 4. Refleksi Kelompok
- **Kendala Utama:**
  1. Saat pengujian steganografi LSB awal, konversi gambar PNG transparan (`RGBA`) ke `RGB` sempat memunculkan artefak garis pada latar belakang.
  2. Menjaga agar kata sandi/kunci tidak tertulis langsung (*hardcode*) di kode program.
- **Solusi:**
  1. Memisahkan kanal Alpha (`RGBA`) dan hanya menyisipkan bit pesan ke kanal RGB sehingga gambar hasil tetap bersih.
  2. Menggunakan *environment variable* (`UTS_DUMMY_PASSPHRASE`) atau input `getpass` saat runtime.
- **Peningkatan ke Depan:** Mengintegrasikan enkripsi AES-256-GCM sebelum penyisipan LSB agar pesan lebih aman, serta mengeksplorasi pustaka PQC (ML-KEM) untuk pertukaran kunci.
