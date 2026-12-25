"""Figuras del artículo y su anexo (ARTICULO.md, ANEXO.md y sus versiones en inglés).

Lee solo los archivos del repositorio y deja las imágenes en figuras/:
figura_N.png (etiquetas en español) y figure_N.png (en inglés), con N de 1 a 12.

    python3 figuras.py          # las 12
    python3 figuras.py 7        # solo la 7 (o las que se pidan)

Necesita matplotlib. Cada figura imprime los números que dibuja, para cotejarlos con el texto.
"""
import csv
import os
import re
import statistics as st

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, "figuras")

# Paleta validada (los tres primeros colores categóricos, fondo blanco).
AZUL, NARANJA, AGUA = "#257de0", "#f47230", "#00b894"
TEXTO, TEXTO2, GRILLA = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": TEXTO2, "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO2, "ytick.color": TEXTO2, "text.color": TEXTO,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRILLA, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "figure.dpi": 100, "savefig.dpi": 200,
})

REGIONES = ["reloj_luz", "reloj_sonido", "valor_1", "valor_2", "valor_3", "valor_4",
            "dopamina_1", "dopamina_2", "dopamina_3", "dopamina_4", "actor_1", "actor_2"]
GANANCIA, PRECISION = 7, 4  # índices de las medidas m0..m7 del circuito


def ruta(*p):
    return os.path.join(AQUI, *p)


def leer(*p):
    with open(ruta(*p), newline="") as f:
        return list(csv.DictReader(f))


def guardar(fig, n, lengua):
    nombre = f"figura_{n}.png" if lengua == "es" else f"figure_{n}.png"
    fig.savefig(os.path.join(SALIDA, nombre), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def puntos(ax, x, ys, color):
    """Un punto por individuo (con un corrimiento fijo, sin azar) y una raya en la media."""
    n = len(ys)
    for i, y in enumerate(ys):
        ax.plot(x - 0.18 + 0.36 * i / max(n - 1, 1), y, "o", ms=4.5, color=color,
                mec="white", mew=0.6, alpha=0.9, zorder=3)
    m = st.mean(ys)
    ax.plot([x - 0.28, x + 0.28], [m, m], color=TEXTO, lw=2, zorder=4)
    return m


# ---------------------------------------------------------------- figura 1
def figura1():
    g = [r for r in leer("corrida_20", "grupos.csv")
         if r["grupo"] == "dopamina" and r["momento"] == "0" and int(r["medida"]) == GANANCIA]
    g.sort(key=lambda r: int(r["semilla"]))
    series = [[float(r["lesion_grupo"]) for r in g],
              [float(r["suma_shapley_regiones"]) for r in g],
              [float(r["shapley_grupo"]) for r in g]]
    print("figura 1 (medias):", [round(st.mean(s), 3) for s in series],
          "rangos:", [(round(min(s), 3), round(max(s), 3)) for s in series])
    textos = {
        "es": (["lesión del grupo", "suma de los Shapley\npor región", "Shapley del grupo\n(= suma de los Owen)"],
               "efecto en la ganancia", "Las cuatro dopamina, antes de aprender (20 individuos)"),
        "en": (["group lesion", "sum of per-region\nShapley values", "group Shapley\n(= sum of Owen values)"],
               "effect on gain", "The four dopamine regions, before learning (20 individuals)"),
    }
    for lengua, (cats, ylab, tit) in textos.items():
        fig, ax = plt.subplots(figsize=(6.4, 4))
        for i, (s, c) in enumerate(zip(series, (AZUL, NARANJA, AGUA))):
            m = puntos(ax, i, s, c)
            ax.annotate(f"{m:.3f}".replace(".", "," if lengua == "es" else "."), (i + 0.3, m),
                        va="center", fontsize=9, color=TEXTO)
        ax.axhline(0, color=TEXTO2, lw=0.8)
        ax.set_xticks(range(3), cats)
        ax.set_xlim(-0.6, 2.8)
        ax.set_ylabel(ylab)
        ax.set_title(tit, fontsize=10.5, loc="left")
        guardar(fig, 1, lengua)


# ---------------------------------------------------------------- figura 2
def figura2():
    otras = sum(1 << b for b in range(12) if not REGIONES[b].startswith("dopamina"))
    medias = {}
    for clave, archivo in (("promedio", ("corrida_20", "resultados_semillas.csv")),
                           ("suma", ("corrida_suma", "resultados_semillas_suma.csv"))):
        por_n = {n: [] for n in range(5)}
        for r in leer(*archivo):
            if r["momento"] != "0":
                continue
            m = int(r["mascara"])
            if m & otras != otras:
                continue
            n = bin((m >> 6) & 0xF).count("1")
            por_n[n].append(float(r[f"m{GANANCIA}"]))
        medias[clave] = [st.mean(por_n[n]) for n in range(5)]
        print(f"figura 2 ({clave}):", [round(x, 3) for x in medias[clave]])
    textos = {
        "es": ("dopamina vivas", "ganancia media por ensayo", "con el promedio", "con la suma",
               "Ganancia antes de aprender, con todo lo demás sano"),
        "en": ("living dopamine regions", "mean gain per trial", "with the average", "with the sum",
               "Gain before learning, with everything else healthy"),
    }
    for lengua, (xlab, ylab, l1, l2, tit) in textos.items():
        fig, ax = plt.subplots(figsize=(6.4, 4))
        xs = list(range(5))
        for clave, c, l in (("promedio", AZUL, l1), ("suma", NARANJA, l2)):
            ax.plot(xs, medias[clave], "-o", color=c, lw=2, ms=7, mec="white", mew=1.5, label=l)
        ax.annotate(l1, (1, medias["promedio"][1] + 0.03), color=TEXTO, fontsize=9)
        ax.annotate(l2, (1.05, medias["suma"][1] - 0.07), color=TEXTO, fontsize=9)
        ax.set_xticks(xs)
        ax.set_ylim(0, 1)
        ax.set_xlabel(xlab)
        ax.set_ylabel(ylab)
        ax.set_title(tit, fontsize=10.5, loc="left")
        guardar(fig, 2, lengua)


# ---------------------------------------------------------------- figura 3
def figura3():
    """valor_4 (s5): sana, muerta, intermitente a 2/4 y atenuada a 2/4, lesión antes de aprender."""
    def precision(archivo, familia, salud):
        out = {}
        for r in leer(*archivo):
            if r["familia"] != familia or r["momento"] != "0":
                continue
            s = [int(r[f"s{i}"]) for i in range(12)]
            k = [int(r[f"k{i}"]) for i in range(12)]
            if any(x != -1 for x in k):
                continue
            if s[5] == salud and all(s[i] == 4 for i in range(12) if i != 5):
                out[int(r["semilla"])] = float(r[f"m{PRECISION}"])
        return [out[i] for i in sorted(out)]

    par = ("corrida_parciales", "parciales.csv")
    ate = ("corrida_atenuadas", "atenuadas.csv")
    series = [precision(par, "R_valor", 4), precision(par, "R_valor", 0),
              precision(par, "R_valor", 2), precision(ate, "Ra_valor", 2)]
    assert all(len(s) == 20 for s in series), [len(s) for s in series]
    print("figura 3 (medias):", [round(st.mean(s), 3) for s in series])
    textos = {
        "es": (["sana", "muerta", "intermitente\na 2/4", "atenuada\na 2/4"], "precisión temporal",
               "valor_4, lesión antes de aprender (20 individuos)"),
        "en": (["healthy", "dead", "intermittent\nat 2/4", "attenuated\nat 2/4"], "temporal precision",
               "valor_4, lesion before learning (20 individuals)"),
    }
    colores = (TEXTO2, AZUL, NARANJA, AGUA)
    for lengua, (cats, ylab, tit) in textos.items():
        fig, ax = plt.subplots(figsize=(6.4, 4))
        for i, (s, c) in enumerate(zip(series, colores)):
            m = puntos(ax, i, s, c)
            ax.annotate(f"{m:.3f}".replace(".", "," if lengua == "es" else "."), (i + 0.3, m),
                        va="center", fontsize=9)
        ax.set_xticks(range(4), cats)
        ax.set_xlim(-0.6, 3.8)
        ax.set_ylabel(ylab)
        ax.set_title(tit, fontsize=10.5, loc="left")
        guardar(fig, 3, lengua)


# ---------------------------------------------------------------- figura 4
def figura4():
    v = {}
    for r in leer("corrida_modulos", "modulos_shapley.csv"):
        if r["variante"] == "1" and r["modulo"] == "fuerte" and r["medida"] == "2":
            v.setdefault((int(r["mapa"]), int(r["momento"])), []).append(float(r["shapley"]))
    medias = {k: st.mean(x) for k, x in v.items()}
    print("figura 4:", {k: round(x, 3) for k, x in sorted(medias.items())})
    textos = {
        "es": (["todo o nada", "intermitente a 2/4", "atenuado a 2/4"], ["antes de aprender", "después de aprender"],
               "Shapley de fuerte (precisión en c)", "Red de módulos, sin normalización (20 individuos)"),
        "en": (["all-or-nothing", "intermittent at 2/4", "attenuated at 2/4"], ["before learning", "after learning"],
               "Shapley value of fuerte (precision on c)", "Module network, without normalization (20 individuals)"),
    }
    for lengua, (mapas, momentos, ylab, tit) in textos.items():
        fig, ax = plt.subplots(figsize=(6.4, 4))
        ancho = 0.26
        for j, (mapa, c) in enumerate(zip(mapas, (AZUL, NARANJA, AGUA))):
            for mom in range(2):
                x = mom + (j - 1) * (ancho + 0.03)
                y = medias[(j, mom)]
                ax.bar(x, y, ancho, color=c, label=mapa if mom == 0 else None)
                ax.annotate(f"{y:.3f}".replace(".", "," if lengua == "es" else "."), (x, max(y, 0) + 0.02),
                            ha="center", fontsize=8.5)
        ax.set_xticks([0, 1], momentos)
        ax.set_ylim(0, 1.12)
        ax.set_ylabel(ylab)
        ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.1))
        ax.set_title(tit, fontsize=10.5, loc="left")
        guardar(fig, 4, lengua)


# ---------------------------------------------------------------- figura 5
def figura5():
    med, pre = [], []
    with open(ruta("corrida_peor", "callar_20.txt")) as f:
        for linea in f:
            m = re.match(r"\s+(\d+)\s+(-?\d\.\d+)\s+(-?\d\.\d+)\s+(-?\d\.\d+)\s+(-?\d\.\d+)\s+\d+\s+\d+", linea)
            if m:
                med.append(float(m.group(3)))
                pre.append(float(m.group(4)))
    assert len(med) == 20
    print("figura 5: medido", med, "predicho", pre)
    textos = {
        "es": ("predicho por la fórmula q(1−q)c²/var(y)", "medido: intermitente menos muerto",
               "Prueba 1: ruido con el peso de salida fijo (20 individuos)"),
        "en": ("predicted by the formula q(1−q)c²/var(y)", "measured: intermittent minus dead",
               "Test 1: ruido with its output weight fixed (20 individuals)"),
    }
    for lengua, (xlab, ylab, tit) in textos.items():
        fig, ax = plt.subplots(figsize=(5.2, 4.6))
        ax.plot([-0.021, 0.001], [-0.021, 0.001], color=TEXTO2, lw=1, ls="--", zorder=1)
        ax.plot(pre, med, "o", ms=7, color=AZUL, mec="white", mew=1.2, zorder=3)
        ax.set_xlim(-0.021, 0.001)
        ax.set_ylim(-0.021, 0.001)
        ax.set_aspect("equal")
        marcas = [-0.020, -0.015, -0.010, -0.005, 0.0]
        ax.set_xticks(marcas)
        ax.set_yticks(marcas)
        ax.grid(True, axis="both")
        ax.set_xlabel(xlab)
        ax.set_ylabel(ylab)
        ax.set_title(tit, fontsize=10.5, loc="left")
        if lengua == "es":
            ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.3f}".replace(".", ",")))
            ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.3f}".replace(".", ",")))
        guardar(fig, 5, lengua)


# ---------------------------------------------------------------- figura 6
def figura6():
    patron = re.compile(r"valor_4, precisión temporal: D media (-?[\d.]+) \[(-?[\d.]+), (-?[\d.]+)\]")
    with open(ruta("corrida_peor", "peor_20.txt")) as f:
        texto = f.read()
    td_txt, mc_txt = texto.split("-- MC")
    td = [float(x) for x in patron.search(td_txt).groups()]
    mc = [float(x) for x in patron.search(mc_txt).groups()]
    with open(ruta("corrida_peor", "peor_tasa_20.txt")) as f:
        tasa = [float(x) for x in re.search(
            r"valor_4 a 2/4 intermitente menos muerta, precisión temporal: media (-?[\d.]+) \[(-?[\d.]+), (-?[\d.]+)\]",
            f.read()).groups()]
    filas = [td, tasa, mc]
    print("figura 6 (media, mín, máx):", filas)
    textos = {
        "es": (["diferencias\ntemporales\n(tasa 0,1)", "diferencias\ntemporales\n(tasa 0,02)", "Monte Carlo\n(tasa 0,02)"],
               "precisión: intermitente menos muerta", "Prueba 2: valor_4 a 2/4 (media y rango, 20 individuos)"),
        "en": (["temporal\ndifferences\n(rate 0.1)", "temporal\ndifferences\n(rate 0.02)", "Monte Carlo\n(rate 0.02)"],
               "precision: intermittent minus dead", "Test 2: valor_4 at 2/4 (mean and range, 20 individuals)"),
    }
    for lengua, (cats, ylab, tit) in textos.items():
        fig, ax = plt.subplots(figsize=(6.4, 4))
        for i, ((m, lo, hi), c) in enumerate(zip(filas, (AZUL, AZUL, NARANJA))):
            ax.plot([i, i], [lo, hi], color=c, lw=2, solid_capstyle="round", zorder=2)
            ax.plot(i, m, "o", ms=9, color=c, mec="white", mew=1.5, zorder=3)
            ax.annotate(f"{m:+.3f}".replace(".", "," if lengua == "es" else "."), (i + 0.08, m),
                        va="center", fontsize=9)
        ax.axhline(0, color=TEXTO2, lw=0.8)
        ax.set_xticks(range(3), cats)
        ax.set_xlim(-0.5, 2.6)
        ax.set_ylabel(ylab)
        ax.set_title(tit, fontsize=10.5, loc="left")
        guardar(fig, 6, lengua)


# ---------------------------------------------------------------- figura 7
def figura7():
    """La atenuada en los tres sistemas: qué parte de su Shapley de todo o nada le sigue dando el
    mapa a quien compensa, con la lesión intermitente y con la atenuada, a 2/4."""
    from collections import defaultdict

    def por(archivo, filtro, clave, col):
        return {clave(r): float(r[col]) for r in leer(*archivo) if filtro(r)}

    res = {}
    todo = por(("corrida_20", "shapley_semillas.csv"), lambda r: r["region"] == "valor_3" and r["medida"] == "4",
               lambda r: (int(r["momento"]), int(r["semilla"])), "shapley")
    inter = por(("corrida_parciales", "analisis_parciales.csv"),
                lambda r: r["pregunta"] == "P1_shapley_s" and r["clave"] == "valor_3" and r["medida"] == "4",
                lambda r: (int(r["momento"]), int(r["semilla"])), "valor")
    aten = por(("corrida_atenuadas", "analisis_parciales.csv"),
               lambda r: r["pregunta"] == "P1_shapley_s" and r["clave"] == "valor_3" and r["medida"] == "4",
               lambda r: (int(r["momento"]), int(r["semilla"])), "valor")
    for mo in (0, 1):
        res[(0, mo)] = ([inter[(mo, s)] / todo[(mo, s)] for s in range(20)], [aten[(mo, s)] / todo[(mo, s)] for s in range(20)])
    ph = defaultdict(dict)
    for r in leer("corrida_modulos", "modulos_shapley.csv"):
        if r["variante"] == "1" and r["modulo"] == "fuerte" and r["medida"] == "2":
            ph[(int(r["mapa"]), int(r["momento"]))][int(r["individuo"])] = float(r["shapley"])
    for mo in (0, 1):
        res[(1, mo)] = ([ph[(1, mo)][s] / ph[(0, mo)][s] for s in range(20)], [ph[(2, mo)][s] / ph[(0, mo)][s] for s in range(20)])
    t = defaultdict(dict)
    for r in leer("corrida_tercero", "tercero_shapley.csv"):
        if r["medida"] == "0":
            t[(r["regla"], int(r["individuo"]), int(r["momento"]), r["mapa"])][int(r["modulo"])] = float(r["shapley"])
    for j, regla in ((2, "TD"), (3, "MC")):
        for mo in (0, 1):
            ri, ra = [], []
            for s in range(20):
                ks = [k for k in range(10) if t[(regla, s, mo, "todo")][k] > 0]
                st_ = sum(t[(regla, s, mo, "todo")][k] for k in ks)
                ri.append(sum(t[(regla, s, mo, "inter")][k] for k in ks) / st_)
                ra.append(sum(t[(regla, s, mo, "aten")][k] for k in ks) / st_)
            res[(j, mo)] = (ri, ra)
    # el tercer sistema mejor entrenado (sección 12 de la parte 9: reloj por señal, actor al doble; solo MC)
    t2 = defaultdict(dict)
    for r in leer("corrida_tercero2", "tercero2_shapley.csv"):
        if r["medida"] == "0":
            t2[(int(r["individuo"]), int(r["momento"]), r["mapa"])][int(r["modulo"])] = float(r["shapley"])
    for mo in (0, 1):
        ri, ra = [], []
        for s in range(20):
            ks = [k for k in range(10) if t2[(s, mo, "todo")][k] > 0]
            st_ = sum(t2[(s, mo, "todo")][k] for k in ks)
            ri.append(sum(t2[(s, mo, "inter")][k] for k in ks) / st_)
            ra.append(sum(t2[(s, mo, "aten")][k] for k in ks) / st_)
        res[(4, mo)] = (ri, ra)
    for (j, mo), (ri, ra) in sorted(res.items()):
        print(f"figura 7: sistema {j}, momento {mo}: intermitente {st.mean(ri):.3f}, atenuada {st.mean(ra):.3f}, "
              f"atenuada - intermitente {st.mean(ra) - st.mean(ri):+.3f}")
    textos = {
        "es": (["circuito\nvalor_3, precisión", "red de módulos\nfuerte, precisión en c", "tercer sistema, TD\nganancia",
                "tercer sistema, MC\nganancia", "tercer sistema, MC,\nbien entrenado"],
               ["antes de aprender", "después de aprender (*)"], "intermitente a 2/4", "atenuada a 2/4", "todo o nada",
               "parte del Shapley de todo o nada\nque le queda en el mapa",
               "Qué parte de su Shapley de todo o nada le deja cada lesión parcial a quien compensa (media y rango de 20 individuos)",
               "(*) en el circuito, después de aprender todavía hay 50 ensayos de aprendizaje con la lesión puesta;\n"
               "en los otros dos sistemas, la lesión se pone sin seguir aprendiendo"),
        "en": (["circuit\nvalor_3, precision", "module network\nfuerte, precision on c", "third system, TD\ngain",
                "third system, MC\ngain", "third system, MC,\nwell trained"],
               ["before learning", "after learning (*)"], "intermittent at 2/4", "attenuated at 2/4", "all-or-nothing",
               "share of the all-or-nothing Shapley\nvalue left in the map",
               "What share of its all-or-nothing Shapley value each partial lesion leaves to the one that compensates (mean and range, 20 individuals)",
               "(*) in the circuit, after learning there are still 50 learning trials with the lesion in place;\n"
               "in the other two systems, the lesion is applied with no further learning"),
    }
    for lengua, (sistemas, momentos, l_i, l_a, l_t, ylab, tit, nota) in textos.items():
        fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.6), sharey=True)
        for mo, ax in enumerate(axs):
            ax.axhline(1.0, color=TEXTO2, lw=1, ls="--", zorder=1)
            ax.axhline(0.0, color=TEXTO2, lw=0.8, zorder=1)
            for j in range(5):
                ri, ra = res[(j, mo)]
                for dx, v, c, lab in ((-0.13, ri, NARANJA, l_i), (0.13, ra, AGUA, l_a)):
                    m = st.mean(v)
                    ax.plot([j + dx, j + dx], [min(v), max(v)], color=c, lw=2, solid_capstyle="round", zorder=2)
                    ax.plot(j + dx, m, "o", ms=8, color=c, mec="white", mew=1.5, zorder=3,
                            label=lab if (j == 0 and mo == 0) else None)
            ax.set_xticks(range(5), sistemas, fontsize=8)
            ax.set_xlim(-0.5, 4.5)
            ax.set_title(momentos[mo], fontsize=10, loc="left")
            ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.5))
            if lengua == "es":
                ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.1f}".replace(".", ",")))
        axs[0].set_ylabel(ylab)
        axs[0].annotate(l_t, (4.45, 1.0), xytext=(0, 3), textcoords="offset points", ha="right", va="bottom",
                        fontsize=8.5, color=TEXTO2)
        fig.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, -0.02))
        fig.suptitle(tit, fontsize=10.5, x=0.01, ha="left")
        fig.text(0.01, -0.09, nota, fontsize=8, color=TEXTO2, ha="left", va="top")
        fig.tight_layout(rect=(0, 0.07, 1, 0.97))
        guardar(fig, 7, lengua)


# ---------------------------------------------------------------- figura 8
def figura8():
    """El tercer sistema bien entrenado, con tres niveles de daño: A = (sum phi_aten - sum phi_inter) /
    sum phi_todo sobre los módulos con phi_todo positivo (ganancia), antes de aprender, por individuo."""
    from math import factorial
    n_mod, n_masc = 10, 1024
    v = {}
    for arch in ("tercero2_resultados.csv", "tercero2_niveles_resultados.csv"):
        for r in leer("corrida_tercero2", arch):
            if r["momento"] == "0":
                v[(int(r["individuo"]), r["mapa"], int(r["mascara"]))] = float(r["m0"])
    bits = [bin(m).count("1") for m in range(n_masc)]
    w = [factorial(t) * factorial(n_mod - t - 1) / factorial(n_mod) for t in range(n_mod)]

    def phi(s, mapa, k):
        return sum(w[bits[m]] * (v[(s, mapa, m | (1 << k))] - v[(s, mapa, m)])
                   for m in range(n_masc) if not (m >> k) & 1)

    niveles = (("inter1", "aten1"), ("inter", "aten"), ("inter3", "aten3"))
    a = []
    for s in range(20):
        ft = [phi(s, "todo", k) for k in range(n_mod)]
        ks = [k for k in range(n_mod) if ft[k] > 0.0]
        st_ = sum(ft[k] for k in ks)
        fila = []
        for inter, aten in niveles:
            fila.append((sum(phi(s, aten, k) for k in ks) - sum(phi(s, inter, k) for k in ks)) / st_)
        a.append(fila)
    for j in range(3):
        col = [f[j] for f in a]
        print(f"figura 8: nivel {j + 1}/4: media {st.mean(col):.4f}, negativos {sum(x < 0 for x in col)} de 20")
    textos = {
        "es": (["1/4\n(daño fuerte)", "2/4", "3/4\n(daño leve)"], "salud del módulo lesionado",
               "(Σφ_aten − Σφ_inter) / Σφ_todo\nantes de aprender", "un individuo", "media",
               "Tercer sistema bien entrenado: la atenuada esconde a quien compensa solo con daño fuerte"),
        "en": (["1/4\n(heavy damage)", "2/4", "3/4\n(light damage)"], "health of the lesioned module",
               "(Σφ_aten − Σφ_inter) / Σφ_all\nbefore learning", "one individual", "mean",
               "Well-trained third system: attenuation hides the one that compensates only with heavy damage"),
    }
    for lengua, (etq, xlab, ylab, l_ind, l_med, tit) in textos.items():
        fig, ax = plt.subplots(figsize=(6.4, 4.4))
        ax.axhline(0.0, color=TEXTO2, lw=0.8, zorder=1)
        for i, f in enumerate(a):
            ax.plot(range(3), f, "-o", color="#b9c7d6", lw=1, ms=3.5, zorder=2,
                    label=l_ind if i == 0 else None)
        medias = [st.mean(f[j] for f in a) for j in range(3)]
        ax.plot(range(3), medias, "-o", color=AZUL, lw=2.4, ms=8, mec="white", mew=1.5, zorder=3, label=l_med)
        ax.set_xticks(range(3), etq)
        ax.set_xlim(-0.3, 2.3)
        ax.set_xlabel(xlab)
        ax.set_ylabel(ylab)
        if lengua == "es":
            ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.1f}".replace(".", ",")))
        ax.legend(frameon=False, loc="upper left", fontsize=8.5)
        fig.suptitle(tit, fontsize=10, x=0.01, ha="left")
        fig.tight_layout()
        guardar(fig, 8, lengua)


# ---------------------------------------------------------------- figura 9
def figura9():
    """Datos reales: el exponente que relaciona daño y pérdida, y lo que pesa el daño parcial típico
    de cada territorio contra lo que pesaría si la pérdida fuera proporcional."""
    perfil = [{k: float(x) for k, x in r.items()} for r in leer("datos_reales_perfil.csv")]
    mapa = leer("datos_reales.csv")
    g = [r["gamma"] for r in perfil]
    r2 = [r["r2_en_la_muestra"] for r in perfil]

    def rango(col):
        total, acum, sal = sum(r[col] for r in perfil), 0.0, []
        for r in perfil:
            antes, acum = acum, acum + r[col] / total
            if antes < 0.025 <= acum or antes < 0.975 <= acum:
                sal.append(r["gamma"])
        return sal
    ic, nulo = rango("remuestreos_que_lo_eligen"), rango("simulaciones_gamma_1_que_lo_eligen")
    j = r2.index(max(r2))
    print(f"figura 9: gamma {g[j]:.2f}, IC {ic[0]:.2f} a {ic[-1]:.2f}; con gamma = 1 verdadero, {nulo[0]:.2f} a {nulo[-1]:.2f}")
    filas = [r for r in mapa if float(r["phi_todo"]) > 0.05][::-1]
    fuera = len(mapa) - len(filas)
    for r in filas[::-1]:
        print(f"figura 9: {r['territorio']}: parcial {float(r['phi_parcial']):.1f}, "
              f"si fuera proporcional {float(r['phi_parcial_si_proporcional']):.1f}")
    nombres = {
        "es": {"MCATL": "cerebral media, temporal", "MCAPL": "cerebral media, parietal", "MCAFL": "cerebral media, frontal",
               "MCAOL": "cerebral media, occipital", "MCAIL": "cerebral media, ínsula", "LLSL": "lenticuloestriadas laterales",
               "PCTPL": "coroidea posterior y tálamo"},
        "en": {"MCATL": "middle cerebral, temporal", "MCAPL": "middle cerebral, parietal", "MCAFL": "middle cerebral, frontal",
               "MCAOL": "middle cerebral, occipital", "MCAIL": "middle cerebral, insula", "LLSL": "lateral lenticulostriate",
               "PCTPL": "posterior choroidal, thalamus"}}
    textos = {
        "es": ("exponente γ (pérdida ∝ daño^γ)", "R² en la muestra", "estimado (IC 95 %)",
               "lo que saldría si γ fuera 1 (95 %)", "Shapley con el daño parcial típico\n(puntos de WAB-AQ)",
               "estimado (IC 95 %)", "si la pérdida fuera proporcional", "poco daño\ncuesta mucho", "poco daño\ncuesta poco"),
        "en": ("exponent γ (loss ∝ damage^γ)", "in-sample R²", "estimate (95 % CI)",
               "expected if γ were 1 (95 %)", "Shapley value at typical partial damage\n(WAB-AQ points)",
               "estimate (95 % CI)", "if loss were proportional", "a little damage\ncosts a lot", "a little damage\ncosts little")}
    for lengua, (xa, ya, l_est, l_nulo, xb, l_b, l_prop, izq, der) in textos.items():
        fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.3), gridspec_kw={"width_ratios": [1, 1.05]})
        a.axvspan(nulo[0], nulo[-1], color="#e3e6ea", zorder=0, label=l_nulo)
        a.plot(g, r2, "-", color=TEXTO2, lw=1.6, zorder=2)
        a.errorbar([g[j]], [r2[j]], xerr=[[g[j] - ic[0]], [ic[-1] - g[j]]], fmt="o", color=AZUL, ms=8, mec="white",
                   mew=1.2, lw=2.4, zorder=4, label=l_est)
        a.set_xscale("log", base=2)
        a.set_xticks([0.25, 0.5, 1, 2, 4, 8], ["1/4", "1/2", "1", "2", "4", "8"])
        a.set_xlim(0.22, 9)
        a.set_ylim(0.2, 0.6)
        a.set_yticks([0.2, 0.3, 0.4, 0.5, 0.6])
        a.set_xlabel(xa)
        a.set_ylabel(ya)
        a.text(0.235, 0.215, izq, fontsize=8, color=TEXTO2, ha="left", va="bottom")
        a.text(8.6, 0.425, der, fontsize=8.5, color=TEXTO2, ha="right", va="bottom")
        a.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncols=2, fontsize=8, columnspacing=1.0)
        for i, r in enumerate(filas):
            v, lo, hi = (float(r[k]) for k in ("phi_parcial", "phi_parcial_bajo", "phi_parcial_alto"))
            b.plot([lo, hi], [i, i], color=AZUL, lw=2, zorder=2)
            b.plot(v, i, "o", color=AZUL, ms=8, mec="white", mew=1.2, zorder=4, label=l_b if i == 0 else None)
            b.plot(float(r["phi_parcial_si_proporcional"]), i, "D", mfc="white", mec=NARANJA, mew=1.8, ms=6.5, zorder=3,
                   label=l_prop if i == 0 else None)
        b.set_yticks(range(len(filas)), [nombres[lengua][r["territorio"]] for r in filas])
        b.set_ylim(-0.6, len(filas) - 0.4)
        b.set_xlim(-1, 25)
        b.grid(axis="y", visible=False)
        b.grid(axis="x", visible=True)
        b.set_xlabel(xb)
        b.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.4, 1.0), ncols=2, fontsize=8.5)
        for ax, letra in ((a, "a"), (b, "b")):
            ax.text(-0.13 if ax is a else -0.55, 1.05, letra, transform=ax.transAxes, fontsize=13, fontweight="bold")
        if lengua == "es":
            coma = matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.1f}".replace(".", ","))
            a.yaxis.set_major_formatter(coma)
        fig.tight_layout()
        guardar(fig, 9, lengua)
    print(f"figura 9: territorios con papel casi 0, no dibujados: {fuera}")


# ---------------------------------------------------------------- figura 10
def figura10():
    """Salud continua: lo que le da cada mapa a valor_3 y a valor_4 (circuito), y en qué nivel de salud
    está el valor de `fuerte` (red de módulos), antes de aprender."""
    filas = [r for r in leer("continua_individuos.csv") if r["momento"] == "antes"]

    def serie(sistema, jugador, forma, col):
        x = [r for r in filas if (r["sistema"], r["jugador"], r["forma"]) == (sistema, jugador, forma)]
        return [float(r[col]) for r in sorted(x, key=lambda r: int(r["individuo"]))]
    columnas = (("intermitente", "todo_o_nada", TEXTO2), ("intermitente", "mapa_2_4", NARANJA), ("intermitente", "continua", NARANJA),
                ("atenuada", "mapa_2_4", AZUL), ("atenuada", "continua", AZUL))
    textos = {
        "es": (["todo o\nnada", "a 2/4", "continua", "a 2/4", "continua"], "intermitente", "atenuada",
               "Shapley en la precisión temporal", "valor_3: hace falta", "valor_4: casi no hace falta",
               "fuerte: dónde está su valor", "salud del módulo (de muerto a sano)", "lo que suma cada octavo de salud"),
        "en": (["all or\nnothing", "at 2/4", "continuous", "at 2/4", "continuous"], "intermittent", "attenuated",
               "Shapley value in temporal precision", "valor_3: needed", "valor_4: hardly needed",
               "fuerte: where its value lies", "health of the module (dead to healthy)", "added by each eighth of health")}
    for jugador in ("valor_3", "valor_4"):
        print(f"figura 10: {jugador}:", [round(st.mean(serie("circuito", jugador, f, c)), 3) for f, c, _ in columnas])
    tramos = {f: [st.mean(serie("modulos", "fuerte", f, f"tramo_{t}")) for t in range(8)] for f in ("intermitente", "atenuada")}
    for f, x in tramos.items():
        print(f"figura 10: fuerte, {f}, por octavo:", [round(v, 3) for v in x])
    for lengua, (etq, inter, aten, ya, t3, t4, tf, xf, yf) in textos.items():
        fig, ejes = plt.subplots(1, 3, figsize=(12.4, 4.3), gridspec_kw={"width_ratios": [1, 1, 0.95]})
        for ax, jugador, tit in zip(ejes, ("valor_3", "valor_4"), (t3, t4)):
            ref = st.mean(serie("circuito", jugador, "intermitente", "todo_o_nada"))
            ax.axhline(ref, color=TEXTO2, lw=1, ls=(0, (4, 3)), zorder=1)
            for i, (f, c, color) in enumerate(columnas):
                puntos(ax, i, serie("circuito", jugador, f, c), color)
            ax.set_xticks(range(5), etq, fontsize=8.5)
            ax.set_ylim(-0.2, 0.66)
            ax.set_title(tit, fontsize=10, loc="left")
            ax.text(1.5, 0.62, inter, ha="center", fontsize=9, color="#b84a10")
            ax.text(3.5, 0.62, aten, ha="center", fontsize=9, color="#1a5fae")
        ejes[0].set_ylabel(ya)
        ax = ejes[2]
        for f, color, marca, nom, dx in (("intermitente", NARANJA, "s", inter, -0.12), ("atenuada", AZUL, "o", aten, 0.12)):
            for t in range(8):
                x = serie("modulos", "fuerte", f, f"tramo_{t}")
                ax.plot([t + dx] * 2, [min(x), max(x)], color=color, lw=1.2, alpha=0.6, zorder=2)
            ax.plot([t + dx for t in range(8)], tramos[f], marca, color=color, ms=7, mec="white", mew=1, zorder=3, label=nom)
        ax.axhline(0, color=TEXTO2, lw=0.8, zorder=1)
        ax.set_xticks([-0.5, 1.5, 3.5, 5.5, 7.5], ["0", "1/4", "2/4", "3/4", "1"])
        ax.set_xlabel(xf)
        ax.set_ylabel(yf)
        ax.set_title(tf, fontsize=10, loc="left")
        ax.legend(frameon=False, loc="upper right", fontsize=9)
        for ax, letra in zip(ejes, "abc"):
            ax.text(-0.13, 1.05, letra, transform=ax.transAxes, fontsize=13, fontweight="bold", ha="right")
            if lengua == "es":
                ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.1f}".replace(".", ",")))
        fig.tight_layout()
        guardar(fig, 10, lengua)


# ---------------------------------------------------------------- figura 11
def figura11():
    """Dopamina con señales distintas: la ganancia, la precisión temporal y el error del valor con 0 a 4
    dopamina vivas y lo demás sano (lectura promedio)."""
    filas = [r for r in leer("senales_individuos.csv") if r["lectura"] == "promedio"]
    estilo = (("igual", TEXTO2, "o", -0.1), ("canal", NARANJA, "s", 0.0), ("asimetrica", AZUL, "D", 0.1))
    paneles = (("ganancia", "antes"), ("precision", "antes"), ("error", "después"))
    textos = {
        "es": ({"igual": "las cuatro iguales", "canal": "por canal", "asimetrica": "optimistas y pesimistas"},
               ("conducta (lesión antes de aprender)", "señal (lesión antes de aprender)", "valor (lesión después de aprender)"),
               ("ganancia por ensayo", "precisión temporal", "error del valor"), "dopamina vivas"),
        "en": ({"igual": "all four the same", "canal": "by channel", "asimetrica": "optimistic and pessimistic"},
               ("behavior (lesion before learning)", "signal (lesion before learning)", "value (lesion after learning)"),
               ("gain per trial", "temporal precision", "value error"), "dopamine regions alive")}
    datos = {}
    for (med, mo) in paneles:
        for s, *_ in estilo:
            x = [r for r in filas if r["senal"] == s and r["momento"] == mo]
            datos[med, s] = [[float(r[f"{med}_vivas_{k}"]) for r in x] for k in range(5)]
            print(f"figura 11: {med}, {s}, {mo}:", [round(st.mean(v), 3) for v in datos[med, s]])
    for lengua, (nom, titulos, ejes_y, xl) in textos.items():
        fig, ejes = plt.subplots(1, 3, figsize=(12.4, 4.2))
        for ax, (med, mo), tit, yl, letra in zip(ejes, paneles, titulos, ejes_y, "abc"):
            for s, color, marca, dx in estilo:
                x = [k + dx for k in range(5)]
                for a, v in zip(x, datos[med, s]):
                    ax.plot([a, a], [min(v), max(v)], color=color, lw=1.2, alpha=0.5, zorder=2)
                ax.plot(x, [st.mean(v) for v in datos[med, s]], "-", marker=marca, color=color, lw=1.6, ms=6.5, mec="white",
                        mew=1, zorder=3, label=nom[s])
            ax.set_xticks(range(5))
            ax.set_xlabel(xl)
            ax.set_ylabel(yl)
            ax.set_title(tit, fontsize=10, loc="left")
            if med == "error":
                ax.set_yscale("log")
                ax.set_yticks([0.1, 0.2, 0.5, 1, 2, 5], ["0,1", "0,2", "0,5", "1", "2", "5"] if lengua == "es" else
                              ["0.1", "0.2", "0.5", "1", "2", "5"])
                ax.minorticks_off()
            else:
                ax.set_ylim(-0.03, 1.03 if med == "ganancia" else 0.8)
                if lengua == "es":
                    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.1f}".replace(".", ",")))
            ax.text(-0.13, 1.05, letra, transform=ax.transAxes, fontsize=13, fontweight="bold", ha="right")
        fig.legend(*ejes[0].get_legend_handles_labels(), frameon=False, loc="lower center", ncols=3, fontsize=9.5)
        fig.tight_layout(rect=(0, 0.07, 1, 1))
        guardar(fig, 11, lengua)


def figura12():
    """Actores que fallan a ratos: (a) la ganancia contra el actor muerto; (b) el actor sano medido solo, contra la
    regla g(T(1 - q)); (c) el sistema mínimo: el compañero que más daña según cuánto se aprendió."""
    ic = lambda v: 1.96 * st.stdev(v) / len(v) ** 0.5
    a = {}
    for t in (200, 800):
        d = {(int(r["semilla"]), int(r["actor"]), int(r["salud"])): float(r["ganancia"]) for r in leer("corrida_actores", f"actores_{t}.csv")}
        ss = sorted({k[0] for k in d})
        # por individuo, el promedio de los dos actores
        a[t] = [[st.mean(d[s, k, q] - d[s, k, 0] for k in (1, 2)) for s in ss] for q in (1, 2, 3)]
        print(f"figura 12a: T={t}, q=1/4, 2/4, 3/4:", [round(st.mean(v), 3) for v in a[t]])
    d = {(int(r["semilla"]), int(r["falla"]), int(r["salud"]), int(r["ensayos"])): float(r["ganancia_solo"]) for r in leer("corrida_actores", "solos.csv")}
    ss = sorted({k[0] for k in d})
    solo = lambda q, t: [st.mean(d[s, k, q, t] for k in (1, 2)) for s in ss]
    ts = (50, 100, 150, 200, 400, 600, 800)
    g = [st.mean(solo(0, t)) for t in ts]
    print("figura 12b: g(T):", [round(x, 3) for x in g])
    med = {(t, q): solo(q, t) for t in (200, 800) for q in (1, 2, 3)}
    print("figura 12b: medidos:", {k: round(st.mean(v), 3) for k, v in med.items()})
    texto = open(ruta("corrida_redundantes", "informe_regla.txt")).read().split("== crédito compartido")[0]
    c = {int(m[1]): [float(x) for x in re.findall(r"([+-]\d\.\d{3}) \(", m[0])] for m in ((l, l.split()[0]) for l in texto.splitlines() if re.match(r"\s+\d+ ", l))}
    qs = (0, .1, .2, .3, .4, .5, .6, .7, .8, .9, .95, 1)
    print("figura 12c:", {t: c[t] for t in (100, 200, 400, 800)})
    textos = {
        "es": (("ensayos", "criado solo, g(T)", "con compañero, T = "), "salud del actor que falla", "ganancia: a ratos menos muerto",
               "lecciones: ensayos × fracción en que faltó el otro", "ganancia del sano, a solas", "fracción del tiempo que funciona el otro",
               "premio: a ratos menos ausente", ("circuito, los dos juntos", "circuito, el sano medido solo", "sistema mínimo, los dos juntos")),
        "en": (("trials", "raised alone, g(T)", "with a partner, T = "), "health of the failing actor", "gain: intermittent minus dead",
               "lessons: trials × fraction the other was missing", "gain of the healthy one, alone", "fraction of time the other one works",
               "reward: intermittent minus absent", ("circuit, both together", "circuit, healthy one alone", "minimal system, both together"))}
    for lengua, (nom, xa, ya, xb, yb, xc, yc, tit) in textos.items():
        num = (lambda f: matplotlib.ticker.FuncFormatter(lambda x, _: f.format(x).replace(".", ",").replace("-", "−"))) if lengua == "es" else (lambda f: matplotlib.ticker.FuncFormatter(lambda x, _: f.format(x).replace("-", "−")))
        fig, (e1, e2, e3) = plt.subplots(1, 3, figsize=(12.4, 4.4))
        for (t, color, marca, dx) in ((200, NARANJA, "o", -0.05), (800, AZUL, "s", 0.05)):
            e1.errorbar([q + dx for q in (1, 2, 3)], [st.mean(v) for v in a[t]], yerr=[ic(v) for v in a[t]], color=color, marker=marca, ms=7, mec="white", lw=1.6, elinewidth=1.2, label=f"{t} {nom[0]}")
            e2.errorbar([t * (1 - q / 4) for q in (1, 2, 3)], [st.mean(med[t, q]) for q in (1, 2, 3)], yerr=[ic(med[t, q]) for q in (1, 2, 3)], color=color, marker=marca, ms=7, mec="white", ls="none", elinewidth=1.2, label=f"{nom[2]}{t}", zorder=3)
        e1.axhline(0, color=TEXTO2, lw=1)
        e1.set_xticks((1, 2, 3), ("1/4", "2/4", "3/4"))
        e1.set_xlim(0.6, 3.4)
        e1.set_ylim(-0.115, 0.012)
        e2.plot(ts, g, "-", marker="D", ms=4, color=TEXTO2, lw=1.4, label=nom[1], zorder=2)
        e2.set_xscale("log")
        e2.set_xticks((50, 100, 200, 400, 800), ("50", "100", "200", "400", "800"))
        e2.minorticks_off()
        e2.set_ylim(0.4, 1)
        for t, color, marca, tr in ((100, TEXTO2, "D", ":"), (200, NARANJA, "o", "-"), (400, AGUA, "^", "--"), (800, AZUL, "s", "-.")):
            v = c[t]
            e3.plot(qs[:-1], v[:-1], tr, color=color, lw=1.6, label=f"{t} {nom[0]}")
            i = min(range(len(qs) - 1), key=lambda k: v[k])
            e3.plot(qs[i], v[i], marca, color=color, ms=9, mec="white", zorder=4)
        e3.axhline(0, color=TEXTO2, lw=1)
        e3.set_ylim(-0.018, 0.012)
        e3.set_xticks((0, .25, .5, .75, 1))
        for e, x, y, ti, le, f in ((e1, xa, ya, tit[0], "a", "{:.2f}"), (e2, xb, yb, tit[1], "b", "{:.1f}"), (e3, xc, yc, tit[2], "c", "{:.3f}")):
            e.set_xlabel(x)
            e.set_ylabel(y)
            e.set_title(ti, fontsize=10, loc="left")
            e.yaxis.set_major_formatter(num(f))
            e.text(-0.17, 1.05, le, transform=e.transAxes, fontsize=13, fontweight="bold", ha="right")
            e.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncols=2, fontsize=9)
        e3.xaxis.set_major_formatter(num("{:g}"))
        fig.tight_layout()
        guardar(fig, 12, lengua)


if __name__ == "__main__":
    import sys
    os.makedirs(SALIDA, exist_ok=True)
    todas = {1: figura1, 2: figura2, 3: figura3, 4: figura4, 5: figura5, 6: figura6, 7: figura7, 8: figura8,
             9: figura9, 10: figura10, 11: figura11, 12: figura12}
    pedidas = [int(x) for x in sys.argv[1:]] or sorted(todas)
    for n in pedidas:
        todas[n]()
    print("listo: figuras/")
