"""Parte 7 de INVESTIGACION.md: prueba del signo y Holm-Bonferroni sobre lo ya corrido.

    python3 estadistica.py

Lee solo archivos del repositorio. Escribe estadistica.csv (una fila por celda) e
informe_estadistica.txt. No usa bibliotecas fuera de la estándar.
"""
import csv
import os
import re
from collections import defaultdict
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
REGIONES = ["reloj_luz", "reloj_sonido", "valor_1", "valor_2", "valor_3", "valor_4",
            "dopamina_1", "dopamina_2", "dopamina_3", "dopamina_4", "actor_1", "actor_2"]
MODULOS = ["par_1", "par_2", "fuerte", "debil", "general", "ruido"]
GANANCIA, PRECISION = 7, 4
ALFA = 0.05


def ruta(*p):
    return os.path.join(AQUI, *p)


def leer(*p):
    with open(ruta(*p), newline="") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------ la prueba del signo
def p_signo(pos, neg):
    """Bilateral exacta: p = mín(1, 2 P(X <= k)), X ~ Bin(n, 1/2), k = el signo menos frecuente."""
    n = pos + neg
    if n == 0:
        return 1.0
    k = min(pos, neg)
    cola = sum(comb(n, i) for i in range(k + 1))
    return min(1.0, 2 * cola / 2 ** n)


def holm(ps):
    """Devuelve, para cada p, si sobrevive a Holm-Bonferroni con ALFA, y el p ajustado."""
    m = len(ps)
    orden = sorted(range(m), key=lambda i: ps[i])
    ajust = [0.0] * m
    previo = 0.0
    for rango, i in enumerate(orden):
        a = min(1.0, (m - rango) * ps[i])
        previo = max(previo, a)  # monótono
        ajust[i] = previo
    return [a <= ALFA for a in ajust], ajust


# ------------------------------------------------------------ las celdas
celdas = {}  # (familia, nombre) -> lista de 20 valores (o conteos)
conteos = {}  # (familia, nombre) -> (pos, neg) cuando solo hay conteos


def agregar(familia, nombre, valores):
    clave = (familia, nombre)
    assert clave not in celdas, clave
    celdas[clave] = valores


def por_semilla(filas, clave_fn, valor_fn, semilla="semilla"):
    d = defaultdict(dict)
    for r in filas:
        d[clave_fn(r)][int(r[semilla])] = valor_fn(r)
    return {k: [v[i] for i in sorted(v)] for k, v in d.items()}


def mapas_circuito(pref, carpeta, arch_shapley, arch_grupos, arch_inter, arch_owen, arch_informe):
    s = leer(carpeta, arch_shapley) if carpeta else leer(arch_shapley)
    for col, fam in (("shapley", "shapley"), ("lesion_sola", "lesion_sola")):
        for k, v in por_semilla(s, lambda r: f"{r['region']}|m{r['medida']}|mom{r['momento']}",
                                lambda r, c=col: float(r[c])).items():
            agregar(pref + fam, k, v)
    g = leer(carpeta, arch_grupos)
    for col in ("lesion_grupo", "shapley_grupo", "suma_shapley_regiones"):
        for k, v in por_semilla(g, lambda r, c=col: f"{c}|{r['grupo']}|m{r['medida']}|mom{r['momento']}",
                                lambda r, c=col: float(r[c])).items():
            agregar(pref + "grupos", k, v)
    it = leer(carpeta, arch_inter)
    for k, v in por_semilla(it, lambda r: f"{r['tipo']}|{r['a']}|{r['b']}|m{r['medida']}|mom{r['momento']}",
                            lambda r: float(r["interaccion"])).items():
        agregar(pref + "interacciones", k, v)
    o = leer(arch_owen) if pref == "" else leer(carpeta, arch_owen)
    for k, v in por_semilla(o, lambda r: f"{r['region']}|m{r['medida']}|mom{r['momento']}",
                            lambda r: float(r["owen"])).items():
        agregar(pref + "owen", k, v)
    # La interacción de orden 4 de la dopamina no está en ningún CSV: se lee del informe.
    with open(ruta(*arch_informe)) as f:
        texto = f.read()
    m = re.search(r"interacción de las 4 juntas \(orden 4\):((?: -?\d\.\d+){20})", texto)
    agregar(pref + "interacciones", "orden4|dopamina|m7|mom0", [float(x) for x in m.group(1).split()])


mapas_circuito("", "corrida_20", "shapley_semillas.csv", "grupos.csv", "interacciones.csv", "owen.csv",
               ("corrida_20", "informe_grupos_20.txt"))
mapas_circuito("suma_", "corrida_suma", "shapley_semillas_suma.csv", "grupos.csv", "interacciones.csv",
               "owen.csv", ("corrida_suma", "informe_grupos_suma.txt"))


def rejilla(archivo, pref_familia, forma):
    """Valores con todo lo demás sano: v[(region, salud, momento)] y muertes v[('k', region, k)]."""
    v = defaultdict(dict)
    for r in leer(*archivo):
        s = [int(r[f"s{i}"]) for i in range(12)]
        k = [int(r[f"k{i}"]) for i in range(12)]
        sem, mom = int(r["semilla"]), int(r["momento"])
        ms = [float(r[f"m{j}"]) for j in range(8)]
        fam = r["familia"]
        if fam.startswith(pref_familia) and all(x == -1 for x in k):
            bajos = [i for i in range(12) if s[i] != 4]
            if len(bajos) == 0:
                v[("sana", None, mom)][sem] = ms
            elif len(bajos) == 1:
                v[(REGIONES[bajos[0]], s[bajos[0]], mom)][sem] = ms
        if forma == "intermitente" and fam == "M" and all(x == 4 for x in s):
            muertas = [i for i in range(12) if k[i] != -1]
            if len(muertas) == 1:
                v[("k", REGIONES[muertas[0]], k[muertas[0]])][sem] = ms
    return v


inter = rejilla(("corrida_parciales", "parciales.csv"), "R_", "intermitente")
aten = rejilla(("corrida_atenuadas", "atenuadas.csv"), "Ra_", "atenuada")


def serie(d, clave, j):
    return [d[clave][i][j] for i in sorted(d[clave])]


for reg in REGIONES:
    for mom in (0, 1):
        for j in range(8):
            muerta_i = serie(inter, (reg, 0, mom), j)
            muerta_a = serie(aten, (reg, 0, mom), j)
            for s in (1, 2, 3):
                ii = serie(inter, (reg, s, mom), j)
                aa = serie(aten, (reg, s, mom), j)
                agregar("parciales", f"inter{s}-muerta|{reg}|m{j}|mom{mom}", [a - b for a, b in zip(ii, muerta_i)])
                agregar("atenuadas", f"aten{s}-muerta|{reg}|m{j}|mom{mom}", [a - b for a, b in zip(aa, muerta_a)])
                agregar("atenuadas", f"aten{s}-inter{s}|{reg}|m{j}|mom{mom}", [a - b for a, b in zip(aa, ii)])
    for kk in (10, 25, 50, 100, 150):
        for j in range(8):
            agregar("parciales", f"muere{kk}-ausente|{reg}|m{j}|mom0",
                    [a - b for a, b in zip(serie(inter, ("k", reg, kk), j), serie(inter, (reg, 0, 0), j))])

# Los mapas de Shapley a 2/4 (P1_shapley_s), ya calculados por SCAR.
for fam, arch in (("parciales", "corrida_parciales"), ("atenuadas", "corrida_atenuadas")):
    filas = [r for r in leer(arch, "analisis_parciales.csv") if r["pregunta"] == "P1_shapley_s"]
    for k, v in por_semilla(filas, lambda r: f"shapley2/4|{r['clave']}|m{r['medida']}|mom{r['momento']}",
                            lambda r: float(r["valor"])).items():
        agregar(fam, k, v)

# La red de módulos.
ms = leer("corrida_modulos", "modulos_shapley.csv")
phi = defaultdict(dict)
for r in ms:
    phi[(r["variante"], r["mapa"], r["momento"], r["modulo"], r["medida"])][int(r["individuo"])] = float(r["shapley"])
for clave, d in phi.items():
    agregar("modulos", "shapley|v{}|mapa{}|mom{}|{}|m{}".format(*clave), [d[i] for i in sorted(d)])
for v_ in ("1", "2"):
    for mom in ("0", "1"):
        t = phi[(v_, "0", mom, "fuerte", "2")]
        i_ = phi[(v_, "1", mom, "fuerte", "2")]
        a_ = phi[(v_, "2", mom, "fuerte", "2")]
        agregar("modulos", f"Q1:aten-inter(razón)|v{v_}|mom{mom}|fuerte|m2",
                [(a_[i] - i_[i]) / t[i] for i in sorted(t)])
mr = leer("corrida_modulos", "modulos_resultados.csv")
base = defaultdict(dict)
curva = defaultdict(dict)
for r in mr:
    ind = int(r["individuo"])
    vals = [float(r[f"m{j}"]) for j in range(4)]
    if r["tipo"] == "todo":
        base[(r["variante"], r["momento"], int(r["mascara"]))][ind] = vals
    elif r["tipo"] == "curva":
        curva[(r["variante"], r["momento"], int(r["modulo"]), int(r["salud"]), r["forma"])][ind] = vals
for v_ in ("1", "2"):
    for mom in ("0", "1"):
        for mod in range(6):
            muerto = base[(v_, mom, 63 - (1 << mod))]
            for forma in ("intermitente", "atenuada"):
                c = curva[(v_, mom, mod, 2, forma)]
                for j in range(4):
                    agregar("modulos", f"{forma}2-muerto|v{v_}|mom{mom}|{MODULOS[mod]}|m{j}",
                            [c[i][j] - muerto[i][j] for i in sorted(c)])

# Las pruebas de "peor que muerta": conteos que ya imprimen, y valores de la prueba 1.
with open(ruta("corrida_peor", "callar_20.txt")) as f:
    libre, fijo = [], []
    for linea in f:
        m = re.match(r"\s+(\d+)\s+(-?\d\.\d+)\s+(-?\d\.\d+)\s+(-?\d\.\d+)\s+(-?\d\.\d+)\s+\d+\s+\d+", linea)
        if m:
            libre.append(float(m.group(2)))
            fijo.append(float(m.group(3)))
# A 3 decimales hay ceros que no son ceros: la prueba 1 usa los conteos que imprime SCAR.
with open(ruta("corrida_peor", "callar_20.txt")) as f:
    t = f.read()
for nombre, etiqueta in (("prueba1|peso libre", "peso libre"), ("prueba1|peso fijo", "peso fijo")):
    m = re.search(etiqueta + r":\s+media [^\n]*negativos (\d+) de 20", t)
    neg = int(m.group(1))
    conteos[("pruebas", nombre)] = (20 - neg, neg)
for arch in ("peor_20.txt", "peor_tasa_20.txt"):
    with open(ruta("corrida_peor", arch)) as f:
        regla = "TD"
        for linea in f:
            if linea.startswith("-- MC"):
                regla = "MC"
            m = (re.search(r"(valor_\d), (precisión temporal|error del valor):\s+D media .*?, negativos (\d+) de 20", linea)
                 or re.search(r"(valor_\d) a 2/4 intermitente menos muerta, (precisión temporal): media .*?, negativos (\d+) de 20",
                              linea))
            if m:
                nombre = f"prueba2|{regla if arch == 'peor_20.txt' else 'TD con tasa MC'}|{m.group(1)}|{m.group(2)}"
                neg = int(m.group(3))
                conteos[("pruebas", nombre)] = (20 - neg, neg)

# ------------------------------------------------------------ cálculo
filas = []
for (fam, nombre), vals in celdas.items():
    pos = sum(x > 0 for x in vals)
    neg = sum(x < 0 for x in vals)
    filas.append({"familia": fam, "celda": nombre, "n": len(vals), "pos": pos, "neg": neg,
                  "media": sum(vals) / len(vals), "p": p_signo(pos, neg)})
for (fam, nombre), (pos, neg) in conteos.items():
    filas.append({"familia": fam, "celda": nombre, "n": 20, "pos": pos, "neg": neg, "media": float("nan"),
                  "p": p_signo(pos, neg)})
assert all(f["n"] == 20 for f in filas), [f for f in filas if f["n"] != 20][:3]

familias = sorted(set(f["familia"] for f in filas))
for fam in familias:
    sub = [f for f in filas if f["familia"] == fam]
    ok, aj = holm([f["p"] for f in sub])
    for f, o, a in zip(sub, ok, aj):
        f["holm_familia"], f["p_aj_familia"] = o, a
ok, aj = holm([f["p"] for f in filas])
for f, o, a in zip(filas, ok, aj):
    f["holm_unica"], f["p_aj_unica"] = o, a

with open(ruta("estadistica.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["familia", "celda", "n", "positivos", "negativos", "media", "p", "p_holm_familia",
                "sobrevive_familia", "p_holm_unica", "sobrevive_unica"])
    for r in sorted(filas, key=lambda r: (r["familia"], r["celda"])):
        w.writerow([r["familia"], r["celda"], r["n"], r["pos"], r["neg"], f"{r['media']:.6f}", f"{r['p']:.3e}",
                    f"{r['p_aj_familia']:.3e}", r["holm_familia"], f"{r['p_aj_unica']:.3e}", r["holm_unica"]])

# ------------------------------------------------------------ informe
L = []
L.append("Fase 1: prueba del signo exacta (bilateral) y Holm-Bonferroni, alfa = 0,05 (DISENO_ESTADISTICA.md)\n")
L.append("Control 3 (la prueba, contra valores a mano): 20/20 -> %.4e (1,907e-06); 19/20 -> %.4e (4,005e-05); "
         "18/20 -> %.4e (4,025e-04)" % (p_signo(20, 0), p_signo(19, 1), p_signo(18, 2)))
assert abs(p_signo(20, 0) - 1.9073e-6) < 1e-9 and abs(p_signo(19, 1) - 4.0054e-5) < 1e-8
L.append("\nControl 2 (celdas por familia):")
total = len(filas)
for fam in familias:
    sub = [f for f in filas if f["familia"] == fam]
    firmes = [f for f in sub if f["pos"] == 20 or f["neg"] == 20]
    L.append(f"   {fam:22s} {len(sub):6d} celdas; 20 de 20: {len(firmes):5d}; sobreviven por familia: "
             f"{sum(f['holm_familia'] for f in sub):5d}; con la familia única: {sum(f['holm_unica'] for f in sub):5d}")
L.append(f"   {'TOTAL':22s} {total:6d}")


def de(fam, nombre):
    return next(f for f in filas if f["familia"] == fam and f["celda"] == nombre)


firmes = [f for f in filas if f["pos"] == 20 or f["neg"] == 20]
r19 = [f for f in filas if max(f["pos"], f["neg"]) == 19 and min(f["pos"], f["neg"]) == 1]
r18 = [f for f in filas if max(f["pos"], f["neg"]) == 18 and min(f["pos"], f["neg"]) == 2]
L.append("\nPredicciones:")
L.append(f"E1. Todas las celdas 20 de 20 sobreviven por familia: {all(f['holm_familia'] for f in firmes)} "
         f"({sum(f['holm_familia'] for f in firmes)} de {len(firmes)})")
L.append(f"E2. Todas las celdas 20 de 20 sobreviven con la familia única (total {total} < 26.214): "
         f"{all(f['holm_unica'] for f in firmes)} ({sum(f['holm_unica'] for f in firmes)} de {len(firmes)})")
L.append(f"E3. Celdas 19 de 20: {len(r19)}; sobreviven por familia {sum(f['holm_familia'] for f in r19)}, "
         f"con la familia única {sum(f['holm_unica'] for f in r19)}")
L.append(f"E4. Celdas 18 de 20: {len(r18)}; sobreviven con la familia única {sum(f['holm_unica'] for f in r18)} "
         f"(se predijo 0)")

AF = [
    ("A1", "lesión del grupo dopamina, ganancia, antes", "grupos", "lesion_grupo|dopamina|m7|mom0"),
    ("A2", "Shapley del grupo dopamina, ganancia, antes", "grupos", "shapley_grupo|dopamina|m7|mom0"),
    ("A3", "Owen dopamina_1, ganancia, antes", "owen", "dopamina_1|m7|mom0"),
    ("A3", "Owen dopamina_2, ganancia, antes", "owen", "dopamina_2|m7|mom0"),
    ("A3", "Owen dopamina_3, ganancia, antes", "owen", "dopamina_3|m7|mom0"),
    ("A3", "Owen dopamina_4, ganancia, antes", "owen", "dopamina_4|m7|mom0"),
    ("A4", "interacción de orden 4 de la dopamina", "interacciones", "orden4|dopamina|m7|mom0"),
    ("A5", "interacción dopamina con relojes", "interacciones", "grupos|relojes|dopamina|m7|mom0"),
    ("A5", "interacción de los dos actores", "interacciones", "regiones|actor_1|actor_2|m7|mom0"),
    ("A6", "Shapley valor_3, precisión, antes", "shapley", "valor_3|m4|mom0"),
    ("A6", "Shapley valor_4, precisión, antes", "shapley", "valor_4|m4|mom0"),
    ("A7", "suma: interacción de orden 4 de la dopamina", "suma_interacciones", "orden4|dopamina|m7|mom0"),
    ("A8", "valor_4 intermitente 2/4 menos muerta, precisión", "parciales", "inter2-muerta|valor_4|m4|mom0"),
    ("A9", "actor_1 muere en 150 menos ausente, ganancia", "parciales", "muere150-ausente|actor_1|m7|mom0"),
    ("A10", "valor_4 atenuada 2/4 menos muerta, precisión", "atenuadas", "aten2-muerta|valor_4|m4|mom0"),
    ("A10", "valor_4 atenuada 2/4 menos intermitente 2/4", "atenuadas", "aten2-inter2|valor_4|m4|mom0"),
    ("A11", "Q1 variante 1, antes", "modulos", "Q1:aten-inter(razón)|v1|mom0|fuerte|m2"),
    ("A11", "Q1 variante 2, antes", "modulos", "Q1:aten-inter(razón)|v2|mom0|fuerte|m2"),
    ("A12", "prueba 1, peso fijo", "pruebas", "prueba1|peso fijo"),
    ("A13", "prueba 2, TD, valor_4, precisión", "pruebas", "prueba2|TD|valor_4|precisión temporal"),
    ("A13", "prueba 2, MC, valor_4, precisión", "pruebas", "prueba2|MC|valor_4|precisión temporal"),
    ("A13", "prueba 2, TD con tasa MC, valor_4, precisión", "pruebas",
     "prueba2|TD con tasa MC|valor_4|precisión temporal"),
    ("A14", "Q4b: ruido intermitente 2/4 menos muerto, variante 2, antes", "modulos",
     "intermitente2-muerto|v2|mom0|ruido|m0"),
]
L.append("\nLas afirmaciones del artículo (pos/neg de 20; p sin corregir; Holm por familia; Holm con la familia única):")
for cod, desc, fam, nombre in AF:
    f = de(fam, nombre)
    L.append(f"   {cod:4s} {desc:58s} {f['pos']:2d}/{f['neg']:2d}  p={f['p']:.2e}  "
             f"familia: {f['p_aj_familia']:.2e} {'sí' if f['holm_familia'] else 'NO'}  "
             f"única: {f['p_aj_unica']:.2e} {'sí' if f['holm_unica'] else 'NO'}")

with open(ruta("informe_estadistica.txt"), "w") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
