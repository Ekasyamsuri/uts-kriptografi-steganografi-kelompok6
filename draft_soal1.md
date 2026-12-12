# Soal 1 — Analisis Kebutuhan dan Ancaman Kriptografi

## 1. Analisis Kebutuhan Keamanan
Dalam studi kasus pengiriman data nilai, data penelitian, dan dokumen layanan kampus melalui jaringan yang tidak sepenuhnya tepercaya, terdapat tiga kebutuhan keamanan utama:

1. **Kerahasiaan (*Confidentiality*):**
   Data nilai mahasiswa, hasil penelitian, dan dokumen internal kampus tidak boleh dibaca oleh pihak yang tidak berwenang saat melintasi jaringan publik. Solusi yang dibutuhkan adalah enkripsi modern (seperti **AES-256-GCM**) agar data berubah menjadi *ciphertext* yang tidak dapat dipahami penyadap.
2. **Integritas (*Integrity*):**
   Data yang dikirim harus dijamin tidak mengalami perubahan, pemalsuan, atau manipulasi nilai di tengah jalan. Solusi yang dibutuhkan adalah mekanisme autentikasi pesan seperti **HMAC-SHA-256** atau *authentication tag* pada mode GCM.
3. **Autentikasi (*Authentication*):**
   Sistem harus memastikan bahwa pengirim dan penerima pesan adalah pihak yang sah (bukan penyerang yang menyamar). Hal ini didukung oleh penggunaan kunci rahasia bersama yang diturunkan secara aman (KDF) serta autentikasi pengguna yang kuat.

---

## 2. Ancaman *Harvest-Now, Decrypt-Later* (HNDL)
*Harvest-now, decrypt-later* adalah strategi serangan di mana pihak lawan menyadap dan menyimpan (*harvest*) lalu lintas data terenkripsi saat ini, meskipun mereka belum mampu memecahkannya sekarang. Tujuannya adalah menunggu hingga teknologi komputasi masa depan—khususnya **komputer kuantum** yang cukup kuat—tersedia untuk mendekripsi (*decrypt*) arsip data tersebut di kemudian hari.

**Relevansi bagi Data Kampus:**
- Data penelitian strategis, hak kekayaan intelektual, rekam jejak akademik, dan data pribadi mahasiswa/dosen harus tetap rahasia selama bertahun-tahun (bahkan puluhan tahun).
- Jika pertukaran kunci atau tanda tangan digital saat ini masih bergantung sepenuhnya pada kriptografi asimetris klasik (RSA/ECC) tanpa rencana migrasi ke *Post-Quantum Cryptography* (PQC), maka data yang disadap hari ini berisiko terbongkar di masa depan.

---

## 3. Tabel Kebutuhan Keamanan

| No | Aset Data (Dummy) | Ancaman Utama | Aspek Keamanan | Solusi Kriptografi yang Diterapkan |
|----|-------------------|---------------|----------------|-------------------------------------|
| 1 | Data nilai mahasiswa | Penyadapan di jaringan publik | Kerahasiaan | Enkripsi simetris **AES-256-GCM** |
| 2 | Dokumen layanan kampus | Perubahan isi dokumen di tengah jalan | Integritas | **HMAC-SHA-256** & *tag* GCM |
| 3 | Kata sandi / kunci akses | *Brute-force* & *rainbow table* | Manajemen Kunci & Autentikasi | **PBKDF2-HMAC-SHA256** + *salt* acak 16 byte |
| 4 | Media pengiriman rahasia | Kecurigaan terhadap pengiriman teks sandi | Kerahasiaan Tambahan | Steganografi **LSB** pada citra PNG |

---

## 4. Rumusan Masalah dan Batasan Proyek

### Rumusan Masalah
1. Bagaimana merancang mekanisme enkripsi yang aman untuk melindungi kerahasiaan data dummy kampus dibanding cipher klasik?
2. Bagaimana menyembunyikan pesan dummy ke dalam citra digital menggunakan metode LSB serta mengukur kualitas dan ketahanannya?
3. Bagaimana menurunkan kunci dari kata sandi secara aman dan memastikan integritas pesan agar manipulasi data dapat ditolak?

### Batasan Proyek
1. Seluruh pengujian menggunakan **data dummy** (`data_dummy.txt`) dan **citra dummy** (`media-stego.png`) di lingkungan lokal kelompok, tanpa menguji atau memindai sistem kampus.
2. Implementasi kriptografi dan steganografi dibuat dalam bentuk skrip prototipe **Python** untuk simulasi edukatif, bukan sistem produksi penuh.
3. Kunci dan *passphrase* tidak ditulis (*hardcode*) di dalam kode program maupun ditampilkan dalam video presentasi.
