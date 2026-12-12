"""
Soal 2 — Implementasi Kriptografi Klasik (Vigenere) dan Modern (AES-256-GCM)
Membaca data dummy dari data_dummy.txt, lalu membandingkan:
1. Vigenere Cipher + Analisis Frekuensi (menunjukkan kelemahan pola berulang).
2. AES-256-GCM menggunakan library terverifikasi (cryptography).
"""

import getpass
import os
from collections import Counter
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def vigenere_encrypt(plaintext: str, key: str) -> str:
    """Mengenkripsi teks alfabet menggunakan Vigenere Cipher."""
    result = []
    key = key.upper()
    key_idx = 0
    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_idx % len(key)]) - ord("A")
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_idx += 1
        else:
            result.append(char)
    return "".join(result)


def vigenere_decrypt(ciphertext: str, key: str) -> str:
    """Mendekripsi ciphertext Vigenere Cipher."""
    result = []
    key = key.upper()
    key_idx = 0
    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_idx % len(key)]) - ord("A")
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base - shift) % 26 + base))
            key_idx += 1
        else:
            result.append(char)
    return "".join(result)


def frequency_analysis(text: str, top_n: int = 10) -> list[tuple[str, int, float]]:
    """Menghitung frekuensi kemunculan huruf pada teks (case-insensitive)."""
    letters = [c.upper() for c in text if c.isalpha()]
    total = len(letters)
    if total == 0:
        return []
    counts = Counter(letters)
    return [
        (char, count, (count / total) * 100)
        for char, count in counts.most_common(top_n)
    ]


def main():
    with open("data_dummy.txt", "r", encoding="utf-8") as f:
        plaintext = f.read()

    print("=" * 60)
    print("1. KRIPTOGRAFI KLASIK: VIGENERE CIPHER")
    print("=" * 60)
    vigenere_key = os.environ.get("UTS_VIGENERE_KEY")
    if not vigenere_key:
        vigenere_key = getpass.getpass("Masukkan kunci Vigenere (huruf, tidak ditampilkan): ").strip()
    v_cipher = vigenere_encrypt(plaintext, vigenere_key)
    v_plain = vigenere_decrypt(v_cipher, vigenere_key)

    print(f"Panjang Kunci Vigenere : {len(vigenere_key)} karakter (tidak di-hardcode)")
    print(f"Plaintext (awal): {plaintext[:80]!r}...")
    print(f"Ciphertext (awal): {v_cipher[:80]!r}...")
    print(f"Dekripsi cocok? : {v_plain == plaintext}")

    print("\nAnalisis Frekuensi Ciphertext Vigenere (Top 10 huruf):")
    for char, count, pct in frequency_analysis(v_cipher, 10):
        print(f"  Huruf '{char}': {count:3d} kali ({pct:5.2f}%)")

    print("\n" + "=" * 60)
    print("2. KRIPTOGRAFI MODERN: AES-256-GCM")
    print("=" * 60)
    # Kunci 256-bit (32 byte) dan Nonce 96-bit (12 byte) acak
    aes_key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    aesgcm = AESGCM(aes_key)

    plaintext_bytes = plaintext.encode("utf-8")
    # AESGCM.encrypt menghasilkan ciphertext + 16-byte authentication tag
    aes_ciphertext = aesgcm.encrypt(nonce, plaintext_bytes, associated_data=None)
    aes_decrypted = aesgcm.decrypt(nonce, aes_ciphertext, associated_data=None)

    print(f"Key (256-bit / 32 byte, hex) : {aes_key.hex()}")
    print(f"Nonce (96-bit / 12 byte, hex): {nonce.hex()}")
    print(f"Panjang Plaintext            : {len(plaintext_bytes)} byte")
    print(f"Panjang Ciphertext + Tag     : {len(aes_ciphertext)} byte")
    print(f"Ciphertext (64 hex pertama)  : {aes_ciphertext.hex()[:64]}...")
    print(f"Dekripsi cocok?              : {aes_decrypted.decode('utf-8') == plaintext}")


if __name__ == "__main__":
    main()
