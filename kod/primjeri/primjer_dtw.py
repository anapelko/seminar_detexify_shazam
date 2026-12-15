"""Primjer upotrebe: usporedba euklidske i DTW udaljenosti.

Pokretanje iz korijena projekta: python3 -m primjeri.primjer_dtw
"""

import math

from dtw.dtw import dtw_udaljenost, matrica_dtw, optimalni_put

siljak = (0, 2, 0, 0)
pomaknuti_siljak = (0, 0, 2, 0)
ravna_crta = (1, 1, 1, 1)

for ime, niz in [("pomaknuti šiljak", pomaknuti_siljak), ("ravna crta", ravna_crta)]:
    print(f"šiljak vs {ime}:")
    print(f"  euklidska udaljenost: {math.dist(siljak, niz):.2f}")
    print(f"  DTW udaljenost:       {dtw_udaljenost(siljak, niz):.2f}")

print("Optimalni put savijanja (šiljak, pomaknuti šiljak):")
print(" ", optimalni_put(matrica_dtw(siljak, pomaknuti_siljak)))
