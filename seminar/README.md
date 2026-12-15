# Što je zajedničko Detexifyju, Shazamu i sličnim servisima?

Programski dio seminarskog rada iz kolegija Seminar (Računarstvo i matematika), PMF-MO.

Implementirano je dinamičko vremensko savijanje (DTW) i klasifikator rukom crtanih simbola

## Struktura

```
dtw/dtw.py              DTW, Sakoe-Chiba pojas, povratno praćenje puta
dtw/klasifikator.py     predobrada poteza i klasifikacija
testovi/                testovi (pytest)
primjeri/               primjeri upotrebe s ispisom
```

## Pokretanje

Potreban je Python 3.10 ili noviji i paket `pytest` (`pip install pytest`).
Sve naredbe pokreću se iz korijena repozitorija.

```
python3 -m pytest                          # svi testovi
python3 -m primjeri.primjer_dtw            # euklidska udaljenost i DTW, optimalni put
python3 -m primjeri.primjer_klasifikator   # klasifikacija novog crteža
```

## Primjer

```python
from dtw.dtw import dtw_udaljenost

dtw_udaljenost((0, 2, 0, 0), (0, 0, 2, 0))   # 0: isti oblik, pomaknut u vremenu
dtw_udaljenost((0, 2, 0, 0), (1, 1, 1, 1))   # 4
```

## Literatura

- H. Sakoe, S. Chiba: *Dynamic programming algorithm optimization for spoken word recognition*, IEEE Transactions on Acoustics, Speech, and Signal Processing 26(1), 1978.
- D. Kirsch: *Detexify: Erkennung handgemalter LaTeX-Symbole*, diplomski rad, Westfälische Wilhelms-Universität Münster, 2010.
