"""Klasifikacija rukom crtanih simbola u stilu Detexifyja.

Crtež je lista poteza, potez je lista točaka (u, v) u redoslijedu crtanja
Postupak: predobrada (uklanjanje duplikata, normalizacija u jedinični
kvadrat, preuzorkovanje po duljini luka, spajanje poteza), zatim DTW
udaljenost do svakog primjera u bazi i rangiranje simbola po srednjoj
udaljenosti do njihovih k najbližih primjera.
"""

import math
from collections import defaultdict

from dtw.dtw import dtw_udaljenost


def manhattan(p, q):
    """Manhattan (l1) udaljenost dviju točaka u ravnini."""
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def ukloni_uzastopne_duplikate(potez):
    """Uklanja uzastopno ponovljene točke (miš je stajao na mjestu)."""
    rezultat = []
    for tocka in potez:
        if not rezultat or tocka != rezultat[-1]:
            rezultat.append(tocka)
    return rezultat


def normaliziraj(crtez):
    """skalira crtež u [0, 1] x [0, 1] uz očuvanje omjera stranica.
    """
    sve_tocke = [tocka for potez in crtez for tocka in potez]
    u_min = min(u for u, _ in sve_tocke)
    v_min = min(v for _, v in sve_tocke)
    sirina = max(u for u, _ in sve_tocke) - u_min
    visina = max(v for _, v in sve_tocke) - v_min
    mjerilo = max(sirina, visina) or 1.0
    pomak_u = (1 - sirina / mjerilo) / 2
    pomak_v = (1 - visina / mjerilo) / 2
    return [
        [((u - u_min) / mjerilo + pomak_u, (v - v_min) / mjerilo + pomak_v) for u, v in potez]
        for potez in crtez
    ]


def preuzorkuj(potez, broj_tocaka):
    """Vraća broj_tocaka točaka jednoliko raspoređenih po duljini luka poteza.

    Potez se promatra kao izlomljena linija, a nove točke dobivaju se
    linearnom interpolacijom R = (1 - t) P + t Q na odgovarajućem segmentu.
    Rezultat ne ovisi o brzini crtanja, nego samo o obliku poteza.
    """
    if broj_tocaka < 2:
        raise ValueError("Potrebne su barem 2 točke po potezu.")
    if len(potez) == 1:
        return [potez[0]] * broj_tocaka

    duljine_segmenata = [math.dist(p, q) for p, q in zip(potez, potez[1:])]
    ukupna_duljina = sum(duljine_segmenata)
    if ukupna_duljina == 0:
        return [potez[0]] * broj_tocaka

    korak = ukupna_duljina / (broj_tocaka - 1)
    nove_tocke = [potez[0]]
    segment, prijedeno_do_segmenta = 0, 0.0
    for k in range(1, broj_tocaka - 1):
        cilj = k * korak
        while prijedeno_do_segmenta + duljine_segmenata[segment] < cilj:
            prijedeno_do_segmenta += duljine_segmenata[segment]
            segment += 1
        t = (cilj - prijedeno_do_segmenta) / duljine_segmenata[segment]
        (pu, pv), (qu, qv) = potez[segment], potez[segment + 1]
        nove_tocke.append(((1 - t) * pu + t * qu, (1 - t) * pv + t * qv))
    nove_tocke.append(potez[-1])
    return nove_tocke


def predobradi(crtez, broj_tocaka_po_potezu=10):
    """Cjelokupna predobrada crteža; vraća jedan niz točaka (spojeni potezi)."""
    ocisceni = [ukloni_uzastopne_duplikate(potez) for potez in crtez if potez]
    if not ocisceni:
        raise ValueError("Crtež mora sadržavati barem jednu točku.")
    normalizirani = normaliziraj(ocisceni)
    return [
        tocka
        for potez in normalizirani
        for tocka in preuzorkuj(potez, broj_tocaka_po_potezu)
    ]


class KlasifikatorSimbola:
    """Klasifikator temeljen na primjerima (lijeno učenje) s DTW udaljenošću.

    Ocjena simbola je srednja DTW udaljenost novog crteža do k najbližih
    spremljenih primjera tog simbola; manja ocjena znači veću sličnost.
    """

    def __init__(self, k=2, broj_tocaka_po_potezu=10, pojas=None):
        self.k = k
        self.broj_tocaka_po_potezu = broj_tocaka_po_potezu
        self.pojas = pojas
        self._primjeri = defaultdict(list)

    def dodaj_primjer(self, crtez, simbol):
        """Sprema predobrađeni crtež kao primjer simbola ("učenje")."""
        self._primjeri[simbol].append(predobradi(crtez, self.broj_tocaka_po_potezu))

    def _udaljenost(self, a, b):
        return dtw_udaljenost(a, b, manhattan, self.pojas)

    def rangiraj(self, crtez):
        """Vraća listu (simbol, ocjena) uzlazno po ocjeni."""
        if not self._primjeri:
            raise ValueError("Baza primjera je prazna.")
        niz = predobradi(crtez, self.broj_tocaka_po_potezu)
        ocjene = []
        for simbol, primjeri in self._primjeri.items():
            najblize = sorted(self._udaljenost(niz, primjer) for primjer in primjeri)[: self.k]
            ocjene.append((simbol, sum(najblize) / len(najblize)))
        return sorted(ocjene, key=lambda par: par[1])

    def klasificiraj(self, crtez):
        """Vraća najvjerojatniji simbol za zadani crtež."""
        return self.rangiraj(crtez)[0][0]
