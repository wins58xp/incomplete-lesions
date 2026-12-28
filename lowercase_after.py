"""Parte 30 de INVESTIGACION.md, lo mirado después de ver el resultado.

    python3 lowercase_after.py precisiones.csv pareja.csv > informe_despues.txt
    python3 lowercase_after.py cotejo precisiones.csv    # rehace casos con la red de modules.py (medio minuto por caso)
"""
import csv
import random
import sys

import numpy as np

import lowercase as mi


def read_in(path_):
    P = {}
    for r in csv.DictReader(open(path_)):
        P.setdefault((int(r["semilla"]), int(r["aprende"]), int(r["forma"]), int(r["octavos"])), np.zeros(64))[int(r["mascara"])] = float(r["precision"])
    return P


def check(path_):
    import modules as mo
    P, random_, worst = read_in(path_), random.Random(30), 0

    def pres_and_inputs(s, k_oct, shape_, q, n, m, x, other):
        """Presencia de cada módulo y, si se equivoca, la entrada ajena que usa."""
        pres, ent = [0] * 6, [x] * 6
        for k in range(6):
            pres[k] = 4
            if q >> k & 1:
                continue
            if shape_ == 2:
                pres[k] = k_oct / 2
            elif mo.fine_turn(s, k, m, 2) >= k_oct:
                if shape_ == 1:
                    pres[k] = 0
                else:
                    ent[k] = other(k, n)
        return pres, ent

    def forward(p, pres, ent):
        h, out_ = {}, p[-1]
        for k in range(6):
            nk = len(mo.FIELDS[k])
            for u in range(4):
                g = mo.gain(pres[k], u)
                if g > 0:
                    b = mo.START[k] + u * mo.unit_size(k)
                    a = g * np.tanh(p[b + nk] + sum(p[b + i] * ent[k][c] for i, c in enumerate(mo.FIELDS[k])))
                    h[k, u] = (a, g, b)
                    out_ += p[b + nk + 1] * a
        return out_, h

    def follow(s, p, o, shape_, q, begin_at):
        ej = lambda k, n: mo.example(s, 0, (mo.hash4(s, 30 + k, n, 0) >> 32) % 20000)
        for m in range(20000):
            n = begin_at + m
            x = mo.example(s, 0, n)
            pres, ent = pres_and_inputs(s, o, shape_, q, n, n, x, ej)
            out_, h = forward(p, pres, ent)
            e = out_ - mo.goal(x)
            t = 0.05 * min(1.0, (20000 - m) / 5000)
            changes = [(len(p) - 1, e)]
            for (k, u), (a, g, b) in h.items():
                nk = len(mo.FIELDS[k])
                changes.append((b + nk + 1, e * a))
                if k < 5 and ent[k] is x:
                    d = e * p[b + nk + 1] * (g - a * a / g)
                    changes += [(b + i, d * x[c]) for i, c in enumerate(mo.FIELDS[k])] + [(b + nk, d)]
            for i, d in changes:
                p[i] -= t * d

    def precision(s, p, o, shape_, q):
        ej = lambda k, n: mo.example(s, 1, (mo.hash4(s, 40 + k, n, 0) >> 32) % 20000)
        y, out_ = [], []
        for n in range(20000):
            x = mo.example(s, 1, n)
            pres, ent = pres_and_inputs(s, o, shape_, q, n, 1000000 + n, x, ej)
            y.append(mo.goal(x))
            out_.append(forward(p, pres, ent)[0])
        return 1 - np.mean((np.array(out_) - y) ** 2) / np.var(y)

    for ap, shape_, o in ((0, 0, 7), (0, 1, 4), (0, 2, 7), (1, 0, 7), (1, 0, 0), (1, 1, 6), (1, 2, 7), (1, 2, 4)):
        s, q = random_.randrange(100, 200), random_.randrange(63)
        p = mo.initial_weights(s)
        follow(s, p, 8, 0, 63, 0)
        if ap:
            follow(s, p, o, shape_, q, 20000)
        v, w = precision(s, p, o, shape_, q), P[s, ap, shape_, o][q]
        worst = max(worst, abs(v - w))
        print(f"individuo {s}, aprende {ap}, forma {shape_}, octavos {o}, máscara {q}: {v:.9f} aquí, {w:.9f} guardado", flush=True)
    print(f"mayor diferencia {worst:.1e}")


def main(path_, pair):
    P, Q = read_in(path_), read_in(pair)
    S = sorted({k[0] for k in P})
    parts = lambda p: mi.shapley(p) / abs(mi.shapley(p)).sum()
    ref_f = np.array([mi.fca(P[s, 0, 2, 0])[0][2] for s in S])
    ref_s = np.array([parts(P[s, 0, 2, 0])[2] for s in S])
    print("== Quién se lleva el mapa sin aprender (Shapley, mediana de la parte de cada módulo): " + " ".join(mi.NAMES))
    for f, o, n in ((2, 0, "muerto"), (0, 7, "se equivoca 1/8 del tiempo"), (1, 7, "se calla 1/8 del tiempo"), (2, 7, "debilitada en 1/8")):
        for ap in (0, 1):
            print(f"   {n}, {'sigue aprendiendo' if ap else 'ya no aprende'}: " + " ".join(f"{x:+.2f}" for x in np.median([parts(P[s, ap, f, o]) for s in S], axis=0)))
    print("== Debilitada pareja: todas las unidades del módulo rinden menos")
    for ap in (0, 1):
        for o, n in ((4, "1/2"), (7, "1/8")):
            X = [Q[s, ap, 3, o] for s in S]
            r = np.array([np.ptp(x) for x in X])
            c = np.array([mi.fca(x)[0][2] for x in X])
            h = np.array([parts(x)[2] for x in X])
            print(f"   {'sigue aprendiendo' if ap else 'ya no aprende'}, nivel {n}: variación (mediana) {np.median(r):.4f}, bajo 0,005 en {(r < 0.005).sum()}; "
                  f"delata a fuerte en {((r >= 0.005) & (c >= ref_f / 2)).sum()} con contribución funcional y {((r >= 0.005) & (h >= ref_s / 2)).sum()} con Shapley")


if __name__ == "__main__":
    check(sys.argv[2]) if sys.argv[1] == "cotejo" else main(*sys.argv[1:3])
