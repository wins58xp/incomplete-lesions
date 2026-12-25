"""Referencia independiente del análisis de `modulos semillas` (INVESTIGACION.md, parte 6, control 9).

Lee modulos_resultados.csv, rehace los Shapley de los tres mapas, las interacciones y los
números de las predicciones, y los compara con modulos_q.csv (lo que calculó modulos.scar).
Como el CSV guarda 6 decimales, las diferencias de hasta ~1e-5 son de redondeo.

    python3 modulos_analisis.py [modulos_resultados.csv] [modulos_q.csv]
"""
import csv
import math
import sys
from itertools import combinations

N = 6
NOMBRES = ['par_1', 'par_2', 'fuerte', 'debil', 'general', 'ruido']
MAPAS = {'todo': 0, 'inter': 1, 'aten': 2}


def leer(ruta):
    mapas, curvas = {}, {}
    with open(ruta) as f:
        for r in csv.DictReader(f):
            v, s, mo = int(r['variante']), int(r['individuo']), int(r['momento'])
            med = [float(r[f'm{k}']) for k in range(4)]
            if r['tipo'] == 'curva':
                curvas[(v, s, int(r['modulo']), int(r['salud']), r['forma'], mo)] = med
            else:
                mapas[(v, s, MAPAS[r['tipo']], mo, int(r['mascara']))] = med
    return mapas, curvas


def shapley(mapas, v, s, mapa, mo, k, med):
    phi = 0.0
    for m in range(1 << N):
        if m >> k & 1:
            continue
        t = bin(m).count('1')
        w = math.factorial(t) * math.factorial(N - t - 1) / math.factorial(N)
        phi += w * (mapas[(v, s, mapa, mo, m | 1 << k)][med] - mapas[(v, s, mapa, mo, m)][med])
    return phi


def interaccion(mapas, v, s, mapa, mo, a, b, med):
    tot = 0.0
    for m in range(1 << N):
        if m >> a & 1 or m >> b & 1:
            continue
        t = bin(m).count('1')
        w = math.factorial(t) * math.factorial(N - t - 2) / math.factorial(N - 1)
        x = lambda mm: mapas[(v, s, mapa, mo, mm)][med]
        tot += w * (x(m | 1 << a | 1 << b) - x(m | 1 << a) - x(m | 1 << b) + x(m))
    return tot


def media(x):
    return sum(x) / len(x)


def desv(x):
    if len(x) < 2:
        return 0.0
    m = media(x)
    return math.sqrt(sum((a - m) ** 2 for a in x) / (len(x) - 1))


def firme(x):
    pos, neg = all(a > 0 for a in x), all(a < 0 for a in x)
    if not (pos or neg):
        return False
    return len(x) < 2 or abs(media(x)) > 2 * desv(x) / math.sqrt(len(x))


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else 'modulos_resultados.csv'
    ruta_q = sys.argv[2] if len(sys.argv) > 2 else 'modulos_q.csv'
    mapas, curvas = leer(ruta)
    sems = sorted({k[1] for k in mapas})
    completa = (1 << N) - 1
    q = {}
    for v in (1, 2):
        for mo in (0, 1):
            d = []
            for s in sems:
                base = shapley(mapas, v, s, 0, mo, 2, 2)
                ri = shapley(mapas, v, s, 1, mo, 2, 2) / base
                ra = shapley(mapas, v, s, 2, mo, 2, 2) / base
                d.append(ra - ri)
            q[f"q{1 + mo}_v{v}"] = d
    for k in range(N):
        for mo in (0, 1):
            for med in range(4):
                q[f"q3_{NOMBRES[k]}_m{mo}_med{med}"] = [
                    curvas[(1, s, k, 2, 'intermitente', mo)][med] - mapas[(1, s, 0, mo, completa ^ 1 << k)][med]
                    for s in sems]
    for v in (1, 2):
        for mo in (0, 1):
            q[f"ruido_v{v}_m{mo}"] = [
                curvas[(v, s, 5, 2, 'intermitente', mo)][0] - mapas[(v, s, 0, mo, completa ^ 1 << 5)][0]
                for s in sems]
    for mo in (0, 1):
        q[f"q5i_m{mo}"] = [shapley(mapas, 2, s, 1, mo, 5, 0) - shapley(mapas, 2, s, 0, mo, 5, 0) for s in sems]
        q[f"q5a_m{mo}"] = [shapley(mapas, 2, s, 2, mo, 5, 0) - shapley(mapas, 2, s, 0, mo, 5, 0) for s in sems]
    for v in (1, 2):
        q[f"q6_v{v}"] = [interaccion(mapas, v, s, 0, 0, 0, 1, 1) for s in sems]

    peor, distintos, redondeo, n = 0.0, [], [], 0
    with open(ruta_q) as f:
        for r in csv.DictReader(f):
            x = q[r['nombre']]
            n += 1
            peor = max(peor, abs(media(x) - float(r['media'])), abs(desv(x) - float(r['desviacion'])))
            mio = (sum(a < 0 for a in x), sum(a > 0 for a in x), 'true' if firme(x) else 'false')
            suyo = (int(r['negativos']), int(r['positivos']), r['firme'])
            if mio != suyo:
                # un valor que en el CSV quedó en 0 (|x| bajo 1e-6) puede tener otro signo en el
                # programa, que no redondea: eso es redondeo, no un error
                if any(abs(a) < 2e-6 for a in x):
                    redondeo.append(r['nombre'])
                else:
                    distintos.append((r['nombre'], mio, suyo))
    print(f"{n} números de las predicciones: diferencia máxima en media y desviación {peor:.2e}")
    print(f"conteos y 'firme' distintos: {len(distintos)} (y {len(redondeo)} por valores que el CSV redondea a 0)")
    for d in distintos:
        print("  ", d)
    print("OK" if peor < 1e-4 and not distintos else "REVISAR")


if __name__ == '__main__':
    main()
