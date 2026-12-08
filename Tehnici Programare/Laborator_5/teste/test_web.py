"""
Teste unitare pentru modulul client (A7).
Ruleaza din Laborator_5:
    python -m pytest teste/test_web.py -v
sau fara pytest:
    python teste/test_web.py

Testele au nevoie de o tinta care raspunde. Implicit folosesc
http://127.0.0.1:5000 (tinta de test locala); schimba BAZA daca rulezi
pe masina de laborator.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from arsenal.web.client import exista, stare

BAZA = os.environ.get("TINTA", "http://127.0.0.1:5000")


def test_pagina_exista():
    # pagina principala trebuie sa existe
    assert exista(BAZA + "/") is True


def test_cale_inexistenta():
    # o cale aiurea nu trebuie sa existe
    assert exista(BAZA + "/zzz_cale_care_nu_exista_98765/") is False


def test_director_interzis_e_tot_existent():
    # 403 inseamna ca resursa exista, deci exista() = True
    cod = stare(BAZA + "/config/")
    if cod == 403:
        assert exista(BAZA + "/config/") is True


if __name__ == "__main__":
    teste = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    trecute = 0
    for t in teste:
        try:
            t()
            print(f"  OK   {t.__name__}")
            trecute += 1
        except AssertionError as e:
            print(f"  ESEC {t.__name__}: {e}")
        except Exception as e:
            print(f"  EROARE {t.__name__}: {e}")
    print(f"\n{trecute}/{len(teste)} teste trecute")
