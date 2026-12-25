"""Parte 32 de INVESTIGACION.md: ¿los pesos se quedan quietos o se disparan cuando una región falla a ratos?

    python3 estabilidad.py > corrida_cadena/estabilidad.txt      # necesita numpy y numba

La sorpresa es lineal en los pesos. Un cambio chico en los pesos evoluciona entonces por su cuenta, sin importar el premio ni el ruido: aquí se sigue ese
cambio con fallas al azar y se mide cuánto crece por ensayo (exponente de Lyapunov). Positivo: tarde o temprano se dispara.
"""
import numpy as np
from numba import njit

T, LUZ, L = 25, 5, 20


def rasgos(reparto, presencia):
    f = np.zeros((T, 4, L + 1))
    for r in range(4):
        for p in range(L):
            f[LUZ + p, r, p] = 0.5 if reparto else float(p % 4 == r)
            f[LUZ + p, r, L] = presencia
    return f


@njit
def lyapunov(f, k, q, mc, tasa, ensayos, semilla):
    np.random.seed(semilla)
    w = np.zeros((4, L + 1))
    for r in range(4):
        for j in range(L + 1):
            if f[:, r, j].any() and not (r == k and q == 0):
                w[r, j] = np.random.normal()
    total, v_ant = 0.0, 0.0
    est, ant = np.ones((T, 4)), np.ones(4)
    v = np.zeros(T)
    for e in range(ensayos):
        for t in range(T):
            for r in range(4):
                est[t, r] = 1.0 if r != k or np.random.random() < q else 0.0
            v[t] = 0.0
            for r in range(4):
                v[t] += est[t, r] * (w[r] * f[t, r]).sum()
            if not mc:
                d = v[t] - v_ant
                for r in range(4):
                    if est[t, r] and ant[r]:
                        w[r] += tasa * d * f[t - 1, r]
            v_ant = v[t]
            ant[:] = est[t]
        if mc:
            for t in range(T - 1, -1, -1):
                for r in range(4):
                    if est[t, r]:
                        w[r] -= tasa * v[t] * f[t, r]
        n = np.sqrt((w ** 2).sum())
        total += np.log(n)
        w /= n
        v_ant /= n
    return total / ensayos


if __name__ == "__main__":
    N = 200000
    print(f"Crecimiento por ensayo ({N} ensayos); entre paréntesis, ensayos para multiplicarse por 2,7")
    x = lambda v: f"{v:+.6f}" + (f" ({1 / v:.0f})" if v > 2e-5 else "")
    for mc, tasa in ((0, .1), (0, .02), (1, .02)):
        for rep in (0, 1):
            for pres in (.5, 0.):
                f = rasgos(rep, pres)
                print(f"{'MC' if mc else 'TD'}, tasa {tasa}, {'compartido' if rep else 'con dueño'}, presencia {pres}: sano {x(lyapunov(f, -1, 1, mc, tasa, N, 1))}; valor_4 " +
                      "; ".join(f"{int(4 * q)}/4 {x(lyapunov(f, 3, q, mc, tasa, N, 1))}" for q in (0, .25, .5, .75)), flush=True)
    f = rasgos(0, .5)
    print("TD, tasa 0.1, con dueño, presencia 0.5, a 2/4: " + "; ".join(f"valor_{k + 1} {x(lyapunov(f, k, .5, 0, .1, N, 2))}" for k in range(4)))
