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

# ===================== seconda parte: lezioni 4-7 =====================
from math import log10, asin, degrees

I0 = 1.0e-12  # soglia di udibilità (W/m^2)


def beta(I):
    return 10 * log10(I / I0)


def intens(b):
    return I0 * 10 ** (b / 10)


def sfera(P, r):
    return P / (4 * pi * r**2)


def doppler(f, v_oss=0.0, v_sorg=0.0):
    """Velocità con segno: positive quando osservatore e sorgente si avvicinano."""
    assert abs(v_sorg) < vs, "la sorgente deve essere più lenta del suono"
    return f * (vs + v_oss) / (vs - v_sorg)


def diffr(lam, D, k=1.0):
    s = k * lam / D
    return s, (degrees(asin(s)) if s < 1 else None)


print("== lezione 4 ==")
p("L4 esempio beta 3.2e-5", beta(3.2e-5)); p("L4 esempio I 85 dB", intens(85))
I = sfera(0.50, 4.0); p("L4 esempio sfera I", I); p("L4 esempio sfera beta", beta(I))
p("L4 esempio sfera 8 m I", sfera(0.50, 8.0)); p("L4 esempio sfera 8 m beta", beta(sfera(0.50, 8.0)))
p("L4 regola x2 dB", 10 * log10(2)); p("L4 regola r doppia dB", 10 * log10(4))
p("L4 e1 P", 4.0e-6 * 1.5)
p("L4 e2 beta 1e-7", beta(1e-7)); p("L4 e2 beta 1e-3", beta(1e-3))
p("L4 e3 I 75 dB", intens(75))
p("L4 e4 rapporto 80/40", intens(80) / intens(40))
for r in (5.0, 10.0):
    p(f"L4 e5 I r={r}", sfera(1.2, r)); p(f"L4 e5 beta r={r}", beta(sfera(1.2, r)))
p("L4 e6 due motorini", beta(2 * intens(70)))
P = 2.0e-4 * 4 * pi * 3.0**2; p("L4 e7 P", P); p("L4 e7 r 60 dB", sqrt(P / (4 * pi * intens(60))))
p("L4 e8 fattore 20 dB", 10 ** (20 / 10))
p("L4 e9 25 voci", beta(25 * intens(60)))
p("L4 e10 r 70 dB", 10 * sqrt(intens(100) / intens(70)))
I = sfera(0.10, 2.0); p("L4 e11 I", I); p("L4 e11 beta", beta(I))
P = intens(90) * 6.0e-5; p("L4 e12 P", P); p("L4 e12 E 1 h", P * 3600)

print("== lezione 5 ==")
p("L5 esempio motorino avvicina", doppler(600, v_sorg=15)); p("L5 esempio motorino allontana", doppler(600, v_sorg=-15))
p("L5 esempio lam davanti", (vs - 15) / 600); p("L5 esempio lam ferma", vs / 600)
p("L5 esempio bici rapporto", (vs + 8.0) / vs); p("L5 esempio bici", doppler(800, v_oss=8.0))
f1 = doppler(40e3, v_sorg=6.0); p("L5 esempio pipistrello parete", f1); p("L5 esempio pipistrello eco", doppler(f1, v_oss=6.0))
for V in (50, 100, 200, 300):
    p(f"L5 figura sorg V={V}", doppler(500, v_sorg=V)); p(f"L5 figura oss V={V}", doppler(500, v_oss=V))
p("L5 e1 avvicina", doppler(700, v_sorg=25)); p("L5 e1 allontana", doppler(700, v_sorg=-25))
p("L5 e2 avvicina", doppler(1000, v_oss=5.0)); p("L5 e2 allontana", doppler(1000, v_oss=-5.0))
u = vs * (520 - 460) / (520 + 460); f = 520 * (vs - u) / vs
p("L5 e3 u", u); p("L5 e3 v-u", vs - u); p("L5 e3 f", f); assert isclose(doppler(f, v_sorg=-u), 460)
p("L5 e4 sorg", doppler(500, v_sorg=30)); p("L5 e4 oss", doppler(500, v_oss=30))
p("L5 e5 entrambi", doppler(400, v_oss=6.0, v_sorg=20))
p("L5 e6 inseguimento", doppler(900, v_oss=-25, v_sorg=30))
p("L5 e7 lam davanti", (vs - 15) / 600); p("L5 e7 lam dietro", (vs + 15) / 600); p("L5 e7 lam ferma", vs / 600)
p("L5 e8 u pipistrello", vs * (51.5 - 50.0) / (51.5 + 50.0))
p("L5 e9 moto", doppler(300, v_sorg=40))
p("L5 e10 u sorg +10%", vs * (1 - 1 / 1.1)); p("L5 e10 u oss +10%", vs * 0.1)
p("L5 e11 pullman", doppler(440, v_oss=-20, v_sorg=20))

print("== lezione 6 ==")
p("L6 esempio dA", sqrt(1.2**2 + 1.6**2)); p("L6 esempio dd", sqrt(1.2**2 + 1.6**2) - 1.6)
p("L6 esempio lam 425", vs / 425); p("L6 esempio lam 850", vs / 850)
p("L6 esempio porta 200 Hz sin", diffr(vs / 200, 0.90)[0]); p("L6 esempio porta 2000 Hz sin", diffr(vs / 2000, 0.90)[0]); p("L6 esempio porta 2000 Hz theta", diffr(vs / 2000, 0.90)[1])
p("L6 esempio woofer 1000 sin", diffr(vs / 1000, 0.20, 1.22)[0]); p("L6 esempio woofer 5000 sin", diffr(vs / 5000, 0.20, 1.22)[0]); p("L6 esempio woofer 5000 theta", diffr(vs / 5000, 0.20, 1.22)[1])
p("L6 soglia foro lam/D", 1 / 1.22)
p("L6 esempio chitarra, prima", 440 + 3)
p("L6 figura battimenti", 44 - 40)
p("L6 e2 lam", vs / 340)
dB = sqrt(2.4**2 + 1.8**2); p("L6 e3 dB", dB); p("L6 e3 dd", dB - 2.4)
p("L6 e3 f distr min", vs / (2 * (dB - 2.4))); p("L6 e3 f costr min", vs / (dB - 2.4))
lam = vs / 1275; p("L6 e4 lam", lam); p("L6 e4 dd/lam", 0.40 / lam)
p("L6 e5 x", 1.0 / 4)
p("L6 e6 lam", vs / 1000); p("L6 e6 theta", diffr(vs / 1000, 0.85)[1])
for f in (4000, 8000):
    p(f"L6 e8 lam f={f}", vs / f); s, th = diffr(vs / f, 0.12, 1.22); p(f"L6 e8 sin f={f}", s); p(f"L6 e8 theta f={f}", th)
p("L6 e10 ora", 440 + 2); p("L6 e9 fb", 440 - 437); p("L6 e9 Tb", 1 / 3)
p("L6 e11 al minuto", (516 - 512) * 60)
for k in range(0, 4):
    p(f"L6 e12 costr k={k}", k * vs / 0.85); p(f"L6 e12 distr k={k}", (k + 0.5) * vs / 0.85)

print("== lezione 7 ==")
v = sqrt(70 / 1.0e-3); p("L7 esempio corda v", v); p("L7 esempio corda f1", v / (2 * 0.65))
p("L7 esempio accordare F x", 1.1**2); p("L7 esempio F accordata", 70 * 1.1**2)
p("L7 esempio organo aperta f1", vs / (2 * 1.70)); p("L7 esempio organo chiusa f1", vs / (4 * 1.70))
chiuse = [(2 * n - 1) * vs / (4 * 1.70) for n in (1, 2, 3)]; p("L7 esempio chiusa f2", chiuse[1]); p("L7 esempio chiusa f3", chiuse[2])
assert all(isclose(fn / chiuse[0], m) for fn, m in zip(chiuse, (1, 3, 5))), "tubo chiuso: solo armoniche dispari"
for n in (1, 2, 3):
    p(f"L7 e1 f{n}", n * 240 / (2 * 0.80))
p("L7 e2 lam", 2 * 0.25); p("L7 e2 v", 2 * 0.25 * 600)
v = 330 * 2 * 0.65; p("L7 e3 v", v); p("L7 e3 F", 1.2e-3 * v**2)
p("L7 e4 F x4", 220 * sqrt(4)); p("L7 e4 L/2", 220 * 2)
p("L7 e6 f1", vs / (2 * 0.50)); p("L7 e6 f2", 2 * vs / (2 * 0.50))
for n in (1, 2, 3):
    p(f"L7 e7 f n={n}", (2 * n - 1) * vs / (4 * 0.85))
p("L7 e8 L", vs / (2 * 440))
p("L7 e9 f 20 cm", vs / (4 * 0.20)); p("L7 e9 f 15 cm", vs / (4 * 0.15))
f1 = (850 - 510) / 2; p("L7 e10 f1", f1); p("L7 e10 510/f1", 510 / f1); p("L7 e10 850/f1", 850 / f1); p("L7 e10 L", vs / (4 * f1))
p("L7 e11 aperto", vs / (2 * 0.34)); p("L7 e11 chiuso", vs / (4 * 0.34))
p("L7 e12 F nuova", 50 * (440 / 438) ** 2); p("L7 e12 dF", 50 * (440 / 438) ** 2 - 50)
print("== verifica, seconda parte ==")
I = sfera(2.0, 6.0); p("ver B14 I", I); p("ver B14 beta", beta(I)); p("ver B14 r 80 dB", sqrt(2.0 / (4 * pi * intens(80))))
p("ver B15 tre macchine", beta(3 * intens(85))); p("ver B15 quante per 95", intens(95) / intens(85))
p("ver B16 avvicina", doppler(450, v_sorg=30)); p("ver B16 allontana", doppler(450, v_sorg=-30))
p("ver B16 salto", doppler(450, v_sorg=30) - doppler(450, v_sorg=-30))
p("ver B17", doppler(500, v_oss=20, v_sorg=25))
d2 = sqrt(3.0**2 + 4.0**2); p("ver B18 d2", d2); p("ver B18 dd", d2 - 4.0); p("ver B18 lam 170", vs / 170); p("ver B18 lam 340", vs / 340)
s, th = diffr(vs / 500, 1.2); p("ver B19 lam", vs / 500); p("ver B19 sin", s); p("ver B19 theta", th)
s, th = diffr(vs / 200, 1.2); p("ver B19 sin 200 Hz", s)
p("ver B20 fb", 266 - 262); p("ver B20 Tb", 1 / 4)
mu = 4.5e-3 / 0.90; v = sqrt(180 / mu); p("ver B21 mu", mu); p("ver B21 v", v); p("ver B21 f1", v / (2 * 0.90)); p("ver B21 f3", 3 * v / (2 * 0.90))
p("ver B21 lam suono f1", vs / (v / (2 * 0.90)))
p("ver B22 L", vs / (4 * 170)); p("ver B22 aperto", vs / (2 * vs / (4 * 170))); p("ver B22 chiuso 2a", 3 * 170)
