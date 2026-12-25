"""Parte 34 de INVESTIGACION.md: las cifras del anexo que no están en cotejo_articulo.py, recalculadas desde los datos crudos.

    python3 cotejo_anexo.py > corrida_revision/cotejo_anexo.txt      # cerca de un minuto; necesita numpy, pandas y scipy

No usa código de los otros programas ni sus tablas resumidas. Cada línea: sección, qué es, lo que dice el anexo, lo
recalculado y si coincide al redondear a los decimales del anexo.
"""
from itertools import combinations
from math import factorial

import numpy as np
import pandas as pd
from scipy.stats import binomtest

malas = total = 0
M = [f"m{k}" for k in range(8)]
PREC, GAN = 4, 7


def ver(sec, que, dice, sale, dec=3):
    global malas, total
    total += 1
    bien = abs(float(sale) - dice) <= 0.5 * 10 ** -dec + 1e-9
    malas += not bien
    print(f"{'  igual ' if bien else '**DISTINTO'} {sec:5} {que}: dice {dice}, sale {float(sale):.{dec + 2}f}", flush=True)


def titulo(t):
    print("== " + t)


def rango(sec, que, lo, hi, x, dec=3, media=None):
    ver(sec, que + ", menor", lo, np.min(x), dec)
    ver(sec, que + ", mayor", hi, np.max(x), dec)
    if media is not None:
        ver(sec, que + ", media", media, np.mean(x), dec)


def interaccion(v, S):
    """Índice de interacción de Shapley del conjunto S. v[..., mascara], bit en 1 = presente. Con |S| = 1 es Shapley."""
    v = np.asarray(v)
    n = v.shape[-1].bit_length() - 1
    q = np.arange(1 << n)
    c = np.array([bin(x).count("1") for x in q])
    b = sum(1 << i for i in S)
    fuera = q[(q & b) == 0]
    s = len(S)
    w = np.array([factorial(t) * factorial(n - t - s) / factorial(n - s + 1) for t in c[fuera]])
    d = 0
    for k in range(s + 1):
        for L in combinations(S, k):
            d = d + (-1) ** (s - k) * v[..., fuera | sum(1 << i for i in L)]
    return (d * w).sum(-1)


def shapley(v):
    n = np.asarray(v).shape[-1].bit_length() - 1
    return np.stack([interaccion(v, (i,)) for i in range(n)], -1)


def p_signo(x):
    a, b = int((x > 0).sum()), int((x < 0).sum())
    return binomtest(a, a + b).pvalue


def firme(x):
    x = np.asarray(x)
    return (np.all(x > 0) or np.all(x < 0)) and abs(x.mean()) > 2 * x.std(ddof=1) / len(x) ** .5


def cubo(ruta):
    return pd.read_csv(ruta).sort_values(["semilla", "momento", "mascara"])[M].values.reshape(20, 2, 4096, 8)


# ---------------------------------------------------------------- A3
titulo("A3.1 a A3.4 Todo o nada")
T = cubo("corrida_20/resultados_semillas.csv")
D4 = 0b1111 << 6
g, pr = T[:, 0, :, GAN], T[:, 0, :, PREC]
rango("A3.1", "quitar las cuatro dopamina", .403, .642, g[:, 4095] - g[:, 4095 ^ D4], media=.512)
q = np.arange(4096)
otras = q[(q & D4) == 0]
dif = (g[:, otras | D4] - g[:, otras])
for nombre, x in (("con la media de los 20", dif.mean(0)), ("sumando individuos", dif)):
    print(f"          agregar las cuatro ({nombre}): ayuda {(x > 1e-9).sum()}, perjudica {(x < -1e-9).sum()}, nada {(abs(x) <= 1e-9).sum()}")
x = dif.mean(0)
ver("A3.1", "combinaciones en que ayuda", 96, (x > 1e-9).sum(), 0)
ver("A3.1", "combinaciones en que perjudica", 96, (x < -1e-9).sum(), 0)
ver("A3.1", "combinaciones sin cambio", 64, (abs(x) <= 1e-9).sum(), 0)
GR = [(0, 1), (2, 3, 4, 5), (6, 7, 8, 9), (10, 11)]                 # relojes, valor, dopamina, actores
bg = [sum(1 << i for i in G) for G in GR]
mg = np.array([sum(bg[k] for k in range(4) if h >> k & 1) for h in range(16)])


def grupos(v):
    return v[..., mg]


rango("A3.1", "Shapley del grupo dopamina", .083, .193, shapley(grupos(g))[:, 2], media=.131)


def owen(v):
    r = np.zeros(v.shape[:-1] + (12,))
    for k, G in enumerate(GR):
        resto = [j for j in range(4) if j != k]
        for a in range(4):
            for H in combinations(resto, a):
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
rango("A3.1", "Owen de cada dopamina (medias)", .032, .033, O[:, 6:10].mean(0))
ver("A3.1", "dopamina firmes con Owen", 4, sum(firme(O[:, i]) for i in range(6, 10)), 0)
ver("A3.1", "regiones firmes con Shapley", 3, sum(firme(SH[:, i]) for i in range(12)), 0)
ver("A3.1", "regiones firmes con Owen", 7, sum(firme(O[:, i]) for i in range(12)), 0)
I4 = interaccion(g, (6, 7, 8, 9))
rango("A3.2", "interacción de orden 4", -.185, -.037, I4, media=-.132)
rango("A3.2", "media de las seis parejas", -.008, .024, np.mean([interaccion(g, p) for p in combinations(range(6, 10), 2)], 0))
rango("A3.2", "los dos actores", -.568, -.133, interaccion(g, (10, 11)))
rango("A3.2", "dopamina y relojes, como grupos", .292, .448, interaccion(grupos(g), (0, 2)))
SP = shapley(pr)
ver("A3.3", "valor_3", .161, SP[:, 4].mean())
print(f"          valor_3: desviación {SP[:, 4].std(ddof=1):.4f}, error estándar {SP[:, 4].std(ddof=1) / 20 ** .5:.4f} (dice ± 0,011)")
rango("A3.3", "precisión sin reloj_luz", .003, .133, pr[:, 4094])
rango("A3.3", "precisión sana", .461, .688, pr[:, 4095])
ver("A3.4", "desviación de actor_1, Shapley", .059, SH[:, 10].std(ddof=1))
ver("A3.4", "desviación de actor_1, lesión de a una", .181, (g[:, 4095] - g[:, 4095 ^ 1 << 10]).std(ddof=1))
caen = [f"{'antes' if mo == 0 else 'después'} {med} r{i}" for mo in (0, 1) for med in (PREC, GAN) for i in range(12)
        if firme(shapley(T[:5, mo, :, med])[:, i]) and not firme(shapley(T[:, mo, :, med])[:, i])]
print("          firmes con 5 individuos y no con 20 (4 = precisión, 7 = ganancia):", ", ".join(caen))
ver("A3.4", "firmes con cinco que se caen, antes de aprender", 5, sum(z.startswith("antes") for z in caen), 0)

titulo("A3.5 Promedio y suma")
TS = cubo("corrida_suma/resultados_semillas_suma.csv")
gs = TS[:, 0, :, GAN]
ver("A3.5", "el circuito sano es idéntico, individuos", 20, (TS[:, 0, 4095] == T[:, 0, 4095]).all(1).sum(), 0)
for n, v, a, b, c, d in (("promedio", g, 94, 107, 93, 117), ("suma", gs, 41, 72, 32, 76)):
    una = 100 * np.stack([v[:, 4095 ^ D4 | 1 << k] for k in range(6, 10)], 1) / v[:, 4095][:, None]
    rango("A3.5", f"{n}, una sola, por individuo %", a, b, una.mean(1), 0)
    rango("A3.5", f"{n}, una sola, por separado %", c, d, una, 0)
    if n == "suma":
        ver("A3.5", "suma, media %", 58, una.mean(), 0)
        ver("A3.5", "suma, bajo 93 %, individuos", 20, (una.mean(1) < 93).sum(), 0)
x = interaccion(gs, (6, 7, 8, 9))
ver("A3.5", "orden 4 con suma, media", .098, x.mean())
ver("A3.5", "orden 4 con suma, positiva en", 18, (x > 0).sum(), 0)
ver("A3.5", "p sin corregir x 10^4", 4.0, p_signo(x) * 1e4, 1)

titulo("A3.6 Señales distintas")
d = pd.read_csv("corrida_senales/senales.csv")
V = {k: h.sort_values(["semilla", "combo"])[M + ["error_valor"]].values.reshape(20, 128, 9) for k, h in d.groupby(["lectura", "senal", "momento"])}
RE = 0b1110000


def vivas(sen, mo, med, n):
    return np.mean([V["promedio", sen, mo][:, RE + sum(1 << i for i in c), med] for c in combinations(range(4), n)], 0)


for s in ("igual", "canal", "asimetrica"):
    ver("A3.6", f"ganancia sana, {s}", .843, vivas(s, 0, GAN, 4).mean())
c1 = {s: vivas(s, 0, GAN, 4) - vivas(s, 0, GAN, 3) for s in ("igual", "canal", "asimetrica")}
ver("A3.6", "por canal cuesta más que iguales, individuos", 17, (c1["canal"] > c1["igual"]).sum(), 0)
ver("A3.6", "por canal, ganancia con tres", .820, vivas("canal", 0, GAN, 3).mean())
ver("A3.6", "   % de lo que cuesta perder las cuatro", 4, 100 * c1["canal"].mean() / (vivas("canal", 0, GAN, 4) - vivas("canal", 0, GAN, 0)).mean(), 0)
i4 = {s: interaccion(V["promedio", s, 0][:, :, GAN], (0, 1, 2, 3)) for s in ("igual", "canal", "asimetrica")}
ver("A3.6", "orden 4, canal", -.111, i4["canal"].mean())
ver("A3.6", "orden 4, igual", -.126, i4["igual"].mean())
print("          canal menos igual, positiva en", (i4["canal"] > i4["igual"]).sum(), "(dice 10 de 20)")
ver("A3.6", "después, perder una peor que cuatro, individuos", 10, (vivas("canal", 1, GAN, 3) < vivas("canal", 1, GAN, 0)).sum(), 0)
ver("A3.6", "precisión sana", .575, vivas("canal", 0, PREC, 4).mean())
ver("A3.6", "precisión con tres, canal", .243, vivas("canal", 0, PREC, 3).mean())
ver("A3.6", "precisión con tres, igual", .560, vivas("igual", 0, PREC, 3).mean())
for n, dice in ((4, .188), (3, .780), (0, .186)):
    ver("A3.6", f"error del valor después, canal, {n} vivas", dice, vivas("canal", 1, 8, n).mean())
ver("A3.6", "   con tres, peor que sin ninguna, individuos", 20, (vivas("canal", 1, 8, 3) > vivas("canal", 1, 8, 0)).sum(), 0)
ver("A3.6", "asimétrica, perder una", .007, c1["asimetrica"].mean())
ver("A3.6", "asimétrica, orden 4 positiva en", 17, (i4["asimetrica"] > 0).sum(), 0)
solas = [V["promedio", "asimetrica", 0][:, RE + (1 << k), GAN].mean() for k in range(4)]
ver("A3.6", "asimétrica, sola la más optimista", .053, solas[0])
ver("A3.6", "asimétrica, sola la más pesimista", .756, solas[3])
ver("A3.6", "asimétrica, ninguna", .332, vivas("asimetrica", 0, GAN, 0).mean())
print("          solas, de la dopamina_1 a la 4:", np.round(solas, 3))

# ---------------------------------------------------------------- A4
titulo("A4.1 a A4.3 Lesiones parciales del circuito")
R, S = {}, {}
for forma, ruta, a, b in (("inter", "corrida_parciales/parciales.csv", "S", "R_valor"), ("aten", "corrida_atenuadas/atenuadas.csv", "Sa", "Ra_valor")):
    d = pd.read_csv(ruta)
    r = d[d.familia == b]
    R[forma] = np.full((20, 2, 5, 5, 5, 5, 8), np.nan)
    R[forma][tuple(r[c].values for c in ("semilla", "momento", "s2", "s3", "s4", "s5"))] = r[M].values
    s = d[d.familia == a].copy()
    s["q"] = sum((s[f"s{i}"].values == 4).astype(int) << i for i in range(12))
    S[forma] = s.sort_values(["semilla", "momento", "q"])[M].values.reshape(20, 2, 4096, 8)
    if forma == "inter":
        MU = d[d.familia == "M"].copy()


def reg(forma, k, s, med=PREC, mo=0):
    ix = [4, 4, 4, 4]
    ix[k] = s
    return R[forma][(slice(None), mo, *ix, med)]


x = reg("inter", 3, 2) - reg("inter", 3, 0)
ver("A4.1", "valor_4 a ratos menos muerta", -.163, x.mean())
for k, n in ((0, 17), (1, 15), (2, 0)):
    ver("A4.1", f"valor_{k + 1} a ratos peor que muerta en", n, (reg("inter", k, 2) < reg("inter", k, 0)).sum(), 0)
ver("A4.2", "atenuada menos muerta", .103, (reg("aten", 3, 2) - reg("aten", 3, 0)).mean())
ver("A4.2", "atenuada menos intermitente", .266, (reg("aten", 3, 2) - reg("inter", 3, 2)).mean())
ver("A4.2", "valor_3 atenuada a 2/4", .556, reg("aten", 2, 2).mean())
ver("A4.2", "valor_3 a 0/4", .023, reg("aten", 2, 0).mean())
ks = [f"k{i}" for i in range(12)]


def muere(regs, en):
    ok = np.all([(MU[f"k{i}"] == (en if i in regs else -1)) for i in range(12)], 0)
    return MU[ok].sort_values("semilla")


x0, x150 = g[:, 4095 ^ 1 << 10], muere([10], 150).m7.values
ver("A4.3", "actor_1 falta desde el principio", .831, x0.mean())
ver("A4.3", "actor_1 muere en el 150", .466, x150.mean())
ver("A4.3", "   diferencia", -.365, (x150 - x0).mean())
ver("A4.3", "   peor en", 19, (x150 < x0).sum(), 0)
ver("A4.3", "   mejor en", 0, (x150 > x0).sum(), 0)
y = muere([6, 7, 8, 9], 150)
sin = g[:, 4095 ^ D4]
if len(y):
    r1, r2 = (y.m7.values - sin).mean() / (g[:, 4095] - sin).mean(), y.m7.mean() / g[:, 4095].mean()
    print(f"          dopamina muere en el 150: recupera {100 * r1:.1f} % de lo perdido; ganancia {100 * r2:.1f} % de la sana; media de razones {100 * ((y.m7.values - sin) / (g[:, 4095] - sin)).mean():.1f} % (dice 94)")
else:
    print("          sin filas para la muerte de las cuatro dopamina;", MU[ks].drop_duplicates().shape)

titulo("A4.4 Red de módulos")
d = pd.read_csv("corrida_modulos/modulos_resultados.csv")
e = d[d.tipo != "curva"].sort_values(["variante", "tipo", "momento", "individuo", "mascara"])
MOD = {k: h[M[:4]].values.reshape(20, 64, 4) for k, h in e.groupby(["variante", "tipo", "momento"])}
var = {v: h for v, h in d.groupby("variante")}
print("          variantes:", list(var), "; la 1 es sin normalización según cotejo_articulo.py")
SN, CN = 1, [v for v in var if v != 1][0]
f = {k: shapley(v[:, :, 2])[:, 2] for k, v in MOD.items()}
for v, a, b in ((SN, -.504, -.032), (CN, -.503, -.093)):
    for mo, dice in ((0, a), (1, b)):
        x = (f[v, "aten", mo] - f[v, "inter", mo]) / f[v, "todo", mo]
        ver("A4.4", f"Q1/Q2 variante {v}, {'después' if mo else 'antes'}", dice, x.mean())
        if mo == 0:
            ver("A4.4", "   negativa en", 20, (x < 0).sum(), 0)
    ver("A4.4", f"fuerte atenuado variante {v}", 0, f[v, "aten", 0].mean())
    ver("A4.4", "   individuos en 0,000", 20, (abs(f[v, "aten", 0]) < .0005).sum(), 0)
x = f[SN, "aten", 1] / f[SN, "todo", 1]
rango("A4.4", "los otros 9 conservan", .71, 1.41, x[x > .05], 2)
c = d[(d.variante == CN) & (d.momento == 0) & (d.tipo == "curva") & (d.modulo == 5) & (d.salud == 2) & (d.forma == "intermitente")].sort_values("individuo").m0.values
x = c - MOD[CN, "todo", 0][:, 31, 0]
ver("A4.4", "ruido a ratos peor que muerto, con normalización", 15, (x < 0).sum(), 0)
ver("A4.4", "   mediana, diezmilésimas", -3, np.median(x) * 1e4, 0)
ver("A4.4", "   media", .004, x.mean())
for med in range(4):
    z = {v: interaccion(MOD[v, "todo", 0][:, :, med], (0, 1)) for v in (SN, CN)}
    if med == 1:
        ver("A4.4", "interacción de la pareja", -.320, z[SN].mean())
        ver("A4.4", "   negativa en", 20, (z[SN] < 0).sum(), 0)
    print(f"          interacción de la pareja, medida m{med}: " + "; ".join(f"variante {v}: {a.mean():.3f}, negativa en {(a < 0).sum()}" for v, a in z.items()) + " (dice -0,320 en 20)")

titulo("A4.5 Tercer sistema")
TER = {}
for ruta, red in (("corrida_tercero/tercero_resultados.csv", "medias"), ("corrida_tercero2/tercero2_resultados.csv", "bien"), ("corrida_tercero2/tercero2_niveles_resultados.csv", "bien")):
    d = pd.read_csv(ruta, usecols=["regla", "individuo", "mapa", "momento", "mascara", "m0"]).sort_values(["regla", "mapa", "momento", "individuo", "mascara"])
    for k, h in d.groupby(["regla", "mapa", "momento"]):
        TER[(red, *k)] = h.m0.values.reshape(20, 1024)
Z = {k: shapley(v) for k, v in TER.items()}


def con(red, regla, mapa, mo):
    b = Z[red, regla, "todo", mo]
    return (Z[red, regla, mapa, mo] * (b > 0)).sum(1) / (b * (b > 0)).sum(1)


def A(red, regla, mo, n=""):
    return con(red, regla, "aten" + n, mo) - con(red, regla, "inter" + n, mo)


for a, dice, neg, dec in ((("medias", "TD", 0), -.53, 20, 2), (("medias", "MC", 0), -.10, 19, 2), (("medias", "TD", 1), .01, None, 2), (("medias", "MC", 1), .03, None, 2),
                          (("bien", "MC", 0), -.015, 12, 3), (("bien", "MC", 0, "1"), -.24, 19, 2), (("bien", "MC", 0, "3"), .02, None, 2)):
    x = A(*a)
    ver("A4.5", " ".join(map(str, a)), dice, x.mean(), dec)
    if neg is not None:
        ver("A4.5", "   negativa en", neg, (x < 0).sum(), 0)
x = A("bien", "MC", 0, "3")
print(f"          daño leve: positiva en {(x > 0).sum()}, negativa en {(x < 0).sum()} (dice 13 de 20); p de 12 de 20: {p_signo(A('bien', 'MC', 0)):.2f} (dice 0,50)")
ver("A4.5", "entre niveles, negativa en", 20, (A("bien", "MC", 0, "1") < x).sum(), 0)
for red, regla, mo, i, a in (("medias", "TD", 0, 1.01, .47), ("medias", "MC", 0, .04, -.06), ("bien", "MC", 0, .02, 0), ("medias", "TD", 1, .28, .29), ("medias", "MC", 1, .30, .33), ("bien", "MC", 1, .23, .21)):
    ver("A4.5", f"conserva {red} {regla} {'después' if mo else 'antes'}, intermitente", i, con(red, regla, "inter", mo).mean(), 2)
    ver("A4.5", f"conserva {red} {regla} {'después' if mo else 'antes'}, atenuada", a, con(red, regla, "aten", mo).mean(), 2)
P = {("todo", mo): shapley(T[:, mo, :, PREC])[:, 4] for mo in (0, 1)} | {(k, mo): shapley(S[k][:, mo, :, PREC])[:, 4] for k in S for mo in (0, 1)}
for mo, a, i in ((0, .09, .66), (1, .34, .88)):
    ver("A4.5", f"valor_3 {'después' if mo else 'antes'}, atenuada", a, (P["aten", mo] / P["todo", mo]).mean(), 2)
    ver("A4.5", f"valor_3 {'después' if mo else 'antes'}, intermitente", i, (P["inter", mo] / P["todo", mo]).mean(), 2)
fila = np.arange(20)[:, None]


def tres(red, regla):
    menos = np.argsort(Z[red, regla, "todo", 0], 1)[:, :3]
    m = 1023 - (1 << menos)
    mapa = (Z[red, regla, "inter", 0][fila, menos] - Z[red, regla, "todo", 0][fila, menos]).mean(1)
    return mapa, (TER[red, regla, "inter", 0][fila, m] - TER[red, regla, "todo", 0][fila, m]).mean(1)


x = tres("bien", "MC")[0]
ver("A4.5", "los 3 que menos aportan, mapa intermitente", -.031, x.mean())
ver("A4.5", "   bajo en", 20, (x < 0).sum(), 0)

titulo("A4.6 Salud continua")


def cont(R, tramos):
    return sum(shapley(np.stack([R[(slice(None), 0, *[hi if q >> k & 1 else lo for k in range(4)], PREC)] for q in range(16)], -1)) for lo, hi in tramos)


fino = [(0, 1), (1, 2), (2, 3), (3, 4)]
a, b = cont(R["inter"], fino)[:, 3], cont(R["inter"], [(2, 4)])[:, 3]
ver("A4.6", "valor_4 a 2/4", .121, b.mean())
ver("A4.6", "continuo menor que a 2/4 en", 12, (a < b).sum(), 0)
t, c, m = (cont(R["aten"], z)[:, 2] for z in ([(0, 4)], fino, [(2, 4)]))
ver("A4.6", "V1: continuo más cerca que a 2/4, individuos", 20, (c > t / 2).sum(), 0)
d = pd.read_csv("corrida_continua/modulos_continua.csv")
print("          formas:", d.forma.unique(), "anchos:", d.ancho.unique())
C = {k: shapley(h.sort_values(["individuo", "mascara"]).m2.values.reshape(20, 64))[:, 2] for k, h in d[(d.momento == 0) & (d.ancho == d.ancho.min())].groupby(["forma", "abajo"])}
for fo in d.forma.unique():
    por = np.stack([C[k] for k in sorted(C) if k[0] == fo], 1)
    print(f"          fuerte, {fo}: % por octavo", np.round(100 * (por / por.sum(1, keepdims=True)).mean(0), 1))
x = MOD[SN, "aten", 1][:, 0, 0]
ver("A4.6", "red entrenada, la mitad de las unidades de todos", -.62, x.mean(), 2)
ver("A4.6", "   peor que ninguna en", 13, (x < MOD[SN, "todo", 1][:, 0, 0]).sum(), 0)

titulo("A4.7 Lesiones muy pequeñas")
d = pd.concat([pd.read_csv("corrida_minusculas/precisiones.csv"), pd.read_csv("corrida_minusculas/pareja.csv")]).sort_values(["aprende", "forma", "octavos", "semilla", "mascara"])
MIN = {k: h.precision.values.reshape(100, 64) for k, h in d.groupby(["aprende", "forma", "octavos"])}
parte = lambda v: (lambda f: f[:, 2] / abs(f).sum(1))(shapley(v))
ref = parte(MIN[0, 2, 0])
v = MIN[0, 0, 7]
ver("A4.7", "Shapley, se equivoca a ratos, ya no aprende", 26, ((np.ptp(v, 1) >= .005) & (parte(v) >= ref / 2)).sum(), 0)
for fo in (2, 3):
    print(f"          sigue aprendiendo, forma {fo}: la precisión varía {np.median(np.ptp(MIN[1, fo, 7], 1)):.5f} (mediana), {np.ptp(MIN[1, fo, 7], 1).mean():.5f} (media) (dice 0,0003)")
sano, nada = MIN[0, 0, 0][:, 63], MIN[0, 2, 0][:, 0]
for o, dice in ((4, .2499), (7, .0156)):
    ver("A4.7", f"pérdida con {8 - o}/8", dice, np.median((sano - MIN[0, 3, o][:, 0]) / (sano - nada)), 4)
ver("A4.7", "quitar la mitad de las unidades, veces", 1.45, np.median((sano - MIN[0, 2, 4][:, 0]) / (sano - nada)), 2)

# ---------------------------------------------------------------- A5
titulo("A5.4 y A5.5 Diferencias temporales en los otros sistemas")
d = pd.read_csv("corrida_td/modulos_td_resultados.csv").sort_values(["regla", "tipo", "momento", "individuo", "mascara"])
ver("A5.4", "red sana con TD, la menor", .855, d[(d.regla == "TD") & (d.tipo == "todo") & (d.momento == 0) & (d.mascara == 63)].m0.min())
pr4 = []
for regla, dd, nd, sm, ns, dec in (("TD", -.0001, 15, .007, 16, 4), ("MC", None, None, -.020, 16, 4)):
    h = {ti: d[(d.regla == regla) & (d.tipo == ti) & (d.momento == 0)] for ti in ("todo", "inter")}
    x = h["inter"][h["inter"].mascara == 31].m0.values - h["todo"][h["todo"].mascara == 31].m0.values
    if dd is not None:
        ver("A5.4", f"{regla}: ruido a ratos menos muerto", dd, x.mean(), dec)
        ver("A5.4", "   negativa en", nd, (x < 0).sum(), 0)
    sh = {ti: shapley(h[ti].m0.values.reshape(20, 64))[:, 5] for ti in h}
    y = sh["inter"] - sh["todo"]
    ver("A5.4", f"{regla}: Shapley intermitente menos todo o nada", sm, y.mean())
    ver("A5.4", "   mismo signo en", ns, max((y > 0).sum(), (y < 0).sum()), 0)
    pr4 += [p_signo(x), p_signo(y)]


def holm(p):
    p = np.asarray(p)
    o, r, m = np.argsort(p), np.zeros(len(p)), 0
    for j, i in enumerate(o):
        m = max(m, min(1, p[i] * (len(p) - j)))
        r[i] = m
    return r


h4 = holm(pr4)
ver("A5.4", "p corregido, TD, ruido", .083, h4[0])
ver("A5.4", "p corregido, TD, mapa", .047, h4[1])
ver("A5.4", "p corregido, MC, mapa", .047, h4[3])
for regla, a, ad, b, n, sg in (("TD", .0005, 4, .004, 15, 1), ("MC", -.002, 3, -.018, 20, -1)):
    y, x = tres("medias", regla)
    ver("A5.5", f"{regla}: los 3 menores, a ratos menos muerto", a, x.mean(), ad)
    ver("A5.5", f"{regla}: mapa intermitente menos todo o nada", b, y.mean())
    ver("A5.5", "   mismo signo en", n, (y * sg > 0).sum(), 0)

titulo("A5.6 y A5.7 Actores")
G = {t: {k: h.sort_values("semilla").ganancia.values for k, h in pd.read_csv(f"corrida_actores/actores_{t}.csv").groupby(["actor", "salud"])} for t in (200, 800)}
tab = {(200, 1): ((-.051, 92), (-.072, 93), (-.068, 87)), (200, 2): ((-.053, 91), (-.076, 91), (-.063, 94)),
       (800, 1): ((-.009, 72), (-.024, 78), (-.056, 84)), (800, 2): ((-.005, 73), (-.030, 76), (-.050, 81))}
medias, medianas, hund, ps = {200: [], 800: []}, {200: [], 800: []}, [], []
for (t, a), fil in tab.items():
    for s, (m, n) in enumerate(fil, 1):
        x = G[t][a, s] - G[t][a, 0]
        ver("A5.6", f"{t} ensayos, actor_{a}, {s}/4", m, x.mean())
        ver("A5.6", "   peor en", n, (x < 0).sum(), 0)
        medias[t].append(x.mean()), medianas[t].append(np.median(x)), ps.append(p_signo(x))
        if t == 200:
            hund.append((x < -.3).sum())
ver("A5.6", "daño medio, 200", -.064, np.mean(medias[200]))
ver("A5.6", "daño medio, 800", -.029, np.mean(medias[800]))
rango("A5.6", "medianas, 200", -.050, -.017, medianas[200])
ver("A5.6", "mediana más grande, 800", -.005, min(medianas[800]))
rango("A5.6", "pierden más de 0,3", 2, 11, hund, 0)
print(f"          mayor p corregido: {holm(ps).max():.1e} (dice bajo 1e-12)")
sanos = [v.mean() for (a, s), v in G[200].items() if s == 4]
print("          ganancia sana:", np.round(sanos, 4), "(dice 0,840)")
ver("A5.6", "actor_1 muerto", .854, G[200][1, 0].mean())
ver("A5.6", "actor_2 muerto", .842, G[200][2, 0].mean())
s = pd.read_csv("corrida_actores/solos.csv").groupby(["falla", "salud", "ensayos"]).ganancia_solo.mean()
for q4, dice in enumerate((.925, .924, .904, .736, .401)):
    ver("A5.6", f"sin actor_1, 800, compañero {q4}/4", dice, s[1, q4, 800])
c12 = [(s[f, q4, t] - s[f, 0, t]) < 0 for f in (1, 2) for t in (200, 800) for q4 in (1, 2, 3)]
print(f"          casos en que la media queda bajo la del criado solo: {sum(c12)} de 12 (el anexo dice 11 con prueba del signo)")
for que, dice, x in (("200, 3/4, regla", .491, s[1, 0, 50]), ("200, 3/4, medido", .610, s[1, 3, 200]), ("800, 3/4, regla", .866, s[2, 0, 200]), ("800, 3/4, medido", .780, s[2, 3, 800])):
    ver("A5.7", que, dice, x)

titulo("A5.8 La muerte que sale limpia")
d = pd.read_csv("corrida_cadena/real.csv")
for k, dice in enumerate((-.053, -.029, .211, -.163)):
    y = d[(d.reparto == 0) & (d.region == k + 1)].pivot(index="semilla", columns="salud", values="precision")
    ver("A5.8", f"real TD valor_{k + 1}", dice, (y[2] - y[0]).mean())
y = d[(d.reparto == 1) & (d.region == 4)].pivot(index="semilla", columns="salud", values="precision")
ver("A5.8", "compartida, muerta", .546, y[0].mean())
y = d[(d.reparto == 0) & (d.region == 4)].pivot(index="semilla", columns="salud", values="error")
ver("A5.3", "error del valor, TD, valor_4 a ratos menos muerta", -.095, (y[2] - y[0]).mean())
inf = open("corrida_peor/peor_20.txt").read().split("-- MC")[1]
for k, dice in enumerate((.110, .098, .154, .161)):
    ver("A5.8", f"real MC valor_{k + 1} (del informe, repetido en la parte 34)", dice, float(inf.split(f"valor_{k + 1}, precisión temporal: D media ")[1].split()[0]))


d = pd.read_csv("corrida_cadena/ideal.csv")
for r, nom, fila4 in ((0, "TD", (-.157, -.165, .190, -.149)), (1, "MC", (.166, .152, .169, .197))):
    for k, dice in enumerate(fila4):
        y = d[(d.regla == r) & (d.reparto == 0) & (d.falla == 0) & (d.region == k + 1)].pivot_table(index="semilla", columns="salud", values="precision")
        ver("A5.8", f"ideal {nom} valor_{k + 1}", dice, (y[2] - y[0]).mean())
print(f"\n{total} cifras comparadas, {malas} distintas")
