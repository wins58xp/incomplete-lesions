"""Referencia independiente de la parte 12 de INVESTIGACION.md: lo principal, rehecho con pandas y scipy.

    python3 datos_reales_referencia.py CARPETA    # la misma carpeta que datos_reales.py

No usa nada de datos_reales.py. Compara gamma, C, K y los mapas con informe y CSV del repositorio.
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy.optimize import lsq_linear

aqui = os.path.dirname(os.path.abspath(__file__))
t = pd.read_csv(os.path.join(sys.argv[1], "merged_artery_participants.tsv"), sep="\t")
cols = [c for c in t if c[0].isdigit() and not c.endswith("_LVL")]
X, y = t[cols].to_numpy(), t.wab_aq.to_numpy()
libre = np.column_stack([np.ones(len(t)), t.age_at_stroke])
cota = ([-np.inf, -np.inf] + [0] * len(cols), np.inf)
ajustes = {}
for k in range(21):
    g = 2 ** (-2 + k / 4)
    s = lsq_linear(np.hstack([libre, -X ** g]), y, bounds=cota, method="bvls", tol=1e-14)
    ajustes[g] = (2 * s.cost, s.x[2:])
g = min(ajustes, key=lambda a: ajustes[a][0])
b = ajustes[g][1]
p = np.array([np.median(x[x >= 0.05]) for x in X.T])
print(f"gamma = {g:.4f}   R2 = {1 - ajustes[g][0] / ((y - y.mean()) ** 2).sum():.4f}   C = {(b * p ** g).sum() / (b * p).sum():.4f}")
i = [c.endswith("MCAIL") for c in cols].index(True)
Z = np.column_stack([libre, X, np.maximum(X[:, i] - 0.5, 0)])
Z[:, 2 + i] = np.minimum(X[:, i], 0.5)
c = np.linalg.lstsq(Z, y, rcond=None)[0]
print(f"K = {-0.25 * (c[2 + i] - c[-1]):.4f}")
r = pd.read_csv(os.path.join(aqui, "datos_reales.csv")).set_index("territorio").loc[[c.split("_")[1] for c in cols]]
print(f"mayor diferencia con datos_reales.csv: todo {np.abs(r.phi_todo - b).max():.1e}, parcial {np.abs(r.phi_parcial - b * p ** g).max():.1e}")
