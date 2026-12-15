"""Testovi za modul klasifikator. Pokretanje: python3 -m pytest"""

import math

import pytest

from dtw.klasifikator import (
    KlasifikatorSimbola,
    normaliziraj,
    predobradi,
    preuzorkuj,
    ukloni_uzastopne_duplikate,
)


def test_uklanjanje_duplikata():
    assert ukloni_uzastopne_duplikate([(0, 0), (0, 0), (1, 1), (1, 1), (0, 0)]) == [
        (0, 0),
        (1, 1),
        (0, 0),
    ]


def test_preuzorkovanje_iz_lekcije():
    # brzo nacrtan "L" naopako, duljine 4 + 3 = 7, s razmakom 1
    rezultat = preuzorkuj([(0, 0), (4, 0), (4, 3)], broj_tocaka=8)
    ocekivano = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3)]
    for tocka, ocekivana in zip(rezultat, ocekivano):
        assert tocka == pytest.approx(ocekivana)


def test_preuzorkovanje_ne_ovisi_o_brzini_crtanja():
    brzo = [(0, 0), (4, 0), (4, 3)]
    sporo = [(u / 2, 0) for u in range(9)] + [(4, v / 2) for v in range(1, 7)]
    for a, b in zip(preuzorkuj(brzo, 8), preuzorkuj(sporo, 8)):
        assert a == pytest.approx(b)


def test_normalizacija_u_jedinicni_kvadrat():
    tocke = [t for potez in normaliziraj([[(10, 20), (30, 20), (30, 30)]]) for t in potez]
    assert min(u for u, _ in tocke) == pytest.approx(0)
    assert max(u for u, _ in tocke) == pytest.approx(1)
    assert max(v for _, v in tocke) <= 1


def test_predobrada_invarijantna_na_polozaj_i_velicinu():
    crtez = [[(0, 0), (1, 2), (2, 0)]]
    pomaknut_i_uvecan = [[(100 + 5 * u, 50 + 5 * v) for u, v in crtez[0]]]
    for a, b in zip(predobradi(crtez), predobradi(pomaknut_i_uvecan)):
        assert a == pytest.approx(b)


def napravi_bazu():
    klasifikator = KlasifikatorSimbola(k=2)
    klasifikator.dodaj_primjer([[(0, 0), (10, 0)]], "-")
    klasifikator.dodaj_primjer([[(0, 1), (10, 0)]], "-")
    klasifikator.dodaj_primjer([[(0, 0), (0, 10)]], "|")
    klasifikator.dodaj_primjer([[(1, 0), (0, 10)]], "|")
    klasifikator.dodaj_primjer([[(0, 0), (5, 5), (10, 0)]], "\\wedge")
    klasifikator.dodaj_primjer([[(0, 1), (5, 6), (10, 0)]], "\\wedge")
    return klasifikator


def test_klasifikacija_novih_crteza():
    klasifikator = napravi_bazu()
    assert klasifikator.klasificiraj([[(3, 3), (40, 4)]]) == "-"
    assert klasifikator.klasificiraj([[(7, 2), (8, 60)]]) == "|"
    assert klasifikator.klasificiraj([[(0, 0), (2, 3), (4, 0.5)]]) == "\\wedge"


def test_rangiranje_je_uzlazno_po_ocjeni():
    ocjene = [ocjena for _, ocjena in napravi_bazu().rangiraj([[(0, 0), (9, 1)]])]
    assert ocjene == sorted(ocjene)


def test_prazna_baza():
    with pytest.raises(ValueError):
        KlasifikatorSimbola().klasificiraj([[(0, 0), (1, 1)]])


def test_prazan_crtez():
    with pytest.raises(ValueError):
        predobradi([[], []])
