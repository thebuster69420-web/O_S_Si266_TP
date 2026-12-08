"""
comun.py - configurari partajate de tot arsenalul.
Un singur loc in care tin valorile folosite de mai multe module, ca sa
nu le repet (DRY). Importat de arsenal/web/client.py.
"""

# cat astept un raspuns inainte sa renunt (secunde)
TIMEOUT = 6

# nu urmaresc redirecturi automat, ca sa vad codul de stare real
URMARESTE_REDIRECT = False

# un User-Agent neutru, ca sa nu par un browser si sa nu fiu blocat ca bot evident
ANTET_UA = {"User-Agent": "lab5-recon/1.0 (UTM FCIM; scop educational)"}
