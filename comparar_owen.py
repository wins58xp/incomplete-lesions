#!/usr/bin/env python3
"""Compara el owen.csv que escribe `./owen` con owen_referencia.csv (de owen.py).

    python3 comparar_owen.py owen.csv owen_referencia.csv
Los dos guardan 6 decimales, así que se acepta una diferencia de hasta 2e-6.
"""
import sys
import pandas as pd

a = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else 'owen.csv')
b = pd.read_csv(sys.argv[2] if len(sys.argv) > 2 else 'owen_referencia.csv')
clave = ['semilla', 'momento', 'region', 'medida']
if len(a) != len(b):
    sys.exit('NO: %d filas contra %d' % (len(a), len(b)))
m = a.merge(b, on=clave, suffixes=('_scar', '_ref'))
if len(m) != len(b):
    sys.exit('NO: las claves no coinciden (%d de %d)' % (len(m), len(b)))
dif = max((m.owen_scar - m.owen_ref).abs().max(), (m.shapley_scar - m.shapley_ref).abs().max())
print('filas: %d, diferencia máxima: %.2e' % (len(m), dif))
print('OK' if dif <= 2e-6 else 'NO')
sys.exit(0 if dif <= 2e-6 else 1)
