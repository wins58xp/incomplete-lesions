#!/usr/bin/env python3
"""Compara analisis_parciales.csv (de ./parciales) con analisis_parciales_referencia.csv
(de parciales.py), fila por fila.

    python3 comparar_parciales.py analisis_parciales.csv analisis_parciales_referencia.csv
"""
import sys
import pandas as pd

a = pd.read_csv(sys.argv[1])
b = pd.read_csv(sys.argv[2])
clave = ['pregunta', 'semilla', 'momento', 'clave', 'medida']
if len(a) != len(b):
    print('distinto número de filas:', len(a), len(b))
    sys.exit(1)
u = a.merge(b, on=clave, suffixes=('_scar', '_py'), how='outer', indicator=True)
faltan = u[u._merge != 'both']
if len(faltan):
    print('filas que están en uno solo:', len(faltan))
    print(faltan.head())
    sys.exit(1)
dif = (u.valor_scar - u.valor_py).abs()
print('filas:', len(u), ', diferencia máxima:', f'{dif.max():.2e}')
for p, d in u.assign(dif=dif).groupby('pregunta').dif.max().items():
    print(f'   {p:16s} {d:.2e}')
print('OK' if dif.max() <= 1e-6 else 'DISTINTO')
sys.exit(0 if dif.max() <= 1e-6 else 1)
