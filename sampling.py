"""Parte 11: Shapley por muestreo contra Shapley exacto (INVESTIGACION.md).

Lee las tablas exactas del repositorio (ningún experimento nuevo) y, para cada K, estima los
Shapley promediando lo que agrega cada jugador al entrar en K órdenes al azar (Castro, Gómez y
Tejada, 2009). Compara con el exacto: error, celdas firmes y costo en experimentos.

    python3 sampling.py            # escribe muestreo.csv e informe_muestreo.txt

Necesita numpy. La semilla del azar es fija: da lo mismo cada vez.
"""
import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KS = (10, 30, 100, 300, 1000, 3000, 10000)
SEED = 23122026


def circuit_table():
    """V[individuo, momento, máscara, medida] del circuito de todo o nada (12 regiones, 8 medidas)."""
    V = np.zeros((20, 2, 4096, 8))
    with open(os.path.join(HERE, "corrida_20", "resultados_semillas.csv"), newline="") as f:
        for r in csv.DictReader(f):
            V[int(r["semilla"]), int(r["momento"]), int(r["mascara"])] = [float(r[f"m{k}"]) for k in range(8)]
    return V


def third2_table():
    """V[individuo, momento, máscara, medida] del tercer sistema bien entrenado, todo o nada (10 módulos)."""
    V = np.zeros((20, 2, 1024, 4))
    with open(os.path.join(HERE, "corrida_tercero2", "tercero2_resultados.csv"), newline="") as f:
        for r in csv.DictReader(f):
            if r["mapa"] == "todo":
                V[int(r["individuo"]), int(r["momento"]), int(r["mascara"])] = [float(r[f"m{k}"]) for k in range(4)]
    return V


def exact_shapley(V, n):
    """phi[individuo, momento, jugador, medida]."""
    bits = np.array([bin(m).count("1") for m in range(1 << n)])
    w = np.array([math.factorial(t) * math.factorial(n - t - 1) / math.factorial(n) for t in range(n)])
    phi = np.zeros((V.shape[0], V.shape[1], n, V.shape[3]))
    masks = np.arange(1 << n)
    for k in range(n):
        sin_k = masks[(masks >> k) & 1 == 0]
        weight = w[bits[sin_k]][:, None]
        phi[:, :, k, :] = (weight * (V[:, :, sin_k | (1 << k), :] - V[:, :, sin_k, :])).sum(axis=2)
    return phi


def orders(rng, kmax, n):
    """kmax órdenes al azar de n jugadores y las máscaras por las que pasa cada uno."""
    perm = np.argsort(rng.random((kmax, n)), axis=1)
    more = np.zeros((kmax, n + 1), dtype=np.int64)
    more[:, 1:] = np.cumsum(1 << perm, axis=1)
    return perm, more


def estimate(V, n, kmax):
    """est[K][individuo, momento, jugador, medida] y visitadas[K] (máscaras distintas, promedio)."""
    rng = np.random.default_rng(SEED)
    est = {K: np.zeros((V.shape[0], V.shape[1], n, V.shape[3])) for K in KS}
    visited = {K: [] for K in KS}
    for s in range(V.shape[0]):
        for mo in range(V.shape[1]):
            perm, more = orders(rng, kmax, n)
            contribution = V[s, mo][more[:, 1:]] - V[s, mo][more[:, :-1]]       # (kmax, n, medidas)
            total_ = np.zeros((n, V.shape[3]))
            done_ = 0
            for K in KS:
                np.add.at(total_, perm[done_:K].ravel(), contribution[done_:K].reshape(-1, V.shape[3]))
                done_ = K
                est[K][s, mo] = total_ / K
                visited[K].append(len(np.unique(more[:K])))
    return est, {K: float(np.mean(v)) for K, v in visited.items()}


def steady_(phi):
    """Celdas (momento, jugador, medida) con el mismo signo en los 20 individuos: +1, -1 o 0."""
    pos = (phi > 0).all(axis=0)
    neg = (phi < 0).all(axis=0)
    return pos.astype(int) - neg.astype(int)


def analyze(name_, V, n, L, rows):
    phi = exact_shapley(V, n)
    # control: eficiencia del exacto
    ef = np.abs(phi.sum(axis=2) - (V[:, :, (1 << n) - 1, :] - V[:, :, 0, :])).max()
    scale = phi.reshape(-1, phi.shape[3]).std(axis=0)
    use_it = scale > 0
    est, vis = estimate(V, n, max(KS))
    f_ex = steady_(phi)
    n_steady = int((f_ex != 0).sum())
    L.append(f"== {name_}: {n} jugadores, {2 ** n} combinaciones; control de eficiencia del exacto: {ef:.2e}")
    L.append(f"   celdas firmes en el exacto (20 de 20): {n_steady}")
    L.append("        K   error relativo   firmes que siguen firmes   firmes con signo contrario   combinaciones visitadas")
    errors = []
    for K in KS:
        dif = (est[K] - phi)[..., use_it] / scale[use_it]
        err = float(np.sqrt((dif ** 2).mean()))
        errors.append(err)
        f_es = steady_(est[K])
        follow = int(((f_ex != 0) & (f_es == f_ex)).sum())
        opposite = int(((f_ex != 0) & (f_es == -f_ex)).sum())
        L.append(f"   {K:6d}   {err:14.4f}   {follow:5d} de {n_steady} ({100 * follow / n_steady:5.1f} %)"
                 f"   {opposite:26d}   {vis[K]:9.1f} de {2 ** n} ({100 * vis[K] / 2 ** n:5.1f} %)")
        rows.append({"sistema": name_, "K": K, "error_relativo": f"{err:.6f}", "firmes_exacto": n_steady,
                      "firmes_siguen": follow, "firmes_contrario": opposite, "visitadas": f"{vis[K]:.1f}",
                      "combinaciones": 2 ** n})
    pend = float(np.polyfit(np.log(KS), np.log(errors), 1)[0])
    L.append(f"   pendiente de log(error) contra log(K): {pend:.3f}")
    return pend, errors, n_steady, est, phi, f_ex


def control_all_orders(V):
    """Con los 24 órdenes de 4 jugadores (un juego de 4 regiones del circuito: las demás ausentes),
    el promedio de las contribuciones tiene que dar el Shapley exacto de ese juego."""
    import itertools
    sub = V[:, :, :16, :]
    phi = exact_shapley(sub, 4)
    est = np.zeros_like(phi)
    everyone = list(itertools.permutations(range(4)))
    for order in everyone:
        m = 0
        for k in order:
            est[:, :, k, :] += sub[:, :, m | (1 << k), :] - sub[:, :, m, :]
            m |= 1 << k
    est /= len(everyone)
    return float(np.abs(est - phi).max())


def main():
    L, rows = [], []
    res = {}
    for name_, V, n in (("circuito", circuit_table(), 12), ("tercer sistema bien entrenado", third2_table(), 10)):
        res[name_] = analyze(name_, V, n, L, rows)
        if n == 12:
            L.append(f"   control: con los 24 órdenes de un juego de 4 regiones, el estimador da el exacto "
                     f"(mayor diferencia {control_all_orders(V):.1e})")
            pend, errors, n_steady, est, phi, f_ex = res[name_]
            f_es = steady_(est[1000])
            for mo, k, med in zip(*np.nonzero((f_ex != 0) & (f_es != f_ex))):
                x = phi[:, mo, k, med]
                L.append(f"   firme que se pierde con K = 1.000: momento {mo}, región {k}, medida {med}: exacto media "
                         f"{x.mean():.4f}, menor |valor| {np.abs(x).min():.4f}; estimado: "
                         f"{int((est[1000][:, mo, k, med] * np.sign(x.mean()) > 0).sum())} de 20 con el signo")
        L.append("")
    i1000 = KS.index(1000)
    L.append("== RESPUESTA (INVESTIGACION.md, parte 11)")
    m1 = all(-0.6 <= r[0] <= -0.4 for r in res.values())
    L.append("M1. El error baja como 1/raíz(K) (pendiente entre -0,6 y -0,4) en los dos: " + str(m1) + "  ("
             + ", ".join(f"{k}: {r[0]:.3f}" for k, r in res.items()) + ")")
    m2 = True
    detail = []
    for f in rows:
        if f["K"] == 1000:
            ok = f["firmes_siguen"] >= 0.95 * f["firmes_exacto"] and f["firmes_contrario"] == 0
            m2 = m2 and ok
            detail.append(f"{f['sistema']}: {f['firmes_siguen']} de {f['firmes_exacto']}, contrario {f['firmes_contrario']}")
    L.append("M2. Con K = 1.000, al menos 95 % de las firmes siguen firmes y ninguna cambia de signo: " + str(m2)
             + "  (" + "; ".join(detail) + ")")
    m3 = all(float(f["visitadas"]) >= 0.9 * f["combinaciones"] for f in rows if f["K"] == 1000)
    L.append("M3. Con K = 1.000 se visita al menos el 90 % de las combinaciones: " + str(m3))
    # M4: con la ley de M1, el K que da el error relativo de K = 1.000 en el circuito, para 20 módulos
    L.append("M4 (para planear). Cada orden cuesta n + 1 experimentos (a lo sumo). Con 20 módulos:")
    for K in (300, 1000, 3000):
        L.append(f"     K = {K:5d}: hasta {K * 21:7d} experimentos, contra 2^20 = 1.048.576 ({100 * K * 21 / 2 ** 20:.1f} %)")
    with open(os.path.join(HERE, "muestreo.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    text_ = "\n".join(L) + "\n"
    with open(os.path.join(HERE, "informe_muestreo.txt"), "w") as f:
        f.write(text_)
    print(text_, end="")


if __name__ == "__main__":
    main()
