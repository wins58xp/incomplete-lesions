"""Parte 38 de INVESTIGACION.md: el laberinto contra la teoría.   python3 maze_analysis.py > corrida_laberinto/informe.txt"""
import pandas as pd
from scipy.stats import binomtest

d, t = pd.read_csv("corrida_laberinto/redes.csv"), pd.read_csv("corrida_laberinto/teoria.csv")
print(f"{len(d)} redes, {d.semilla.nunique()} individuos")
P = d.pivot_table(index=["lambda", "cubre", "semilla"], columns="salud", values="precision")
T = t.pivot_table(index=["lambda", "cubre", "semilla"], columns="salud", values="precision")
for lam in (0., .5, 1.):
    intact, st = P.loc[(lam, 4)][4], T.loc[(lam, 4)][4]
    print(f"== lambda {lam:g}: sana {intact.mean():.3f} (teoría {st.mean():.3f})")
    worst = abs(intact.mean() - st.mean())
    for c in (4, 8, 12, 16, 20):
        x, y = P.loc[(lam, c)], T.loc[(lam, c)]
        D, E = x[2] - x[0], y[2] - y[0]
        n = int((D < 0).sum())
        worst = max(worst, *(abs(x[q].mean() - y[q].mean()) for q in (0, 2)))
        print(f"   cubre {c:2} de 20: muerta {x[0].mean():.3f} ({y[0].mean():.3f}), a ratos {x[2].mean():.3f} ({y[2].mean():.3f}); D {D.mean():+.3f} [{D.min():+.3f}, {D.max():+.3f}] (teoría {E.mean():+.3f}), "
              f"negativa en {n}, positiva en {(D > 0).sum()}, p {binomtest(n, len(D)).pvalue:.1e}; mismo signo que su teoría en {(D * E > 0).sum()}")
    print(f"   mayor diferencia de una precisión media con la teoría: {worst:.3f}")
