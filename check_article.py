"""Parte 31 de INVESTIGACION.md: las cifras del artículo, recalculadas desde los datos crudos.

    python3 check_article.py > corrida_revision/cotejo.txt      # menos de un minuto; necesita numpy, pandas y scipy

No usa código de los otros programas. Cada línea: sección, qué es, lo que dice el artículo, lo recalculado y si coincide
al redondear a los decimales del artículo.
"""
from math import factorial

import numpy as np
import pandas as pd
from scipy.stats import binomtest

bad = total = 0
M = [f"m{k}" for k in range(8)]
PREC, GAN = 4, 7
all_p = []


def view(sec, that, says, sale, dec=3):
    """dice: número del artículo; sale: lo recalculado."""
    global bad, total
    total += 1
    is_ok = abs(sale - says) <= 0.5 * 10 ** -dec + 1e-9
    bad += not is_ok
    print(f"{'  igual ' if is_ok else '**DISTINTO'} {sec:5} {that}: dice {says}, sale {sale:.{dec + 2}f}")


def note(text_):
    print("          " + text_)


def shapley(v):
    """v[..., mascara], bit en 1 = presente. Devuelve [..., jugador]."""
    v = np.asarray(v)
    n = v.shape[-1].bit_length() - 1
    q = np.arange(1 << n)
    c = np.array([bin(x).count("1") for x in q])
    r = []
    for k in range(n):
        sin = q[(q >> k & 1) == 0]
        w = np.array([factorial(t) * factorial(n - 1 - t) / factorial(n) for t in c[sin]])
        r.append(((v[..., sin | 1 << k] - v[..., sin]) * w).sum(-1))
    return np.stack(r, -1)


def count_(x):
    return int((x > 0).sum()), int((x < 0).sum())


# ------------------------------------------------------------------ circuito
t = pd.read_csv("corrida_20/resultados_semillas.csv").sort_values(["semilla", "momento", "mascara"])
ALL = t[M].values.reshape(20, 2, 4096, 8)
par, S, R = {}, {}, {}
for shape_, path_, a, b in (("inter", "corrida_parciales/parciales.csv", "S", "R_valor"), ("aten", "corrida_atenuadas/atenuadas.csv", "Sa", "Ra_valor")):
    d = pd.read_csv(path_)
    s = d[d.familia == a].copy()
    s["q"] = sum((s[f"s{i}"].values == 4).astype(int) << i for i in range(12))
    S[shape_] = s.sort_values(["semilla", "momento", "q"])[M].values.reshape(20, 2, 4096, 8)
    r = d[d.familia == b]
    R[shape_] = np.full((20, 2, 5, 5, 5, 5, 8), np.nan)
    R[shape_][tuple(r[c].values for c in ("semilla", "momento", "s2", "s3", "s4", "s5"))] = r[M].values
P = {"todo": shapley(ALL[:, 0, :, PREC]), "inter": shapley(S["inter"][:, 0, :, PREC]), "aten": shapley(S["aten"][:, 0, :, PREC])}

print("== 3.1 El circuito")
intact, dead = R["inter"][:, 0, 4, 4, 4, 4, PREC], R["inter"][:, 0, 4, 4, 4, 0, PREC]
v4i, v4a = R["inter"][:, 0, 4, 4, 4, 2, PREC], R["aten"][:, 0, 4, 4, 4, 2, PREC]
for that, says, x in (("precisión sana", .575, intact), ("valor_4 muerta", .396, dead), ("valor_4 intermitente", .233, v4i), ("valor_4 atenuada", .499, v4a)):
    view("3.1", that, says, x.mean())
view("3.1", "intermitente peor que muerta, individuos", 20, (v4i < dead).sum(), 0)
view("3.1", "atenuada mejor que muerta, individuos", 20, (v4a > dead).sum(), 0)
view("3.1", "atenuada mejor que intermitente, individuos", 20, (v4a > v4i).sum(), 0)
for k in range(3):
    ix = [4, 4, 4, 4]
    ix[k] = 2
    a = R["inter"][(slice(None), 0, *ix, PREC)]
    ix[k] = 0
    b = R["inter"][(slice(None), 0, *ix, PREC)]
    note(f"valor_{k + 1} intermitente menos muerta: {(a - b).mean():+.3f}, sube/baja en {count_(a - b)}")
table = {"todo": (.052, .052, .161, .016), "inter": (.088, .077, .106, .084), "aten": (.029, .026, .014, .031)}
suben = {"inter": (20, 18, 3, 20), "aten": (0, 0, 0, 20)}
for f, v in table.items():
    for k in range(4):
        view("3.1", f"Shapley valor_{k + 1}, {f}", v[k], P[f][:, 2 + k].mean())
        if f != "todo":
            view("3.1", f"   sube en, valor_{k + 1}, {f}", suben[f][k], (P[f][:, 2 + k] > P["todo"][:, 2 + k]).sum(), 0)
total_ = {f: P[f][:, 2:6].sum(1) for f in P}
for f, v, n in (("todo", .281, None), ("inter", .355, 20), ("aten", .101, 0)):
    view("3.1", f"las cuatro, {f}", v, total_[f].mean())
    if n is not None:
        view("3.1", f"   sube en, las cuatro, {f}", n, (total_[f] > total_["todo"]).sum(), 0)

# ------------------------------------------------------------------ módulos
print("== 3.2 La red de módulos")
d = pd.read_csv("corrida_modulos/modulos_resultados.csv")
d = d[(d.variante == 1) & (d.tipo != "curva")].sort_values(["tipo", "momento", "individuo", "mascara"])
MOD = {(ti, mo): g[["m0", "m1", "m2", "m3"]].values.reshape(20, 64, 4) for (ti, mo), g in d.groupby(["tipo", "momento"])}
F = {k: shapley(v[:, :, 2])[:, 2] for k, v in MOD.items()}       # fuerte (bit 2) en la precisión en c (m2)
view("3.2", "fuerte muerto", 1.0, F["todo", 0].mean())
view("3.2", "fuerte atenuado", 0.0, F["aten", 0].mean())
view("3.2", "   individuos en que es 0,000", 20, (abs(F["aten", 0]) < .0005).sum(), 0)
view("3.2", "fuerte intermitente", .504, F["inter", 0].mean())
dif = {mo: (F["aten", mo] - F["inter", mo]) / F["todo", mo] for mo in (0, 1)}
view("3.2", "atenuada menos intermitente, antes", -.504, dif[0].mean())
view("3.2", "atenuada menos intermitente, después", -.032, dif[1].mean())
view("3.2", "   negativa en", 11, (dif[1] < 0).sum(), 0)
x = F["aten", 1] / F["todo", 1]
note(f"después, atenuada / todo o nada: de {x.min():.2f} a {x.max():.2f}; menor que 1 en {(x < 1).sum()}; individuos {np.round(np.sort(x), 2)}")

for ti in ("inter", "aten"):
    for mo in (0, 1):
        x = F[ti, mo] / F["todo", mo]
        note(f"qué conserva fuerte, {ti}, {'después' if mo else 'antes'}: media {x.mean():.3f}; bajo 0,05 en {(x < .05).sum()}, de 0,05 a 0,95 en {((x >= .05) & (x < .95)).sum()}, de 0,95 a 1,05 en {((x >= .95) & (x <= 1.05)).sum()}, sobre 1,05 en {(x > 1.05).sum()}")

view("3.2", "conserva fuerte atenuado, ya no aprende", .45, (F["aten", 1] / F["todo", 1]).mean(), 2)
view("3.2", "conserva fuerte intermitente, ya no aprende (anexo)", .49, (F["inter", 1] / F["todo", 1]).mean(), 2)
view("3.2", "   fuerte atenuado borrado, individuos", 11, (F["aten", 1] < .05).sum(), 0)

print("== 3.2 La red entrenada")
TER = {}
for path_, red in (("corrida_tercero/tercero_resultados.csv", "medias"), ("corrida_tercero2/tercero2_resultados.csv", "bien"), ("corrida_tercero2/tercero2_niveles_resultados.csv", "bien")):
    d = pd.read_csv(path_, usecols=["regla", "individuo", "mapa", "momento", "mascara", "m0"]).sort_values(["regla", "mapa", "momento", "individuo", "mascara"])
    for k, g in d.groupby(["regla", "mapa", "momento"]):
        TER[(red, *k)] = g.m0.values.reshape(20, 1024)
SH = {k: shapley(v) for k, v in TER.items()}


def keeps(red, rule, map_, mo):
    base = SH[red, rule, "todo", mo]
    ap = base > 0
    return (SH[red, rule, map_, mo] * ap).sum(1) / (base * ap).sum(1)


def A(red, rule, mo, niv=""):
    return keeps(red, rule, "aten" + niv, mo) - keeps(red, rule, "inter" + niv, mo)


for red, rule, mo, niv, says in (("medias", "TD", 0, "", 20), ("medias", "MC", 0, "", 19), ("bien", "MC", 0, "", 12), ("bien", "MC", 0, "1", 19)):
    x = A(red, rule, mo, niv)
    view("3.2", f"{red}, {rule}, nivel {niv or 2}/4, antes: negativa en", says, (x < 0).sum(), 0)
    note(f"media {x.mean():+.3f}")
for red, rule, mo, niv in (("medias", "TD", 1, ""), ("medias", "MC", 1, ""), ("bien", "MC", 0, "3"), ("bien", "MC", 1, ""), ("bien", "MC", 1, "1")):
    x = A(red, rule, mo, niv)
    note(f"{red}, {rule}, nivel {niv or 2}/4, {'después' if mo else 'antes'}: media {x.mean():+.3f}, sube/baja {count_(x)}")
for red, rule in (("medias", "TD"), ("medias", "MC"), ("bien", "MC")):
    for mo in (0, 1):
        x, y = keeps(red, rule, "inter", mo), keeps(red, rule, "aten", mo)
        note(f"{red}, {rule}, {'después' if mo else 'antes'}: conserva, intermitente {x.mean():.3f}, atenuada {y.mean():.3f} (de {y.min():.2f} a {y.max():.2f}; menor que 1 en {(y < 1).sum()})")
for red, rule, i, a in (("medias", "TD", .28, .29), ("medias", "MC", .30, .33), ("bien", "MC", .23, .21)):
    view("3.2", f"{red}, {rule}, ya no aprende: conserva, intermitente", i, keeps(red, rule, "inter", 1).mean(), 2)
    view("3.2", f"{red}, {rule}, ya no aprende: conserva, atenuada", a, keeps(red, rule, "aten", 1).mean(), 2)
    view("3.2", "   atenuada bajo su valor, individuos", 20, (keeps(red, rule, "aten", 1) < 1).sum(), 0)
note(f"bien entrenada a 2/4, qué conserva: intermitente {keeps('bien', 'MC', 'inter', 0).mean():.3f}, atenuada {keeps('bien', 'MC', 'aten', 0).mean():.3f}")

# ------------------------------------------------------------------ lesiones muy pequeñas (Shapley; el otro método, en check_contribution.py)
print("== 3.3 Lesiones de 1/8, con Shapley")
d = pd.concat([pd.read_csv("corrida_minusculas/precisiones.csv"), pd.read_csv("corrida_minusculas/pareja.csv")]).sort_values(["aprende", "forma", "octavos", "semilla", "mascara"])
MIN = {k: g.precision.values.reshape(100, 64) for k, g in d.groupby(["aprende", "forma", "octavos"])}
part = lambda v: (lambda f: f[:, 2] / abs(f).sum(1))(shapley(v))
ref = part(MIN[0, 2, 0])
for ap, shape_, says in ((1, 0, 100), (1, 1, 100), (1, 2, 0), (1, 3, 0)):
    v = MIN[ap, shape_, 7]
    view("3.3", f"delata con Shapley, sigue aprendiendo, forma {shape_}", says, ((np.ptp(v, 1) >= .005) & (part(v) >= ref / 2)).sum(), 0)
for shape_ in range(4):
    v = MIN[0, shape_, 7]
    note(f"delata con Shapley, ya no aprende, forma {shape_}: {((np.ptp(v, 1) >= .005) & (part(v) >= ref / 2)).sum()}")

# ------------------------------------------------------------------ salud continua
print("== 3.4 Salud continua")
def continuous(R, spans):
    f = 0
    for lo, hi in spans:
        v = np.stack([R[(slice(None), 0, *[hi if q >> k & 1 else lo for k in range(4)], PREC)] for q in range(16)], -1)
        f = f + shapley(v)
    return f
fine = [(0, 1), (1, 2), (2, 3), (3, 4)]
for shape_, k, cont, nothing, middle in (("aten", 2, .359, .366, .006), ("inter", 3, .088, -.017, None)):
    view("3.4", f"valor_{k + 1} {shape_}, continua", cont, continuous(R[shape_], fine)[:, k].mean())
    view("3.4", f"valor_{k + 1} {shape_}, todo o nada", nothing, continuous(R[shape_], [(0, 4)])[:, k].mean())
    m24 = continuous(R[shape_], [(2, 4)])[:, k]
    if middle is not None:
        view("3.4", f"valor_{k + 1} {shape_}, a 2/4", middle, m24.mean())
    else:
        note(f"valor_{k + 1} {shape_}, a 2/4: {m24.mean():.3f} (el artículo no da el número)")
a = continuous(R["inter"], fine)[:, 2]
note(f"valor_3 intermitente, continua: {a.mean():.3f} contra {continuous(R['inter'], [(0, 4)])[:, 2].mean():.3f} con todo o nada")

# ------------------------------------------------------------------ peor que muerta
print("== 3.5 Peor que muerta")
rows = [l.split() for l in open("corrida_peor/callar_20.txt") if len(l.split()) >= 7 and l.split()[0].isdigit()]
fixed, pred, free = (np.array([float(f[k]) for f in rows]) for k in (2, 3, 1))
note(f"desde el informe (3 decimales): peso fijo, peor en {(fixed < 0).sum()} y 0,000 en {(fixed == 0).sum()} de {len(rows)}; pendiente {(fixed * pred).sum() / (pred ** 2).sum():.3f}")
d = pd.read_csv("corrida_modulos/modulos_resultados.csv")
d = d[(d.variante == 1) & (d.momento == 0)]
i = d[(d.tipo == "curva") & (d.modulo == 5) & (d.salud == 2) & (d.forma == "intermitente")].sort_values("individuo").m0.values
mu = MOD["todo", 0][:, 31, 0]
view("3.5", "ruido con peso libre, intermitente peor que muerto", 12, (i < mu).sum(), 0)
x = v4i - dead
view("3.5", "TD: valor_4 peor que muerta en", 20, (x < 0).sum(), 0)
d = pd.read_csv("corrida_td/modulos_td_resultados.csv")
d = d[d.momento == 0]
for rule in ("TD", "MC"):
    e = d[d.regla == rule]
    g = {ti: e[(e.tipo == ti) & (e.mascara == 31)].sort_values("individuo").m0.values for ti in ("todo", "inter")}
    x = g["inter"] - g["todo"]
    note(f"módulos con {rule}: ruido intermitente menos muerto, media {x.mean():+.4f}, sube/baja {count_(x)}")
for red, rule in (("medias", "TD"), ("medias", "MC"), ("bien", "MC")):
    minus = np.argsort(SH[red, rule, "todo", 0], 1)[:, :3]
    q = 1023 - (1 << minus)
    f = np.arange(20)[:, None]
    x = (TER[red, rule, "inter", 0][f, q] - TER[red, rule, "todo", 0][f, q]).mean(1)
    note(f"red entrenada ({red}, {rule}): los 3 que menos aportan, intermitente menos muerto {x.mean():+.4f}, sube/baja {count_(x)}")

# ------------------------------------------------------------------ actores
print("== 3.6 Actores")
G = {}
for T in (200, 800):
    d = pd.read_csv(f"corrida_actores/actores_{T}.csv")
    G[T] = {k: g.sort_values("semilla").ganancia.values for k, g in d.groupby(["actor", "salud"])}
D = {T: {(a, s): G[T][a, s] - G[T][a, 0] for a in (1, 2) for s in (1, 2, 3)} for T in G}
me, md = [x.mean() for x in D[200].values()], [np.median(x) for x in D[200].values()]
view("3.6", "media menos mala, 200", -.051, max(me))
view("3.6", "media más mala, 200", -.076, min(me))
view("3.6", "mediana menos mala", -.017, max(md))
view("3.6", "mediana más mala", -.050, min(md))
intact_ones = [v.mean() for k, v in G[200].items() if k[1] in (0, 4)]
view("3.6", "ganancia de base, menor", .84, min(intact_ones), 2)
view("3.6", "ganancia de base, mayor", .85, max(intact_ones), 2)
for k in D[200]:
    p = binomtest(count_(D[200][k])[0], sum(count_(D[200][k]))).pvalue
    note(f"actor {k[0]} sano {k[1]}/4: 200 ensayos {D[200][k].mean():+.3f} (peor en {count_(D[200][k])[1]}, p {p:.0e}); 800 ensayos {D[800][k].mean():+.3f}, queda el {100 * D[800][k].mean() / D[200][k].mean():.0f} %")
d = pd.read_csv("corrida_actores/solos.csv")
g = d.groupby(["falla", "salud", "ensayos"]).ganancia_solo.mean()
e = [g[f, s, T] - g[f, 0, T * (4 - s) // 4] for f in (1, 2) for T in (200, 800) for s in (1, 2, 3)]
view("3.6", "error típico de la regla, circuito", .059, float(np.sqrt(np.mean(np.square(e)))))
note(f"{len(e)} casos, media {np.mean(e):+.3f}")

# ------------------------------------------------------------------ dopamina
print("== 3.8 Dopamina")
D4 = 0b1111 << 6
drops = ALL[:, 0, 4095, GAN] - ALL[:, 0, 4095 ^ D4, GAN]
view("3.8", "quitarlas juntas baja la ganancia", .512, drops.mean())
sh = shapley(ALL[:, 0, :, GAN])[:, 6:10]
s = sh.sum(1)
view("3.8", "suma de los Shapley, menor", -.088, s.min())
view("3.8", "suma de los Shapley, mayor", .010, s.max())
for reading, lo, hi, file in (("promedio", 94, 107, "corrida_20/resultados_semillas.csv"), ("suma", 41, 72, "corrida_suma/resultados_semillas_suma.csv")):
    e = pd.read_csv(file)
    e = e[e.momento == 0].sort_values(["semilla", "mascara"])[M].values.reshape(20, 4096, 8)[:, :, GAN]
    one_ = np.stack([e[:, 4095 ^ D4 | 1 << k] for k in range(6, 10)], 1) / e[:, 4095][:, None]
    m = one_.mean(1) * 100
    note(f"{reading}: una sola dopamina, % de la ganancia: por individuo {m.min():.1f} a {m.max():.1f}; por individuo y región {100 * one_.min():.1f} a {100 * one_.max():.1f}; media {100 * one_.mean():.1f}")

# ------------------------------------------------------------------ partes 32 y 33
print("== 3.3 y 3.5 La cuenta del cuadrado y la muerte que sale limpia")
for o, says in ((4, .250), (7, .016)):
    e = (MIN[0, 0, 0][:, 63] - MIN[0, 3, o][:, 0]) / (MIN[0, 0, 0][:, 63] - MIN[0, 2, 0][:, 0])
    view("3.3", f"pérdida con daño de {8 - o}/8, todas rinden menos, mediana", says, np.median(e))
view("3.5", "(1 + 2q)(1 - q^3), muerta", 1, 1, 0)
view("3.5", "(1 + 2q)(1 - q^3), 2/4", 1.75, (1 + 2 * .5) * (1 - .5 ** 3), 2)
d = pd.read_csv("corrida_cadena/real.csv")
y = d[(d.reparto == 1) & (d.region == 4)].pivot(index="semilla", columns="salud", values="precision")
view("3.5", "compartido, valor_4 a ratos menos muerta", -.137, (y[2] - y[0]).mean())
view("3.5", "   negativa en", 20, (y[2] < y[0]).sum(), 0)
y = d[(d.reparto == 0) & (d.region == 4)].pivot(index="semilla", columns="salud", values="error")
view("3.5", "error del valor menor a ratos que muerta en", 19, (y[2] < y[0]).sum(), 0)
d = pd.read_csv("corrida_cadena/tiempo.csv")
x = d[d.reparto == 1].pivot_table(index=["regla", "ensayos", "semilla"], columns="salud", values="precision")
x = (x[2] - x[0]).groupby(["regla", "ensayos"]).mean()
for (r, e), says in {(0, 200): -.129, (0, 1000): -.354, (0, 4000): -.129, (0, 16000): 0., (1, 200): -.295, (1, 1000): -.004}.items():
    view("A5.8", f"ideal compartido, {'MC' if r else 'TD'}, {e} ensayos", says, x[r, e])
d = pd.read_csv("corrida_cadena/red10.csv")
pairs = [(m, s) for s, tau in enumerate((8, 11, 14)) for m in range(1, 6) if 2 * m + 1 < tau - 1]
for (du, r, e), says, neg in (((1, "TD", 8000), -.017, 20), ((1, "MC", 8000), .023, 0), ((0, "TD", 8000), -.009, 20), ((0, "MC", 8000), -.007, 20), ((0, "TD", 32000), -.003, 20)):
    g = d[(d.dueno == du) & (d.regla == r) & (d.episodios == e)].set_index(["semilla", "modulo", "salud"])
    x = sum(g.xs((m, 2), level=("modulo", "salud"))[f"senal_{s}"] - g.xs((m, 0), level=("modulo", "salud"))[f"senal_{s}"] for m, s in pairs) / len(pairs)
    view("3.5", f"red de 10 módulos, {'con dueño' if du else 'compartida'}, {r}, {e}", says, x.mean())
    view("3.5", "   negativa en", neg, (x < 0).sum(), 0)
d = pd.read_csv("corrida_cadena/real_16000.csv")
view("4.3", "16.000 ensayos: se disparan a ratos (error sobre 1.000), de 40", 40, (d[d.salud == 2].error > 1000).sum(), 0)
view("4.3", "16.000 ensayos: se disparan sana o muerta", 0, (d[d.salud != 2].error > 1000).sum(), 0)

# ------------------------------------------------------------------ parte 37
print("== 3.5 Las mezclas de reglas")
tab = {"ideal": ((-.127, 20), (-.027, 20), (.061, 0), (.133, 0), (.201, 0)), "real": ((-.056, 20), (-.017, 15), (.055, 5), (.126, 4), (.161, 1))}
for r, rows in tab.items():
    d = pd.read_csv(f"corrida_lambda/{r}.csv")
    for i, (says, neg) in enumerate(rows):
        y = d[(d.region == 4) & (d.mezcla == i / 4)].pivot(index="semilla", columns="salud", values="precision")
        view("3.5", f"{r}, lambda {i / 4}, valor_4 a ratos menos muerta", says, (y[2] - y[0]).mean())
        view("3.5", "   negativa en", neg, (y[2] < y[0]).sum(), 0)
d = pd.read_csv("corrida_lambda/real.csv")
for k, says in ((1, .007), (2, -.003)):
    y = d[(d.region == k) & (d.mezcla == 0)].pivot(index="semilla", columns="salud", values="precision")
    view("A5.8", f"real, lambda 0, valor_{k}", says, (y[2] - y[0]).mean())
s, r = np.loadtxt("corrida_ciega/secreto_abierto.txt"), pd.read_csv("corrida_ciega/respuestas.csv")
view("A5.8", "a ciegas, error mediano, D", .025, np.median(abs(r.D_limpia - s)))
view("A5.8", "a ciegas, error mediano, muerta", .001, np.median(abs(r.muerta_limpia - s)))

# ------------------------------------------------------------------ parte 38
print("== 3.5 El laberinto")
x = {n: pd.read_csv(f"corrida_laberinto/{n}.csv").pivot_table(index=["lambda", "cubre", "semilla"], columns="salud", values="precision") for n in ("teoria", "redes")}
for l, rows in ((0, (((.096, .048, .002, -.049, -.113), None), ((.096, .048, .002, -.050, -.114), (0, 0, 7, 20, 20)))),
                 (.5, (((.123, .104, .076, .050, .026), None), ((.124, .103, .076, .050, .025), (0,) * 5))),
                 (1, (((.134, .183, .182, .157, .129), None), ((.116, .158, .161, .142, .119), (0,) * 5)))):
    for n, (says, neg) in zip(("teoria", "redes"), rows):
        for i, c in enumerate((4, 8, 12, 16, 20)):
            y = x[n].loc[(l, c)]
            view("A5.9", f"{n}, lambda {l}, cubre {c}", says[i], (y[2] - y[0]).mean())
            if neg:
                view("A5.9", "   negativa en", neg[i], (y[2] < y[0]).sum(), 0)
for n, says in (("redes", .701), ("teoria", .784)):
    view("A5.9", f"Monte Carlo, sana, {n}", says, x[n].loc[(1, 4)][4].mean())

# ------------------------------------------------------------------ métodos
print("== 2 y 4.2 Métodos y búsqueda")
lin = lambda r: sum(1 for _ in open(r)) - 1
n = {r: lin(r) for r in ("corrida_20/resultados_semillas.csv", "corrida_parciales/parciales.csv", "corrida_atenuadas/atenuadas.csv", "corrida_suma/resultados_semillas_suma.csv",
                         "corrida_senales/senales.csv", "corrida_actores/actores_200.csv", "corrida_actores/actores_800.csv", "corrida_actores/solos.csv")}
note(f"experimentos del circuito guardados: {sum(n.values())} (dice cerca de 800.000)")
e = pd.read_csv("estadistica.csv")
view("2.4", "comparaciones", 6649, len(e), 0)
f = e[(e.positivos == e.n) | (e.negativos == e.n)]
note(f"con el mismo signo en los {e.n.max()}: {len(f)}; sobreviven a Holm con todas juntas: {f.sobrevive_unica.sum()}")
c = pd.read_csv("revision/cribado_pubmed.csv")
view("4.2", "cribados", 480, len(c), 0)
view("4.2", "incluidos", 74, (c.decision == "incluido").sum(), 0)
for red, rule, says in (("medias", "TD", 60), ("medias", "MC", 60), ("bien", "MC", 88)):
    note(f"red entrenada {red}, {rule}: ganancia sana {TER[red, rule, 'todo', 0][:, 1023].mean():.4f} (dice {says} % de la mejor)")
print(f"\n{total} cifras comparadas, {bad} distintas")
