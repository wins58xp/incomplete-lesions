"""Parte 32 de INVESTIGACION.md: compara corrida_cadena/ con las predicciones.   python3 chain_analysis.py > corrida_cadena/informe.txt"""
import numpy as np
import pandas as pd
from scipy.stats import binomtest

from chain import precision


def steady(d):
    return "negativa" if (d < 0).all() and abs(d.mean()) > 2 * d.std(ddof=1) / len(d) ** .5 else "positiva" if (d > 0).all() and d.mean() > 2 * d.std(ddof=1) / len(d) ** .5 else "no"


d = pd.read_csv("corrida_cadena/ideal.csv")
M = d.groupby(["regla", "reparto", "falla", "region", "salud"])[["precision", "error"]].mean()
print("== Circuito ideal: precisión media de 100 individuos (teoría); error del valor (teoría)")
for name_, r, f in (("C1 TD, con dueño", 0, 0), ("C2 MC, con dueño", 1, 0), ("C4 TD, falla por ensayos enteros", 0, 1)):
    worst = 0
    print("-- " + name_)
    for k in range(4):
        row = []
        for q in range(5):
            p, e = M.loc[r, 0, f, k + 1, q]
            tp, te = precision(k, q / 4, "MC" if r else "TD", bool(f))
            worst = max(worst, abs(p - tp)) if q < 4 else worst
            row.append(f"{q}/4 {p:.3f} ({tp:.3f}) e {e:.3f} ({te:.3f})")
        D = M.loc[r, 0, f, k + 1, 2].precision - M.loc[r, 0, f, k + 1, 0].precision
        print(f"   valor_{k + 1}: " + "; ".join(row) + f"; D {D:+.3f}")
    print(f"   mayor diferencia con la teoría (16 casos): {worst:.3f} -> 0,03 o menos: {worst <= .03}")
print("-- C3 TD, compartido: D a 2/4 " + ", ".join(f"valor_{k}: {M.loc[0, 1, 0, k, 2].precision - M.loc[0, 1, 0, k, 0].precision:+.3f} (muerta {M.loc[0, 1, 0, k, 0].precision:.3f})" for k in range(1, 5)))
d = pd.read_csv("corrida_cadena/real.csv")
print("== C5 Circuito real, 20 individuos: a ratos menos muerta")
for rep in (0, 1):
    x = d[d.reparto == rep]
    intact = x[(x.salud == 4) & (x.region == 1)]
    print(f"-- {'compartido' if rep else 'con dueño'}: sano, precisión {intact.precision.mean():.3f}, ganancia {intact.ganancia.mean():.3f}, error {intact.error.mean():.3f}")
    for k in range(1, 5):
        y = x[x.region == k].pivot(index="semilla", columns="salud", values="precision")
        e = x[x.region == k].pivot(index="semilla", columns="salud", values="error")
        print(f"   valor_{k}: muerta {y[0].mean():.3f}; " + "; ".join(
            f"{q}/4: {y[q].mean():.3f}, D {(y[q] - y[0]).mean():+.3f}, negativa en {((y[q] - y[0]) < 0).sum()}, firme {steady(y[q] - y[0])}" for q in (1, 2, 3)) + f"; error a 2/4 menos muerta {(e[2] - e[0]).mean():+.3f} (menor en {((e[2] - e[0]) < 0).sum()})")

d = pd.read_csv("corrida_cadena/tiempo.csv")
print("== C8 y C9 Circuito ideal compartido: D de valor_4 a 2/4 según los ensayos")
for r in (0, 1):
    x = d[(d.regla == r) & (d.reparto == 1)].pivot_table(index=["ensayos", "semilla"], columns="salud", values="precision")
    print("   " + ("MC" if r else "TD") + ": " + "; ".join(f"{e}: {v:+.3f}" for e, v in (x[2] - x[0]).groupby("ensayos").mean().items()))
y = d[d.reparto == 0].groupby(["region", "salud"]).precision.mean()
print(f"== C10 Con dueño, tasa 0,01: mayor diferencia con la teoría {max(abs(y[k, q] - precision(k - 1, q / 4)[0]) for k in range(1, 5) for q in range(4)):.3f}")
d = pd.read_csv("corrida_cadena/real_16000.csv")
print("== C12 Circuito real con 16.000 ensayos, valor_4")
for rep in (0, 1):
    y = d[d.reparto == rep].pivot(index="semilla", columns="salud", values="precision")
    e = d[d.reparto == rep].pivot(index="semilla", columns="salud", values="error")
    print(f"   {'compartido' if rep else 'con dueño'}: sana {y[4].mean():.3f}, muerta {y[0].mean():.3f}, a ratos {y[2].mean():.3f}; D {(y[2] - y[0]).mean():+.3f}, negativa en {((y[2] - y[0]) < 0).sum()}, firme {steady(y[2] - y[0])}; error {e[4].mean():.3f}, {e[0].mean():.3f}, {e[2].mean():.3f}")
d = pd.read_csv("corrida_cadena/red10.csv")
print("== C6, C7 y C11 Red de 10 módulos que predice el premio: D promedio de los pares (módulo, señal)")
PAIRS = [(m, s) for s, tau in enumerate((8, 11, 14)) for m in range(1, 6) if 2 * m + 1 < tau - 1]
for (du, rule, ep), g in d.groupby(["dueno", "regla", "episodios"]):
    p = {q: g[g.salud == q].pivot(index="semilla", columns="modulo", values=[f"senal_{s}" for s in range(3)]) for q in (0, 2)}
    D = np.mean([p[2][f"senal_{s}"][m] - p[0][f"senal_{s}"][m] for m, s in PAIRS], axis=0)
    n = int((D < 0).sum())
    intact = g[g.salud == 4][["senal_0", "senal_1", "senal_2"]].values.mean()
    mu, ra = (np.mean([p[q][f"senal_{s}"][m] for m, s in PAIRS]) for q in (0, 2))
    print(f"   {'con dueño' if du else 'compartida'}, {rule}, {ep} episodios: sana {intact:.3f}, muerto {mu:.3f}, a ratos {ra:.3f}; D {D.mean():+.4f}, negativa en {n} de {len(D)}, p {binomtest(n, len(D)).pvalue:.1e}")
print(f"   ({len(PAIRS)} pares)")
