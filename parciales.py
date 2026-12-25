#!/usr/bin/env python3
"""Referencia en Python de parciales.scar: los números de P1 a P4, escritos por separado.

    python3 parciales.py parciales.csv corrida_20/resultados_semillas.csv
    # escribe analisis_parciales_referencia.csv (mismo formato que analisis_parciales.csv)

No comparte código con parciales.scar: Shapley sale de sumar las contribuciones marginales
coalición por coalición, Spearman de scipy, y las rejillas se buscan por las columnas de
salud del CSV (no por la codificación de la combinación).
"""
import sys
import itertools
from math import factorial as F
import numpy as np, pandas as pd
from scipy.stats import spearmanr

NOM = ['reloj_luz', 'reloj_sonido', 'valor_1', 'valor_2', 'valor_3', 'valor_4',
       'dopamina_1', 'dopamina_2', 'dopamina_3', 'dopamina_4', 'actor_1', 'actor_2']
GRUPOS = ['relojes', 'valor', 'dopamina', 'actores']
BITS = [[0, 1], [2, 3, 4, 5], [6, 7, 8, 9], [10, 11]]
NIVELES, NIVEL_S = 4, 2
MUERTES = [10, 25, 50, 100, 150]
GAN, PREC, APR = 7, 4, 0
S_COLS = [f's{b}' for b in range(12)]
K_COLS = [f'k{b}' for b in range(12)]
M_COLS = [f'm{k}' for k in range(8)]


def shapley(f):
    """f: (4096, 8). Contribuciones marginales: para cada región i y coalición sin i."""
    n = 12
    phi = np.zeros((n, 8))
    w = [F(t) * F(n - t - 1) / F(n) for t in range(n)]
    for i in range(n):
        for m in range(4096):
            if not (m >> i) & 1:
                phi[i] += w[bin(m).count('1')] * (f[m | (1 << i)] - f[m])
    return phi


def main():
    par = pd.read_csv(sys.argv[1])
    tod = pd.read_csv(sys.argv[2])
    # atenuadas.csv: las mismas familias con otro nombre (Ra_ y Sa), sin M
    atenuada = par.familia.str.startswith('Ra_') | (par.familia == 'Sa')
    assert atenuada.all() or not atenuada.any(), 'mezcla de formas'
    par['familia'] = par.familia.str.replace(r'^Ra_', 'R_', regex=True).replace({'Sa': 'S'})
    ns = par.semilla.nunique()
    tod = tod[tod.semilla < ns]
    filas = []
    g = lambda p, s, mo, clave, k, x: filas.append((p, s, mo, clave, k, x))

    # P1
    S = par[par.familia == 'S'].copy()
    S['mascara'] = sum((S[f's{b}'].values == NIVELES).astype(np.int64) << b for b in range(12))
    for mo in range(2):
        for s in range(ns):
            fs = np.zeros((4096, 8)); ft = np.zeros((4096, 8))
            a = S[(S.semilla == s) & (S.momento == mo)]
            fs[a.mascara.values] = a[M_COLS].values
            b = tod[(tod.semilla == s) & (tod.momento == mo)]
            ft[b.mascara.values] = b[M_COLS].values
            PS, P0 = shapley(fs), shapley(ft)
            for k in (GAN, PREC):
                ps, p0 = PS[:, k], P0[:, k]
                for i in range(12):
                    g('P1_shapley_s', s, mo, NOM[i], k, ps[i])
                    g('P1_shapley_0', s, mo, NOM[i], k, p0[i])
                g('P1_rho', s, mo, 'todas', k, spearmanr(ps, p0).statistic)

    # las rejillas, buscadas por sus columnas de salud
    R = par[par.familia.str.startswith('R_')]
    indice = {}
    for fila, fam, sem, mo, sal in zip(R[M_COLS].values, R.familia, R.semilla, R.momento, R[S_COLS].values):
        clave = (sem, fam, mo, tuple(sal))
        assert clave not in indice
        indice[clave] = fila

    def rejilla(s, grupo, mo, saludes):
        sal = tuple(saludes.get(b, NIVELES) for b in range(12))
        return indice[(s, 'R_' + GRUPOS[grupo], mo, sal)]

    # P2
    for grupo in (2, 1):
        for k in (GAN, APR):
            for n in (1, 2, 3):
                for s in range(ns):
                    ent = np.mean([rejilla(s, grupo, 0, {b: 0 for b in c})[k]
                                   for c in itertools.combinations(BITS[grupo], n)])
                    rep = rejilla(s, grupo, 0, {b: NIVELES - n for b in BITS[grupo]})[k]
                    g('P2_' + GRUPOS[grupo], s, 0, f'n{n}', k, rep - ent)

    # P3
    for k in (GAN, PREC):
        for i in range(12):
            grupo = next(j for j in range(4) if i in BITS[j])
            for h in range(NIVELES + 1):
                for s in range(ns):
                    g('P3', s, 0, f'{NOM[i]}_{h}', k, rejilla(s, grupo, 0, {i: h})[k])

    # P4
    M = par[par.familia == 'M']
    if len(M) == 0:
        MUERTES_USAR = []
    else:
        MUERTES_USAR = MUERTES
    muertes = {(sem, tuple(k)): fila for sem, k, fila in zip(M.semilla, M[K_COLS].values, M[M_COLS].values)}
    for blanco in range(16):
        bits = [blanco] if blanco < 12 else BITS[blanco - 12]
        nombre = NOM[blanco] if blanco < 12 else 'grupo ' + GRUPOS[blanco - 12]
        for kk in MUERTES_USAR:
            for s in range(ns):
                k = tuple(kk if b in bits else -1 for b in range(12))
                g('P4', s, 0, f'{nombre}_{kk}', GAN, muertes[(s, k)][GAN])

    out = pd.DataFrame(filas, columns=['pregunta', 'semilla', 'momento', 'clave', 'medida', 'valor'])
    out.to_csv('analisis_parciales_referencia.csv', index=False, float_format='%.9f')
    print('escrito analisis_parciales_referencia.csv:', len(out), 'filas')


if __name__ == '__main__':
    main()
