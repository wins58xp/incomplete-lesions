"""Parte 37 de INVESTIGACION.md: la prueba a ciegas.

    python3 ciega.py sellar SECRETO          # elige 60 lambda al azar, los guarda y muestra solo la huella SHA-256
    ./lambda ciega SECRETO > corrida_ciega/medidas.csv
    python3 ciega.py adivinar                # lee solo medidas.csv; escribe corrida_ciega/respuestas.csv
    python3 ciega.py abrir SECRETO           # comprueba la huella y califica

Para adivinar se busca, en una rejilla de lambda de 0 a 1 cada 0,005, el que la teoría pone más cerca de lo medido: con la muerta
sola, con la de a ratos sola, o con la diferencia D. Con ruido, la teoría lleva el mismo ruido (uniforme en +-0,1 por paso), que
se supone conocido. No se ajusta nada con los datos.
"""
import hashlib
import secrets
import sys
from itertools import product

import numpy as np
import pandas as pd

from cadena import P, PREMIO
from lambda_teoria import pesos

K, Q, DIR = 3, .5, "corrida_ciega/"
REJILLA = np.arange(0, 1.0001, .005)


def huella(ruta):
    return hashlib.sha256(open(ruta, "rb").read()).hexdigest()


def tabla(q, ruido):
    """Precisión media según la teoría, para cada lambda de la rejilla."""
    suyas, n = [p for p in range(P) if p % 4 == K], 20000
    if ruido:
        r = np.random.default_rng(37)
        x = np.ones((n, P))
        x[:, suyas] = r.random((n, len(suyas))) < q
        e, peso = r.uniform(-.1, .1, (n, P - 1)), np.full(n, 1 / n)
    else:
        m = list(product((0, 1), repeat=len(suyas)))
        x = np.ones((len(m), P))
        x[:, suyas] = m
        e, peso = 0, np.array([np.prod([q if a else 1 - q for a in f]) for f in m])
    sale = []
    for lam in REJILLA:
        d = np.abs(np.diff(x * pesos(K, q, lam), axis=1) + e)
        s = d.sum(1)
        sale.append((peso * np.divide(d[:, PREMIO - 1], s, out=np.zeros_like(s), where=s > 0)).sum())
    return np.array(sale)


def adivinar():
    d = pd.read_csv(DIR + "medidas.csv").pivot(index="caso", columns="salud")
    r = {}
    for nombre, col, ruido in (("limpia", "precision", False), ("ruido", "precision_con_ruido", True)):
        t0, t2 = tabla(0, ruido), tabla(Q, ruido)
        m0, m2 = d[col][0].values, d[col][2].values
        for forma, t, m in (("muerta", t0, m0), ("ratos", t2, m2), ("D", t2 - t0, m2 - m0)):
            r[f"{forma}_{nombre}"] = REJILLA[np.abs(m[:, None] - t).argmin(1)]
        r[f"signo_D_{nombre}"] = np.sign(m2 - m0).astype(int)
    pd.DataFrame(r).to_csv(DIR + "respuestas.csv", index_label="caso", float_format="%.3f")


def abrir(ruta):
    sello = open(DIR + "sello.txt").read().split()[0]
    print("huella del secreto igual a la sellada:", huella(ruta) == sello)
    lam, r = np.loadtxt(ruta), pd.read_csv(DIR + "respuestas.csv")
    for n in ("limpia", "ruido"):
        print(f"== señal {'limpia' if n == 'limpia' else 'con ruido'}")
        err = {f: np.abs(r[f"{f}_{n}"].values - lam) for f in ("muerta", "ratos", "D")}
        for f, e in err.items():
            print(f"   {f:7}: error mediano {np.median(e):.3f}, medio {e.mean():.3f}, mayor {e.max():.3f}; a 0,10 o menos en {(e <= .1).sum()} de {len(e)}")
        print(f"   la muerta acierta más que D en {(err['muerta'] < err['D']).sum()}, D más en {(err['D'] < err['muerta']).sum()}, empate en {(err['D'] == err['muerta']).sum()}")
        neg = r[f"signo_D_{n}"].values < 0
        print(f"   D negativa en {neg.sum()}; su lambda va de {lam[neg].min():.3f} a {lam[neg].max():.3f}; los de D positiva, de {lam[~neg].min():.3f} a {lam[~neg].max():.3f}")
    print(f"   referencia, decir siempre 0,5: error mediano {np.median(abs(lam - .5)):.3f}")


if __name__ == "__main__":
    if sys.argv[1] == "sellar":
        with open(sys.argv[2], "x") as f:
            f.write("".join(f"{secrets.randbits(53) / 2 ** 53:.17f}\n" for _ in range(60)))
        print(huella(sys.argv[2]), "SHA-256 del archivo secreto con 60 lambda")
    elif sys.argv[1] == "adivinar":
        adivinar()
    else:
        abrir(sys.argv[2])
