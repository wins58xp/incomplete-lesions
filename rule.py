"""Parte 28 B de INVESTIGACION.md, prueba 2: la regla g(T(1 - q)) contra redundantes.csv.

    python3 rule.py redundantes.csv > informe_regla.txt
"""
import sys

import numpy as np

D = np.loadtxt(sys.argv[1], delimiter=",", skiprows=1)
Q, TT, C = np.unique(D[:, 1]), np.unique(D[:, 2]), np.unique(D[:, 0])
X = {(c, q, t): D[(D[:, 0] == c) & (D[:, 1] == q) & (D[:, 2] == t)] for c in C for q in Q for t in TT}
dmax, worst = {}, {}
for c in C:
    print("== crédito " + ("compartido (control)" if c else "a la propia acción"))
    print("   daño: premio juntos menos el de B criado solo (q = 0); entre paréntesis, el de B a solas")
    print("   ensayos " + "".join(f"     q={q:<9g}" for q in Q))
    for t in TT:
        base = X[c, 0.0, t][:, 4]
        row, any_of = [], []
        for q in Q:
            x = X[c, q, t]
            d = x[:, 4].mean() - base.mean()
            ee = (x[:, 4].var(ddof=1) / len(x) + base.var(ddof=1) / len(base)) ** .5
            row.append((d, x[:, 5].mean()))
            any_of.append(d + 3 * ee < 0 and 0 < q < 1)
        dmax[c, t] = min(a[0] for a in row)
        worst[c, t] = (Q[int(np.argmin([a[0] for a in row]))], any(any_of))
        print(f"   {t:7.0f} " + "".join(f" {a:+.3f} ({b:.3f})" for a, b in row) + f"   peor en q={worst[c, t][0]:g}")
g = np.array([X[0.0, 0.0, t][:, 5].mean() for t in TT])
curve = lambda n: np.interp(np.log(np.maximum(n, 1e-9)), np.r_[-5, np.log(TT)], np.r_[1 / 4, g])
E = [(q, t, X[0.0, q, t][:, 5].mean(), float(curve(t * (1 - q)))) for q in Q if 0 < q < 1 for t in TT if t * (1 - q) >= TT[0]]
err = np.array([a[2] - a[3] for a in E])
print(f"== La regla: {len(E)} casos; error cuadrático medio {np.sqrt((err ** 2).mean()):.3f}, media {err.mean():+.3f}, mayor {abs(err).max():.3f}")
for a in E:
    if a[1] in (400, 3200, 12800):
        print(f"   T={a[1]:.0f} q={a[0]:g}: B solo {a[2]:.3f}, regla {a[3]:.3f}")
print("== Predicciones")
print("R1:", all(worst[0.0, t][1] for t in TT), {int(t): worst[0.0, t][1] for t in TT})
p = [worst[0.0, t][0] for t in TT]
print("R2:", bool(all(np.diff(p) >= 0) and p[-1] >= .9), [float(a) for a in p])
print("R3:", bool(np.sqrt((err ** 2).mean()) <= .10))
a, b = min(dmax[0.0, t] for t in TT), min(dmax[1.0, t] for t in TT)
print(f"R4: daño máximo {a:.3f} y {b:.3f} con crédito compartido (menos de la cuarta parte: {b > a / 4})")
