#!/usr/bin/env python3
"""
Optimasi Pengangkutan Logistik Bantuan Bencana (0/1 Knapsack)
Studi Kasus: Posko Relawan

- Kapasitas kendaraan: 30 kg
- Setiap paket hanya boleh dipilih 0 atau 1 kali (0/1 knapsack)
- Metode: Dynamic Programming
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple


@dataclass(frozen=True)
class Item:
    nama: str
    berat: int
    nilai: int


def knapsack_01_dp(items: List[Item], kapasitas: int) -> Tuple[int, int, List[Item], List[int]]:
    """
    Mengembalikan:
    - max_nilai: nilai prioritas maksimum
    - total_berat: total berat dari item terpilih
    - terpilih: list item yang dipilih
    - keputusan_01: list 0/1 (panjang = jumlah item) sesuai urutan items
    """
    n = len(items)

    # dp[i][w] = nilai maksimum menggunakan item 1..i dengan kapasitas w
    dp = [[0] * (kapasitas + 1) for _ in range(n + 1)]
    keep = [[False] * (kapasitas + 1) for _ in range(n + 1)]  # apakah item i dipilih pada kapasitas w

    for i in range(1, n + 1):
        wi = items[i - 1].berat
        vi = items[i - 1].nilai
        for w in range(0, kapasitas + 1):
            if wi <= w:
                ambil = vi + dp[i - 1][w - wi]
                tidak = dp[i - 1][w]
                if ambil > tidak:
                    dp[i][w] = ambil
                    keep[i][w] = True
                else:
                    dp[i][w] = tidak
            else:
                dp[i][w] = dp[i - 1][w]

    # Rekonstruksi pilihan item dari tabel keep
    w = kapasitas
    terpilih_idx: List[int] = []
    for i in range(n, 0, -1):
        if keep[i][w]:
            terpilih_idx.append(i - 1)
            w -= items[i - 1].berat

    terpilih_idx.reverse()
    terpilih = [items[i] for i in terpilih_idx]
    total_berat = sum(it.berat for it in terpilih)
    max_nilai = dp[n][kapasitas]

    keputusan_01 = [0] * n
    for i in terpilih_idx:
        keputusan_01[i] = 1

    return max_nilai, total_berat, terpilih, keputusan_01


def main() -> None:
    # Data sesuai tabel tugas Anda (10 item)
    items = [
        Item("Paket Beras 5kg", 5, 500),
        Item("Kotak Obat-obatan", 3, 700),
        Item("Tenda Lipat", 8, 900),
        Item("Paket Pakaian Layak", 4, 450),
        Item("Jerigen Air Bersih", 6, 600),
        Item("Selimut Tebal", 3, 400),
        Item("Lampu Darurat (Solar)", 2, 550),
        Item("Paket Makanan Instan", 5, 650),
        Item("Kompor Portable", 4, 300),
        Item("Peralatan Sanitasi", 2, 350),
    ]
    kapasitas = 30

    max_nilai, total_berat, terpilih, keputusan_01 = knapsack_01_dp(items, kapasitas)

    print("=== HASIL OPTIMASI 0/1 KNAPSACK (DP) ===")
    print(f"Kapasitas Maksimum : {kapasitas} kg")
    print(f"Total Berat Dipilih: {total_berat} kg")
    print(f"Nilai Maksimum     : {max_nilai}")
    print("\nPaket Terpilih:")
    for it in terpilih:
        print(f"- {it.nama} (berat={it.berat} kg, nilai={it.nilai})")

    print("\nVektor Keputusan (0/1) sesuai urutan data:")
    print(keputusan_01)

    # (Opsional) Tampilkan contoh pruning secara konsep
    print("\nContoh Pruning (Konsep State Space Tree):")
    print("- Jika pada suatu cabang total berat sementara W > 30 kg, maka cabang dipotong (PRUNE).")
    print("- Misal W=29 kg masih VALID, tapi jika memilih item berikutnya 2 kg -> W=31 kg, maka PRUNE.")


if __name__ == "__main__":
    main()