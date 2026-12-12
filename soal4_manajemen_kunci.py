"""
Soal 4 — Manajemen Kunci (KDF) dan Integritas Pesan (HMAC-SHA-256)
1. Menurunkan kunci 256-bit dari kata sandi menggunakan PBKDF2-HMAC-SHA256 + salt acak.
2. Melindungi integritas pesan dummy dengan HMAC-SHA-256.
3. Membuktikan pesan yang dimodifikasi ditolak.
Catatan: Kata sandi tidak ditulis (hardcode) di kode; diambil dari environment variable
atau input pengguna saat runtime.
"""

import getpass
import hashlib
import hmac
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def derive_key_pbkdf2(passphrase: str, salt: bytes, iterations: int = 200_000) -> bytes:
    """Menurunkan kunci 32-byte (256-bit) dari passphrase menggunakan PBKDF2-HMAC-SHA256."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=iterations,
    )
    return kdf.derive(passphrase.encode("utf-8"))


def compute_hmac_sha256(key: bytes, message: bytes) -> bytes:
    """Menghitung tag HMAC-SHA-256 untuk pesan."""
    return hmac.new(key, message, hashlib.sha256).digest()


def verify_hmac_sha256(key: bytes, message: bytes, tag: bytes) -> bool:
    """Memverifikasi integritas pesan secara constant-time."""
    expected_tag = compute_hmac_sha256(key, message)
    return hmac.compare_digest(expected_tag, tag)


def main():
    # Ambil passphrase dari environment variable agar tidak hardcode di kode
    passphrase = os.environ.get("UTS_DUMMY_PASSPHRASE")
    if not passphrase:
        passphrase = getpass.getpass("Masukkan passphrase dummy (tidak ditampilkan): ")

    with open("data_dummy.txt", "rb") as f:
        message = f.read()

    print("=" * 60)
    print("1. KEY DERIVATION FUNCTION (PBKDF2-HMAC-SHA256)")
    print("=" * 60)
    salt = os.urandom(16)
    derived_key = derive_key_pbkdf2(passphrase, salt)
    print(f"Salt acak (16 byte, hex) : {salt.hex()}")
    print(f"Panjang kunci turunan    : {len(derived_key)} byte (256-bit)")
    print("Status kunci             : Disimpan di memori runtime (tidak di-hardcode)")

    print("\n" + "=" * 60)
    print("2. PENGUJIAN INTEGRITAS PESAN (HMAC-SHA-256)")
    print("=" * 60)
    tag = compute_hmac_sha256(derived_key, message)
    print(f"HMAC-SHA-256 Tag (hex)   : {tag.hex()}")

    # Skenario 1: Pesan asli
    is_valid_orig = verify_hmac_sha256(derived_key, message, tag)
    print(f"\n[Uji 1] Pesan asli       -> {'DITERIMA (Valid)' if is_valid_orig else 'DITOLAK'}")

    # Skenario 2: Pesan dimodifikasi (mengubah 1 byte terakhir)
    tampered_message = message[:-1] + (b"X" if message[-1:] != b"X" else b"Y")
    is_valid_tampered = verify_hmac_sha256(derived_key, tampered_message, tag)
    print(f"[Uji 2] Pesan dimodifikasi -> {'DITERIMA' if is_valid_tampered else 'DITOLAK (Integritas gagal!)'}")


if __name__ == "__main__":
    main()
