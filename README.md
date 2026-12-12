# UTS Kriptografi dan Steganografi — Kelompok 6 (IF504)

Repositori kode program, data dummy, dan media citra untuk proyek UTS Kriptografi dan Steganografi (Semester Ganjil 2026/2027) — Universitas Siber Asia.

## Anggota Kelompok 6
1. **Eka Syamsuri Nasution** (`250401010106`)
2. **Ahmad Vije Ahsan** (`250401010099`)
3. **Septiambodo Haryo Wratsongko** (`250401010207`)

## Berkas di Repositori
- `data_dummy.txt` — Data dummy layanan kampus untuk pengujian.
- `soal2_kriptografi.py` — Implementasi Vigenère Cipher (+ analisis frekuensi) dan AES-256-GCM.
- `soal3_steganografi.py` — Implementasi steganografi LSB pada citra PNG (`media-stego.png` → `stego_hasil.png`), MSE/PSNR, uji JPEG/Resize, dan analisis Chi-Square.
- `soal4_manajemen_kunci.py` — Penurunan kunci PBKDF2-HMAC-SHA256 (salt acak) dan verifikasi integritas HMAC-SHA-256.
- `media-stego.png`, `stego_hasil.png`, `stego_kompres.jpg`, `stego_resize.png` — Citra asli dan hasil pengujian steganografi.

> **Catatan Keamanan:** Tidak ada kata sandi atau kunci yang ditulis (*hardcode*) di dalam repositori ini.
