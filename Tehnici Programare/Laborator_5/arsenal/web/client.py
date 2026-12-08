"""
client.py - client HTTP comun, reutilizabil (A5).
Toata logica apelurilor trece pe aici, ca sa nu duplic requests.get prin
fiecare modul. Foloseste configurarile din arsenal/comun.py.
"""
import requests

from arsenal.comun import TIMEOUT, URMARESTE_REDIRECT, ANTET_UA


def ia(url, params=None):
    """Un GET cu timeout si antetele comune. Intoarce raspunsul brut
    (sau arunca exceptie, pe care o trateaza apelantul)."""
    return requests.get(
        url,
        params=params,
        timeout=TIMEOUT,
        allow_redirects=URMARESTE_REDIRECT,
        headers=ANTET_UA,
    )


def stare(url):
    """Codul de stare HTTP al unei resurse, sau None daca nu raspunde."""
    try:
        return ia(url).status_code
    except requests.RequestException:
        return None


def exista(url):
    """True daca resursa raspunde cu un cod care arata ca exista.
    200 = exista; 403 = exista dar interzis (tot relevant in recon).
    404 sau lipsa raspunsului = nu exista."""
    cod = stare(url)
    return cod in (200, 301, 302, 403)
