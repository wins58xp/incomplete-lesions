"""Parte 31 de INVESTIGACION.md: la tabla de 3.3 con el análisis de contribución funcional, escrito otra vez y de otra forma.

    python3 cotejo_contribucion.py > corrida_revision/contribucion.txt      # un par de minutos; necesita numpy, pandas y scipy

La precisión de cada combinación es una función creciente de la suma de las contribuciones de los módulos presentes. Aquí la
curva es una regresión isotónica con rectas entre los centros de los bloques (no la cúbica de minusculas.py) y las contribuciones se buscan con evolución
diferencial y un refinado (no con BFGS). No tiene por qué dar los mismos conteos exactos: dice si la conclusión depende de cómo se ajusta.
"""
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.optimize import differential_evolution, isotonic_regression, minimize

Q = np.array([[q >> k & 1 for k in range(6)] for q in range(64)], float)


def error(c, p):
    s = Q @ c
    o = np.argsort(s, kind="stable")
    r = isotonic_regression(p[o])
    b = r.blocks
    n = np.diff(b)
    x = np.add.reduceat(s[o], b[:-1]) / n
    y = r.x[b[:-1]]
    return ((np.interp(s, x, y) - p) ** 2).mean() / p.var()


def contribuciones(p):
    if p.var() < 1e-18:
        return np.zeros(6)
    norma = lambda z: z / max(abs(z).sum(), 1e-12)
    f = lambda z: error(norma(z), p)
    r = differential_evolution(f, [(-1, 1)] * 6, popsize=12, maxiter=120, tol=1e-6, seed=31, polish=False)
    r = minimize(f, r.x, method="Nelder-Mead", options={"maxiter": 800, "xatol": 1e-5, "fatol": 1e-10})
    return np.r_[norma(r.x), r.fun]


if __name__ == "__main__":
    d = pd.concat([pd.read_csv("corrida_minusculas/precisiones.csv"), pd.read_csv("corrida_minusculas/pareja.csv")])
    d = d.sort_values(["aprende", "forma", "octavos", "semilla", "mascara"])
    P = {k: g.precision.values.reshape(100, 64) for k, g in d.groupby(["aprende", "forma", "octavos"])}
    casos = [(0, 2, 0), (0, 0, 0)] + [(a, f, 7) for a in (0, 1) for f in range(4)]
    with Pool() as pool:
        C = {k: np.array(pool.map(contribuciones, list(P[k]), chunksize=5)) for k in casos}
    ref = C[0, 2, 0][:, 2]
    dice = {(0, 0): 60, (0, 1): 53, (0, 2): 21, (0, 3): 90, (1, 0): 100, (1, 1): 100, (1, 2): 0, (1, 3): 0}
    print(f"referencia (muerto): parte media de fuerte {ref.mean():.3f}")
    for a in (0, 1):
        for f, nombre in enumerate(("se equivoca a ratos", "se calla a ratos", "pierde unidades", "todas rinden menos")):
            n = ((np.ptp(P[a, f, 7], 1) >= .005) & (C[a, f, 7][:, 2] >= ref / 2)).sum()
            print(f"{'sigue aprendiendo' if a else 'ya no aprende':18} {nombre:20} el artículo dice {dice[a, f]:3}, con este ajuste {n:3}")
    print(f"error del método menor con 1/8 que con 1 (se equivoca a ratos, ya no aprende): {(C[0, 0, 7][:, 6] < C[0, 0, 0][:, 6]).sum()} de 100")
