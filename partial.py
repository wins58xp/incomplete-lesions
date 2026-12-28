#!/usr/bin/env python3
"""Referencia en Python de partial.scar: los números de P1 a P4, escritos por separado.

    python3 partial.py parciales.csv corrida_20/resultados_semillas.csv
    # escribe analisis_parciales_referencia.csv (mismo formato que analisis_parciales.csv)

No comparte código con partial.scar: Shapley sale de sumar las contribuciones marginales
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
GROUPS = ['relojes', 'valor', 'dopamina', 'actores']
BITS = [[0, 1], [2, 3, 4, 5], [6, 7, 8, 9], [10, 11]]
LEVELS, LEVEL_S = 4, 2
DEATHS = [10, 25, 50, 100, 150]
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
    weakened = par.familia.str.startswith('Ra_') | (par.familia == 'Sa')
    assert weakened.all() or not weakened.any(), 'mezcla de formas'
    par['familia'] = par.familia.str.replace(r'^Ra_', 'R_', regex=True).replace({'Sa': 'S'})
    ns = par.semilla.nunique()
    tod = tod[tod.semilla < ns]
    rows = []
    g = lambda p, s, mo, key_, k, x: rows.append((p, s, mo, key_, k, x))

    # P1
    S = par[par.familia == 'S'].copy()
    S['mascara'] = sum((S[f's{b}'].values == LEVELS).astype(np.int64) << b for b in range(12))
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
    index_ = {}
    for row, fam, sem, mo, out_ in zip(R[M_COLS].values, R.familia, R.semilla, R.momento, R[S_COLS].values):
        key_ = (sem, fam, mo, tuple(out_))
        assert key_ not in index_
        index_[key_] = row

    def lattice_grid(s, group, mo, healths):
        out_ = tuple(healths.get(b, LEVELS) for b in range(12))
        return index_[(s, 'R_' + GROUPS[group], mo, out_)]

    # P2
    for group in (2, 1):
        for k in (GAN, APR):
            for n in (1, 2, 3):
                for s in range(ns):
                    ent = np.mean([lattice_grid(s, group, 0, {b: 0 for b in c})[k]
                                   for c in itertools.combinations(BITS[group], n)])
                    rep = lattice_grid(s, group, 0, {b: LEVELS - n for b in BITS[group]})[k]
                    g('P2_' + GROUPS[group], s, 0, f'n{n}', k, rep - ent)

    # P3
    for k in (GAN, PREC):
        for i in range(12):
            group = next(j for j in range(4) if i in BITS[j])
            for h in range(LEVELS + 1):
                for s in range(ns):
                    g('P3', s, 0, f'{NOM[i]}_{h}', k, lattice_grid(s, group, 0, {i: h})[k])

    # P4
    M = par[par.familia == 'M']
    if len(M) == 0:
        DEATHS_USE = []
    else:
        DEATHS_USE = DEATHS
    deaths = {(sem, tuple(k)): row for sem, k, row in zip(M.semilla, M[K_COLS].values, M[M_COLS].values)}
    for white in range(16):
        bits = [white] if white < 12 else BITS[white - 12]
        name_ = NOM[white] if white < 12 else 'grupo ' + GROUPS[white - 12]
        for kk in DEATHS_USE:
            for s in range(ns):
                k = tuple(kk if b in bits else -1 for b in range(12))
                g('P4', s, 0, f'{name_}_{kk}', GAN, deaths[(s, k)][GAN])

    out = pd.DataFrame(rows, columns=['pregunta', 'semilla', 'momento', 'clave', 'medida', 'valor'])
    out.to_csv('analisis_parciales_referencia.csv', index=False, float_format='%.9f')
    print('escrito analisis_parciales_referencia.csv:', len(out), 'filas')


if __name__ == '__main__':
    main()
