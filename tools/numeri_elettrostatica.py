"""Calcola tutti i risultati dell'unità di elettrostatica (fonte unica dei numeri).

Le etichette seguono le pagine: "L1 e8" è l'esercizio 8 della lezione 1.
Costanti come nel libro di riferimento dell'unità.
Uso: python3 tools/numeri_elettrostatica.py
"""
from math import pi, sqrt, atan2, degrees, isclose, cos, radians

k0 = 8.988e9      # costante di Coulomb nel vuoto (N m^2/C^2)
eps0 = 8.854e-12  # costante dielettrica del vuoto (C^2/(N m^2))
e = 1.602e-19     # carica elementare (C)
me = 9.11e-31     # massa dell'elettrone (kg)
mp = 1.673e-27    # massa del protone (kg)
G = 6.67e-11      # costante di gravitazione universale (N m^2/kg^2)
MT = 5.97e24      # massa della Terra (kg)
RT = 6.37e6       # raggio della Terra (m)
ML = 7.35e22      # massa della Luna (kg)

assert isclose(k0, 1 / (4 * pi * eps0), rel_tol=1e-3)


def p(k, v):
    print(f"{k:34s} {v:.4g}")


def campo(Q, r):
    """Modulo del campo di una carica puntiforme (o fuori da una sfera carica)."""
    return k0 * abs(Q) / r**2


def coulomb(q1, q2, r):
    return campo(q1, r) * abs(q2)


print("== lezione 1 ==")
p("L1 esempio elettroni in 1 nC", 1.0e-9 / e)
p("L1 esempio Coulomb F", coulomb(4.0e-6, 2.5e-6, 0.30))
p("L1 esempio acqua F", coulomb(4.0e-6, 2.5e-6, 0.30) / 80)
F = coulomb(6.0e-9, 2.0e-9, 0.20)
p("L1 esempio sovrapp. F singola", F); p("L1 esempio sovrapp. F totale", 2 * F)
r = k0 * e**2 / (G * mp**2)
p("L1 esempio protoni Fe/Fg", r)
p("L1 e1 elettroni", 3.2e-9 / e)
p("L1 e2 F", coulomb(2.0e-6, 5.0e-6, 0.40))
p("L1 e3 fattore", 3 * 2**2)
p("L1 e4 q", 0.15 * sqrt(0.80 / k0))
p("L1 e5 r", sqrt(k0 * 6.0e-9 * 4.0e-9 / 1.0e-4))
p("L1 e6 F prima", coulomb(8.0e-9, 2.0e-9, 0.10))
q = (8.0e-9 - 2.0e-9) / 2
p("L1 e6 q dopo", q); p("L1 e6 F dopo", coulomb(q, q, 0.10))
p("L1 e7 F acqua", coulomb(2.0e-6, 5.0e-6, 0.40) / 80)
F13 = coulomb(2.0e-6, 1.0e-6, 0.60); F23 = coulomb(3.0e-6, 1.0e-6, 0.30)
p("L1 e8 F13 (+x)", F13); p("L1 e8 F23 (-x)", F23); p("L1 e8 risultante (-x)", F23 - F13)
x = 0.60 * 2 / 3  # 4/x^2 = 1/(0.6-x)^2  ->  2(0.6-x) = x
assert isclose(4.0e-9 / x**2, 1.0e-9 / (0.60 - x) ** 2)
p("L1 e9 x equilibrio", x)
F = coulomb(1.0e-6, 2.0e-6, 0.20)
p("L1 e10 F singola", F); p("L1 e10 risultante", sqrt(2) * F)
p("L1 e10 angolo con -x (gradi)", degrees(atan2(F, F)))
p("L1 e11 Q Terra-Luna", sqrt(G * MT * ML / k0))
p("L1 e11 elettroni in Q", sqrt(G * MT * ML / k0) / e)
F = k0 * e**2 / (5.3e-11) ** 2
p("L1 e12 F idrogeno", F); p("L1 e12 a elettrone", F / me); p("L1 e12 a/g", F / me / 9.81)

print("== lezione 2 ==")
p("L2 esempio E=F/q", 6.0e-5 / 2.0e-9); p("L2 esempio F elettrone", e * 6.0e-5 / 2.0e-9)
p("L2 esempio E puntiforme", campo(5.0e-9, 0.30))
E1 = campo(8.0e-9, 0.20); E2 = campo(2.0e-9, 0.10)
assert isclose(E1, E2)
p("L2 esempio punto nullo E1=E2", E1)
p("L2 esempio uniforme F elettrone", e * 2.0e3); p("L2 esempio uniforme a", e * 2.0e3 / me)
p("L2 esempio uniforme a/g", e * 2.0e3 / me / 9.81)
p("L2 e1 E", 2.0e-4 / 4.0e-9)
p("L2 e2 F", e * 1.5e3); p("L2 e2 a protone", e * 1.5e3 / mp); p("L2 e2 a elettrone", e * 1.5e3 / me)
p("L2 e2 mp/me", mp / me)
p("L2 e3 E", campo(2.0e-6, 0.50))
p("L2 e4 r", sqrt(k0 * 1.0e-9 / 100))
p("L2 e5 fattore", 2 / 2**2)
EA = campo(5.0e-9, 0.10); EB = campo(5.0e-9, 0.30)
p("L2 e6 EA", EA); p("L2 e6 EB", EB); p("L2 e6 E", EA - EB)
E1 = campo(3.0e-9, 0.30); E2 = campo(4.0e-9, 0.40)
p("L2 e7 E1", E1); p("L2 e7 E2", E2); p("L2 e7 tan", E2 / E1); p("L2 e7 E", sqrt(E1**2 + E2**2)); p("L2 e7 angolo", degrees(atan2(E2, E1)))
p("L2 e8 q", 5 * e); p("L2 e8 E", 3.3e-15 * 9.81 / (5 * e))
a = e * 500 / me
p("L2 e10 a", a); p("L2 e10 v", sqrt(2 * a * 0.010))
p("L2 e11 E olio", campo(6.0e-9, 0.20) / 2.5)
Q = 900 * 0.20**2 / k0
p("L2 e12 |Q|", Q); p("L2 e12 E a 60 cm", campo(Q, 0.60))

print("== lezione 3 ==")
def flusso(E, S, ang):
    return E * S * cos(radians(ang))
p("L3 esempio flusso perpendicolare", flusso(2.0e3, 0.10**2, 0))
p("L3 esempio flusso 60 gradi", flusso(2.0e3, 0.10**2, 60))
p("L3 esempio Gauss +3 nC", 3.0e-9 / eps0)
p("L3 esempio Gauss +3 -5 nC", (3.0e-9 - 5.0e-9) / eps0)
p("L3 verifica E 4 pi r^2 (r=0.5)", campo(3.0e-9, 0.5) * 4 * pi * 0.5**2)
p("L3 esempio sfera E 30 cm", campo(20e-9, 0.30)); p("L3 esempio sfera E superficie", campo(20e-9, 0.10))
p("L3 e1 flusso", flusso(500, 0.20 * 0.30, 0))
p("L3 e2 flusso", flusso(500, 0.20 * 0.30, 30))
p("L3 e4 flusso", 5.0e-9 / eps0)
p("L3 e5 flusso", (2.0e-6 - 6.0e-6) / eps0)
p("L3 e6 Q", -1.13e3 * eps0)
p("L3 e7 flusso tot", 6.0e-9 / eps0); p("L3 e7 flusso faccia", 6.0e-9 / eps0 / 6)
p("L3 e8 E 5 cm", campo(8.0e-9, 0.05)); p("L3 e8 E 15 cm", campo(8.0e-9, 0.15))
Q = 6.0e4 * 0.12**2 / k0
p("L3 e9 Q", Q); p("L3 e9 E 24 cm", campo(Q, 0.24))
p("L3 e10 E 15 cm", campo(4.0e-9, 0.15))
p("L3 e11 g superficie nuova", 4 * 9.81)
p("L3 e12 Q Terra", 130 * RT**2 / k0)
p("L3 e12 sigma C/m^2", 130 * RT**2 / k0 / (4 * pi * RT**2))
