"""Parte 28 de INVESTIGACION.md: actores que fallan a ratos contra actores muertos.

    ./circuit actores 100 200 > actores_200.csv      (y lo mismo con 800 ensayos de aprendizaje: actores_800.csv)
    python3 actors.py actores_200.csv actores_800.csv > informe_actores.txt
"""
import csv
import sys

import numpy as np
from scipy.stats import binomtest


def read_in(f):
    return {(int(r["semilla"]), int(r["actor"]), int(r["salud"])): (float(r["ganancia"]), float(r["premios"])) for r in csv.DictReader(open(f))}


res = {}
for f in sys.argv[1:]:
    D = read_in(f)
    S = sorted({k[0] for k in D})
    intact_ = np.array([D[s, 1, 4][0] for s in S])
    print(f"== {f}: {len(S)} individuos; ganancia del sano {intact_.mean():.3f}")
    F = []
    for a in (1, 2):
        m = np.array([D[s, a, 0] for s in S])
        print(f"   actor {a} muerto: ganancia {m[:, 0].mean():.3f}, premios {m[:, 1].mean():.3f}")
        for q in (1, 2, 3):
            i = np.array([D[s, a, q] for s in S])
            d = i[:, 0] - m[:, 0]
            n, p = (d < 0).sum(), (d > 0).sum()
            F.append([a, q, d.mean(), d.std(ddof=1) / len(d) ** .5, np.median(d), n, p, binomtest(int(n), int(n + p)).pvalue, (i[:, 1] - m[:, 1]).mean(), (d < -.3).sum(), (d > .3).sum()])
    ps = np.array([x[7] for x in F])
    o = np.argsort(ps)
    h = np.empty(6)
    h[o] = np.minimum(1, np.maximum.accumulate(ps[o] * (6 - np.arange(6))))
    for x, y in zip(F, h):
        print(f"   actor {x[0]} sano {x[1]}/4: diferencia {x[2]:+.3f} (error {x[3]:.3f}), mediana {x[4]:+.3f}; peor {x[5]}, mejor {x[6]}; Holm p = {y:.2g}; premios {x[8]:+.3f}; se hunden (< -0,3) {x[9]}, se salvan (> 0,3) {x[10]}")
    res[f] = (F, h)
f = list(res)
F, h = res[f[0]]
print("== Predicciones")
print("N1:", sum(x[2] < 0 and x[5] > x[6] and y < .05 for x, y in zip(F, h)), "de 6")
print("N2:", sum(-.08 <= x[2] <= -.02 for x in F), "de 6")
if len(f) > 1:
    a, b = np.mean([x[2] for x in F]), np.mean([x[2] for x in res[f[1]][0]])
    print(f"N3: media {a:+.4f} con 200 ensayos, {b:+.4f} con 800 (menos de la mitad: {abs(b) < abs(a) / 2 if a < 0 else 'no se aplica'})")
