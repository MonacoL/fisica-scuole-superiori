"""Calcola tutti i risultati dell'unità sulle onde (fonte unica dei numeri).

Le etichette seguono le pagine: "L2 e8" è l'esercizio 8 della lezione 2,
"ver B5" il problema B5 della verifica.
Uso: python3 tools/numeri_onde.py
"""
from math import pi, sqrt, sin, isclose

c = 3.00e8    # velocità della luce (m/s)
vs = 340      # velocità del suono nell'aria a temperatura ambiente (m/s)


def p(k, v):
    print(f"{k:34s} {v:.4g}")


def ritardo_PS(dt, vP, vS):
    """Distanza dall'ipocentro dal ritardo tra onde S e P."""
    k = 1 / vS - 1 / vP
    d = dt / k
    assert isclose(d / vS - d / vP, dt)
    return k, d


print("== lezione 1 ==")
p("L1 esempio impulso v", 8.0 / 0.50)
k, d = ritardo_PS(20, 6.0e3, 3.5e3)
p("L1 esempio sismica 1/vS-1/vP", k); p("L1 esempio d", d); p("L1 esempio tP", d / 6.0e3); p("L1 esempio tS", d / 3.5e3)
p("L1 e2 v", 6.0 / 0.40); p("L1 e2 t 15 m", 15 / (6.0 / 0.40))
p("L1 e3 v", 750 / 60); p("L1 e3 km/h", 750 / 60 * 3.6)
p("L1 e5 v", 1.2 / 0.60)
p("L1 e6 profondita", 1500 * 0.80 / 2)
p("L1 e7 t aria", 1.0e3 / vs); p("L1 e7 t acciaio", 1.0e3 / 5.0e3); p("L1 e7 differenza", 1.0e3 / vs - 1.0e3 / 5.0e3)
p("L1 e7 rapporto velocita", 5.0e3 / vs)
k, d = ritardo_PS(45, 6.0e3, 3.5e3); p("L1 e8 d km", d / 1e3)

print("== lezione 2 ==")
p("L2 esempio T (f=50)", 1 / 50)
p("L2 esempio mare v", 24 / 4.0)
p("L2 quesito v", 2.0 * 3.0); p("L2 quesito lam", 2.0 * 3.0 / 6.0)
mu = 12e-3 / 1.5
p("L2 esempio corda mu", mu); p("L2 esempio corda v", sqrt(80 / mu))
for F in (20, 80, 180):
    p(f"L2 figura v(F={F})", sqrt(F / mu))
p("L2 e1 T", 1 / 5.0); p("L2 e1 v", 0.80 * 5.0)
p("L2 e2 f", 1 / 0.25); p("L2 e2 v", 1.2 / 0.25)
p("L2 e3 T ms", 1e3 / 440); p("L2 e3 lam", vs / 440)
p("L2 e4 lam FM", c / 100e6); p("L2 e4 lam AM", c / 1.0e6)
p("L2 e5 f", 1 / 4.0); p("L2 e5 v", 12 / 4.0)
f = 30 / 60; p("L2 e6 f", f); p("L2 e6 T", 1 / f); p("L2 e6 v", 6.0 * f)
p("L2 e7 lam cm", 60 / 3)
p("L2 e8 F", 1.2e-3 * 250**2)
p("L2 e9 fattore F", (300 / 150) ** 2); p("L2 e9 v con F x9", 150 * sqrt(9))
v = 2.0 / 0.016; mu = 50 / v**2
p("L2 e10 v", v); p("L2 e10 v^2", v**2); p("L2 e10 mu", mu); p("L2 e10 massa g", mu * 2.0 * 1e3)
p("L2 e11 4A cm", 4 * 5.0); p("L2 e11 strada cm", 4 * 5.0 * 2.0 * 1.0); p("L2 e11 onda m", 1.5 * 2.0 * 1.0)
p("L2 e12 lam mm", vs / 50e3 * 1e3)
v = sqrt(45 / 5.0e-3); p("L2 e13 F/mu", 45 / 5.0e-3); p("L2 e13 v", v); p("L2 e13 lam", v / 60)
p("L2 e14 v1", sqrt(72 / 2.0e-3)); p("L2 e14 mu2", 4 * 2.0e-3); p("L2 e14 v2", sqrt(72 / 8.0e-3))

print("== lezione 3 ==")
A, f, lam = 0.020, 5.0, 0.60
ph = 2 * pi * f * 0.10 - 2 * pi * 0.15 / lam
p("L3 esempio T", 1 / f); p("L3 esempio v", lam * f); p("L3 esempio fase/pi", ph / pi); p("L3 esempio y", A * sin(ph))
p("L3 esempio tuono d", vs * 6.0)
p("L3 e1 f", 8.0 / 2); p("L3 e1 T", 2 / 8.0); p("L3 e1 lam", 2 / 4.0); p("L3 e1 v", 2 / 4.0 * 8.0 / 2)
p("L3 e2 lam", 1.2 / 2.0); p("L3 e2 coeff t /pi", 2 * 2.0)
ph = 8.0 * pi * 0.0625 - 4.0 * pi * 0.25
p("L3 e3 fase/pi", ph / pi); p("L3 e3 y", 0.020 * sin(ph))
p("L3 e4 ritardo", 4.5 / 3.0); p("L3 e4 periodi", 4.5 / 3.0 / 0.20); p("L3 e4 lam", 3.0 * 0.20); p("L3 e4 x/lam", 4.5 / (3.0 * 0.20))
for dx in (0.20, 0.40, 1.60):
    p(f"L3 e5 dphi/pi dx={dx}", 2 * dx / 0.80)
p("L3 e6 f", 6 / 2); p("L3 e6 lam", 2 / 2); p("L3 e6 v", 3 * 1)
p("L3 e7 v", 0.10 * 4); p("L3 e7 raggio", 0.10 * 4 * 2.5)
p("L3 e8 d", vs * 2.4)
p("L3 e10 lam", vs / 170); p("L3 e10 mezzo lam", vs / 170 / 2)
p("L3 e11 d", vs * 1.2 / 2)
A, f, lam = 0.040, 0.50, 6.0
p("L3 e12 T", 1 / f); p("L3 e12 v", lam * f); p("L3 e12 fase x /pi", 2 * 1.5 / lam)
for t in (0, 0.5, 1.0, 1.5, 2.0):
    p(f"L3 e12 y(t={t}) cm", 100 * A * sin(2 * pi * f * t - 2 * pi * 1.5 / lam))

print("== verifica ==")
p("ver A4 radice 2", sqrt(2))
f = 10 / 6.0; p("ver B1 f", f); p("ver B1 T", 1 / f); p("ver B1 v", 0.54 * f)
p("ver B2 lam 256", vs / 256); p("ver B2 lam 2048", vs / 2048)
p("ver B3 lam 96 MHz", c / 96e6)
p("ver B4 oscillazioni", 1.5 * 10); p("ver B4 strada m", 4 * 0.040 * 1.5 * 10); p("ver B4 onda m", 2.0 * 1.5 * 10)
mu = 4.8e-3 / 0.60; v = sqrt(120 / mu)
p("ver B5 mu", mu); p("ver B5 F/mu", 120 / mu); p("ver B5 v", v); p("ver B5 t ms", 0.60 / v * 1e3); p("ver B5 F", mu * 150**2)
mu = 3.0e-3; v = sqrt(200 / mu)
p("ver B6 F/mu", 200 / mu); p("ver B6 v", v); p("ver B6 lam", v / 330); p("ver B6 v F x4", sqrt(800 / mu))
v = 1.5 / 0.060; p("ver B7 v", v); p("ver B7 F", 6.0e-3 * v**2)
ph = 20 * pi * 0.050 - 5.0 * pi * 0.10
p("ver B8 f", 20 / 2); p("ver B8 lam", 2 / 5.0); p("ver B8 v", 2 / 5.0 * 10); p("ver B8 fase/pi", ph / pi); p("ver B8 y", 0.015 * sin(ph))
T = 24 / 6.0; p("ver B9 T", T); p("ver B9 f", 1 / T); p("ver B9 coeff t /pi", 2 / T)
p("ver B10 dphi/pi", 2 * 0.30 / 1.2); p("ver B10 dx opposizione", 1.2 / 2)
p("ver B11 d", vs * 4.5); p("ver B11 regola 3 s km", 4.5 / 3)
p("ver B12 d", vs * 0.40 / 2)
k, d = ritardo_PS(30, 7.0e3, 4.0e3)
p("ver B13 1/vS-1/vP", k); p("ver B13 d", d); p("ver B13 tP", d / 7.0e3); p("ver B13 tS", d / 4.0e3)

print("== realismo delle onde sull'acqua (acqua profonda: lambda = g T^2 / 2 pi) ==")
g = 9.81
for nome, T, lam in (("L2 esempio al largo", 4.0, 24), ("L2 e6 lago", 2.0, 6.0), ("ver B1 piscina", 0.60, 0.54), ("ver B9 al largo", 4.0, 24), ("L3 e7 stagno", 0.25, 0.10)):
    p(f"{nome}: lambda / lambda profonda", lam / (g * T**2 / (2 * pi)))
