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


EMAX_ARIA = 3.0e6  # N/C, campo oltre cui l'aria diventa conduttrice


def sfere_collegate(Qt, R1, R2):
    """Divide la carica Qt tra due sfere lontane collegate da un filo (stesso potenziale)."""
    Q1 = Qt * R1 / (R1 + R2)
    return Q1, Qt - Q1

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

print("== lezione 4 ==")
def U(q1, q2, r):
    """Energia potenziale di una coppia di cariche (zero a distanza infinita), con il segno."""
    return k0 * q1 * q2 / r
p("L4 esempio coppia ++", U(2.0e-6, 5.0e-6, 0.30))
a = 0.10
p("L4 esempio triangolo", U(2e-9, 2e-9, a) + U(2e-9, -2e-9, a) + U(2e-9, -2e-9, a))
p("L4 esempio uniforme dU", e * 4.0e3 * 5.0e-3)
p("L4 e1 U", U(4.0e-9, -6.0e-9, 0.12))
p("L4 e2 1/rA - 1/rB", 1 / 0.020 - 1 / 0.080)
p("L4 e2 W", U(1e-6, 1e-6, 0.020) - U(1e-6, 1e-6, 0.080))
p("L4 e4 dU elettrone", e * 1.2e4 * 0.030)
p("L4 e5 U tre cariche", U(1e-6, 1e-6, 0.10) * 2 + U(1e-6, 1e-6, 0.20))
l = 0.20
p("L4 e6 diagonale", l * sqrt(2)); p("L4 e6 4/l + 2/diag", 4 / l + 2 / (l * sqrt(2)))
p("L4 e6 U quadrato", 4 * U(2e-9, 2e-9, l) + 2 * U(2e-9, 2e-9, l * sqrt(2)))
K = e * 2.5e3 * 0.040
p("L4 e7 K", K); p("L4 e7 v", sqrt(2 * K / me))
K = 0.5 * mp * (2.0e5) ** 2
p("L4 e8 K", K); p("L4 e8 r minima", k0 * 5.0e-9 * e / K)
p("L4 e9 r minima alfa-oro", k0 * (2 * e) * (79 * e) / 8.0e-13)
p("L4 e9 raggio atomo / r minima", 1e-10 / (k0 * (2 * e) * (79 * e) / 8.0e-13))
Uc = U(e, e, 1.0e-12)
p("L4 e10 U", Uc); p("L4 e10 v ciascuno", sqrt(Uc / mp))

print("== lezione 5 ==")
def V(Q, r):
    return k0 * Q / r
p("L5 esempio pila energia", 9.0 * 2.0)
K = e * 200
p("L5 esempio 200 V K", K); p("L5 esempio 200 V v", sqrt(2 * K / me))
p("L5 esempio V 8 nC 20 cm", V(8.0e-9, 0.20))
p("L5 esempio dipolo E punto medio", 2 * campo(8.0e-9, 0.20))
p("L5 esempio E piastre", 12 / 0.015)
p("L5 e1 W esterno", 3.0e-6 * (150 - 20))
p("L5 e2 5 keV J", 5.0e3 * e); p("L5 e2 3.2e-19 J in eV", 3.2e-19 / e)
p("L5 e3 V", V(-6.0e-9, 0.30))
x1 = 0.50 * 4 / 5; x2 = 0.50 * 4 / 3
assert isclose(V(4e-9, x1) + V(-1e-9, 0.50 - x1), 0, abs_tol=1e-9)
assert isclose(V(4e-9, x2) + V(-1e-9, x2 - 0.50), 0, abs_tol=1e-9)
p("L5 e4 x dentro", x1); p("L5 e4 x fuori", x2)
d = 0.10 / sqrt(2)
p("L5 e5 distanza centro-vertice", d)
p("L5 e5 V centro", V(2e-9, d) * 3 + V(-2e-9, d))
p("L5 e6 E", 6.0 / 2.0e-3); p("L5 e6 F elettrone", e * 6.0 / 2.0e-3)
p("L5 e7 K", e * 1.0e3); p("L5 e7 v", sqrt(2 * e * 1.0e3 / me)); p("L5 e7 v/c", sqrt(2 * e * 1.0e3 / me) / 3.00e8)
K = e * 500
p("L5 e10 K", K); p("L5 e10 v", sqrt(2 * K / mp))
p("L5 e11 E per lato lungo (V)", 200 * 0.30)
Q = 900 * 0.10 / k0
p("L5 e12 Q", Q); p("L5 e12 E superficie", 900 / 0.10)

print("== lezione 6 ==")
def sigma(Q, R):
    return Q / (4 * pi * R**2)
Q, R = 30e-9, 0.15
s = sigma(Q, R)
p("L6 esempio sigma", s); p("L6 esempio E=sigma/eps0", s / eps0); p("L6 esempio kQ/R^2", campo(Q, R)); p("L6 esempio V", V(Q, R))
R1, R2, Qt = 0.10, 0.020, 12e-9
Q1, Q2 = sfere_collegate(Qt, R1, R2)
assert isclose(V(Q1, R1), V(Q2, R2))
p("L6 esempio Q1", Q1); p("L6 esempio Q2", Q2); p("L6 esempio V", V(Q1, R1))
p("L6 esempio sigma1", sigma(Q1, R1)); p("L6 esempio sigma2", sigma(Q2, R2)); p("L6 esempio rapporto", sigma(Q2, R2) / sigma(Q1, R1))
Q, R = -12e-9, 0.20
p("L6 e1 sigma", sigma(Q, R)); p("L6 e1 E", campo(Q, R)); p("L6 e1 V", V(Q, R))
p("L6 e3 sigma", eps0 * 2.0e4)
Q = EMAX_ARIA * 0.050**2 / k0
p("L6 e4 Q max", Q); p("L6 e4 V", EMAX_ARIA * 0.050)
R1, R2, Qt = 0.30, 0.10, 8.0e-9
Q1, Q2 = sfere_collegate(Qt, R1, R2)
p("L6 e5 Q1", Q1); p("L6 e5 Q2", Q2); p("L6 e5 V", V(Q1, R1)); p("L6 e5 E1", campo(Q1, R1)); p("L6 e5 E2", campo(Q2, R2))
p("L6 e6 E 20 cm", campo(5.0e-9, 0.20))
Q = 2.0e5 * 0.15 / k0
p("L6 e7 Q", Q); p("L6 e7 E superficie", 2.0e5 / 0.15)
p("L6 e9 E 12 cm", 300 * 0.06 / 0.12**2); p("L6 e9 V 12 cm", 300 * 0.06 / 0.12)

print("== verifica ==")
p("ver B1 F", coulomb(3.0e-6, 3.0e-6, 0.25))
p("ver B2 elettroni", 8.0e-9 / e); p("ver B2 F", coulomb(8.0e-9, 8.0e-9, 0.040))
F1 = coulomb(5e-9, 2e-9, 0.30); F2 = coulomb(5e-9, 2e-9, 0.10)
p("ver B3 F1", F1); p("ver B3 F2", F2); p("ver B3 F", F1 + F2)
x = 0.50 * 3 / 5
assert isclose(9e-9 / x**2, 4e-9 / (0.50 - x) ** 2)
p("ver B4 x", x)
p("ver B5 E", campo(12e-9, 0.40))
p("ver B6 F", e * 3.0e4); p("ver B6 a", e * 3.0e4 / mp)
p("ver B7 E singolo", campo(6e-9, 0.15)); p("ver B7 E", 2 * campo(6e-9, 0.15))
p("ver B8 flusso", (7.0e-9 - 2.0e-9) / eps0)
p("ver B9 E 16 cm", campo(16e-9, 0.16))
p("ver B10 U", U(5e-6, -2e-6, 0.50))
K = e * 1.5e4 * 0.020
p("ver B11 K", K); p("ver B11 v", sqrt(2 * K / me))
p("ver B12 V", V(-5.0e-9, 0.25))
p("ver B13 K", e * 1500)
p("ver B13 v", sqrt(2 * e * 1500 / me))
p("ver B14 E", 24 / 4.0e-3)
Vp = V(3e-9, 0.10) + V(-1e-9, 0.10)
p("ver B15 V", Vp); p("ver B15 W", 2e-9 * Vp)
Q, R = 5.0e-9, 0.10
p("ver B16 sigma", sigma(Q, R)); p("ver B16 E", campo(Q, R)); p("ver B16 V", V(Q, R))
R1, R2, Qt = 0.12, 0.04, 16e-9
Q1, Q2 = sfere_collegate(Qt, R1, R2)
p("ver B17 Q1", Q1); p("ver B17 Q2", Q2); p("ver B17 V", V(Q1, R1)); p("ver B17 E1", campo(Q1, R1)); p("ver B17 E2", campo(Q2, R2))
p("ver B18 Q max", EMAX_ARIA * 0.020**2 / k0); p("ver B18 V", EMAX_ARIA * 0.020)
