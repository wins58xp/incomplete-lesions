"""Parte 34 de INVESTIGACION.md: las cifras del anexo que no están en check_article.py, recalculadas desde los datos crudos.

    python3 check_supplement.py > corrida_revision/cotejo_anexo.txt      # cerca de un minuto; necesita numpy, pandas y scipy

No usa código de los otros programas ni sus tablas resumidas. Cada línea: sección, qué es, lo que dice el anexo, lo
recalculado y si coincide al redondear a los decimales del anexo.
"""
from itertools import combinations
from math import factorial

import numpy as np
import pandas as pd
from scipy.stats import binomtest

bad = total = 0
M = [f"m{k}" for k in range(8)]
PREC, GAN = 4, 7


def view(sec, that, says, sale, dec=3):
    global bad, total
    total += 1
    is_ok = abs(float(sale) - says) <= 0.5 * 10 ** -dec + 1e-9
    bad += not is_ok
    print(f"{'  igual ' if is_ok else '**DISTINTO'} {sec:5} {that}: dice {says}, sale {float(sale):.{dec + 2}f}", flush=True)


def title_(t):
    print("== " + t)


def span(sec, that, lo, hi, x, dec=3, mean_=None):
    view(sec, that + ", menor", lo, np.min(x), dec)
    view(sec, that + ", mayor", hi, np.max(x), dec)
    if mean_ is not None:
        view(sec, that + ", media", mean_, np.mean(x), dec)


def interaction(v, S):
    """Índice de interacción de Shapley del conjunto S. v[..., mascara], bit en 1 = presente. Con |S| = 1 es Shapley."""
    v = np.asarray(v)
    n = v.shape[-1].bit_length() - 1
    q = np.arange(1 << n)
    c = np.array([bin(x).count("1") for x in q])
    b = sum(1 << i for i in S)
    outside = q[(q & b) == 0]
    s = len(S)
    w = np.array([factorial(t) * factorial(n - t - s) / factorial(n - s + 1) for t in c[outside]])
    d = 0
    for k in range(s + 1):
        for L in combinations(S, k):
            d = d + (-1) ** (s - k) * v[..., outside | sum(1 << i for i in L)]
    return (d * w).sum(-1)


def shapley(v):
    n = np.asarray(v).shape[-1].bit_length() - 1
    return np.stack([interaction(v, (i,)) for i in range(n)], -1)


def p_sign(x):
    a, b = int((x > 0).sum()), int((x < 0).sum())
    return binomtest(a, a + b).pvalue


def steady(x):
    x = np.asarray(x)
    return (np.all(x > 0) or np.all(x < 0)) and abs(x.mean()) > 2 * x.std(ddof=1) / len(x) ** .5


def cube(path_):
    return pd.read_csv(path_).sort_values(["semilla", "momento", "mascara"])[M].values.reshape(20, 2, 4096, 8)


# ---------------------------------------------------------------- A3
title_("A3.1 a A3.4 Todo o nada")
T = cube("corrida_20/resultados_semillas.csv")
D4 = 0b1111 << 6
g, pr = T[:, 0, :, GAN], T[:, 0, :, PREC]
span("A3.1", "quitar las cuatro dopamina", .403, .642, g[:, 4095] - g[:, 4095 ^ D4], mean_=.512)
q = np.arange(4096)
others = q[(q & D4) == 0]
dif = (g[:, others | D4] - g[:, others])
for name_, x in (("con la media de los 20", dif.mean(0)), ("sumando individuos", dif)):
    print(f"          agregar las cuatro ({name_}): ayuda {(x > 1e-9).sum()}, perjudica {(x < -1e-9).sum()}, nada {(abs(x) <= 1e-9).sum()}")
x = dif.mean(0)
view("A3.1", "combinaciones en que ayuda", 96, (x > 1e-9).sum(), 0)
view("A3.1", "combinaciones en que perjudica", 96, (x < -1e-9).sum(), 0)
view("A3.1", "combinaciones sin cambio", 64, (abs(x) <= 1e-9).sum(), 0)
GR = [(0, 1), (2, 3, 4, 5), (6, 7, 8, 9), (10, 11)]                 # relojes, valor, dopamina, actores
bg = [sum(1 << i for i in G) for G in GR]
mg = np.array([sum(bg[k] for k in range(4) if h >> k & 1) for h in range(16)])


def groups(v):
    return v[..., mg]


span("A3.1", "Shapley del grupo dopamina", .083, .193, shapley(groups(g))[:, 2], mean_=.131)


def owen(v):
    r = np.zeros(v.shape[:-1] + (12,))
    for k, G in enumerate(GR):
        rest = [j for j in range(4) if j != k]
        for a in range(4):
            for H in combinations(rest, a):
                wh = factorial(a) * factorial(3 - a) / factorial(4)
                base = sum(bg[j] for j in H)
                for i in G:
                    com = [z for z in G if z != i]
                    for t in range(len(com) + 1):
                        wt = factorial(t) * factorial(len(G) - 1 - t) / factorial(len(G))
                        for Z in combinations(com, t):
                            m = base + sum(1 << z for z in Z)
                            r[..., i] += wh * wt * (v[..., m | 1 << i] - v[..., m])
    return r


O, SH = owen(g), shapley(g)
span("A3.1", "Owen de cada dopamina (medias)", .032, .033, O[:, 6:10].mean(0))
view("A3.1", "dopamina firmes con Owen", 4, sum(steady(O[:, i]) for i in range(6, 10)), 0)
view("A3.1", "regiones firmes con Shapley", 3, sum(steady(SH[:, i]) for i in range(12)), 0)
view("A3.1", "regiones firmes con Owen", 7, sum(steady(O[:, i]) for i in range(12)), 0)
I4 = interaction(g, (6, 7, 8, 9))
span("A3.2", "interacción de orden 4", -.185, -.037, I4, mean_=-.132)
span("A3.2", "media de las seis parejas", -.008, .024, np.mean([interaction(g, p) for p in combinations(range(6, 10), 2)], 0))
span("A3.2", "los dos actores", -.568, -.133, interaction(g, (10, 11)))
span("A3.2", "dopamina y relojes, como grupos", .292, .448, interaction(groups(g), (0, 2)))
SP = shapley(pr)
view("A3.3", "valor_3", .161, SP[:, 4].mean())
print(f"          valor_3: desviación {SP[:, 4].std(ddof=1):.4f}, error estándar {SP[:, 4].std(ddof=1) / 20 ** .5:.4f} (dice ± 0,011)")
span("A3.3", "precisión sin reloj_luz", .003, .133, pr[:, 4094])
span("A3.3", "precisión sana", .461, .688, pr[:, 4095])
view("A3.4", "desviación de actor_1, Shapley", .059, SH[:, 10].std(ddof=1))
view("A3.4", "desviación de actor_1, lesión de a una", .181, (g[:, 4095] - g[:, 4095 ^ 1 << 10]).std(ddof=1))
fall = [f"{'antes' if mo == 0 else 'después'} {med} r{i}" for mo in (0, 1) for med in (PREC, GAN) for i in range(12)
        if steady(shapley(T[:5, mo, :, med])[:, i]) and not steady(shapley(T[:, mo, :, med])[:, i])]
print("          firmes con 5 individuos y no con 20 (4 = precisión, 7 = ganancia):", ", ".join(fall))
view("A3.4", "firmes con cinco que se caen, antes de aprender", 5, sum(z.startswith("antes") for z in fall), 0)

title_("A3.5 Promedio y suma")
TS = cube("corrida_suma/resultados_semillas_suma.csv")
gs = TS[:, 0, :, GAN]
view("A3.5", "el circuito sano es idéntico, individuos", 20, (TS[:, 0, 4095] == T[:, 0, 4095]).all(1).sum(), 0)
for n, v, a, b, c, d in (("promedio", g, 94, 107, 93, 117), ("suma", gs, 41, 72, 32, 76)):
    one_ = 100 * np.stack([v[:, 4095 ^ D4 | 1 << k] for k in range(6, 10)], 1) / v[:, 4095][:, None]
    span("A3.5", f"{n}, una sola, por individuo %", a, b, one_.mean(1), 0)
    span("A3.5", f"{n}, una sola, por separado %", c, d, one_, 0)
    if n == "suma":
        view("A3.5", "suma, media %", 58, one_.mean(), 0)
        view("A3.5", "suma, bajo 93 %, individuos", 20, (one_.mean(1) < 93).sum(), 0)
x = interaction(gs, (6, 7, 8, 9))
view("A3.5", "orden 4 con suma, media", .098, x.mean())
view("A3.5", "orden 4 con suma, positiva en", 18, (x > 0).sum(), 0)
view("A3.5", "p sin corregir x 10^4", 4.0, p_sign(x) * 1e4, 1)

title_("A3.6 Señales distintas")
d = pd.read_csv("corrida_senales/senales.csv")
V = {k: h.sort_values(["semilla", "combo"])[M + ["error_valor"]].values.reshape(20, 128, 9) for k, h in d.groupby(["lectura", "senal", "momento"])}
RE = 0b1110000


def alive_(sen, mo, med, n):
    return np.mean([V["promedio", sen, mo][:, RE + sum(1 << i for i in c), med] for c in combinations(range(4), n)], 0)


for s in ("igual", "canal", "asimetrica"):
    view("A3.6", f"ganancia sana, {s}", .843, alive_(s, 0, GAN, 4).mean())
c1 = {s: alive_(s, 0, GAN, 4) - alive_(s, 0, GAN, 3) for s in ("igual", "canal", "asimetrica")}
view("A3.6", "por canal cuesta más que iguales, individuos", 17, (c1["canal"] > c1["igual"]).sum(), 0)
view("A3.6", "por canal, ganancia con tres", .820, alive_("canal", 0, GAN, 3).mean())
view("A3.6", "   % de lo que cuesta perder las cuatro", 4, 100 * c1["canal"].mean() / (alive_("canal", 0, GAN, 4) - alive_("canal", 0, GAN, 0)).mean(), 0)
i4 = {s: interaction(V["promedio", s, 0][:, :, GAN], (0, 1, 2, 3)) for s in ("igual", "canal", "asimetrica")}
view("A3.6", "orden 4, canal", -.111, i4["canal"].mean())
view("A3.6", "orden 4, igual", -.126, i4["igual"].mean())
print("          canal menos igual, positiva en", (i4["canal"] > i4["igual"]).sum(), "(dice 10 de 20)")
view("A3.6", "después, perder una peor que cuatro, individuos", 10, (alive_("canal", 1, GAN, 3) < alive_("canal", 1, GAN, 0)).sum(), 0)
view("A3.6", "precisión sana", .575, alive_("canal", 0, PREC, 4).mean())
view("A3.6", "precisión con tres, canal", .243, alive_("canal", 0, PREC, 3).mean())
view("A3.6", "precisión con tres, igual", .560, alive_("igual", 0, PREC, 3).mean())
for n, says in ((4, .188), (3, .780), (0, .186)):
    view("A3.6", f"error del valor después, canal, {n} vivas", says, alive_("canal", 1, 8, n).mean())
view("A3.6", "   con tres, peor que sin ninguna, individuos", 20, (alive_("canal", 1, 8, 3) > alive_("canal", 1, 8, 0)).sum(), 0)
view("A3.6", "asimétrica, perder una", .007, c1["asimetrica"].mean())
view("A3.6", "asimétrica, orden 4 positiva en", 17, (i4["asimetrica"] > 0).sum(), 0)
alone = [V["promedio", "asimetrica", 0][:, RE + (1 << k), GAN].mean() for k in range(4)]
view("A3.6", "asimétrica, sola la más optimista", .053, alone[0])
view("A3.6", "asimétrica, sola la más pesimista", .756, alone[3])
view("A3.6", "asimétrica, ninguna", .332, alive_("asimetrica", 0, GAN, 0).mean())
print("          solas, de la dopamina_1 a la 4:", np.round(alone, 3))

# ---------------------------------------------------------------- A4
title_("A4.1 a A4.3 Lesiones parciales del circuito")
R, S = {}, {}
for shape_, path_, a, b in (("inter", "corrida_parciales/parciales.csv", "S", "R_valor"), ("aten", "corrida_atenuadas/atenuadas.csv", "Sa", "Ra_valor")):
    d = pd.read_csv(path_)
    r = d[d.familia == b]
    R[shape_] = np.full((20, 2, 5, 5, 5, 5, 8), np.nan)
    R[shape_][tuple(r[c].values for c in ("semilla", "momento", "s2", "s3", "s4", "s5"))] = r[M].values
    s = d[d.familia == a].copy()
    s["q"] = sum((s[f"s{i}"].values == 4).astype(int) << i for i in range(12))
    S[shape_] = s.sort_values(["semilla", "momento", "q"])[M].values.reshape(20, 2, 4096, 8)
    if shape_ == "inter":
        MU = d[d.familia == "M"].copy()


def reg(shape_, k, s, med=PREC, mo=0):
    ix = [4, 4, 4, 4]
    ix[k] = s
    return R[shape_][(slice(None), mo, *ix, med)]


x = reg("inter", 3, 2) - reg("inter", 3, 0)
view("A4.1", "valor_4 a ratos menos muerta", -.163, x.mean())
for k, n in ((0, 17), (1, 15), (2, 0)):
    view("A4.1", f"valor_{k + 1} a ratos peor que muerta en", n, (reg("inter", k, 2) < reg("inter", k, 0)).sum(), 0)
view("A4.2", "atenuada menos muerta", .103, (reg("aten", 3, 2) - reg("aten", 3, 0)).mean())
view("A4.2", "atenuada menos intermitente", .266, (reg("aten", 3, 2) - reg("inter", 3, 2)).mean())
view("A4.2", "valor_3 atenuada a 2/4", .556, reg("aten", 2, 2).mean())
view("A4.2", "valor_3 a 0/4", .023, reg("aten", 2, 0).mean())
ks = [f"k{i}" for i in range(12)]


def dies(regs, en):
    ok = np.all([(MU[f"k{i}"] == (en if i in regs else -1)) for i in range(12)], 0)
    return MU[ok].sort_values("semilla")


x0, x150 = g[:, 4095 ^ 1 << 10], dies([10], 150).m7.values
view("A4.3", "actor_1 falta desde el principio", .831, x0.mean())
view("A4.3", "actor_1 muere en el 150", .466, x150.mean())
view("A4.3", "   diferencia", -.365, (x150 - x0).mean())
view("A4.3", "   peor en", 19, (x150 < x0).sum(), 0)
view("A4.3", "   mejor en", 0, (x150 > x0).sum(), 0)
y = dies([6, 7, 8, 9], 150)
sin = g[:, 4095 ^ D4]
if len(y):
    r1, r2 = (y.m7.values - sin).mean() / (g[:, 4095] - sin).mean(), y.m7.mean() / g[:, 4095].mean()
    print(f"          dopamina muere en el 150: recupera {100 * r1:.1f} % de lo perdido; ganancia {100 * r2:.1f} % de la sana; media de razones {100 * ((y.m7.values - sin) / (g[:, 4095] - sin)).mean():.1f} % (dice 94)")
else:
    print("          sin filas para la muerte de las cuatro dopamina;", MU[ks].drop_duplicates().shape)

title_("A4.4 Red de módulos")
d = pd.read_csv("corrida_modulos/modulos_resultados.csv")
e = d[d.tipo != "curva"].sort_values(["variante", "tipo", "momento", "individuo", "mascara"])
MOD = {k: h[M[:4]].values.reshape(20, 64, 4) for k, h in e.groupby(["variante", "tipo", "momento"])}
var = {v: h for v, h in d.groupby("variante")}
print("          variantes:", list(var), "; la 1 es sin normalización según check_article.py")
SN, CN = 1, [v for v in var if v != 1][0]
f = {k: shapley(v[:, :, 2])[:, 2] for k, v in MOD.items()}
for v, a, b in ((SN, -.504, -.032), (CN, -.503, -.093)):
    for mo, says in ((0, a), (1, b)):
        x = (f[v, "aten", mo] - f[v, "inter", mo]) / f[v, "todo", mo]
        view("A4.4", f"Q1/Q2 variante {v}, {'después' if mo else 'antes'}", says, x.mean())
        if mo == 0:
            view("A4.4", "   negativa en", 20, (x < 0).sum(), 0)
    view("A4.4", f"fuerte atenuado variante {v}", 0, f[v, "aten", 0].mean())
    view("A4.4", "   individuos en 0,000", 20, (abs(f[v, "aten", 0]) < .0005).sum(), 0)
x = f[SN, "aten", 1] / f[SN, "todo", 1]
span("A4.4", "los otros 9 conservan", .71, 1.41, x[x > .05], 2)
c = d[(d.variante == CN) & (d.momento == 0) & (d.tipo == "curva") & (d.modulo == 5) & (d.salud == 2) & (d.forma == "intermitente")].sort_values("individuo").m0.values
x = c - MOD[CN, "todo", 0][:, 31, 0]
view("A4.4", "ruido a ratos peor que muerto, con normalización", 15, (x < 0).sum(), 0)
view("A4.4", "   mediana, diezmilésimas", -3, np.median(x) * 1e4, 0)
view("A4.4", "   media", .004, x.mean())
for med in range(4):
    z = {v: interaction(MOD[v, "todo", 0][:, :, med], (0, 1)) for v in (SN, CN)}
    if med == 1:
        view("A4.4", "interacción de la pareja", -.320, z[SN].mean())
        view("A4.4", "   negativa en", 20, (z[SN] < 0).sum(), 0)
    print(f"          interacción de la pareja, medida m{med}: " + "; ".join(f"variante {v}: {a.mean():.3f}, negativa en {(a < 0).sum()}" for v, a in z.items()) + " (dice -0,320 en 20)")

title_("A4.5 Tercer sistema")
TER = {}
for path_, red in (("corrida_tercero/tercero_resultados.csv", "medias"), ("corrida_tercero2/tercero2_resultados.csv", "bien"), ("corrida_tercero2/tercero2_niveles_resultados.csv", "bien")):
    d = pd.read_csv(path_, usecols=["regla", "individuo", "mapa", "momento", "mascara", "m0"]).sort_values(["regla", "mapa", "momento", "individuo", "mascara"])
    for k, h in d.groupby(["regla", "mapa", "momento"]):
        TER[(red, *k)] = h.m0.values.reshape(20, 1024)
Z = {k: shapley(v) for k, v in TER.items()}


def masked_mean(red, rule, map_, mo):
    b = Z[red, rule, "todo", mo]
    return (Z[red, rule, map_, mo] * (b > 0)).sum(1) / (b * (b > 0)).sum(1)


def A(red, rule, mo, n=""):
    return masked_mean(red, rule, "aten" + n, mo) - masked_mean(red, rule, "inter" + n, mo)


for a, says, neg, dec in ((("medias", "TD", 0), -.53, 20, 2), (("medias", "MC", 0), -.10, 19, 2), (("medias", "TD", 1), .01, None, 2), (("medias", "MC", 1), .03, None, 2),
                          (("bien", "MC", 0), -.015, 12, 3), (("bien", "MC", 0, "1"), -.24, 19, 2), (("bien", "MC", 0, "3"), .02, None, 2)):
    x = A(*a)
    view("A4.5", " ".join(map(str, a)), says, x.mean(), dec)
    if neg is not None:
        view("A4.5", "   negativa en", neg, (x < 0).sum(), 0)
x = A("bien", "MC", 0, "3")
print(f"          daño leve: positiva en {(x > 0).sum()}, negativa en {(x < 0).sum()} (dice 13 de 20); p de 12 de 20: {p_sign(A('bien', 'MC', 0)):.2f} (dice 0,50)")
view("A4.5", "entre niveles, negativa en", 20, (A("bien", "MC", 0, "1") < x).sum(), 0)
for red, rule, mo, i, a in (("medias", "TD", 0, 1.01, .47), ("medias", "MC", 0, .04, -.06), ("bien", "MC", 0, .02, 0), ("medias", "TD", 1, .28, .29), ("medias", "MC", 1, .30, .33), ("bien", "MC", 1, .23, .21)):
    view("A4.5", f"conserva {red} {rule} {'después' if mo else 'antes'}, intermitente", i, masked_mean(red, rule, "inter", mo).mean(), 2)
    view("A4.5", f"conserva {red} {rule} {'después' if mo else 'antes'}, atenuada", a, masked_mean(red, rule, "aten", mo).mean(), 2)
P = {("todo", mo): shapley(T[:, mo, :, PREC])[:, 4] for mo in (0, 1)} | {(k, mo): shapley(S[k][:, mo, :, PREC])[:, 4] for k in S for mo in (0, 1)}
for mo, a, i in ((0, .09, .66), (1, .34, .88)):
    view("A4.5", f"valor_3 {'después' if mo else 'antes'}, atenuada", a, (P["aten", mo] / P["todo", mo]).mean(), 2)
    view("A4.5", f"valor_3 {'después' if mo else 'antes'}, intermitente", i, (P["inter", mo] / P["todo", mo]).mean(), 2)
row = np.arange(20)[:, None]


def three(red, rule):
    minus = np.argsort(Z[red, rule, "todo", 0], 1)[:, :3]
    m = 1023 - (1 << minus)
    map_ = (Z[red, rule, "inter", 0][row, minus] - Z[red, rule, "todo", 0][row, minus]).mean(1)
    return map_, (TER[red, rule, "inter", 0][row, m] - TER[red, rule, "todo", 0][row, m]).mean(1)


x = three("bien", "MC")[0]
view("A4.5", "los 3 que menos aportan, mapa intermitente", -.031, x.mean())
view("A4.5", "   bajo en", 20, (x < 0).sum(), 0)

title_("A4.6 Salud continua")


def cont(R, spans):
    return sum(shapley(np.stack([R[(slice(None), 0, *[hi if q >> k & 1 else lo for k in range(4)], PREC)] for q in range(16)], -1)) for lo, hi in spans)


fine = [(0, 1), (1, 2), (2, 3), (3, 4)]
a, b = cont(R["inter"], fine)[:, 3], cont(R["inter"], [(2, 4)])[:, 3]
view("A4.6", "valor_4 a 2/4", .121, b.mean())
view("A4.6", "continuo menor que a 2/4 en", 12, (a < b).sum(), 0)
t, c, m = (cont(R["aten"], z)[:, 2] for z in ([(0, 4)], fine, [(2, 4)]))
view("A4.6", "V1: continuo más cerca que a 2/4, individuos", 20, (c > t / 2).sum(), 0)
d = pd.read_csv("corrida_continua/modulos_continua.csv")
print("          formas:", d.forma.unique(), "anchos:", d.ancho.unique())
C = {k: shapley(h.sort_values(["individuo", "mascara"]).m2.values.reshape(20, 64))[:, 2] for k, h in d[(d.momento == 0) & (d.ancho == d.ancho.min())].groupby(["forma", "abajo"])}
for fo in d.forma.unique():
    per = np.stack([C[k] for k in sorted(C) if k[0] == fo], 1)
    print(f"          fuerte, {fo}: % por octavo", np.round(100 * (per / per.sum(1, keepdims=True)).mean(0), 1))
x = MOD[SN, "aten", 1][:, 0, 0]
view("A4.6", "red entrenada, la mitad de las unidades de todos", -.62, x.mean(), 2)
view("A4.6", "   peor que ninguna en", 13, (x < MOD[SN, "todo", 1][:, 0, 0]).sum(), 0)

title_("A4.7 Lesiones muy pequeñas")
d = pd.concat([pd.read_csv("corrida_minusculas/precisiones.csv"), pd.read_csv("corrida_minusculas/pareja.csv")]).sort_values(["aprende", "forma", "octavos", "semilla", "mascara"])
MIN = {k: h.precision.values.reshape(100, 64) for k, h in d.groupby(["aprende", "forma", "octavos"])}
part = lambda v: (lambda f: f[:, 2] / abs(f).sum(1))(shapley(v))
ref = part(MIN[0, 2, 0])
v = MIN[0, 0, 7]
view("A4.7", "Shapley, se equivoca a ratos, ya no aprende", 26, ((np.ptp(v, 1) >= .005) & (part(v) >= ref / 2)).sum(), 0)
for fo in (2, 3):
    print(f"          sigue aprendiendo, forma {fo}: la precisión varía {np.median(np.ptp(MIN[1, fo, 7], 1)):.5f} (mediana), {np.ptp(MIN[1, fo, 7], 1).mean():.5f} (media) (dice 0,0003)")
intact_, nothing = MIN[0, 0, 0][:, 63], MIN[0, 2, 0][:, 0]
for o, says in ((4, .2499), (7, .0156)):
    view("A4.7", f"pérdida con {8 - o}/8", says, np.median((intact_ - MIN[0, 3, o][:, 0]) / (intact_ - nothing)), 4)
view("A4.7", "quitar la mitad de las unidades, veces", 1.45, np.median((intact_ - MIN[0, 2, 4][:, 0]) / (intact_ - nothing)), 2)

# ---------------------------------------------------------------- A5
title_("A5.4 y A5.5 Diferencias temporales en los otros sistemas")
d = pd.read_csv("corrida_td/modulos_td_resultados.csv").sort_values(["regla", "tipo", "momento", "individuo", "mascara"])
view("A5.4", "red sana con TD, la menor", .855, d[(d.regla == "TD") & (d.tipo == "todo") & (d.momento == 0) & (d.mascara == 63)].m0.min())
pr4 = []
for rule, dd, nd, sm, ns, dec in (("TD", -.0001, 15, .007, 16, 4), ("MC", None, None, -.020, 16, 4)):
    h = {ti: d[(d.regla == rule) & (d.tipo == ti) & (d.momento == 0)] for ti in ("todo", "inter")}
    x = h["inter"][h["inter"].mascara == 31].m0.values - h["todo"][h["todo"].mascara == 31].m0.values
    if dd is not None:
        view("A5.4", f"{rule}: ruido a ratos menos muerto", dd, x.mean(), dec)
        view("A5.4", "   negativa en", nd, (x < 0).sum(), 0)
    sh = {ti: shapley(h[ti].m0.values.reshape(20, 64))[:, 5] for ti in h}
    y = sh["inter"] - sh["todo"]
    view("A5.4", f"{rule}: Shapley intermitente menos todo o nada", sm, y.mean())
    view("A5.4", "   mismo signo en", ns, max((y > 0).sum(), (y < 0).sum()), 0)
    pr4 += [p_sign(x), p_sign(y)]


def holm(p):
    p = np.asarray(p)
    o, r, m = np.argsort(p), np.zeros(len(p)), 0
    for j, i in enumerate(o):
        m = max(m, min(1, p[i] * (len(p) - j)))
        r[i] = m
    return r


h4 = holm(pr4)
view("A5.4", "p corregido, TD, ruido", .083, h4[0])
view("A5.4", "p corregido, TD, mapa", .047, h4[1])
view("A5.4", "p corregido, MC, mapa", .047, h4[3])
for rule, a, ad, b, n, sg in (("TD", .0005, 4, .004, 15, 1), ("MC", -.002, 3, -.018, 20, -1)):
    y, x = three("medias", rule)
    view("A5.5", f"{rule}: los 3 menores, a ratos menos muerto", a, x.mean(), ad)
    view("A5.5", f"{rule}: mapa intermitente menos todo o nada", b, y.mean())
    view("A5.5", "   mismo signo en", n, (y * sg > 0).sum(), 0)

title_("A5.6 y A5.7 Actores")
G = {t: {k: h.sort_values("semilla").ganancia.values for k, h in pd.read_csv(f"corrida_actores/actores_{t}.csv").groupby(["actor", "salud"])} for t in (200, 800)}
tab = {(200, 1): ((-.051, 92), (-.072, 93), (-.068, 87)), (200, 2): ((-.053, 91), (-.076, 91), (-.063, 94)),
       (800, 1): ((-.009, 72), (-.024, 78), (-.056, 84)), (800, 2): ((-.005, 73), (-.030, 76), (-.050, 81))}
means, medians, hund, ps = {200: [], 800: []}, {200: [], 800: []}, [], []
for (t, a), fil in tab.items():
    for s, (m, n) in enumerate(fil, 1):
        x = G[t][a, s] - G[t][a, 0]
        view("A5.6", f"{t} ensayos, actor_{a}, {s}/4", m, x.mean())
        view("A5.6", "   peor en", n, (x < 0).sum(), 0)
        means[t].append(x.mean()), medians[t].append(np.median(x)), ps.append(p_sign(x))
        if t == 200:
            hund.append((x < -.3).sum())
view("A5.6", "daño medio, 200", -.064, np.mean(means[200]))
view("A5.6", "daño medio, 800", -.029, np.mean(means[800]))
span("A5.6", "medianas, 200", -.050, -.017, medians[200])
view("A5.6", "mediana más grande, 800", -.005, min(medians[800]))
span("A5.6", "pierden más de 0,3", 2, 11, hund, 0)
print(f"          mayor p corregido: {holm(ps).max():.1e} (dice bajo 1e-12)")
intact_all = [v.mean() for (a, s), v in G[200].items() if s == 4]
print("          ganancia sana:", np.round(intact_all, 4), "(dice 0,840)")
view("A5.6", "actor_1 muerto", .854, G[200][1, 0].mean())
view("A5.6", "actor_2 muerto", .842, G[200][2, 0].mean())
s = pd.read_csv("corrida_actores/solos.csv").groupby(["falla", "salud", "ensayos"]).ganancia_solo.mean()
for q4, says in enumerate((.925, .924, .904, .736, .401)):
    view("A5.6", f"sin actor_1, 800, compañero {q4}/4", says, s[1, q4, 800])
c12 = [(s[f, q4, t] - s[f, 0, t]) < 0 for f in (1, 2) for t in (200, 800) for q4 in (1, 2, 3)]
print(f"          casos en que la media queda bajo la del criado solo: {sum(c12)} de 12 (el anexo dice 11 con prueba del signo)")
for that, says, x in (("200, 3/4, regla", .491, s[1, 0, 50]), ("200, 3/4, medido", .610, s[1, 3, 200]), ("800, 3/4, regla", .866, s[2, 0, 200]), ("800, 3/4, medido", .780, s[2, 3, 800])):
    view("A5.7", that, says, x)

title_("A5.8 La muerte que sale limpia")
d = pd.read_csv("corrida_cadena/real.csv")
for k, says in enumerate((-.053, -.029, .211, -.163)):
    y = d[(d.reparto == 0) & (d.region == k + 1)].pivot(index="semilla", columns="salud", values="precision")
    view("A5.8", f"real TD valor_{k + 1}", says, (y[2] - y[0]).mean())
y = d[(d.reparto == 1) & (d.region == 4)].pivot(index="semilla", columns="salud", values="precision")
view("A5.8", "compartida, muerta", .546, y[0].mean())
y = d[(d.reparto == 0) & (d.region == 4)].pivot(index="semilla", columns="salud", values="error")
view("A5.3", "error del valor, TD, valor_4 a ratos menos muerta", -.095, (y[2] - y[0]).mean())
inf = open("corrida_peor/peor_20.txt").read().split("-- MC")[1]
for k, says in enumerate((.110, .098, .154, .161)):
    view("A5.8", f"real MC valor_{k + 1} (del informe, repetido en la parte 34)", says, float(inf.split(f"valor_{k + 1}, precisión temporal: D media ")[1].split()[0]))


d = pd.read_csv("corrida_cadena/ideal.csv")
for r, nom, row4 in ((0, "TD", (-.157, -.165, .190, -.149)), (1, "MC", (.166, .152, .169, .197))):
    for k, says in enumerate(row4):
        y = d[(d.regla == r) & (d.reparto == 0) & (d.falla == 0) & (d.region == k + 1)].pivot_table(index="semilla", columns="salud", values="precision")
        view("A5.8", f"ideal {nom} valor_{k + 1}", says, (y[2] - y[0]).mean())
print(f"\n{total} cifras comparadas, {bad} distintas")
