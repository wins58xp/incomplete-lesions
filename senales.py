"""Parte 14: dopamina con señales distintas (INVESTIGACION.md).

    python3 senales.py      # lee corrida_senales/senales.csv; escribe informe_senales.txt y dos CSV

senales_medias.csv: por modelo y momento, la ganancia y la precisión con 0 a 4 dopamina vivas, y las
interacciones. senales_individuos.csv: por individuo, lo que dibuja la figura 11. Necesita numpy.
"""
import csv
import itertools
import math
import os

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
LECTURAS, SENALES, MOMENTOS = ("promedio", "suma"), ("igual", "canal", "asimetrica"), ("antes", "después")
PRECISION, GANANCIA, ERROR = 4, 7, 8
RESTO = 0b1110000          # relojes, valor y actores vivos
JUGADORES = ("dopamina_1", "dopamina_2", "dopamina_3", "dopamina_4", "relojes", "valor", "actores")


def leer():
    """V[lectura, señal, momento, individuo, combo, medida], y las huellas."""
    V, H = np.full((2, 3, 2, 20, 128, 9), np.nan), np.zeros((2, 3, 2, 20, 128), dtype=object)
    h = 14695981039346656037
    with open(os.path.join(AQUI, "corrida_senales", "senales.csv"), newline="") as f:
        for r in csv.DictReader(f):
            i = (LECTURAS.index(r["lectura"]), SENALES.index(r["senal"]), int(r["momento"]), int(r["semilla"]), int(r["combo"]))
            V[i] = [float(r[f"m{k}"]) for k in range(8)] + [float(r["error_valor"])]
            H[i] = r["huella"]
            h = ((h ^ int(r["huella"])) * 1099511628211) & (2 ** 64 - 1)
    return V, H, h


def referencia(carpeta, archivo):
    """Los mismos combos en las corridas de 4.096 lesiones: [momento, individuo, combo, medida]."""
    R, combo = np.full((2, 20, 128, 8), np.nan), {}
    for q in range(128):
        m = (q & 15) << 6 | (3 if q >> 4 & 1 else 0) | (60 if q >> 5 & 1 else 0) | (3072 if q >> 6 & 1 else 0)
        combo[str(m)] = q
    with open(os.path.join(AQUI, carpeta, archivo), newline="") as f:
        for r in csv.DictReader(f):
            if r["mascara"] in combo:
                R[int(r["momento"]), int(r["semilla"]), combo[r["mascara"]]] = [float(r[f"m{k}"]) for k in range(8)]
    return R


def shapley(v):
    """v[..., combo] -> phi[..., jugador]."""
    n = 7
    phi = np.zeros(v.shape[:-1] + (n,))
    for k, q in itertools.product(range(n), range(1 << n)):
        if not q >> k & 1:
            t = bin(q).count("1")
            phi[..., k] += math.factorial(t) * math.factorial(n - t - 1) / math.factorial(n) * (v[..., q | 1 << k] - v[..., q])
    return phi


def orden4(v):
    """Interacción de Shapley de las cuatro dopamina juntas (con los tres grupos como resto)."""
    n, s, total = 7, 4, 0
    for q in range(8):
        t = bin(q).count("1")
        w = math.factorial(t) * math.factorial(n - t - s) / math.factorial(n - s + 1)
        total = total + w * sum((-1) ** (4 - bin(d).count("1")) * v[..., q << 4 | d] for d in range(16))
    return total


def con_vivas(v, k):
    """Media sobre las lesiones que dejan k dopamina vivas, con lo demás sano."""
    return np.mean([v[..., RESTO | d] for d in range(16) if bin(d).count("1") == k], axis=0)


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


def main():
    V, H, h = leer()
    G, P = V[..., GANANCIA], V[..., PRECISION]
    L = [f"== Dopamina con señales distintas: {V[..., 0].size} experimentos, 6 modelos, 20 individuos", f"   huella de todo: {h}",
         f"   valores que no son números finitos: {int((~np.isfinite(V)).sum())}"]
    for i, (c, a) in enumerate((("corrida_20", "resultados_semillas.csv"), ("corrida_suma", "resultados_semillas_suma.csv"))):
        R = referencia(c, a)
        L.append(f"   control: la señal igual con la lectura {LECTURAS[i]} contra la corrida de 4.096 lesiones: "
                 f"mayor diferencia {np.nanmax(np.abs(R - V[i, 0, ..., :8])):.6f}, faltan {int(np.isnan(R).sum())}")
    nadie = [q for q in range(128) if q & 15 == 0]
    L.append("   control: antes de aprender y sin dopamina, las seis dan la misma huella: "
             + str(all(len(set(H[:, :, 0, i, q].ravel())) == 1 for i in range(20) for q in nadie)))
    L.append("   control: con las cuatro vivas, las dos lecturas dan la misma huella: "
             + str(bool((H[0][..., 15::16] == H[1][..., 15::16]).all())))
    sano = G[0, :, 0, :, 127]
    L.append("   circuito sano, ganancia media antes de aprender: " + ", ".join(f"{s} {x.mean():.3f}" for s, x in zip(SENALES, sano))
             + f"; difieren en menos de 0,02: {sano.mean(1).max() - sano.mean(1).min() < 0.02}")

    filas = []
    for med, nom in ((GANANCIA, "ganancia por ensayo"), (PRECISION, "precisión temporal"), (ERROR, "error del valor")):
        for mo in range(2):
            L.append(f"-- {nom} con 0 a 4 dopamina vivas y lo demás sano, lesión {MOMENTOS[mo]} de aprender (media de 20)")
            for i, s in itertools.product(range(2), range(3)):
                x = [con_vivas(V[i, s, mo, :, :, med], k).mean() for k in range(5)]
                L.append(f"   {LECTURAS[i]:8s} {SENALES[s]:10s} " + " ".join(f"{y:9.3f}" for y in x))
                filas.append([nom, LECTURAS[i], SENALES[s], MOMENTOS[mo]] + [f"{y:.6f}" for y in x])
    with open(os.path.join(AQUI, "senales_medias.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["medida", "lectura", "senal", "momento"] + [f"vivas_{k}" for k in range(5)])
        w.writerows(filas)

    L.append("-- quitar una sola dopamina: ganancia sana menos lesionada (media de 20), por región")
    for mo, i, s in itertools.product(range(2), range(2), range(3)):
        x = [(G[i, s, mo, :, 127] - G[i, s, mo, :, 127 ^ 1 << k]).mean() for k in range(4)]
        L.append(f"   {MOMENTOS[mo]:8s} {LECTURAS[i]:8s} {SENALES[s]:10s} " + " ".join(f"{y:7.3f}" for y in x))
    L.append("-- Shapley en el juego de 7, ganancia (media de 20): " + ", ".join(JUGADORES) + "; y suma de las 4 dopamina contra quitarlas juntas")
    phi, i4 = shapley(G), orden4(G)
    for mo, i, s in itertools.product(range(2), range(2), range(3)):
        f = phi[i, s, mo]
        g = G[i, s, mo, :, 127] - G[i, s, mo, :, RESTO]
        L.append(f"   {MOMENTOS[mo]:8s} {LECTURAS[i]:8s} {SENALES[s]:10s} " + " ".join(f"{y:7.3f}" for y in f.mean(0))
                 + f" | {f[:, :4].sum(1).mean():7.3f} contra {g.mean():.3f}")
    ef = np.abs(phi.sum(-1) - (G[..., 127] - G[..., 0])).max()
    L.append(f"   control de eficiencia bajo 1e-9: {ef < 1e-9}")
    L.append("-- interacción de orden 4 de las dopamina, ganancia")
    for mo, i, s in itertools.product(range(2), range(2), range(3)):
        L.append(f"   {MOMENTOS[mo]:8s} {LECTURAS[i]:8s} {SENALES[s]:10s} {signo(i4[i, s, mo])}")

    una = G[..., 127] - con_vivas(G, 3)                       # lo que cuesta perder una
    cuatro = G[..., 127] - G[..., RESTO]
    for i in range(2):
        d = [una[i, 1, 0] - una[i, 0, 0], una[i, 1, 1] - cuatro[i, 1, 1], i4[i, 1, 0] - i4[i, 0, 0]]
        nombres = ["D1. antes: perder una, por canal menos igual (se espera +)",
                   "D2. después, por canal: perder una menos perder las cuatro (se espera +)",
                   "D3. antes: interacción de orden 4, por canal menos igual (se espera +)"]
        ps = [p_signo(x) for x in d]
        L += ["", f"== {'RESPUESTAS' if i == 0 else 'LO MISMO, EXPLORATORIO'}: lectura {LECTURAS[i]}" + (" (Holm sobre 3)" if i == 0 else " (sin corregir)")]
        for n, x, p, q in zip(nombres, d, ps, holm(ps)):
            L.append(f"   {n}: {signo(x)}; p {p:.2g}" + (f", corregido {q:.2g}; se cumple: {bool(x.mean() > 0 and q < 0.05)}" if i == 0 else ""))
        a, b = una[i, 2, 0], i4[i, 2, 0]
        L.append(f"   D4. asimétrica, antes: perder una {signo(a)}; orden 4 negativa en {(b < 0).sum()} de 20"
                 + (f"; se cumple: {bool(abs(a.mean()) < 0.05 and (b < 0).sum() >= 17)}" if i == 0 else ""))
    L += ["", "== Después de ver el resultado (no confirmatorio, sin corregir): lectura promedio"]
    E = V[..., ERROR]
    for mo in range(2):
        a = (P[0, 1, mo, :, 127] - con_vivas(P[0, 1, mo], 3)) - (P[0, 0, mo, :, 127] - con_vivas(P[0, 0, mo], 3))
        L.append(f"   {MOMENTOS[mo]}: lo que baja la precisión temporal al perder una, por canal menos igual: {signo(a)}; p {p_signo(a):.2g}")
    a = con_vivas(E[0, 1, 1], 3) - E[0, 1, 1, :, RESTO]
    L.append(f"   después, por canal: error del valor al perder una menos al perder las cuatro: {signo(a)}; p {p_signo(a):.2g}")
    a = una[0, 1, 0] / cuatro[0, 1, 0]
    L.append(f"   antes, por canal: perder una cuesta el {100 * a.mean():.1f} % de lo que cuesta perder las cuatro")
    L.append("   antes: ganancia con una sola dopamina viva, según cuál (1 a 4): " + "; ".join(
        f"{SENALES[s]} " + " ".join(f"{G[0, s, 0, :, RESTO | 1 << k].mean():.3f}" for k in range(4)) for s in range(3)))
    a = G[0, 2, 0, :, RESTO | 1] - G[0, 2, 0, :, RESTO | 8]
    L.append(f"   antes, asimétrica: con solo la más optimista menos con solo la más pesimista: {signo(a)}; p {p_signo(a):.2g}")
    with open(os.path.join(AQUI, "senales_individuos.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lectura", "senal", "momento", "individuo"] + [f"{m}_vivas_{k}" for m in ("ganancia", "precision", "error") for k in range(5)] + ["orden_4"])
        for i, s, mo, n in itertools.product(range(2), range(3), range(2), range(20)):
            w.writerow([LECTURAS[i], SENALES[s], MOMENTOS[mo], n] + [f"{con_vivas(V[i, s, mo, n, :, med], k):.6f}" for med in (GANANCIA, PRECISION, ERROR) for k in range(5)]
                       + [f"{i4[i, s, mo, n]:.6f}"])
    texto = "\n".join(L) + "\n"
    with open(os.path.join(AQUI, "informe_senales.txt"), "w") as f:
        f.write(texto)
    print(texto, end="")


if __name__ == "__main__":
    main()
