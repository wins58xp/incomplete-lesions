"""Parte 37 de INVESTIGACION.md: la teoría de la cadena para una mezcla de las dos reglas, TD(lambda). Nada se ajusta ni se simula.

    python3 lambda_teoria.py

lambda = 0 es diferencias temporales; lambda = 1, Monte Carlo. Mismo circuito ideal de cadena.py: posición p = pasos desde la
luz, el premio llega al pasar a p = 15 y cada posición es de una sola región (p % 4). Cada región aprende, cuando está, hacia
    G_p = premio + (1 - lambda) V_{p+1} + lambda G_{p+1}.
En el punto final, si la región k funciona una fracción q del tiempo, el objetivo se multiplica por m = lambda + (1 - lambda) q cada
vez que pasa por un momento suyo. Muerta, m = lambda.
"""
from itertools import product

from cadena import P, PREMIO
from cadena import precision as extremos


def pesos(k, q, lam):
    g, w = 0.0, [0.0] * P
    for p in range(PREMIO - 1, -1, -1):
        g = 1.0 if p + 1 == PREMIO else g * (lam + (1 - lam) * q if (p + 1) % 4 == k else 1.0)
        w[p] = g
    return w


def precision(k, q, lam):
    """Media, sobre todos los patrones de fallas, de |sorpresa al omitir el premio| / suma de |sorpresa|."""
    w, suyas, total = pesos(k, q, lam), [p for p in range(P) if p % 4 == k], 0.0
    for m in product((0, 1), repeat=len(suyas)):
        pr = 1.0
        for x in m:
            pr *= q if x else 1 - q
        if pr == 0:
            continue
        v = list(w)
        for p, x in zip(suyas, m):
            v[p] *= x
        d = [abs(v[p] - v[p - 1]) for p in range(1, P)]
        total += pr * (d[PREMIO - 1] / sum(d) if sum(d) > 0 else 0.0)
    return total


def D(k, q, lam):
    return precision(k, q, lam) - precision(k, 0, lam)


def cruce(k, q):
    a, b = 0.0, 1.0
    if D(k, q, a) * D(k, q, b) > 0:
        return None
    for _ in range(50):
        c = (a + b) / 2
        a, b = (c, b) if D(k, q, c) * D(k, q, a) > 0 else (a, c)
    return (a + b) / 2


if __name__ == "__main__":
    peor = max(abs(precision(k, q / 4, lam) - extremos(k, q / 4, r)[0]) for k in range(4) for q in range(4) for lam, r in ((0, "TD"), (1, "MC")))
    print(f"control: en los extremos, igual a cadena.py (mayor diferencia {peor:.1e})")
    LAM = [i / 10 for i in range(11)]
    for q in (.25, .5, .75):
        print(f"== D = a ratos ({q:g}) menos muerta, por lambda; al final, el lambda en que cambia de signo")
        print("            " + "".join(f"{x:8.1f}" for x in LAM))
        for k in range(4):
            c = cruce(k, q)
            f = [D(k, q, x) for x in LAM]
            sube = all(b > a for a, b in zip(f, f[1:]))
            print(f"   valor_{k + 1}: " + "".join(f"{x:+8.3f}" for x in f) + f"   cruce {'no hay' if c is None else format(c, '.3f')}; siempre sube: {sube}")
    print("== precisión, valor_4 muerta y a 2/4, por lambda")
    for q in (0, .5):
        print(f"   {q:g}: " + "".join(f"{precision(3, q, x):8.3f}" for x in LAM))
