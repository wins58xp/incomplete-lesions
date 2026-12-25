"""Parte 33 de INVESTIGACION.md: T1 a T4.   python3 aprender_analisis.py > corrida_aprender/informe.txt"""
import numpy as np
import pandas as pd
from scipy.stats import binomtest


def signo(d):
    a, b = int((d > 0).sum()), int((d < 0).sum())
    return f"mayor en {a}, menor en {b}, p {binomtest(a, a + b).pvalue if a + b else 1:.1e}"


a = pd.read_csv("corrida_minusculas/precisiones.csv")
b = pd.read_csv("corrida_minusculas/pareja.csv")
f = lambda d, forma, oct_, m: d[(d.aprende == 0) & (d.forma == forma) & (d.octavos == oct_) & (d.mascara == m)].set_index("semilla").precision
sana, muerta = f(a, 2, 0, 63), f(a, 2, 0, 0)
print("== T1. Sin aprendizaje, todas las unidades rinden menos: qué se pierde, sobre lo que se pierde con todo muerto")
for o, dice, tol in ((4, .25, .02), (7, .015625, .005)):
    r = (sana - f(b, 3, o, 0)) / (sana - muerta)
    print(f"   daño de {8 - o}/8: mediana {r.median():.4f} (de {r.min():.4f} a {r.max():.4f}); predicho {dice:.4f}: {abs(r.median() - (.016 if o == 7 else dice)) <= tol}")
r = (sana - f(a, 2, 4, 0)) / (sana - muerta)
print(f"   perdiendo la mitad de las unidades: mediana {r.median():.3f}; un cuarto o más en {(r >= .25).sum()} de {len(r)}")

d = pd.read_csv("corrida_aprender/modulos.csv")
print("== T2. Red de módulos, fuerte a la mitad: qué conserva en la parte c (mediana)")
for p, g in d.groupby("pasos"):
    ok = g.sana > .05
    g = g[ok]
    x, y = (g.sana - g.desde_cero) / (g.sana - g.muerta), (g.sana - g.congelada) / (g.sana - g.muerta)
    print(f"   {p:6} pasos ({len(g):3} individuos; sana {g.sana.mean():.3f}): aprendiendo {x.median():+.3f}, sin aprender {y.median():+.3f}; aprendiendo conserva más: {signo(x - y)}")

d = pd.read_csv("corrida_aprender/red10.csv")
print("== T3 y T4. Red de 10 módulos, todos a la mitad: qué se conserva (cociente de las medias; por individuo, la diferencia de lo perdido)")
for regla, h in d.groupby("regla"):
    fila = {}
    for e, g in h.groupby("episodios"):
        x, y = (g.sana - g.mitad), (g.sana - g.mitad_congelada)
        cx, cy = x.sum() / (g.sana - g.muerta).sum(), y.sum() / (g.sana - g.muerta_congelada).sum()
        rx, ry = x / (g.sana - g.muerta), y / (g.sana - g.muerta_congelada)
        fila[e] = rx.values
        print(f"   {regla} {e:6} episodios: sana {g.sana.mean():.3f}; aprendiendo {cx:+.3f}, sin aprender {cy:+.3f}; medianas {rx.median():+.3f} y {ry.median():+.3f}; aprendiendo conserva más: {signo((rx - ry))}")
    print(f"   {regla}: 32.000 contra 1.000 episodios, aprendiendo: {signo(pd.Series(fila[32000] - fila[1000]))}")

d = pd.read_csv("corrida_aprender/modulos_cortos.csv")
print("== T5. Red de módulos con muy pocos pasos, fuerte a la mitad (cociente de las medias)")
for p, g in d.groupby("pasos"):
    s = (g.sana - g.muerta).sum()
    print(f"   {p:4} pasos: sana {g.sana.mean():.3f}; aprendiendo conserva {(g.sana - g.desde_cero).sum() / s:.3f}, sin aprender {(g.sana - g.congelada).sum() / s:.3f}; aprendiendo conserva más: {signo(g.congelada - g.desde_cero)}")
g = pd.read_csv("corrida_aprender/red10_largo.csv")
x, y = (g.sana - g.mitad) / (g.sana - g.muerta), (g.sana - g.mitad_congelada) / (g.sana - g.muerta_congelada)
print(f"== T6. Red de 10 módulos, TD, 128.000 episodios: sana {g.sana.mean():.3f}; aprendiendo {(g.sana - g.mitad).sum() / (g.sana - g.muerta).sum():+.3f}, sin aprender {(g.sana - g.mitad_congelada).sum() / (g.sana - g.muerta_congelada).sum():+.3f}; medianas {x.median():+.3f} y {y.median():+.3f}; aprendiendo conserva más: {signo(x - y)}")
