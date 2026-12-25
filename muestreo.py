"""Parte 11: Shapley por muestreo contra Shapley exacto (INVESTIGACION.md).

Lee las tablas exactas del repositorio (ningún experimento nuevo) y, para cada K, estima los
Shapley promediando lo que agrega cada jugador al entrar en K órdenes al azar (Castro, Gómez y
Tejada, 2009). Compara con el exacto: error, celdas firmes y costo en experimentos.

    python3 muestreo.py            # escribe muestreo.csv e informe_muestreo.txt

Necesita numpy. La semilla del azar es fija: da lo mismo cada vez.
"""
import csv
import math
import os

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
KS = (10, 30, 100, 300, 1000, 3000, 10000)
SEMILLA = 23122026


def tabla_circuito():
    """V[individuo, momento, máscara, medida] del circuito de todo o nada (12 regiones, 8 medidas)."""
    V = np.zeros((20, 2, 4096, 8))
    with open(os.path.join(AQUI, "corrida_20", "resultados_semillas.csv"), newline="") as f:
        for r in csv.DictReader(f):
            V[int(r["semilla"]), int(r["momento"]), int(r["mascara"])] = [float(r[f"m{k}"]) for k in range(8)]
    return V


def tabla_tercero2():
    """V[individuo, momento, máscara, medida] del tercer sistema bien entrenado, todo o nada (10 módulos)."""
    V = np.zeros((20, 2, 1024, 4))
    with open(os.path.join(AQUI, "corrida_tercero2", "tercero2_resultados.csv"), newline="") as f:
        for r in csv.DictReader(f):
            if r["mapa"] == "todo":
                V[int(r["individuo"]), int(r["momento"]), int(r["mascara"])] = [float(r[f"m{k}"]) for k in range(4)]
    return V


def shapley_exacto(V, n):
    """phi[individuo, momento, jugador, medida]."""
    bits = np.array([bin(m).count("1") for m in range(1 << n)])
    w = np.array([math.factorial(t) * math.factorial(n - t - 1) / math.factorial(n) for t in range(n)])
    phi = np.zeros((V.shape[0], V.shape[1], n, V.shape[3]))
    mascaras = np.arange(1 << n)
    for k in range(n):
        sin_k = mascaras[(mascaras >> k) & 1 == 0]
        peso = w[bits[sin_k]][:, None]
        phi[:, :, k, :] = (peso * (V[:, :, sin_k | (1 << k), :] - V[:, :, sin_k, :])).sum(axis=2)
    return phi


def ordenes(rng, kmax, n):
    """kmax órdenes al azar de n jugadores y las máscaras por las que pasa cada uno."""
    perm = np.argsort(rng.random((kmax, n)), axis=1)
    mas = np.zeros((kmax, n + 1), dtype=np.int64)
    mas[:, 1:] = np.cumsum(1 << perm, axis=1)
    return perm, mas


def estimar(V, n, kmax):
    """est[K][individuo, momento, jugador, medida] y visitadas[K] (máscaras distintas, promedio)."""
    rng = np.random.default_rng(SEMILLA)
    est = {K: np.zeros((V.shape[0], V.shape[1], n, V.shape[3])) for K in KS}
    visitadas = {K: [] for K in KS}
    for s in range(V.shape[0]):
        for mo in range(V.shape[1]):
            perm, mas = ordenes(rng, kmax, n)
            aporte = V[s, mo][mas[:, 1:]] - V[s, mo][mas[:, :-1]]       # (kmax, n, medidas)
            suma = np.zeros((n, V.shape[3]))
            hecho = 0
            for K in KS:
                np.add.at(suma, perm[hecho:K].ravel(), aporte[hecho:K].reshape(-1, V.shape[3]))
                hecho = K
                est[K][s, mo] = suma / K
                visitadas[K].append(len(np.unique(mas[:K])))
    return est, {K: float(np.mean(v)) for K, v in visitadas.items()}


def firmes(phi):
    """Celdas (momento, jugador, medida) con el mismo signo en los 20 individuos: +1, -1 o 0."""
    pos = (phi > 0).all(axis=0)
    neg = (phi < 0).all(axis=0)
    return pos.astype(int) - neg.astype(int)


def analizar(nombre, V, n, L, filas):
    phi = shapley_exacto(V, n)
    # control: eficiencia del exacto
    ef = np.abs(phi.sum(axis=2) - (V[:, :, (1 << n) - 1, :] - V[:, :, 0, :])).max()
    escala = phi.reshape(-1, phi.shape[3]).std(axis=0)
    usar = escala > 0
    est, vis = estimar(V, n, max(KS))
    f_ex = firmes(phi)
    n_firmes = int((f_ex != 0).sum())
    L.append(f"== {nombre}: {n} jugadores, {2 ** n} combinaciones; control de eficiencia del exacto: {ef:.2e}")
    L.append(f"   celdas firmes en el exacto (20 de 20): {n_firmes}")
    L.append("        K   error relativo   firmes que siguen firmes   firmes con signo contrario   combinaciones visitadas")
    errores = []
    for K in KS:
        dif = (est[K] - phi)[..., usar] / escala[usar]
        err = float(np.sqrt((dif ** 2).mean()))
        errores.append(err)
        f_es = firmes(est[K])
        siguen = int(((f_ex != 0) & (f_es == f_ex)).sum())
        contrario = int(((f_ex != 0) & (f_es == -f_ex)).sum())
        L.append(f"   {K:6d}   {err:14.4f}   {siguen:5d} de {n_firmes} ({100 * siguen / n_firmes:5.1f} %)"
                 f"   {contrario:26d}   {vis[K]:9.1f} de {2 ** n} ({100 * vis[K] / 2 ** n:5.1f} %)")
        filas.append({"sistema": nombre, "K": K, "error_relativo": f"{err:.6f}", "firmes_exacto": n_firmes,
                      "firmes_siguen": siguen, "firmes_contrario": contrario, "visitadas": f"{vis[K]:.1f}",
                      "combinaciones": 2 ** n})
    pend = float(np.polyfit(np.log(KS), np.log(errores), 1)[0])
    L.append(f"   pendiente de log(error) contra log(K): {pend:.3f}")
    return pend, errores, n_firmes, est, phi, f_ex


def control_todos_los_ordenes(V):
    """Con los 24 órdenes de 4 jugadores (un juego de 4 regiones del circuito: las demás ausentes),
    el promedio de las contribuciones tiene que dar el Shapley exacto de ese juego."""
    import itertools
    sub = V[:, :, :16, :]
    phi = shapley_exacto(sub, 4)
    est = np.zeros_like(phi)
    todos = list(itertools.permutations(range(4)))
    for orden in todos:
        m = 0
        for k in orden:
            est[:, :, k, :] += sub[:, :, m | (1 << k), :] - sub[:, :, m, :]
            m |= 1 << k
    est /= len(todos)
    return float(np.abs(est - phi).max())


def main():
    L, filas = [], []
    res = {}
    for nombre, V, n in (("circuito", tabla_circuito(), 12), ("tercer sistema bien entrenado", tabla_tercero2(), 10)):
        res[nombre] = analizar(nombre, V, n, L, filas)
        if n == 12:
            L.append(f"   control: con los 24 órdenes de un juego de 4 regiones, el estimador da el exacto "
                     f"(mayor diferencia {control_todos_los_ordenes(V):.1e})")
            pend, errores, n_firmes, est, phi, f_ex = res[nombre]
            f_es = firmes(est[1000])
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
    detalle = []
    for f in filas:
        if f["K"] == 1000:
            ok = f["firmes_siguen"] >= 0.95 * f["firmes_exacto"] and f["firmes_contrario"] == 0
            m2 = m2 and ok
            detalle.append(f"{f['sistema']}: {f['firmes_siguen']} de {f['firmes_exacto']}, contrario {f['firmes_contrario']}")
    L.append("M2. Con K = 1.000, al menos 95 % de las firmes siguen firmes y ninguna cambia de signo: " + str(m2)
             + "  (" + "; ".join(detalle) + ")")
    m3 = all(float(f["visitadas"]) >= 0.9 * f["combinaciones"] for f in filas if f["K"] == 1000)
    L.append("M3. Con K = 1.000 se visita al menos el 90 % de las combinaciones: " + str(m3))
    # M4: con la ley de M1, el K que da el error relativo de K = 1.000 en el circuito, para 20 módulos
    L.append("M4 (para planear). Cada orden cuesta n + 1 experimentos (a lo sumo). Con 20 módulos:")
    for K in (300, 1000, 3000):
        L.append(f"     K = {K:5d}: hasta {K * 21:7d} experimentos, contra 2^20 = 1.048.576 ({100 * K * 21 / 2 ** 20:.1f} %)")
    with open(os.path.join(AQUI, "muestreo.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    texto = "\n".join(L) + "\n"
    with open(os.path.join(AQUI, "informe_muestreo.txt"), "w") as f:
        f.write(texto)
    print(texto, end="")


if __name__ == "__main__":
    main()
