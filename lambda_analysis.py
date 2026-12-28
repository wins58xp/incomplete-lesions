"""Parte 37 de INVESTIGACION.md: L1 a L4 contra la teoría.   python3 lambda_analysis.py > corrida_lambda/informe.txt"""
import pandas as pd

from lambda_theory import D, precision

d = pd.read_csv("corrida_lambda/ideal.csv")
m = d.groupby(["mezcla", "region", "salud"]).precision.mean()
e = {i: abs(v - precision(i[1] - 1, i[2] / 4, i[0])) for i, v in m.items()}
print(f"L1: mayor diferencia con la teoría en {len(e)} casos: {max(e.values()):.3f}, en (lambda, región, salud) {max(e, key=e.get)}; sobre 0,03: {sum(v > .03 for v in e.values())}")
for name_, path_ in (("ideal", "ideal"), ("real", "real")):
    d = pd.read_csv(f"corrida_lambda/{path_}.csv")
    print(f"== circuito {name_}: precisión a 2/4 menos muerta, 20 individuos")
    for k in range(1, 5):
        for lam, g in d[d.region == k].groupby("mezcla"):
            y = g.pivot(index="semilla", columns="salud", values="precision")
            x = y[2] - y[0]
            print(f"   valor_{k}, lambda {lam:.2f}: D {x.mean():+.3f} [{x.min():+.3f}, {x.max():+.3f}], negativa en {(x < 0).sum()}, positiva en {(x > 0).sum()}; teoría {D(k - 1, .5, lam):+.3f}; muerta {y[0].mean():.3f}, a ratos {y[2].mean():.3f}"
                  + (f", sana {y[4].mean():.3f}, mayor error {g.error.max():.2f}" if 4 in y else ""))
