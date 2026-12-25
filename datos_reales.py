"""Parte 12: datos reales. ¿La pérdida es proporcional al daño? (INVESTIGACION.md)

Datos: Aphasia Recovery Cohort (Gibson y colegas, 2024). No se copian aquí; se bajan con

    git clone --depth 1 https://github.com/neurolabusc/AphasiaRecoveryCohortDemo

y se pasa la carpeta Scripts de ese repositorio:

    python3 datos_reales.py potencia CARPETA    # solo las lesiones, con un WAB inventado
    python3 datos_reales.py reales CARPETA      # informe_datos_reales.txt y datos_reales*.csv (unos 5 minutos)
    python3 datos_reales.py despues CARPETA     # pruebas pensadas después de ver el resultado

Modelo: WAB = a + b*edad - suma(beta_i * x_i^gamma), beta_i >= 0, un gamma para todos.
Necesita numpy. Las semillas del azar son fijas: da lo mismo cada vez.
"""
import csv
import hashlib
import math
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
SHA = "794feaa81184ea2b9d94f2a29af4ee5c28703133aa84780543f654b95902b35a"
SEMILLA = 23122028
GAMMAS = 2.0 ** np.arange(-2, 3.01, 0.25)
UNO = int(np.argmin(np.abs(GAMMAS - 1)))
UMBRAL = 0.05
N_SIM, N_REM = 2000, 2000


# ---------- datos ----------

def leer(carpeta):
    ruta = os.path.join(carpeta, "merged_artery_participants.tsv")
    with open(ruta, "rb") as f:
        crudo = f.read()
    if hashlib.sha256(crudo).hexdigest() != SHA:
        sys.exit("merged_artery_participants.tsv no es la versión del diseño (SHA-256 distinto)")
    filas = list(csv.DictReader(crudo.decode().splitlines(), delimiter="\t"))
    with open(os.path.join(carpeta, "participants.tsv"), newline="") as f:
        dias = {r["participant_id"]: r["wab_days"] for r in csv.DictReader(f, delimiter="\t")}
    cols = [c for c in filas[0] if c[0].isdigit()]
    d = {"nombres": [c.split("_")[1] for c in cols],
         "X": np.array([[float(r[c]) for c in cols] for r in filas]),
         "edad": np.array([float(r["age_at_stroke"]) for r in filas]),
         "volumen": np.array([float(r["lesion_volume"]) for r in filas]),
         "dias": np.array([float(dias[r["participant_id"]]) for r in filas]),
         "wab": np.array([float(r["wab_aq"]) for r in filas])}
    return d


def sin_ventriculo(d):
    k = [i for i, n in enumerate(d["nombres"]) if n != "LVL"]
    return d["X"][:, k], [d["nombres"][i] for i in k]


# ---------- ajuste: mínimos cuadrados con beta >= 0, muchos casos a la vez ----------

def resolver(G, c, positivos=True, tol=1e-9, vueltas=20000):
    """min b'Gb - 2c'b, con b >= 0. G: (p,p) o (m,p,p); c: (m,p). Descenso por coordenadas."""
    m, p = c.shape
    if G.ndim == 2:
        G = np.broadcast_to(G, (m, p, p))
    diag = np.einsum("mii->mi", G)
    vale = diag > 1e-10
    if not positivos:
        A = G + np.einsum("mi,ij->mij", (~vale).astype(float), np.eye(p))
        return np.linalg.solve(A, np.where(vale, c, 0.0)[..., None])[..., 0]
    d = np.where(vale, diag, 1.0)
    b = np.zeros((m, p))
    activos = np.arange(m)
    Ga, ca, da, va, ba = G, c, d, vale, b.copy()
    for _ in range(vueltas):
        cambio = np.zeros(len(activos))
        for j in range(p):
            r = ca[:, j] - np.einsum("mi,mi->m", Ga[:, j, :], ba) + Ga[:, j, j] * ba[:, j]
            nuevo = np.where(va[:, j], np.maximum(r / da[:, j], 0.0), 0.0)
            cambio = np.maximum(cambio, np.abs(nuevo - ba[:, j]))
            ba[:, j] = nuevo
        listo = cambio < tol * (1.0 + np.abs(ba).max(axis=1))
        if listo.any():
            b[activos[listo]] = ba[listo]
            q = ~listo
            activos, Ga, ca, da, va, ba = activos[q], Ga[q], ca[q], da[q], va[q], ba[q]
            if not len(activos):
                return b
    raise RuntimeError("el ajuste no convergió")


def ajustar_diseno(U, P, Y, W=None, positivos=True):
    """Y ~ U*u - P*b, con b >= 0 y u libre. Y: (m,n) o (1,n); W: pesos (m,n) o None.
    Devuelve u (m,k), b (m,p) y la suma de cuadrados (m)."""
    k = U.shape[1]
    Z = np.hstack([U, -P])
    q = Z.shape[1]
    if W is None:
        m = Y.shape[0]
        G = np.broadcast_to(Z.T @ Z, (m, q, q))
        c = Y @ Z
        yy = (Y ** 2).sum(axis=1)
    else:
        m = W.shape[0]
        G = (W @ (Z[:, :, None] * Z[:, None, :]).reshape(len(Z), -1)).reshape(m, q, q)
        WY = W * Y
        c = WY @ Z
        yy = (WY * Y).sum(axis=1)
    Guu, Gub, Gbb = G[:, :k, :k], G[:, :k, k:], G[:, k:, k:]
    cu, cb = c[:, :k], c[:, k:]
    A = np.linalg.solve(Guu, Gub)
    au = np.linalg.solve(Guu, cu[..., None])[..., 0]
    S = Gbb - np.einsum("mki,mkj->mij", Gub, A)
    s = cb - np.einsum("mki,mk->mi", Gub, au)
    b = resolver(S, s, positivos)
    u = au - np.einsum("mki,mi->mk", A, b)
    sc = yy - (cu * au).sum(1) - 2 * (s * b).sum(1) + np.einsum("mi,mij,mj->m", b, S, b)
    return u, b, sc


def base(edad):
    return np.column_stack([np.ones(len(edad)), (edad - 57.9) / 11.3])


def perfil(X, U, Y, W=None, positivos=True):
    """Ajusta con cada gamma; devuelve SC (gammas,m), U y B de cada gamma, y el índice del mejor."""
    r = [ajustar_diseno(U, X ** g, Y, W, positivos) for g in GAMMAS]
    sc = np.array([x[2] for x in r])
    return sc, np.array([x[0] for x in r]), np.array([x[1] for x in r]), sc.argmin(axis=0)


def tipicas(X, W=None):
    """Mediana de la fracción entre los pacientes con el territorio dañado (>= UMBRAL)."""
    if W is None:
        return np.array([np.median(x[x >= UMBRAL]) for x in X.T])
    sal = np.zeros((len(W), X.shape[1]))
    for i, w in enumerate(W.astype(int)):
        V = np.repeat(X, w, axis=0)
        sal[i] = [np.median(x[x >= UMBRAL]) if (x >= UMBRAL).any() else 0.0 for x in V.T]
    return sal


def cociente_C(b, p, g):
    """C = suma(phi parcial) / suma(p * phi todo), con phi del modelo aditivo."""
    return (b * p ** np.asarray(g)[..., None]).sum(-1) / (b * p).sum(-1)


def insula_K(X, i, U, Y, W=None):
    """K = pérdida(0,5) - pérdida(1)/2 en la ínsula: dos pendientes, sin restricción de signo."""
    P = X.copy()
    P[:, i] = np.minimum(X[:, i], 0.5)
    P = np.column_stack([P, np.maximum(X[:, i] - 0.5, 0.0)])
    _, b, _ = ajustar_diseno(U, P, Y, W, positivos=False)
    return 0.25 * (b[:, i] - b[:, -1])


def p_bilateral(obs, nulo):
    menor = (1 + (nulo <= obs).sum()) / (1 + len(nulo))
    mayor = (1 + (nulo >= obs).sum()) / (1 + len(nulo))
    return min(1.0, 2 * min(menor, mayor))


def simular(rng, media, residuos, m):
    """m muestras: la media del modelo más residuos remuestreados, recortadas a la escala 0-100."""
    r = residuos - residuos.mean()
    return np.clip(media + r[rng.integers(0, len(r), (m, len(r)))], 0, 100)


# ---------- Shapley ----------

def shapley(v, n):
    """Shapley exacto; v[mascara] con el bit k en 1 si el territorio k está sano."""
    bits = np.array([bin(m).count("1") for m in range(1 << n)])
    w = np.array([math.factorial(t) * math.factorial(n - t - 1) / math.factorial(n) for t in range(n)])
    mas = np.arange(1 << n)
    phi = np.zeros(n)
    for k in range(n):
        s = mas[(mas >> k) & 1 == 0]
        phi[k] = (w[bits[s]] * (v[s | (1 << k)] - v[s])).sum()
    return phi


def de_mayor_a_menor(phi):
    """El orden de los territorios. Los empates (varios valen 0) quedan en el orden del atlas, para que
    el informe no dependa del último bit, que cambia de un computador a otro."""
    return np.argsort(-np.round(phi, 6), kind="stable")


def danos(nivel):
    """Daño de cada territorio en las 2^n combinaciones: 0 si está sano, nivel[k] si no."""
    n = len(nivel)
    sano = (np.arange(1 << n)[:, None] >> np.arange(n)) & 1
    return (1 - sano) * nivel


# ---------- sensibilidad: salida logística (tope, piso e interacciones) ----------

def ajustar_logistico(P, U, y, w):
    """y = 100*logistica(U*u - P*b), b >= 0, por Gauss-Newton con freno. Devuelve u, b, SC."""
    def salida(u, b):
        return 100 / (1 + np.exp(-np.clip(U @ u - P @ b, -30, 30)))
    u, b = np.zeros(U.shape[1]), np.zeros(P.shape[1])
    sc = (w * (y - salida(u, b)) ** 2).sum()
    for _ in range(500):
        f = salida(u, b)
        d = np.maximum(f * (100 - f) / 100, 1e-3)
        z = U @ u - P @ b + (y - f) / d
        un, bn, _ = ajustar_diseno(U, P, z[None], (w * d ** 2)[None])
        paso, antes = 1.0, sc
        while paso > 1e-6:
            u2, b2 = u + paso * (un[0] - u), b + paso * (bn[0] - b)
            s2 = (w * (y - salida(u2, b2)) ** 2).sum()
            if s2 <= sc:
                u, b, sc = u2, b2, s2
                break
            paso /= 2
        if antes - sc < 1e-9 * antes:
            break
    return u, b, sc


def logistico(X, U, y, w, p):
    r = [ajustar_logistico(X ** g, U, y, w) for g in GAMMAS]
    i = int(np.argmin([x[2] for x in r]))
    u, b, sc = r[i]
    n = X.shape[1]
    phi = []
    for nivel in (np.ones(n), p):
        phi.append(shapley(100 / (1 + np.exp(-(u[0] - danos(nivel) ** GAMMAS[i] @ b))), n))
    return GAMMAS[i], sc, phi[0], phi[1], phi[1].sum() / (p * phi[0]).sum()


# ---------- partes ----------

def potencia(carpeta):
    d = leer(carpeta)
    X, nombres = sin_ventriculo(d)
    ins = nombres.index("MCAIL")
    rng = np.random.default_rng(SEMILLA)
    U = np.ones((len(X), 1))
    m = 500
    L = ["== Potencia: lesiones reales, WAB inventado (beta iguales, R2 = 0,40, recortado a 0-100)",
         "   gamma verdadero   gamma estimado (mediana; 2,5 % a 97,5 %)   se rechaza gamma = 1   se rechaza K = 0"]

    def inventar(g, m):
        s = (X ** g).sum(axis=1)
        s = s / s.std() * 28 * math.sqrt(0.4)
        mu = 63 - (s - s.mean())
        return np.clip(mu + rng.normal(0, 28 * math.sqrt(0.6), (m, len(X))), 0, 100)
    nulo = inventar(1.0, N_SIM)
    g0 = np.log2(GAMMAS[perfil(X, U, nulo)[3]])
    k0 = insula_K(X, ins, U, nulo)
    for g in (0.5, 2 ** -0.5, 1.0, 2 ** 0.5, 2.0):
        Y = inventar(g, m)
        e = np.log2(GAMMAS[perfil(X, U, Y)[3]])
        k = insula_K(X, ins, U, Y)
        rg = np.mean([p_bilateral(x, g0) < 0.05 for x in e])
        rk = np.mean([p_bilateral(x, k0) < 0.05 for x in k])
        a, med, z = 2 ** np.percentile(e, [2.5, 50, 97.5])
        L.append(f"   {g:15.2f}   {med:8.2f} ({a:.2f} a {z:.2f}){'':14s}   {100 * rg:16.1f} %   {100 * rk:14.1f} %")
    escribir("informe_datos_reales_potencia.txt", L)


def validacion(X, U, d, rng):
    """10 partes, 20 repeticiones; gamma se elige solo con las partes de entrenamiento."""
    y, n = d["wab"], len(X)
    V = np.column_stack([U, (d["volumen"] - 1e5) / 1e5])
    binario = (X >= UMBRAL).astype(float)
    err = {k: np.zeros(n) for k in ("territorios, gamma elegido", "territorios, gamma = 1",
                                  "territorios, dañado sí o no", "edad y volumen")}
    r2 = {k: [] for k in err}
    for _ in range(20):
        parte = rng.permutation(n) % 10
        W = (parte[None, :] != np.arange(10)[:, None]).astype(float)
        media = (W @ y) / W.sum(1)
        _, Us, Bs, mejor = perfil(X, U, y[None], W)
        ub, bb, _ = ajustar_diseno(U, binario, y[None], W)
        uv, _, _ = ajustar_diseno(V, np.zeros((n, 1)), y[None], W)
        for k in err:
            e = np.zeros(n)
            for t in range(10):
                f = parte == t
                if k == "edad y volumen":
                    pr = V[f] @ uv[t]
                elif k == "territorios, dañado sí o no":
                    pr = U[f] @ ub[t] - binario[f] @ bb[t]
                else:
                    j = mejor[t] if k == "territorios, gamma elegido" else UNO
                    pr = U[f] @ Us[j, t] - X[f] ** GAMMAS[j] @ Bs[j, t]
                e[f] = (y[f] - pr) ** 2
            base2 = (y - media[parte]) ** 2
            r2[k].append(1 - e.sum() / base2.sum())
            err[k] += e / 20
    return r2, err


def reales(carpeta):
    d = leer(carpeta)
    X, nombres = sin_ventriculo(d)
    y, U, n, q = d["wab"], base(d["edad"]), len(X), X.shape[1]
    ins = nombres.index("MCAIL")
    rng = np.random.default_rng(SEMILLA + 1)
    f = lambda x, k=2: f"{x:.{k}f}"
    ic = lambda v, k=2: f"{np.percentile(v, 2.5):.{k}f} a {np.percentile(v, 97.5):.{k}f}"
    L = [f"== Datos reales: {n} pacientes, {q} territorios arteriales (sin LVL, que es el ventrículo)"]

    # R1
    r2, err = validacion(X, U, d, rng)
    L.append("-- R1. R2 fuera de muestra (10 partes, 20 repeticiones: media, menor y mayor)")
    for k, v in r2.items():
        L.append(f"   {k:30s} {np.mean(v):.3f}   ({min(v):.3f} a {max(v):.3f})")
    dif = err["edad y volumen"] - err["territorios, gamma elegido"]
    rem = dif[rng.integers(0, n, (N_REM, n))].mean(1) / y.var()
    L.append(f"   ganancia de R2 sobre edad y volumen: {dif.mean() / y.var():.3f} (IC 95 % {ic(rem, 3)})")

    # R2
    sc, Us, Bs, mej = perfil(X, U, y[None])
    j = int(mej[0])
    g, u, b = GAMMAS[j], Us[j, 0], Bs[j, 0]
    p = tipicas(X)
    C = float(cociente_C(b, p, g))
    mu = U @ Us[UNO, 0] - X @ Bs[UNO, 0]
    Y0 = simular(rng, mu, y - mu, N_SIM)
    sc0, _, B0, m0 = perfil(X, U, Y0)
    g0 = np.log2(GAMMAS[m0])
    C0 = cociente_C(B0[m0, np.arange(N_SIM)], p, GAMMAS[m0])
    pg = p_bilateral(math.log2(g), g0)
    W = np.array([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(N_REM)], float)
    _, _, Bw, mw = perfil(X, U, y[None], W)
    gw, bw, pw = GAMMAS[mw], Bw[mw, np.arange(N_REM)], tipicas(X, W)
    Cw = cociente_C(bw, pw, gw)
    L += ["-- R2. ¿La pérdida es proporcional al daño?",
          f"   gamma = {g:.2f} (IC 95 % {ic(gw)}; menor que 1 en {100 * np.mean(gw < 1):.1f} % de los remuestreos, "
          f"mayor en {100 * np.mean(gw > 1):.1f} %)",
          f"   C = {C:.2f} (IC 95 % {ic(Cw)})",
          f"   si la verdad fuera gamma = 1: gamma estimado {ic(2 ** g0)}, mediana {2 ** np.median(g0):.2f}; C {ic(C0)}",
          f"   p bilateral = {pg:.4f}"]
    L.append("   perfil (gamma: R2 en la muestra): " + "  ".join(
        f"{a:.2f}: {1 - s / (n * y.var()):.3f}" for a, s in zip(GAMMAS, sc[:, 0])))

    # R3
    K = float(insula_K(X, ins, U, y[None])[0])
    K0 = insula_K(X, ins, U, Y0)
    Kw = insula_K(X, ins, U, y[None], W)
    pk = p_bilateral(K, K0)
    P = X.copy()
    P[:, ins] = np.minimum(X[:, ins], 0.5)
    P = np.column_stack([P, np.maximum(X[:, ins] - 0.5, 0)])
    bi = ajustar_diseno(U, P, y[None], positivos=False)[1][0]
    L += ["-- R3. La ínsula sola",
          f"   pérdida con la mitad dañada: {0.5 * bi[ins]:.1f} puntos; con toda: {0.5 * (bi[ins] + bi[-1]):.1f}",
          f"   K = {K:.1f} (IC 95 % {ic(Kw, 1)}); p bilateral = {pk:.4f}"]
    chico, grande = sorted((pg, pk))
    h1 = min(1.0, 2 * chico)
    h2 = min(1.0, max(h1, grande))
    hg, hk = (h1, h2) if pg <= pk else (h2, h1)
    L.append(f"   con Holm (2 pruebas): gamma p = {hg:.4f}; K p = {hk:.4f}")

    # mapas
    v_todo = 0 - danos(np.ones(q)) ** g @ b
    v_parc = 0 - danos(p) ** g @ b
    ft, fp = shapley(v_todo, q), shapley(v_parc, q)
    cerr = max(np.abs(ft - b).max(), np.abs(fp - b * p ** g).max())
    efi = max(abs(ft.sum() - (v_todo[-1] - v_todo[0])), abs(fp.sum() - (v_parc[-1] - v_parc[0])))
    ftw, fpw = bw, bw * pw ** gw[:, None]
    st, sp = ft / ft.sum(), fp / fp.sum()
    stw, spw = ftw / ftw.sum(1, keepdims=True), fpw / fpw.sum(1, keepdims=True)
    lin = Bs[UNO, 0]
    filas = []
    L += ["-- Mapas (Shapley en puntos de WAB; parte = porcentaje del mapa)",
          "   territorio  típica  n>=0,5   todo (IC 95 %)            parcial (IC 95 %)        parte todo  parte parcial"]
    for i in de_mayor_a_menor(ft):
        L.append(f"   {nombres[i]:9s}  {p[i]:6.2f}  {(X[:, i] >= .5).sum():6d}   {ft[i]:5.1f} ({ic(ftw[:, i], 1):>14s})"
                 f"   {fp[i]:9.1f} ({ic(fpw[:, i], 1):>12s})   {100 * st[i]:8.1f} %  {100 * sp[i]:10.1f} %")
        filas.append({"territorio": nombres[i], "fraccion_tipica": f(p[i], 4), "pacientes_mitad": int((X[:, i] >= .5).sum()),
                      "fraccion_mayor": f(X[:, i].max(), 4),
                      "phi_todo": f(ft[i], 4), "phi_todo_bajo": f(np.percentile(ftw[:, i], 2.5), 4),
                      "phi_todo_alto": f(np.percentile(ftw[:, i], 97.5), 4),
                      "phi_parcial": f(fp[i], 4), "phi_parcial_bajo": f(np.percentile(fpw[:, i], 2.5), 4),
                      "phi_parcial_alto": f(np.percentile(fpw[:, i], 97.5), 4),
                      "phi_parcial_si_proporcional": f(ft[i] * p[i], 4)})
    dw = spw[:, ins] - stw[:, ins]
    L += [f"   control: diferencia con la fórmula cerrada bajo 1e-9: {cerr < 1e-9}; eficiencia bajo 1e-9: {efi < 1e-9}",
          f"-- R4. Parte de la ínsula: parcial menos todo = {100 * (sp[ins] - st[ins]):.1f} puntos (IC 95 % {ic(100 * dw, 1)})",
          f"   con gamma = 1 sería {100 * ((lin * p / (lin * p).sum())[ins] - (lin / lin.sum())[ins]):.1f} (aritmética)"]

    # R5
    tarde = d["dias"] > np.median(d["dias"])
    grupos = np.array([rng.permutation(tarde) for _ in range(N_SIM)] + [tarde], float)
    a = perfil(X, U, y[None], grupos)[3]
    c = perfil(X, U, y[None], 1 - grupos)[3]
    dl = np.log2(GAMMAS[a]) - np.log2(GAMMAS[c])
    L += ["-- R5 (exploratoria). Tiempo desde el infarto (mediana %.0f días)" % np.median(d["dias"]),
          f"   gamma: tarde {GAMMAS[a[-1]]:.2f} (n = {tarde.sum()}), temprano {GAMMAS[c[-1]]:.2f} (n = {(~tarde).sum()}); "
          f"p por permutación = {p_bilateral(dl[-1], dl[:-1]):.3f}"]

    # sensibilidad
    L.append("-- Sensibilidad")
    s13, _, B13, m13 = perfil(d["X"], U, y[None])
    g13 = GAMMAS[perfil(d["X"], U, y[None], W)[3]]
    L.append(f"   con LVL (13):            gamma = {GAMMAS[m13[0]]:.2f} (IC 95 % {ic(g13)}); LVL: {B13[m13[0], 0, -1]:.1f} puntos")
    _, _, Bl, ml = perfil(X, U, y[None], positivos=False)
    gl = GAMMAS[perfil(X, U, y[None], W, positivos=False)[3]]
    neg = [f"{nombres[i]} {Bl[ml[0], 0, i]:.1f}" for i in range(q) if Bl[ml[0], 0, i] < 0]
    L.append(f"   sin beta >= 0:           gamma = {GAMMAS[ml[0]]:.2f} (IC 95 % {ic(gl)}); negativos: {', '.join(neg) or 'ninguno'}")
    gs, ss, lt, lp, Cs = logistico(X, U, y, np.ones(n), p)
    rw = [logistico(X, U, y, w, pi) for w, pi in zip(W[:300], pw[:300])]
    L.append(f"   salida logística:        gamma = {gs:.2f} (IC 95 % {ic([r[0] for r in rw])}); "
             f"C = {Cs:.2f} (IC 95 % {ic([r[4] for r in rw])}; 300 remuestreos)")
    L.append(f"     R2 en la muestra: aditivo {1 - sc[j, 0] / (n * y.var()):.3f}, logístico {1 - ss / (n * y.var()):.3f}")
    L.append("     parte de cada territorio (todo / parcial): " + ", ".join(
        f"{nombres[i]} {100 * lt[i] / lt.sum():.0f}/{100 * lp[i] / lp.sum():.0f}" for i in de_mayor_a_menor(lt)))

    with open(os.path.join(AQUI, "datos_reales.csv"), "w", newline="") as h:
        w = csv.DictWriter(h, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    with open(os.path.join(AQUI, "datos_reales_perfil.csv"), "w", newline="") as h:
        w = csv.writer(h)
        w.writerow(["gamma", "r2_en_la_muestra", "remuestreos_que_lo_eligen", "simulaciones_gamma_1_que_lo_eligen"])
        for i, a in enumerate(GAMMAS):
            w.writerow([f(a, 4), f(1 - sc[i, 0] / (n * y.var()), 6), int((mw == i).sum()), int((m0 == i).sum())])
    escribir("informe_datos_reales.txt", L)


def despues(carpeta):
    """Pruebas pensadas DESPUÉS de ver que gamma < 1. No son confirmatorias."""
    d = leer(carpeta)
    X, nombres = sin_ventriculo(d)
    y, U = d["wab"], base(d["edad"])
    rng = np.random.default_rng(SEMILLA + 2)
    L = ["== Después de ver el resultado (no confirmatorio)",
         "-- ¿Lo producen las lesiones chicas (que entran a la cohorte solo si dieron síntomas)?",
         "   pacientes                         n    gamma (IC 95 %)           p bilateral contra gamma = 1"]

    def prueba(nombre, q):
        Xq, Uq, yq, n = X[q], U[q], y[q], int(q.sum())
        _, Us, Bs, m = perfil(Xq, Uq, yq[None])
        mu = Uq @ Us[UNO, 0] - Xq @ Bs[UNO, 0]
        g0 = np.log2(GAMMAS[perfil(Xq, Uq, simular(rng, mu, yq - mu, N_SIM))[3]])
        W = np.array([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(N_REM)], float)
        gw = GAMMAS[perfil(Xq, Uq, yq[None], W)[3]]
        g = GAMMAS[m[0]]
        L.append(f"   {nombre:30s} {n:4d}    {g:.2f} ({np.percentile(gw, 2.5):.2f} a {np.percentile(gw, 97.5):.2f})"
                 f"            {p_bilateral(math.log2(g), g0):.4f}")
    v = d["volumen"]
    prueba("todos", v > 0)
    prueba("sin el cuarto de menor volumen", v > np.percentile(v, 25))
    prueba("la mitad de mayor volumen", v > np.median(v))
    L.append("-- ¿Basta un tope y un piso de la escala, con daño proporcional? R2 en la muestra")
    st = ((y - y.mean()) ** 2).sum()
    ad = perfil(X, U, y[None])[0][:, 0]
    lo = np.array([ajustar_logistico(X ** g, U, y, np.ones(len(y)))[2] for g in GAMMAS])
    L.append(f"   aditivo:   gamma = 1: {1 - ad[UNO] / st:.3f}; el mejor ({GAMMAS[ad.argmin()]:.2f}): {1 - ad.min() / st:.3f}")
    L.append(f"   logístico: gamma = 1: {1 - lo[UNO] / st:.3f}; el mejor ({GAMMAS[lo.argmin()]:.2f}): {1 - lo.min() / st:.3f}")
    escribir("informe_datos_reales_despues.txt", L)


def escribir(nombre, L):
    texto = "\n".join(L) + "\n"
    with open(os.path.join(AQUI, nombre), "w") as h:
        h.write(texto)
    print(texto, end="")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("potencia", "reales", "despues"):
        sys.exit(__doc__)
    {"potencia": potencia, "reales": reales, "despues": despues}[sys.argv[1]](sys.argv[2])
