"""Referencia independiente del análisis de `tercero semillas` (INVESTIGACION.md, parte 9, sección 6).

Lee tercero_resultados.csv, recalcula los Shapley exactos (10 módulos, 1.024 combinaciones) y las
predicciones A a E con la prueba del signo y Holm, sin usar tercero_shapley.csv. Tiene que dar
los mismos números que imprime SCAR.

    python3 third_analysis.py [carpeta]            # la parte 9 (tercero_resultados.csv, MC y TD)
    python3 third_analysis.py carpeta tercero2     # la sección 12 de la parte 9 (tercero2_resultados.csv, solo MC;
                                                     # Holm sobre A, C y D: INVESTIGACION.md, parte 9, sección 12)
    python3 third_analysis.py carpeta niveles      # la sección 13 de la parte 9 (tercero2_resultados.csv y
                                                     # tercero2_niveles_resultados.csv: N1 y N2, sección 13)
"""
import csv
import os
import sys
from math import comb, factorial

N_MOD = 10
N_MASC = 1 << N_MOD
COMPLETE = N_MASC - 1
RULES = ("MC", "TD")
MAPS = ("todo", "inter", "aten")


def p_sign(v):
    pos = sum(x > 0 for x in v)
    neg = sum(x < 0 for x in v)
    n = pos + neg
    if n == 0:
        return 1.0
    k = min(pos, neg)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def holm(ps):
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    aj = [0.0] * m
    previous = 0.0
    for r, i in enumerate(order):
        previous = max(previous, min(1.0, (m - r) * ps[i]))
        aj[i] = previous
    return aj


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    prefix = sys.argv[2] if len(sys.argv) > 2 else "tercero"
    v = {}
    individuals = set()
    files = ["tercero2", "tercero2_niveles"] if prefix == "niveles" else [prefix]
    for arch in files:
        with open(os.path.join(folder, arch + "_resultados.csv"), newline="") as f:
            for r in csv.DictReader(f):
                s = int(r["individuo"])
                individuals.add(s)
                v[(r["regla"], s, r["mapa"], int(r["momento"]), int(r["mascara"]))] = float(r["m0"])
    individuals = sorted(individuals)
    weights = [factorial(t) * factorial(N_MOD - t - 1) / factorial(N_MOD) for t in range(N_MOD)]
    bits = [bin(m).count("1") for m in range(N_MASC)]

    def phi(rule, s, map_, mo, k):
        tot = 0.0
        for m in range(N_MASC):
            if not (m >> k) & 1:
                tot += weights[bits[m]] * (v[(rule, s, map_, mo, m | (1 << k))] - v[(rule, s, map_, mo, m)])
        return tot

    if prefix == "niveles":
        def med(x):
            return sum(x) / len(x)

        def a_of(s, inter, aten, mo):
            st = si = sa = 0.0
            for k in range(N_MOD):
                ft = phi("MC", s, "todo", mo, k)
                if ft > 0.0:
                    st += ft
                    si += phi("MC", s, inter, mo, k)
                    sa += phi("MC", s, aten, mo, k)
            return (sa - si) / st if st > 0.0 else 0.0
        a1 = [a_of(s, "inter1", "aten1", 0) for s in individuals]
        a2 = [a_of(s, "inter", "aten", 0) for s in individuals]
        a3 = [a_of(s, "inter3", "aten3", 0) for s in individuals]
        dif = [x - y for x, y in zip(a1, a3)]
        aj = holm([p_sign(a1), p_sign(a3)])
        print(f"Referencia en Python del punto 5 ({len(individuals)} individuos, solo MC)")
        for name_, a in (("1/4", a1), ("2/4", a2), ("3/4", a3)):
            print(f"   A a {name_}: media {med(a):.4f}, negativos {sum(x < 0 for x in a)}, p {p_sign(a):.6f}")
        print(f"p corregidos (1/4, 3/4): {aj[0]:.6f} {aj[1]:.6f}")
        print(f"N1 a 1/4: {med(a1) < -0.05 and aj[0] < 0.05}   N1 a 3/4: {med(a3) < -0.05 and aj[1] < 0.05}   "
              f"N2: A(1/4) - A(3/4) media {med(dif):.4f}, p sin corregir {p_sign(dif):.6f}")
        return

    res = {}
    rules = RULES if prefix == "tercero" else ("MC",)
    for rule in rules:
        a = {0: [], 1: []}
        c, d = [], []
        for s in individuals:
            for mo in (0, 1):
                st = si = sa = 0.0
                for k in range(N_MOD):
                    ft = phi(rule, s, "todo", mo, k)
                    if ft > 0.0:
                        st += ft
                        si += phi(rule, s, "inter", mo, k)
                        sa += phi(rule, s, "aten", mo, k)
                a[mo].append((sa - si) / st if st > 0.0 else 0.0)
            fts = [phi(rule, s, "todo", 0, k) for k in range(N_MOD)]
            smaller = sorted(range(N_MOD), key=lambda k: (fts[k], k))[:3]
            c.append(sum(v[(rule, s, "inter", 0, COMPLETE ^ (1 << k))] - v[(rule, s, "todo", 0, COMPLETE ^ (1 << k))]
                         for k in smaller) / 3.0)
            d.append(sum(phi(rule, s, "inter", 0, k) - fts[k] for k in smaller) / 3.0)
        res[rule] = (a[0], a[1], c, d)

    def med(x):
        return sum(x) / len(x)

    if prefix != "tercero":
        a0, a1, c, d = res["MC"]
        aj = holm([p_sign(a0), p_sign(c), p_sign(d)])
        print(f"Referencia en Python del análisis ({len(individuals)} individuos, solo MC)")
        print(f"   A antes: media {med(a0):.4f}, negativos {sum(x < 0 for x in a0)}, p {p_sign(a0):.6f}")
        print(f"   B después: media {med(a1):.4f}")
        print(f"   C: media {med(c):.4f}, negativos {sum(x < 0 for x in c)}, p {p_sign(c):.6f}")
        print(f"   D: media {med(d):.4f}, negativos {sum(x < 0 for x in d)}, p {p_sign(d):.6f}")
        print("p corregidos (A, C, D): " + " ".join(f"{x:.6f}" for x in aj))
        print(f"A, MC: {med(a0) < -0.05 and aj[0] < 0.05}   B: {abs(med(a1)) < 0.5 * abs(med(a0))}   "
              f"C, MC (no): {not (med(c) < -0.005 and aj[1] < 0.05)}   D, MC (no): {not (med(d) > 0.0 and aj[2] < 0.05)}")
        return

    ps = [p_sign(res["MC"][0]), p_sign(res["TD"][0]), p_sign(res["MC"][2]), p_sign(res["TD"][2]),
          p_sign(res["MC"][3]), p_sign(res["TD"][3])]
    aj = holm(ps)
    print(f"Referencia en Python del análisis ({len(individuals)} individuos)")
    for i, rule in enumerate(RULES):
        a0, a1, c, d = res[rule]
        print(f"-- {rule}")
        print(f"   A antes: media {med(a0):.4f}, negativos {sum(x < 0 for x in a0)}, p {p_sign(a0):.6f}")
        print(f"   B después: media {med(a1):.4f}")
        print(f"   C: media {med(c):.4f}, negativos {sum(x < 0 for x in c)}, p {p_sign(c):.6f}")
        print(f"   D: media {med(d):.4f}, negativos {sum(x < 0 for x in d)}, p {p_sign(d):.6f}")
    print("p corregidos (A MC, A TD, C MC, C TD, D MC, D TD): " + " ".join(f"{x:.6f}" for x in aj))
    print(f"A, MC: {med(res['MC'][0]) < -0.05 and aj[0] < 0.05}   A, TD: {med(res['TD'][0]) < -0.05 and aj[1] < 0.05}")
    print(f"C, TD: {med(res['TD'][2]) < -0.005 and aj[3] < 0.05}   C, MC (no): {not (med(res['MC'][2]) < -0.005 and aj[2] < 0.05)}")
    print(f"D, TD: {med(res['TD'][3]) > 0.0 and aj[5] < 0.05}   D, MC (no): {not (med(res['MC'][3]) > 0.0 and aj[4] < 0.05)}")
    for rule in RULES:
        b = abs(med(res[rule][1])) < 0.5 * abs(med(res[rule][0]))
        print(f"B, {rule}: {b}")


if __name__ == "__main__":
    main()
