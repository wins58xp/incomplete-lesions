"""Parte 13: salud continua, el reparto de Aumann-Shapley (INVESTIGACION.md).

    python3 continua.py                     # todo, con los archivos del repositorio
    python3 continua.py circuito            # solo la parte A (las rejillas ya corridas)

Escribe continua_circuito.csv y continua_modulos.csv (medias), continua_individuos.csv (lo que dibuja la
figura 10) e informe_continua.txt.

Reparto por tramos: la salud se parte en m tramos; en cada uno, el Shapley exacto con los ausentes al
nivel de abajo y los presentes al de arriba; se suman. Con m = 1 es el Shapley de todo o nada; cuando
m crece, el de Aumann-Shapley. Los Shapley se calculan aquí promediando todos los órdenes (no con la
fórmula de pesos por tamaño de modulos.scar): es una cuenta independiente. Necesita numpy.
"""
import csv
import itertools
import math
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
FORMAS = ("intermitente", "atenuada")
MOMENTOS = ("antes", "después")
GRUPOS = {"relojes": (0, 1), "valor": (2, 3, 4, 5), "dopamina": (6, 7, 8, 9), "actores": (10, 11)}
REGIONES = ("reloj_luz", "reloj_sonido", "valor_1", "valor_2", "valor_3", "valor_4",
            "dopamina_1", "dopamina_2", "dopamina_3", "dopamina_4", "actor_1", "actor_2")
MODULOS = ("par_1", "par_2", "fuerte", "debil", "general", "ruido")
PRECISION, GANANCIA = 4, 7


def shapley(v):
    """v[..., máscara, medida] -> phi[..., jugador, medida], promediando los n! órdenes."""
    n = int(math.log2(v.shape[-2]))
    phi = np.zeros(v.shape[:-2] + (n, v.shape[-1]))
    ordenes = list(itertools.permutations(range(n)))
    for orden in ordenes:
        m = 0
        for k in orden:
            phi[..., k, :] += v[..., m | 1 << k, :] - v[..., m, :]
            m |= 1 << k
    return phi / len(ordenes)


def p_signo(x):
    x = x[x != 0]
    n, k = len(x), min((x > 0).sum(), (x < 0).sum())
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def holm(ps):
    sal, mayor = [0.0] * len(ps), 0.0
    for i, j in enumerate(sorted(range(len(ps)), key=lambda j: ps[j])):
        mayor = max(mayor, min(1.0, (len(ps) - i) * ps[j]))
        sal[j] = mayor
    return sal


def signo(x):
    return f"media {x.mean():+.3f} ({x.min():+.3f} a {x.max():+.3f}), positivos {(x > 0).sum()} de {len(x)}"


# ---------- A: el circuito ----------

def rejillas():
    """V[grupo][forma, momento, individuo, salud de cada región del grupo..., medida], en cuartos."""
    V = {g: np.full((2, 2, 20) + (5,) * len(r) + (8,), np.nan) for g, r in GRUPOS.items()}
    for f, (carpeta, archivo, pre) in enumerate((("corrida_parciales", "parciales.csv", "R_"),
                                                 ("corrida_atenuadas", "atenuadas.csv", "Ra_"))):
        with open(os.path.join(AQUI, carpeta, archivo), newline="") as h:
            for r in csv.DictReader(h):
                if r["familia"].startswith(pre):
                    g = r["familia"][len(pre):]
                    s = tuple(int(r[f"s{k}"]) for k in GRUPOS[g])
                    assert all(int(r[f"s{k}"]) == 4 for k in range(12) if k not in GRUPOS[g])
                    V[g][(f, int(r["momento"]), int(r["semilla"])) + s] = [float(r[f"m{k}"]) for k in range(8)]
    assert not any(np.isnan(v).any() for v in V.values())
    return V


def por_tramos_rejilla(v, n, m):
    """phi por tramo, [tramo, forma, momento, individuo, región, medida]."""
    ancho = 4 // m
    sal = []
    for t in range(m):
        esquinas = [tuple(t * ancho + ancho * ((q >> k) & 1) for k in range(n)) for q in range(1 << n)]
        sal.append(shapley(np.stack([v[(slice(None),) * 3 + e] for e in esquinas], axis=-2)))
    return np.array(sal)


def circuito(L, ind):
    V = rejillas()
    T = {g: {m: por_tramos_rejilla(V[g], len(r), m) for m in (1, 2, 4)} for g, r in GRUPOS.items()}
    ef = max(np.abs(T[g][m].sum(axis=(0, 4)) - (V[g][(slice(None),) * 3 + (4,) * len(r)] -
                                             V[g][(slice(None),) * 3 + (0,) * len(r)])).max()
             for g, r in GRUPOS.items() for m in (1, 2, 4))
    L += ["== A. El circuito: reparto dentro de cada grupo, con el resto sano (20 individuos, m = 4)",
          f"   control de eficiencia bajo 1e-9: {ef < 1e-9}",
          "   control: todo o nada igual en las dos formas: "
          + str(all(np.array_equal(T[g][1][:, 0], T[g][1][:, 1]) for g in GRUPOS))]
    filas = []
    for g, reg in GRUPOS.items():
        for f, mo, i, med in itertools.product(range(2), range(2), range(len(reg)), range(8)):
            x = [T[g][1][0], T[g][2][1], T[g][2].sum(0), T[g][4].sum(0)] + list(T[g][4])
            filas.append([g, FORMAS[f], MOMENTOS[mo], REGIONES[reg[i]], med] +
                         [f"{y[f, mo, :, i, med].mean():.6f}" for y in x])
    with open(os.path.join(AQUI, "continua_circuito.csv"), "w", newline="") as h:
        w = csv.writer(h)
        w.writerow(["grupo", "forma", "momento", "region", "medida", "todo_o_nada", "mapa_2_4", "m2", "m4",
                    "tramo_0_1", "tramo_1_2", "tramo_2_3", "tramo_3_4"])
        w.writerows(filas)
    for med, nm in ((PRECISION, "precisión temporal"), (GANANCIA, "ganancia")):
        for mo in range(2):
            L.append(f"-- {nm}, lesión {MOMENTOS[mo]} de aprender (medias)")
            L.append("   región         todo o nada | intermitente: mapa 2/4  continua | atenuada: mapa 2/4  continua"
                     " | atenuada por tramo (0-1/4, 1/4-2/4, 2/4-3/4, 3/4-1)")
            for g, reg in GRUPOS.items():
                for i, k in enumerate(reg):
                    a = [T[g][1][0, 0, mo, :, i, med]] + [x for f in range(2) for x in (
                        T[g][2][1, f, mo, :, i, med], T[g][4][:, f, mo, :, i, med].sum(0))]
                    tr = T[g][4][:, 1, mo, :, i, med].mean(1)
                    L.append(f"   {REGIONES[k]:13s}  {a[0].mean():11.3f} | {a[1].mean():22.3f} {a[2].mean():9.3f} |"
                             f" {a[3].mean():18.3f} {a[4].mean():9.3f} | " + " ".join(f"{x:6.3f}" for x in tr))
    for med, nm in ((PRECISION, "precisión temporal"), (GANANCIA, "ganancia")):
        d = max(np.abs(T[g][4].sum(0) - T[g][2].sum(0))[..., med].mean() for g in GRUPOS)
        L.append(f"   m = 4 contra m = 2 en la {nm}: la mayor diferencia media de un grupo es {d:.3f}")
    v = T["valor"]
    L.append("-- Después de ver el resultado (no confirmatorio): la continua contra la de todo o nada, precisión temporal")
    for mo in range(2):
        for f in range(2):
            c, s = v[4][:, f, mo, :, :, PRECISION].sum(0), v[1][0, f, mo, :, :, PRECISION]
            L.append(f"   {FORMAS[f]}, lesión {MOMENTOS[mo]} de aprender: distancia al mapa de todo o nada (suma de |diferencias| de las "
                     f"4 de valor) {np.abs(c - s).sum(1).mean():.3f}")
            for i in (2, 3):
                d = c[:, i] - s[:, i]
                L.append(f"      {REGIONES[2 + i]}: {signo(d)}; p sin corregir {p_signo(d):.2g}")
    for f, mo, s, i in itertools.product(range(2), range(2), range(20), range(4)):
        ind.append(["circuito", FORMAS[f], MOMENTOS[mo], REGIONES[2 + i], s] + [f"{x[f, mo, s, i, PRECISION]:.6f}" for x in
                   [v[1][0], v[2][1], v[4].sum(0)] + list(v[4])])
    v3 = v[4][:, 1, 0, :, 2, PRECISION].sum(0) - 0.5 * v[1][0, 1, 0, :, 2, PRECISION]
    v4 = v[4][:, 0, 0, :, 3, PRECISION].sum(0) - v[2][1, 0, 0, :, 3, PRECISION]
    return v3, v4


# ---------- B: la red de módulos ----------

def leer_modulos():
    """V[ancho][forma, momento, individuo, tramo, máscara, medida], la huella de todo y las copias."""
    V = {a: np.full((2, 2, 20, 8 // a, 64, 4), np.nan) for a in (8, 4, 2, 1)}
    copias, malas, h = {}, 0, 14695981039346656037
    with open(os.path.join(AQUI, "corrida_continua", "modulos_continua.csv"), newline="") as arch:
        for r in csv.DictReader(arch):
            a, b, q, f = int(r["ancho"]), int(r["abajo"]), int(r["mascara"]), FORMAS.index(r["forma"])
            i, mo = int(r["individuo"]), int(r["momento"])
            V[a][f, mo, i, b // a, q] = [float(r[f"m{k}"]) for k in range(4)]
            h = ((h ^ int(r["huella"])) * 1099511628211) & (2 ** 64 - 1)
            salud = tuple(b + a * ((q >> k) & 1) for k in range(6))
            clave = (i, mo, salud, -1 if set(salud) <= {0, 8} else f)   # todo o nada: la forma da igual
            malas += copias.setdefault(clave, r["huella"]) != r["huella"]
    assert not any(np.isnan(v).any() for v in V.values())
    return V, h, len(copias), malas


def modulos(L, ind):
    V, h, distintos, malas = leer_modulos()
    T = {8 // a: np.moveaxis(shapley(v), 3, 0) for a, v in V.items()}   # [tramo, forma, momento, ind, módulo, medida]
    total = V[8][:, :, :, 0, 63] - V[8][:, :, :, 0, 0]                  # [forma, momento, ind, medida]
    ef = max(np.abs(t.sum(axis=(0, 4)) - total).max() for t in T.values())
    n = sum(v[..., 0].size for v in V.values())
    L += ["", f"== B. La red de módulos: {n} experimentos ({distintos} distintos), 20 individuos",
          f"   huella de todo: {h}",
          f"   control: copias del mismo experimento con distinta huella: {malas}",
          f"   control de eficiencia bajo 1e-8 (los CSV tienen 9 decimales): {ef < 1e-8}"]
    # contra lo ya publicado
    dif = 0.0
    with open(os.path.join(AQUI, "corrida_modulos", "modulos_shapley.csv"), newline="") as arch:
        for r in csv.DictReader(arch):
            if r["variante"] == "1":
                ma = int(r["mapa"])
                aqui = T[1][0, 0] if ma == 0 else T[2][1, ma - 1]
                dif = max(dif, abs(float(r["shapley"]) - aqui[int(r["momento"]), int(r["individuo"]),
                                                              MODULOS.index(r["modulo"]), int(r["medida"])]))
    L.append(f"   control: contra los Shapley publicados (todo o nada y los dos mapas a 2/4): mayor diferencia {dif:.6f}")
    # contra los de SCAR
    d2 = 0.0
    with open(os.path.join(AQUI, "corrida_continua", "modulos_continua_shapley.csv"), newline="") as arch:
        for r in csv.DictReader(arch):
            a = int(r["ancho"])
            d2 = max(d2, abs(float(r["shapley"]) - T[8 // a][int(r["abajo"]) // a, FORMAS.index(r["forma"]), int(r["momento"]),
                                                       int(r["individuo"]), MODULOS.index(r["modulo"]), int(r["medida"])]))
    L.append(f"   control: contra los Shapley por tramo de modulos.scar, diferencia bajo 1e-8: {d2 < 1e-8}")
    S = {m: t.sum(0) for m, t in T.items()}
    conv = {m: np.abs(S[8] - S[m]).mean() for m in (1, 2, 4)}
    L.append("   convergencia, diferencia media con m = 8: " + ", ".join(f"m = {m}: {x:.4f}" for m, x in conv.items())
             + f"; m = 4 bajo 0,02: {conv[4] < 0.02}")
    nm = ("precisión total", "precisión en a y b", "precisión en c", "precisión en d")
    filas = []
    for f, mo, k, med in itertools.product(range(2), range(2), range(6), range(4)):
        filas.append([FORMAS[f], MOMENTOS[mo], MODULOS[k], med] + [f"{x[f, mo, :, k, med].mean():.6f}" for x in
                     [T[1][0], T[2][1], S[2], S[4], S[8]] + list(T[8])])
    with open(os.path.join(AQUI, "continua_modulos.csv"), "w", newline="") as arch:
        w = csv.writer(arch)
        w.writerow(["forma", "momento", "modulo", "medida", "todo_o_nada", "mapa_2_4", "m2", "m4", "m8"] +
                   [f"tramo_{t}_8" for t in range(8)])
        w.writerows(filas)
    for med in range(4):
        for mo in range(2):
            L.append(f"-- {nm[med]}, lesión {MOMENTOS[mo]} de aprender (medias)")
            L.append("   módulo    todo o nada | intermitente: mapa 2/4  continua | atenuada: mapa 2/4  continua")
            for k in range(6):
                L.append(f"   {MODULOS[k]:8s}  {T[1][0, 0, mo, :, k, med].mean():11.3f} | {T[2][1, 0, mo, :, k, med].mean():22.3f} "
                         f"{S[8][0, mo, :, k, med].mean():9.3f} | {T[2][1, 1, mo, :, k, med].mean():18.3f} {S[8][1, mo, :, k, med].mean():9.3f}")
    L.append("-- dónde está el valor de `fuerte` (precisión en c, antes de aprender): lo que suma cada octavo de salud")
    for f in range(2):
        L.append(f"   {FORMAS[f]:12s} " + " ".join(f"{x:6.3f}" for x in T[8][:, f, 0, :, 2, 2].mean(1)))
    bajo = T[8][:2, :, 0, :, 2, 2].sum(0) / S[8][:, 0, :, 2, 2]
    L.append(f"   parte bajo 1/4 de salud: intermitente {bajo[0].mean():.3f}, atenuada {bajo[1].mean():.3f}")
    for f, mo, s in itertools.product(range(2), range(2), range(20)):
        ind.append(["modulos", FORMAS[f], MOMENTOS[mo], "fuerte", s] + [f"{x[f, mo, s, 2, 2]:.6f}" for x in
                   [T[1][0], T[2][1], S[8]] + list(T[8])])
    # T1
    d = S[8][0, 1, :, :, 0] - T[1][0, 0, 1, :, :, 0]
    ps = holm([p_signo(d[:, k]) for k in range(6)])
    L.append("-- T1. Después de aprender, intermitente, precisión total: continua menos todo o nada")
    for k in range(6):
        L.append(f"   {MODULOS[k]:8s} {signo(d[:, k])}; p (Holm, 6) = {ps[k]:.3f}")
    L.append(f"   T1 se cumple: {bool((np.abs(d.mean(0)) < 0.02).all() and min(ps) >= 0.05)}")
    # X1
    def dist(a):
        return np.abs(a[1] - a[0])[0, :, :, 0].sum(1) / total[0, 0, :, 0]
    dc, d24 = dist(S[8]), dist(T[2][1])
    L.append("-- X1 (exploratoria). Distancia entre los mapas atenuado e intermitente, precisión total, antes de aprender")
    L.append(f"   a 2/4: {d24.mean():.3f}; continua: {dc.mean():.3f}; diferencia {signo(dc - d24)}; p sin corregir {p_signo(dc - d24):.2g}")
    # después de ver el resultado
    L.append("-- Después de ver el resultado (no confirmatorio)")
    L.append("   convergencia, |m = 8 menos m = 4| media, por medida (antes / después de aprender): " + "; ".join(
        f"{nm[med]} {np.abs(S[8] - S[4])[:, 0, :, :, med].mean():.3f} / {np.abs(S[8] - S[4])[:, 1, :, :, med].mean():.3f}" for med in range(4)))
    # T1: la extensión multilineal exacta, evaluada en los mismos tramos, contra lo medido
    esquina = V[8][0, 1, :, 0, :, 0]                                     # [individuo, máscara]
    bits = (np.arange(64)[:, None] >> np.arange(6)) & 1
    teo = np.zeros((20, 8, 64, 1))
    for t, q in itertools.product(range(8), range(64)):
        h_ = (t + bits[q]) / 8
        teo[:, t, q, 0] = esquina @ np.where(bits == 1, h_, 1 - h_).prod(1)
    st = shapley(teo).sum(1)[:, :, 0]
    L.append(f"   T1: Owen en los mismos 8 tramos contra Shapley, sin azar: mayor diferencia {np.abs(st - T[1][0, 0, 1, :, :, 0]).max():.4f}")
    L.append("   T1: media / error estándar de lo medido menos Shapley: " + ", ".join(
        f"{MODULOS[k]} {d[:, k].mean() / (d[:, k].std(ddof=1) / 20 ** 0.5):+.1f}" for k in range(6)))
    for mo in range(2):
        L.append(f"   distancia al mapa de todo o nada (como en X1), precisión total, {MOMENTOS[mo]} de aprender: " + "; ".join(
            f"{FORMAS[f]} {(np.abs(S[8] - S[1])[f, mo, :, :, 0].sum(1) / total[f, mo, :, 0]).mean():.3f}" for f in range(2)))
    return bajo[1] - bajo[0]


def main():
    L, ind = [], []
    v1, v2 = circuito(L, ind)
    nombres = ["V1. valor_3, atenuada: continua menos la mitad de todo o nada (se espera +)",
               "V2. valor_4, intermitente: continua menos mapa a 2/4 (se espera -)"]
    series, esperado = [v1, v2], [1, -1]
    solo = len(sys.argv) > 1 and sys.argv[1] == "circuito"
    if not solo:
        series.append(modulos(L, ind))
        nombres.append("V3. fuerte: parte bajo 1/4, atenuada menos intermitente (se espera +)")
        esperado.append(1)
    ps = [p_signo(x) for x in series]
    pc = holm(ps)
    L += ["", "== RESPUESTAS" + (" (faltan los módulos: sin corregir)" if solo else " (Holm sobre 3)")]
    for nom, x, e, p, q in zip(nombres, series, esperado, ps, pc):
        L.append(f"   {nom}: {signo(x)}; p {p:.2g}" + ("" if solo else f", corregido {q:.2g}; se cumple: {bool(x.mean() * e > 0 and q < 0.05)}"))
    texto = "\n".join(L) + "\n"
    if not solo:
        with open(os.path.join(AQUI, "informe_continua.txt"), "w") as h:
            h.write(texto)
        with open(os.path.join(AQUI, "continua_individuos.csv"), "w", newline="") as h:
            w = csv.writer(h)
            w.writerow(["sistema", "forma", "momento", "jugador", "individuo", "todo_o_nada", "mapa_2_4", "continua"] +
                       [f"tramo_{t}" for t in range(8)])
            w.writerows(r + [""] * (16 - len(r)) for r in ind)
    print(texto, end="")


if __name__ == "__main__":
    main()
