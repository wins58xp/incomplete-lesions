"""Parte 31 de INVESTIGACION.md: el exponente de los 226 pacientes (sección 3.7), ajustado otra vez y de otra forma.

    python3 cotejo_pacientes.py CARPETA_Scripts > corrida_revision/pacientes.txt      # menos de un minuto; los datos no se copian aquí

El exponente se busca en una rejilla fina (de 0,05 a 4) con mínimos cuadrados acotados de scipy, no en la de datos_reales.py.
"""
import sys

import numpy as np
import pandas as pd
from scipy.optimize import lsq_linear

d = pd.read_csv(f"{sys.argv[1]}/merged_artery_participants.tsv", sep="\t")
X = d[[c for c in d if c[0].isdigit() and c.split("_")[1] != "LVL"]].values
edad, y = d.age_at_stroke.values, d.wab_aq.values
n, p = X.shape
print(f"{n} pacientes, {p} territorios")
R = np.r_[np.arange(.05, 1.5, .05), np.arange(1.5, 4.01, .25)]
D = [np.c_[np.ones(n), (edad - edad.mean()) / 10, -X ** g * 100] for g in R]
cota = (np.r_[-np.inf, -np.inf, np.zeros(p)], np.inf)


def mejor(i):
    c = [lsq_linear(Z[i], y[i], bounds=cota).cost for Z in D]
    return R[int(np.argmin(c))]


g = mejor(np.arange(n))
azar = np.random.default_rng(31)
b = np.array([mejor(azar.integers(0, n, n)) for _ in range(400)])
print(f"exponente {g:.2f} (el artículo: 0,42 en su rejilla); IC 95 % con 400 remuestreos: {np.quantile(b, .025):.2f} a {np.quantile(b, .975):.2f} (el artículo: 0,25 a 0,59)")
print(f"remuestreos con exponente menor que 1: {(b < 1).mean() * 100:.1f} %")
print(f"dañar un cuarto cuesta {100 * .25 ** 2 ** -1.25:.1f} % con el exponente del artículo (dice 56); {100 * .25 ** g:.1f} % con este")
