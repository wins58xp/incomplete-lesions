"""Parte 32 de INVESTIGACION.md: lo que predice la teoría de la cadena, sin nada que ajustar.

    python3 chain.py

Circuito ideal: sin ruido, sin rasgo de presencia, premio siempre. Posición p = pasos desde la luz (0 a 19); el premio llega en p = 15.
La posición p es de la región p % 4. Pesos: el punto fijo del promedio de cada regla. Precisión: |sorpresa| al omitir el premio
dividida por la suma de |sorpresa| desde p = 1, promediada sobre todos los patrones de fallas.
"""
from itertools import product

P, REWARD = 20, 15


def weights(k, q, rule):
    if rule == "MC":
        return [1.0 if p < REWARD else 0.0 for p in range(P)]
    w = [0.0] * (P + 1)
    for p in range(P - 1, -1, -1):
        follows = w[p + 1] * (q if (p + 1) % 4 == k and p % 4 != k else 1.0)
        w[p] = (1.0 if p + 1 == REWARD else 0.0) + follows
    if q == 0:
        w = [0.0 if p % 4 == k else x for p, x in enumerate(w)]
    return w[:P]


def precision(k, q, rule="TD", block=False):
    """k: región dañada (0 a 3); q: fracción del tiempo que funciona. Devuelve precisión y error medio del valor."""
    w, prec, err = weights(k, q, rule), 0.0, 0.0
    its_own = [p for p in range(P) if p % 4 == k]
    patterns = [(1,) * len(its_own), (0,) * len(its_own)] if block else product((0, 1), repeat=len(its_own))
    for m in patterns:
        pr = (q if m[0] else 1 - q) if block else 1.0
        if not block:
            for x in m:
                pr *= q if x else 1 - q
        if pr == 0:
            continue
        v = list(w)
        for p, x in zip(its_own, m):
            v[p] *= x
        d = [abs(v[p] - v[p - 1]) for p in range(1, P)]
        s = sum(d) + 0.0
        prec += pr * (d[REWARD - 1] / s if s > 0 else 0.0)
        err += pr * sum((v[p] - (p < REWARD)) ** 2 for p in range(P)) / 25
    return prec, err


if __name__ == "__main__":
    for rule in ("TD", "MC"):
        for block in ((False, True) if rule == "TD" else (False,)):
            print(f"== {rule}{', falla por ensayos enteros' if block else ''}: precisión (error del valor)")
            for k in range(4):
                f = [precision(k, q / 4, rule, block) for q in range(5)]
                print(f"   valor_{k + 1}: " + "  ".join(f"{q}/4 {a:.3f} ({e:.3f})" for q, (a, e) in enumerate(f)) + f"   D a 2/4 {f[2][0] - f[0][0]:+.3f}")
