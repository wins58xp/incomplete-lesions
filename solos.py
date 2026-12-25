"""Parte 28 B de INVESTIGACION.md, prueba 1: el actor sano, medido solo.

    python3 solos.py solos.csv > informe_solos.txt
"""
import csv
import sys

import numpy as np
from scipy.stats import binomtest

D = {(int(r["semilla"]), int(r["falla"]), int(r["salud"]), int(r["ensayos"])): float(r["ganancia_solo"]) for r in csv.DictReader(open(sys.argv[1]))}
S = sorted({k[0] for k in D})
v = lambda a, q, t: np.array([D[s, a, q, t] for s in S])
TT = (50, 100, 150, 200, 400, 600, 800)
g = {a: np.array([v(a, 0, t).mean() for t in TT]) for a in (1, 2)}
print(f"{len(S)} individuos; ganancia del actor sano, a solas y sin aprender")
for a in (1, 2):
    print(f"   se quita el actor {a}; criado solo, g(T): " + ", ".join(f"{t}: {x:.3f}" for t, x in zip(TT, g[a])))
P, E = [], []
for t in (200, 800):
    for a in (1, 2):
        base = v(a, 0, t)
        for q in (1, 2, 3, 4):
            d = v(a, q, t) - base
            n, p = int((d < 0).sum()), int((d > 0).sum())
            regla = np.interp(t * (1 - q / 4), (0,) + TT, np.r_[0, g[a]]) if q < 4 else np.nan
            print(f"   T={t}, compañero {a} sano {q}/4: solo {v(a, q, t).mean():.3f} (criado solo {base.mean():.3f}); regla {regla:.3f}; mediana de la diferencia {np.median(d):+.3f}; peor {n}, mejor {p}; se hunden (< -0,3) {(d < -.3).sum()}")
            if q < 4:
                P.append((binomtest(n, n + p).pvalue, d.mean() < 0 and n > p))
                E.append(v(a, q, t).mean() - regla)
ps = np.array([x[0] for x in P])
o = np.argsort(ps)
h = np.empty(len(ps))
h[o] = np.minimum(1, np.maximum.accumulate(ps[o] * (len(ps) - np.arange(len(ps)))))
print("== Predicciones")
print("O1:", int(sum(b and x < .05 for (_, b), x in zip(P, h))), "de", len(P), "; p con Holm:", " ".join(f"{x:.1g}" for x in h))
m = [[v(a, q, 800).mean() for q in range(5)] for a in (1, 2)]
print("O2:", all(np.all(np.diff(x) < 0) for x in m), [[round(float(y), 3) for y in x] for x in m])
print(f"O3: error cuadrático medio {np.sqrt(np.mean(np.square(E))):.3f} (0,10 o menos: {np.sqrt(np.mean(np.square(E))) <= .1}); media {np.mean(E):+.3f}")
