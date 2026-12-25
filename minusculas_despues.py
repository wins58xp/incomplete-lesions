"""Parte 30 de INVESTIGACION.md, lo mirado después de ver el resultado.

    python3 minusculas_despues.py precisiones.csv pareja.csv > informe_despues.txt
    python3 minusculas_despues.py cotejo precisiones.csv    # rehace casos con la red de modulos.py (medio minuto por caso)
"""
import csv
import random
import sys

import numpy as np

import minusculas as mi


def leer(ruta):
    P = {}
    for r in csv.DictReader(open(ruta)):
        P.setdefault((int(r["semilla"]), int(r["aprende"]), int(r["forma"]), int(r["octavos"])), np.zeros(64))[int(r["mascara"])] = float(r["precision"])
    return P


def cotejo(ruta):
    import modulos as mo
    P, azar, peor = leer(ruta), random.Random(30), 0

    def pres_y_entradas(s, k_oct, forma, q, n, m, x, otro):
        """Presencia de cada módulo y, si se equivoca, la entrada ajena que usa."""
        pres, ent = [0] * 6, [x] * 6
        for k in range(6):
            pres[k] = 4
            if q >> k & 1:
                continue
            if forma == 2:
                pres[k] = k_oct / 2
            elif mo.turno_fino(s, k, m, 2) >= k_oct:
                if forma == 1:
                    pres[k] = 0
                else:
                    ent[k] = otro(k, n)
        return pres, ent

    def adelante(p, pres, ent):
        h, sal = {}, p[-1]
        for k in range(6):
            nk = len(mo.CAMPOS[k])
            for u in range(4):
                g = mo.ganancia(pres[k], u)
                if g > 0:
                    b = mo.INICIO[k] + u * mo.tam_unidad(k)
                    a = g * np.tanh(p[b + nk] + sum(p[b + i] * ent[k][c] for i, c in enumerate(mo.CAMPOS[k])))
                    h[k, u] = (a, g, b)
                    sal += p[b + nk + 1] * a
        return sal, h

    def seguir(s, p, o, forma, q, desde):
        ej = lambda k, n: mo.ejemplo(s, 0, (mo.hash4(s, 30 + k, n, 0) >> 32) % 20000)
        for m in range(20000):
            n = desde + m
            x = mo.ejemplo(s, 0, n)
            pres, ent = pres_y_entradas(s, o, forma, q, n, n, x, ej)
            sal, h = adelante(p, pres, ent)
            e = sal - mo.objetivo(x)
            t = 0.05 * min(1.0, (20000 - m) / 5000)
            cambios = [(len(p) - 1, e)]
            for (k, u), (a, g, b) in h.items():
                nk = len(mo.CAMPOS[k])
                cambios.append((b + nk + 1, e * a))
                if k < 5 and ent[k] is x:
                    d = e * p[b + nk + 1] * (g - a * a / g)
                    cambios += [(b + i, d * x[c]) for i, c in enumerate(mo.CAMPOS[k])] + [(b + nk, d)]
            for i, d in cambios:
                p[i] -= t * d

    def precision(s, p, o, forma, q):
        ej = lambda k, n: mo.ejemplo(s, 1, (mo.hash4(s, 40 + k, n, 0) >> 32) % 20000)
        y, sal = [], []
        for n in range(20000):
            x = mo.ejemplo(s, 1, n)
            pres, ent = pres_y_entradas(s, o, forma, q, n, 1000000 + n, x, ej)
            y.append(mo.objetivo(x))
            sal.append(adelante(p, pres, ent)[0])
        return 1 - np.mean((np.array(sal) - y) ** 2) / np.var(y)

    for ap, forma, o in ((0, 0, 7), (0, 1, 4), (0, 2, 7), (1, 0, 7), (1, 0, 0), (1, 1, 6), (1, 2, 7), (1, 2, 4)):
        s, q = azar.randrange(100, 200), azar.randrange(63)
        p = mo.pesos_iniciales(s)
        seguir(s, p, 8, 0, 63, 0)
        if ap:
            seguir(s, p, o, forma, q, 20000)
        v, w = precision(s, p, o, forma, q), P[s, ap, forma, o][q]
        peor = max(peor, abs(v - w))
        print(f"individuo {s}, aprende {ap}, forma {forma}, octavos {o}, máscara {q}: {v:.9f} aquí, {w:.9f} guardado", flush=True)
    print(f"mayor diferencia {peor:.1e}")


def main(ruta, pareja):
    P, Q = leer(ruta), leer(pareja)
    S = sorted({k[0] for k in P})
    partes = lambda p: mi.shapley(p) / abs(mi.shapley(p)).sum()
    ref_f = np.array([mi.fca(P[s, 0, 2, 0])[0][2] for s in S])
    ref_s = np.array([partes(P[s, 0, 2, 0])[2] for s in S])
    print("== Quién se lleva el mapa sin aprender (Shapley, mediana de la parte de cada módulo): " + " ".join(mi.NOMBRES))
    for f, o, n in ((2, 0, "muerto"), (0, 7, "se equivoca 1/8 del tiempo"), (1, 7, "se calla 1/8 del tiempo"), (2, 7, "debilitada en 1/8")):
        for ap in (0, 1):
            print(f"   {n}, {'sigue aprendiendo' if ap else 'ya no aprende'}: " + " ".join(f"{x:+.2f}" for x in np.median([partes(P[s, ap, f, o]) for s in S], axis=0)))
    print("== Debilitada pareja: todas las unidades del módulo rinden menos")
    for ap in (0, 1):
        for o, n in ((4, "1/2"), (7, "1/8")):
            X = [Q[s, ap, 3, o] for s in S]
            r = np.array([np.ptp(x) for x in X])
            c = np.array([mi.fca(x)[0][2] for x in X])
            h = np.array([partes(x)[2] for x in X])
            print(f"   {'sigue aprendiendo' if ap else 'ya no aprende'}, nivel {n}: variación (mediana) {np.median(r):.4f}, bajo 0,005 en {(r < 0.005).sum()}; "
                  f"delata a fuerte en {((r >= 0.005) & (c >= ref_f / 2)).sum()} con contribución funcional y {((r >= 0.005) & (h >= ref_s / 2)).sum()} con Shapley")


if __name__ == "__main__":
    cotejo(sys.argv[2]) if sys.argv[1] == "cotejo" else main(*sys.argv[1:3])
