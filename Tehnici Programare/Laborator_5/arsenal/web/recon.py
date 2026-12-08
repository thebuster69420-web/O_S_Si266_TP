"""
recon.py - recon pasiv si activ al unei aplicatii web (Lucrarea A).
A1 fingerprinting antete  A2 robots.txt  A3/A6 brute-force directoare
A4 extragere link-uri     A5 client comun  A7 fisa JSON

Rulare din Laborator_5:
    python arsenal/web/recon.py http://192.168.56.101/
"""
import argparse
import json
import os
import re
import sys
from urllib.parse import urljoin

# ca `python arsenal/web/recon.py` sa gaseasca pachetul arsenal:
# adaug radacina proiectului (doua nivele mai sus) in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from arsenal.web.client import ia, stare


class Recon:
    def __init__(self, tinta):
        # normalizez: ma asigur ca are schema si se termina cu /
        if not tinta.startswith("http"):
            tinta = "http://" + tinta
        self.tinta = tinta if tinta.endswith("/") else tinta + "/"
        self.rezultat = {"tinta": self.tinta}

    # --- A1. fingerprinting antete ---------------------------------------
    def fingerprint(self):
        r = ia(self.tinta)
        server = r.headers.get("Server")
        powered = r.headers.get("X-Powered-By")
        self.rezultat["cod"] = r.status_code
        self.rezultat["server"] = server
        self.rezultat["x_powered_by"] = powered
        print(f"[A1] {self.tinta}")
        print(f"     cod HTTP   : {r.status_code}")
        print(f"     Server     : {server}")
        print(f"     X-Powered-By: {powered}")
        return self

    # --- A2. robots.txt --------------------------------------------------
    def robots(self):
        disallow = []
        try:
            r = ia(urljoin(self.tinta, "robots.txt"))
            if r.status_code == 200:
                disallow = re.findall(r"(?im)^\s*Disallow:\s*(\S+)", r.text)
        except Exception:
            pass
        self.rezultat["disallow"] = disallow
        print(f"[A2] robots.txt -> {len(disallow)} directive Disallow")
        for d in disallow:
            print(f"     Disallow: {d}")
        return self

    # --- A3/A6. brute-force directoare dintr-o wordlist ------------------
    def dir_brute(self, cale_wordlist):
        gasite = []
        with open(cale_wordlist, encoding="latin1") as f:
            cuvinte = [c.strip() for c in f if c.strip()]
        print(f"[A3] scanez {len(cuvinte)} cai...")
        for cuv in cuvinte:
            url = urljoin(self.tinta, cuv + "/")
            cod = stare(url)
            # 200 = exista ; 403 = exista dar interzis (chiar mai interesant)
            if cod in (200, 301, 302, 403):
                eticheta = "interzis" if cod == 403 else "gasit"
                gasite.append({"cale": cuv, "cod": cod})
                print(f"     [{cod}] /{cuv}  ({eticheta})")
        self.rezultat["directoare"] = gasite
        return self

    # --- A4. extragere link-uri de pe pagina principala -----------------
    def linkuri(self):
        r = ia(self.tinta)
        brute = re.findall(r'href=["\']([^"\']+)["\']', r.text)
        # pastrez unic, in ordine
        unice = list(dict.fromkeys(brute))
        self.rezultat["linkuri"] = unice
        print(f"[A4] {len(unice)} link-uri unice:")
        for l in unice:
            print(f"     -> {l}")
        return self

    # --- A7. salvez fisa JSON -------------------------------------------
    def salveaza(self, cale=None):
        if cale is None:
            aici = os.path.dirname(os.path.abspath(__file__))
            cale = os.path.join(aici, "fisa.json")
        with open(cale, "w", encoding="utf-8") as f:
            json.dump(self.rezultat, f, ensure_ascii=False, indent=2)
        print(f"[A7] fisa salvata in {os.path.relpath(cale)}")
        return self


def main():
    p = argparse.ArgumentParser(description="Recon web pentru laborator")
    p.add_argument("tinta", nargs="?", default="http://192.168.56.101/",
                   help="adresa aplicatiei de laborator")
    p.add_argument("--wordlist",
                   default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                        "wordlist.txt"))
    a = p.parse_args()

    (Recon(a.tinta)
        .fingerprint()
        .robots()
        .dir_brute(a.wordlist)
        .linkuri()
        .salveaza())


if __name__ == "__main__":
    main()
