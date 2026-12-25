"""Referencia independiente del análisis de `tercero semillas` (INVESTIGACION.md, parte 9, sección 6).

Lee tercero_resultados.csv, recalcula los Shapley exactos (10 módulos, 1.024 combinaciones) y las
predicciones A a E con la prueba del signo y Holm, sin usar tercero_shapley.csv. Tiene que dar
los mismos números que imprime SCAR.

    python3 tercero_analisis.py [carpeta]            # la parte 9 (tercero_resultados.csv, MC y TD)
    python3 tercero_analisis.py carpeta tercero2     # la sección 12 de la parte 9 (tercero2_resultados.csv, solo MC;
                                                     # Holm sobre A, C y D: INVESTIGACION.md, parte 9, sección 12)
    python3 tercero_analisis.py carpeta niveles      # la sección 13 de la parte 9 (tercero2_resultados.csv y
                                                     # tercero2_niveles_resultados.csv: N1 y N2, sección 13)
"""
import csv
import os
import sys
from math import comb, factorial

N_MOD = 10
N_MASC = 1 << N_MOD
COMPLETA = N_MASC - 1
REGLAS = ("MC", "TD")
MAPAS = ("todo", "inter", "aten")


def p_signo(v):
    pos = sum(x > 0 for x in v)
    neg = sum(x < 0 for x in v)
    n = pos + neg
    if n == 0:
        return 1.0
    k = min(pos, neg)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def holm(ps):
    m = len(ps)
    orden = sorted(range(m), key=lambda i: ps[i])
    aj = [0.0] * m
    previo = 0.0
    for r, i in enumerate(orden):
        previo = max(previo, min(1.0, (m - r) * ps[i]))
        aj[i] = previo
    return aj


def main():
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    prefijo = sys.argv[2] if len(sys.argv) > 2 else "tercero"
    v = {}
    individuos = set()
    archivos = ["tercero2", "tercero2_niveles"] if prefijo == "niveles" else [prefijo]
    for arch in archivos:
        with open(os.path.join(carpeta, arch + "_resultados.csv"), newline="") as f:
            for r in csv.DictReader(f):
                s = int(r["individuo"])
                individuos.add(s)
                v[(r["regla"], s, r["mapa"], int(r["momento"]), int(r["mascara"]))] = float(r["m0"])
    individuos = sorted(individuos)
    pesos = [factorial(t) * factorial(N_MOD - t - 1) / factorial(N_MOD) for t in range(N_MOD)]
    bits = [bin(m).count("1") for m in range(N_MASC)]

    def phi(regla, s, mapa, mo, k):
        tot = 0.0
        for m in range(N_MASC):
            if not (m >> k) & 1:
                tot += pesos[bits[m]] * (v[(regla, s, mapa, mo, m | (1 << k))] - v[(regla, s, mapa, mo, m)])
        return tot

    if prefijo == "niveles":
        def med(x):
            return sum(x) / len(x)

        def a_de(s, inter, aten, mo):
            st = si = sa = 0.0
            for k in range(N_MOD):
                ft = phi("MC", s, "todo", mo, k)
                if ft > 0.0:
                    st += ft
                    si += phi("MC", s, inter, mo, k)
                    sa += phi("MC", s, aten, mo, k)
            return (sa - si) / st if st > 0.0 else 0.0
        a1 = [a_de(s, "inter1", "aten1", 0) for s in individuos]
        a2 = [a_de(s, "inter", "aten", 0) for s in individuos]
        a3 = [a_de(s, "inter3", "aten3", 0) for s in individuos]
        dif = [x - y for x, y in zip(a1, a3)]
        aj = holm([p_signo(a1), p_signo(a3)])
        print(f"Referencia en Python del punto 5 ({len(individuos)} individuos, solo MC)")
        for nombre, a in (("1/4", a1), ("2/4", a2), ("3/4", a3)):
            print(f"   A a {nombre}: media {med(a):.4f}, negativos {sum(x < 0 for x in a)}, p {p_signo(a):.6f}")
        print(f"p corregidos (1/4, 3/4): {aj[0]:.6f} {aj[1]:.6f}")
        print(f"N1 a 1/4: {med(a1) < -0.05 and aj[0] < 0.05}   N1 a 3/4: {med(a3) < -0.05 and aj[1] < 0.05}   "
              f"N2: A(1/4) - A(3/4) media {med(dif):.4f}, p sin corregir {p_signo(dif):.6f}")
        return

    res = {}
    reglas = REGLAS if prefijo == "tercero" else ("MC",)
    for regla in reglas:
        a = {0: [], 1: []}
        c, d = [], []
        for s in individuos:
            for mo in (0, 1):
                st = si = sa = 0.0
                for k in range(N_MOD):
                    ft = phi(regla, s, "todo", mo, k)
                    if ft > 0.0:
                        st += ft
                        si += phi(regla, s, "inter", mo, k)
                        sa += phi(regla, s, "aten", mo, k)
                a[mo].append((sa - si) / st if st > 0.0 else 0.0)
            fts = [phi(regla, s, "todo", 0, k) for k in range(N_MOD)]
            menores = sorted(range(N_MOD), key=lambda k: (fts[k], k))[:3]
            c.append(sum(v[(regla, s, "inter", 0, COMPLETA ^ (1 << k))] - v[(regla, s, "todo", 0, COMPLETA ^ (1 << k))]
                         for k in menores) / 3.0)
            d.append(sum(phi(regla, s, "inter", 0, k) - fts[k] for k in menores) / 3.0)
        res[regla] = (a[0], a[1], c, d)

    def med(x):
        return sum(x) / len(x)

    if prefijo != "tercero":
        a0, a1, c, d = res["MC"]
        aj = holm([p_signo(a0), p_signo(c), p_signo(d)])
        print(f"Referencia en Python del análisis ({len(individuos)} individuos, solo MC)")
        print(f"   A antes: media {med(a0):.4f}, negativos {sum(x < 0 for x in a0)}, p {p_signo(a0):.6f}")
        print(f"   B después: media {med(a1):.4f}")
        print(f"   C: media {med(c):.4f}, negativos {sum(x < 0 for x in c)}, p {p_signo(c):.6f}")
        print(f"   D: media {med(d):.4f}, negativos {sum(x < 0 for x in d)}, p {p_signo(d):.6f}")
        print("p corregidos (A, C, D): " + " ".join(f"{x:.6f}" for x in aj))
        print(f"A, MC: {med(a0) < -0.05 and aj[0] < 0.05}   B: {abs(med(a1)) < 0.5 * abs(med(a0))}   "
              f"C, MC (no): {not (med(c) < -0.005 and aj[1] < 0.05)}   D, MC (no): {not (med(d) > 0.0 and aj[2] < 0.05)}")
        return

    ps = [p_signo(res["MC"][0]), p_signo(res["TD"][0]), p_signo(res["MC"][2]), p_signo(res["TD"][2]),
          p_signo(res["MC"][3]), p_signo(res["TD"][3])]
    aj = holm(ps)
    print(f"Referencia en Python del análisis ({len(individuos)} individuos)")
    for i, regla in enumerate(REGLAS):
        a0, a1, c, d = res[regla]
        print(f"-- {regla}")
        print(f"   A antes: media {med(a0):.4f}, negativos {sum(x < 0 for x in a0)}, p {p_signo(a0):.6f}")
        print(f"   B después: media {med(a1):.4f}")
        print(f"   C: media {med(c):.4f}, negativos {sum(x < 0 for x in c)}, p {p_signo(c):.6f}")
        print(f"   D: media {med(d):.4f}, negativos {sum(x < 0 for x in d)}, p {p_signo(d):.6f}")
    print("p corregidos (A MC, A TD, C MC, C TD, D MC, D TD): " + " ".join(f"{x:.6f}" for x in aj))
    print(f"A, MC: {med(res['MC'][0]) < -0.05 and aj[0] < 0.05}   A, TD: {med(res['TD'][0]) < -0.05 and aj[1] < 0.05}")
    print(f"C, TD: {med(res['TD'][2]) < -0.005 and aj[3] < 0.05}   C, MC (no): {not (med(res['MC'][2]) < -0.005 and aj[2] < 0.05)}")
    print(f"D, TD: {med(res['TD'][3]) > 0.0 and aj[5] < 0.05}   D, MC (no): {not (med(res['MC'][3]) > 0.0 and aj[4] < 0.05)}")
    for regla in REGLAS:
        b = abs(med(res[regla][1])) < 0.5 * abs(med(res[regla][0]))
        print(f"B, {regla}: {b}")


if __name__ == "__main__":
    main()
