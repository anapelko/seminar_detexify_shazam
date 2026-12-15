"""Dinamičko vremensko savijanje (DTW) za konačne nizove."""

import math


def apsolutna_razlika(a, b):
    """Lokalna udaljenost dvaju brojeva: |a - b|."""
    return abs(a - b)


def matrica_dtw(x, y, lokalna_udaljenost=apsolutna_razlika, pojas=None):
    """Računa matricu cijena D dinamičkim programiranjem.

    D[i][j] je cijena najjeftinijeg puta savijanja od (1, 1) do (i, j),
    (DTW udaljenost prefiksa (x_1, ..., x_i) i (y_1, ..., y_j)).
    Nulti redak i stupac početni uvjeti i postavljeni su ovako: D[0][0] = 0, ostalo je ∞.

    Parametri:
        x, y: neprazni nizovi duljina n i m (smiju biti različitih duljina)
        lokalna_udaljenost: funkcija d(a, b) >= 0 za dva elementa niza
        pojas: širina Sakoe-Chiba pojasa w (dopuštene su samo ćelije
            s |i - j| <= w) ili None za puni DTW
    Vraća:
        matricu (listu listi) dimenzija (n + 1) x (m + 1)
    Iznimke:
        ValueError: ako je neki niz prazan ili je pojas uži od |n - m|
    Složenost: O(nm) vremena i memorije (s pojasom O(n * w) vremena).
    """
    n, m = len(x), len(y)
    if n == 0 or m == 0:
        raise ValueError("Nizovi x i y moraju biti neprazni.")
    if pojas is not None and pojas < abs(n - m):
        raise ValueError("Pojas mora biti barem |n - m|, inače put do (n, m) ne postoji.")

    D = []
    for _ in range(n + 1):
        D.append([math.inf] * (m + 1))
    D[0][0] = 0.0

    for i in range(1, n + 1):
        if pojas is None:
            prvi_j, zadnji_j = 1, m
        else:
            prvi_j, zadnji_j = max(1, i - pojas), min(m, i + pojas)
        for j in range(prvi_j, zadnji_j + 1):
            cijena = lokalna_udaljenost(x[i - 1], y[j - 1])
            D[i][j] = cijena + min(D[i - 1][j], D[i][j - 1], D[i - 1][j - 1])

    return D


def dtw_udaljenost(x, y, lokalna_udaljenost=apsolutna_razlika, pojas=None):
    """Vraća DTW udaljenost nizova x i y.

    DTW(x, y) je minimum, po svim putevima savijanja od (1, 1) do (n, m),
    zbroja lokalnih udaljenosti uparenih elemenata.
    """
    D = matrica_dtw(x, y, lokalna_udaljenost, pojas)
    return D[len(x)][len(y)]


def optimalni_put(D):
    """Povratnim praćenjem rekonstruira optimalni put savijanja iz matrice D.

    Kreće od (n, m) i u svakom koraku prelazi u susjeda (iznad, lijevo
    ili dijagonalno) s najmanjom akumuliranom cijenom, sve do (1, 1).
    Pri jednakim cijenama prednost ima dijagonalni korak.

    Vraća:
        listu parova (i, j), od (1, 1) do (n, m)
    Složenost: O(n + m).
    """
    i, j = len(D) - 1, len(D[0]) - 1
    put = [(i, j)]
    while (i, j) != (1, 1):
        prethodnici = [(i - 1, j - 1), (i - 1, j), (i, j - 1)]
        i, j = min(prethodnici, key=lambda celija: D[celija[0]][celija[1]])
        put.append((i, j))
    put.reverse()
    return put
