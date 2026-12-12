"""
Soal 3 — Steganografi pada Citra Menggunakan Metode LSB
1. Menyisipkan pesan dummy (data_dummy.txt) ke media-stego.png -> stego_hasil.png.
2. Menghitung kualitas citra (MSE dan PSNR).
3. Menguji ketahanan terhadap kompresi JPEG dan perubahan ukuran (resize).
4. Analisis deteksi sederhana (distribusi bit LSB & uji chi-square sederhana).
"""

import math
import numpy as np
from PIL import Image


def _bytes_to_bits(data: bytes) -> list[int]:
    return [(byte >> (7 - i)) & 1 for byte in data for i in range(8)]


def _bits_to_bytes(bits: list[int]) -> bytes:
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        byte = 0
        for b in bits[i : i + 8]:
            byte = (byte << 1) | b
        out.append(byte)
    return bytes(out)


def embed_lsb(cover_path: str, secret_text: str, output_path: str) -> None:
    """Menyisipkan pesan UTF-8 ke kanal RGB citra menggunakan LSB (menjaga kanal Alpha jika ada)."""
    img = Image.open(cover_path).convert("RGBA")
    arr = np.array(img, dtype=np.uint8)
    rgb = arr[:, :, :3]
    alpha = arr[:, :, 3:]
    flat = rgb.flatten()

    payload = secret_text.encode("utf-8")
    header = len(payload).to_bytes(4, byteorder="big")
    bits = _bytes_to_bits(header + payload)

    if len(bits) > len(flat):
        raise ValueError("Kapasitas citra tidak cukup untuk menampung pesan.")

    flat[: len(bits)] = (flat[: len(bits)] & 0xFE) | np.array(bits, dtype=np.uint8)
    stego_rgb = flat.reshape(rgb.shape)
    stego_rgba = np.concatenate([stego_rgb, alpha], axis=2)
    Image.fromarray(stego_rgba).save(output_path, format="PNG")


def extract_lsb(stego_path: str) -> str:
    """Mengekstrak pesan UTF-8 dari citra stego LSB."""
    img = Image.open(stego_path).convert("RGB")
    flat = np.array(img, dtype=np.uint8).flatten()

    header_bits = [int(b & 1) for b in flat[:32]]
    msg_len = int.from_bytes(_bits_to_bytes(header_bits), byteorder="big")

    max_bytes = (len(flat) - 32) // 8
    if msg_len <= 0 or msg_len > max_bytes:
        raise ValueError(f"Header panjang tidak valid ({msg_len} byte).")

    msg_bits = [int(b & 1) for b in flat[32 : 32 + msg_len * 8]]
    return _bits_to_bytes(msg_bits).decode("utf-8")


def calculate_psnr(orig_path: str, stego_path: str) -> tuple[float, float]:
    """Menghitung MSE dan PSNR (dB) antara citra asli dan citra stego."""
    orig = np.array(Image.open(orig_path).convert("RGB"), dtype=np.float64)
    stego = np.array(Image.open(stego_path).convert("RGB"), dtype=np.float64)
    mse = float(np.mean((orig - stego) ** 2))
    if mse == 0:
        return 0.0, float("inf")
    psnr = 10.0 * math.log10((255.0**2) / mse)
    return mse, psnr


def chi_square_lsb(image_path: str) -> tuple[float, int, int]:
    """Uji chi-square sederhana pada keseimbangan bit LSB (0 vs 1)."""
    flat = np.array(Image.open(image_path).convert("RGB"), dtype=np.uint8).flatten()
    lsb = flat & 1
    ones = int(np.sum(lsb))
    zeros = int(len(lsb) - ones)
    expected = len(lsb) / 2.0
    chi2 = ((zeros - expected) ** 2 + (ones - expected) ** 2) / expected
    return float(chi2), zeros, ones


def main():
    cover_img = "media-stego.png"
    stego_img = "stego_hasil.png"
    jpeg_img = "stego_kompres.jpg"
    resize_img = "stego_resize.png"

    with open("data_dummy.txt", "r", encoding="utf-8") as f:
        secret_text = f.read()

    print("=" * 60)
    print("1. PENYISIPAN & EKSTRAKSI LSB")
    print("=" * 60)
    embed_lsb(cover_img, secret_text, stego_img)
    extracted = extract_lsb(stego_img)
    print(f"Citra asli  : {cover_img}")
    print(f"Citra stego : {stego_img}")
    print(f"Pesan cocok?: {extracted == secret_text}")

    print("\n" + "=" * 60)
    print("2. PENGUKURAN KUALITAS CITRA (MSE & PSNR)")
    print("=" * 60)
    mse, psnr = calculate_psnr(cover_img, stego_img)
    print(f"MSE  : {mse:.6f}")
    print(f"PSNR : {psnr:.2f} dB (umumnya > 40 dB tidak terlihat kasat mata)")

    print("\n" + "=" * 60)
    print("3. UJI KETAHANAN (KOMPRESI JPEG & RESIZE)")
    print("=" * 60)
    img_stego = Image.open(stego_img)
    img_stego.convert("RGB").save(jpeg_img, format="JPEG", quality=85)
    try:
        extract_lsb(jpeg_img)
        print("Kompresi JPEG (Q=85): Pesan berhasil diekstrak.")
    except Exception as e:
        print(f"Kompresi JPEG (Q=85): GAGAL diekstrak ({e})")

    w, h = img_stego.size
    img_stego.resize((w // 2, h // 2)).save(resize_img, format="PNG")
    try:
        extract_lsb(resize_img)
        print("Resize 50%          : Pesan berhasil diekstrak.")
    except Exception as e:
        print(f"Resize 50%          : GAGAL diekstrak ({e})")

    print("\n" + "=" * 60)
    print("4. ANALISIS DETEKSI (CHI-SQUARE LSB SEDERHANA)")
    print("=" * 60)
    chi_orig, z_o, o_o = chi_square_lsb(cover_img)
    chi_stego, z_s, o_s = chi_square_lsb(stego_img)
    print(f"Asli  -> LSB 0: {z_o}, LSB 1: {o_o}, Chi-Square: {chi_orig:.2f}")
    print(f"Stego -> LSB 0: {z_s}, LSB 1: {o_s}, Chi-Square: {chi_stego:.2f}")


if __name__ == "__main__":
    main()
