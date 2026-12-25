#!/usr/bin/env python3
"""Referencia en Python de owen.scar: Owen y Shapley por región, desde resultados_semillas.csv.

    python3 owen.py resultados_semillas.csv      # escribe owen_referencia.csv

Mismo formato que el owen.csv de `./owen`: semilla,momento,region,medida,owen,shapley
Owen se calcula con los mismos coeficientes que owen.scar (solo cuentan las coaliciones donde
cada grupo ajeno a la región está entero vivo o entero muerto) y Shapley como shapley_regiones.
"""
import sys
from math import factorial as F
import numpy as np, pandas as pd

NOM = ['reloj_luz', 'reloj_sonido', 'valor_1', 'valor_2', 'valor_3', 'valor_4',
       'dopamina_1', 'dopamina_2', 'dopamina_3', 'dopamina_4', 'actor_1', 'actor_2']
MG = [3, 60, 960, 3072]            # relojes, valor, dopamina, actores
unos = lambda m: bin(m).count('1')
viva = lambda m, b: (m >> b) & 1 == 1
grupo_de = lambda i: 0 if i < 2 else 1 if i < 6 else 2 if i < 10 else 3

def coef_owen():
    n, ng = 12, 4
    c = np.zeros((n, 4096))
    for i in range(n):
        gi = grupo_de(i); b = unos(MG[gi])
        for m in range(4096):
            bien, r = True, 0
            for g in range(ng):
                if g != gi:
                    dentro = unos(m & MG[g])
                    if dentro == unos(MG[g]): r += 1
                    if dentro != 0 and dentro != unos(MG[g]): bien = False
            if bien:
                a = unos(m & MG[gi])
                pg = F(r) * F(ng - r - 1) / F(ng)
                if viva(m, i):
                    t = a - 1; c[i, m] = pg * F(t) * F(b - t - 1) / F(b)
                else:
                    c[i, m] = -pg * F(a) * F(b - a - 1) / F(b)
    return c

def coef_shapley():
    n = 12
    c = np.zeros((n, 4096))
    for i in range(n):
        for m in range(4096):
            t = unos(m)
            c[i, m] = F(t - 1) * F(n - t) / F(n) if viva(m, i) else -F(t) * F(n - t - 1) / F(n)
    return c

if __name__ == '__main__':
    ruta = sys.argv[1] if len(sys.argv) > 1 else 'resultados_semillas.csv'
    d = pd.read_csv(ruta)
    co, cs = coef_owen(), coef_shapley()
    cols = ['m%d' % k for k in range(8)]
    filas = []
    for s in sorted(d.semilla.unique()):
        for mom in (0, 1):
            f = d[(d.semilla == s) & (d.momento == mom)].sort_values('mascara')[cols].values
            o, sh = co @ f, cs @ f
            for i in range(12):
                for k in range(8):
                    filas.append((s, mom, NOM[i], k, o[i, k], sh[i, k]))
    pd.DataFrame(filas, columns=['semilla', 'momento', 'region', 'medida', 'owen', 'shapley']) \
      .to_csv('owen_referencia.csv', index=False, float_format='%.6f')
    print('owen_referencia.csv:', len(filas), 'filas')
