"""Primjer upotrebe: mala baza simbola i klasifikacija novog crteža.

Pokretanje iz korijena projekta: python3 -m primjeri.primjer_klasifikator
"""

from dtw.klasifikator import KlasifikatorSimbola

klasifikator = KlasifikatorSimbola(k=2)

baza = {
    "-": [[[(0, 0), (10, 0)]], [[(0, 1), (10, 0)]]],
    "|": [[[(0, 0), (0, 10)]], [[(1, 0), (0, 10)]]],
    "\\wedge": [[[(0, 0), (5, 5), (10, 0)]], [[(0, 1), (5, 6), (10, 0)]]],
    "\\vee": [[[(0, 5), (5, 0), (10, 5)]], [[(0, 6), (5, 1), (10, 5)]]],
}
for simbol, crtezi in baza.items():
    for crtez in crtezi:
        klasifikator.dodaj_primjer(crtez, simbol)

novi_crtez = [[(200, 300), (230, 340), (262, 302)]]   # mali, pomaknut "krov"
print("Rangirani simboli za novi crtež:")
for simbol, ocjena in klasifikator.rangiraj(novi_crtez):
    print(f"  {simbol:8s} {ocjena:.3f}")
