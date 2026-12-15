"""Testovi za modul dtw. Pokretanje iz korijena projekta: python3 -m pytest"""

import math

import pytest

from dtw.dtw import dtw_udaljenost, matrica_dtw, optimalni_put


@pytest.mark.parametrize(
    "x, y, ocekivano",
    [
        ((0, 2, 0, 0), (0, 0, 2, 0), 0),   # isti oblik, pomaknut u vremenu
        ((0, 2, 0, 0), (1, 1, 1, 1), 4),   # šiljak i ravna crta
        ((0, 2), (0, 1), 1),               # najmanji primjer iz lekcije
        ((0, 1, 0), (0, 3, 0), 2),         # primjer gdje pohlepni DTW daje 4
        ((0,), (0, 0), 0),                 # različite duljine, isti oblik
        ((0, 2), (2, 0), 4),               # "gore" i "dolje" nisu isti oblik
    ],
)
def test_poznate_vrijednosti(x, y, ocekivano):
    assert dtw_udaljenost(x, y) == ocekivano


def test_identitet():
    x = (3, 1, 4, 1, 5, 9, 2, 6)
    assert dtw_udaljenost(x, x) == 0


def test_simetricnost():
    x, y = (1, 5, 2, 8), (2, 2, 6, 1, 7)
    assert dtw_udaljenost(x, y) == dtw_udaljenost(y, x)


def test_dtw_nije_metrika_nejednakost_trokuta():
    x, y, z = (0,), (1, 2), (1, 2, 2)
    assert dtw_udaljenost(x, y) == 3
    assert dtw_udaljenost(y, z) == 0
    assert dtw_udaljenost(x, z) == 5
    assert dtw_udaljenost(x, z) > dtw_udaljenost(x, y) + dtw_udaljenost(y, z)


def test_tocke_u_ravnini_s_euklidskom_udaljenoscu():
    crtez = [(0, 0), (1, 1), (2, 0)]
    sporiji_crtez = [(0, 0), (0, 0), (1, 1), (2, 0), (2, 0)]
    assert dtw_udaljenost(crtez, sporiji_crtez, math.dist) == 0


def test_optimalni_put_iz_lekcije():
    D = matrica_dtw((0, 2, 0, 0), (0, 0, 2, 0))
    assert optimalni_put(D) == [(1, 1), (1, 2), (2, 3), (3, 4), (4, 4)]


def test_pojas_sprjecava_pretjerano_savijanje():
    x = (0, 5, 0, 0, 0, 0, 0)
    y = (0, 0, 0, 0, 0, 5, 0)
    assert dtw_udaljenost(x, y) == 0
    assert dtw_udaljenost(x, y, pojas=1) >= 10


def test_prazan_niz():
    with pytest.raises(ValueError):
        dtw_udaljenost((), (1, 2))


def test_preuski_pojas():
    with pytest.raises(ValueError):
        dtw_udaljenost((1, 2, 3, 4), (1, 2), pojas=1)
