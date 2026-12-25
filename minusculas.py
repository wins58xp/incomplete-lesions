"""Parte 30 de INVESTIGACION.md: el análisis de contribución funcional (Aharonov, 2003; Keinan, 2003) y Shapley.

    python3 minusculas.py prueba                                  # recupera contribuciones conocidas en datos inventados
    python3 minusculas.py precisiones.csv > informe.txt           # lo que da `minusculas correr 100 200`, con encabezado
"""
import csv
import sys
from math import comb, factorial
from multiprocessing import Pool

import numpy as np
from numba import njit
from scipy.optimize import minimize

K = 6
NOMBRES = ("par_1", "par_2", "fuerte", "debil", "general", "ruido")
M = np.array([[q >> k & 1 for k in range(K)] for q in range(1 << K)], float)


@njit(cache=False)
def evaluar(s, p, t):
    """La función creciente, en los puntos t: regresión isotónica de p sobre s, suavizada con una cúbica monótona
    (Fritsch y Butland) por el centro de cada bloque; fuera del rango, constante."""
    n = len(s)
    o = np.argsort(s, kind="mergesort")
    y, x, w = np.empty(n), np.empty(n), np.empty(n)
    m = 0
    for i in o:
        y[m], x[m], w[m] = p[i], s[i], 1.0
        m += 1
        # se juntan los bloques que no crecen, y los que quedarían en el mismo punto
        while m > 1 and (y[m - 2] >= y[m - 1] - 1e-12 or x[m - 1] - x[m - 2] < 1e-12):
            q = w[m - 2] + w[m - 1]
            y[m - 2] = (y[m - 2] * w[m - 2] + y[m - 1] * w[m - 1]) / q
            x[m - 2] = (x[m - 2] * w[m - 2] + x[m - 1] * w[m - 1]) / q
            w[m - 2] = q
            m -= 1
    r = np.empty(len(t))
    if m == 1:
        r[:] = y[0]
        return r
    h, d, g = np.diff(x[:m]), np.empty(m - 1), np.empty(m)
    for i in range(m - 1):
        d[i] = (y[i + 1] - y[i]) / h[i]
    g[0], g[m - 1] = d[0], d[m - 2]
    for i in range(1, m - 1):
        a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
        g[i] = (a + b) / (a / d[i - 1] + b / d[i])
    for j in range(len(t)):
        if t[j] <= x[0]:
            r[j] = y[0]
        elif t[j] >= x[m - 1]:
            r[j] = y[m - 1]
        else:
            i = np.searchsorted(x[:m], t[j], side="right") - 1
            u = (t[j] - x[i]) / h[i]
            r[j] = (1 + 2 * u) * (1 - u) ** 2 * y[i] + u * (1 - u) ** 2 * h[i] * g[i] + u * u * (3 - 2 * u) * y[i + 1] + u * u * (u - 1) * h[i] * g[i + 1]
    return r


def fca(p, comienzos=10, vueltas=40):
    """Contribuciones (suma de |c| = 1) y error normalizado por la varianza. Alterna curva y contribuciones, y refina."""
    azar, mejor, var = np.random.default_rng(30), (np.inf, None), p.var()
    finales = []
    if var < 1e-18:
        return np.zeros(K), np.nan
    for _ in range(comienzos):
        c = azar.uniform(-1, 1, K)
        c /= abs(c).sum()
        local = (np.inf, c)
        for _ in range(vueltas):
            f = (lambda s0: lambda t: evaluar(s0, p, t))(M @ c)
            e = ((f(M @ c) - p) ** 2).mean() / var
            if e < local[0] * (1 - 1e-4):
                local = (e, c)
            elif e > 0:
                break
            d = minimize(lambda z: ((f(M @ z) - p) ** 2).mean() / var, c, method="BFGS", options={"maxiter": 15}).x
            c = d / max(abs(d).sum(), 1e-12)
        finales.append(local)
    # refinado: curva y contribuciones a la vez, desde los tres mejores comienzos
    def perfil(z):
        z = z / max(abs(z).sum(), 1e-12)
        return ((evaluar(M @ z, p, M @ z) - p) ** 2).mean() / var
    for e, c in sorted(finales, key=lambda t: t[0])[:3]:
        for _ in range(3):
            r = minimize(perfil, c, method="Nelder-Mead", options={"maxiter": 500, "initial_simplex": np.vstack([c, c + 0.1 * np.eye(K)]), "xatol": 1e-4, "fatol": 1e-9})
            c, e, antes = r.x / abs(r.x).sum(), r.fun, e
            if e > antes * 0.98:
                break
        if e < mejor[0]:
            mejor = (e, c)
    return mejor[1], mejor[0]


def shapley(p):
    f = np.zeros(K)
    for k in range(K):
        for q in range(1 << K):
            if not q >> k & 1:
                n = bin(q).count("1")
                f[k] += factorial(n) * factorial(K - 1 - n) / factorial(K) * (p[q | 1 << k] - p[q])
    return f


def uno(p):
    c, e = fca(p)
    f = shapley(p)
    return np.r_[c, e, f, np.ptp(p)]


def signo(a, b):
    """Prueba del signo bilateral con a casos a favor y b en contra."""
    n = a + b
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(a, b) + 1)) / 2 ** n) if n else 1.0


def prueba():
    azar = np.random.default_rng(1)
    peor = 0
    for g in (lambda t: t, lambda t: 1 / (1 + np.exp(-8 * (t - 0.4))), lambda t: np.sqrt(np.maximum(t + 0.3, 0))):
        for _ in range(4):
            c = azar.dirichlet(np.ones(K)) * np.r_[np.ones(K - 1), -1]
            h, e = fca(g(M @ c))
            peor = max(peor, abs(h - c).max())
            print("verdad", np.round(c, 3), "recuperada", np.round(h, 3), f"error {e:.1e}")
    print(f"mayor diferencia en una contribución: {peor:.3f}")


def main(ruta):
    P = {}
    for r in csv.DictReader(open(ruta)):
        P.setdefault((int(r["semilla"]), int(r["aprende"]), int(r["forma"]), int(r["octavos"])), np.zeros(1 << K))[int(r["mascara"])] = float(r["precision"])
    claves = sorted(P)
    with Pool() as pool:
        R = dict(zip(claves, pool.map(uno, [P[k] for k in claves], chunksize=8)))
    S = sorted({k[0] for k in claves})
    formas, niveles = ("se equivoca a ratos", "se calla a ratos", "queda debilitada"), {0: "1", 4: "1/2", 6: "1/4", 7: "1/8"}
    parte = {"fca": lambda r: r[2], "shapley": lambda r: r[7 + 2] / max(abs(r[7:13]).sum(), 1e-300)}
    ref = {m: np.array([parte[m](R[s, 0, 2, 0]) for s in S]) for m in parte}
    print(f"{len(S)} individuos; precisión sana {np.mean([P[s, 0, 0, 0][-1] for s in S]):.3f}")
    print(f"referencia (muerto, sin aprender): parte de fuerte con contribución funcional {ref['fca'].mean():.3f}, con Shapley {ref['shapley'].mean():.3f}")
    D, E = {}, {}
    for ap in (0, 1):
        print("== sigue aprendiendo" if ap else "== ya no aprende")
        for f in range(3):
            for o in niveles:
                X = np.array([R[s, ap, f, o] for s in S])
                rango, linea = X[:, 13], []
                for m in parte:
                    q = np.array([parte[m](x) for x in X])
                    D[ap, f, o, m] = (rango >= 0.005) & (q >= ref[m] / 2)
                    linea.append(f"{m}: fuerte {np.median(q):+.2f}, delata {D[ap, f, o, m].sum()}")
                E[ap, f, o] = X[:, 6]
                print(f"   {formas[f]:20} nivel {niveles[o]:4} error normalizado (mediana) {np.nanmedian(X[:, 6]):.4f}; variación (mediana) {np.median(rango):.4f}, "
                      f"bajo 0,005 en {(rango < 0.005).sum()}; Shapley de fuerte {X[:, 9].mean():+.4f}; " + "; ".join(linea))
    n = len(S)
    for m in parte:
        k1 = int((E[0, 0, 7] < E[0, 0, 0]).sum())
        a, b = D[0, 2, 7, m], D[1, 2, 7, m]
        casos = [("K1", k1, n - k1), ("K2", int(D[0, 0, 7, m].sum()), int(n - D[0, 0, 7, m].sum())), ("K3", int(n - b.sum()), int(b.sum())),
                 ("K4", int(D[1, 0, 7, m].sum()), int(n - D[1, 0, 7, m].sum())), ("K5", int((a & ~b).sum()), int((b & ~a).sum()))]
        ps = [signo(x, y) for _, x, y in casos]
        orden, acum = np.argsort(ps), 0
        aj = [0.0] * 5
        for i, j in enumerate(orden):
            acum = max(acum, min(1, ps[j] * (5 - i)))
            aj[j] = acum
        print(f"== Predicciones con {m}" + (" (la principal)" if m == "fca" else " (K1 es la misma)"))
        for (nom, x, y), p in zip(casos, aj):
            print(f"{nom}: {x} a favor, {y} en contra; Holm p = {p:.1e}; {'se cumple' if x > y and p < 0.05 else 'NO se cumple'}")


if __name__ == "__main__":
    prueba() if sys.argv[1] == "prueba" else main(sys.argv[1])
