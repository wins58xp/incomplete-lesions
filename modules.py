"""Referencia independiente de modules.scar (INVESTIGACION.md, parte 6, control 9).

Reescribe en Python, cuenta por cuenta y en el mismo orden, la red de módulos: los
ejemplos, los pesos iniciales, el entrenamiento y las medidas. Imprime la huella de cada
muestra pedida; tiene que ser la misma que da `modulos muestra` (bit a bit).

    python3 modules.py                # individuo 0, variantes 1 y 2 (lambda 0 y 0,5)
    python3 modules.py 0 1 2 3        # varios individuos
    python3 modules.py lesiones       # las huellas de `modulos lesiones` (individuo 0)
    python3 modules.py continua CSV [N]   # parte 13: N experimentos al azar de modulos_continua.csv
    python3 modules.py td [0 1 ...]   # parte 8: sana, ruido muerto e intermitente, con MC y TD
"""
import csv
import decimal
import math
import random
import struct
import sys

M64 = (1 << 64) - 1
N_MOD, N_UNI, N_ENT, N_MED, N_TEST = 6, 4, 4, 4, 500
STEPS, RATE = 20000, 0.05
PI = 3.141592653589793
FIELDS = [[0, 1], [0, 1], [2], [3], [0, 1, 3], []]
LEVELS = 4


def unit_size(k):
    return len(FIELDS[k]) + 2


START = [sum(N_UNI * unit_size(j) for j in range(k)) for k in range(N_MOD + 1)]
N_WEIGHTS = START[N_MOD] + 1


def mix(h):
    h ^= h >> 33
    h = (h * 18397679294719823053) & M64
    h ^= h >> 33
    h = (h * 14181476777654086739) & M64
    h ^= h >> 33
    return h


def hash4(a, b, c, d):
    h = 14695981039346656037
    for v in (a, b, c, d):
        h = ((h ^ v) * 1099511628211) & M64
    return mix(h)


def uniform(a, b, c, d):
    return float(hash4(a, b, c, d) >> 11) / 9007199254740992.0


EXP = math.exp


def rounded_exp(x):
    """La exponencial con redondeo correcto, la de SCAR desde el commit aefb08e (INVESTIGACION.md, parte 9)."""
    return float(CONTEXT.exp(decimal.Decimal(x)))


CONTEXT = decimal.Context(prec=40)


def tanh_(z):
    a = -z if z < 0.0 else z
    t = EXP(-2.0 * a)
    r = (1.0 - t) / (1.0 + t)
    return (0.0 - r) if z < 0.0 else r


def example(s, branch, n):
    x = [0.0] * N_ENT
    for i in range(4):
        x[i] = 2.0 * uniform(s, branch, n, i) - 1.0
    if branch == 2:
        x[2] = 0.0
        x[3] = 0.0
    elif branch == 3:
        x[0] = x[1] = x[3] = 0.0
    elif branch == 4:
        x[0] = x[1] = x[2] = 0.0
    return x


def goal(x):
    return math.sin(PI * x[0]) * x[1] + 0.8 * tanh_(2.0 * x[2]) + 0.15 * x[3]


def initial_weights(s):
    p = [0.0] * N_WEIGHTS
    for k in range(N_MOD):
        nk = len(FIELDS[k])
        for u in range(N_UNI):
            base = START[k] + u * unit_size(k)
            for i in range(nk):
                p[base + i] = 2.0 * uniform(s, 5, base + i, 0) - 1.0
            p[base + nk + 1] = 0.2 * uniform(s, 5, base + nk + 1, 0) - 0.1
            if k == N_MOD - 1:
                p[base + nk] = 4.0 * uniform(s, 5, base + nk, 0) - 2.0
    return p


def gain(amount_of, u):
    """Lo que aporta la unidad u de un módulo con `cuantas` unidades (puede no ser entero)."""
    return min(1.0, max(0.0, amount_of - u))


def forward(p, x, pres, lam):
    h = [0.0] * (N_MOD * N_UNI)
    sum_h2 = 0.0
    n_pres = 0
    j = 0
    for k in range(N_MOD):
        c = FIELDS[k]
        nk = len(c)
        for u in range(N_UNI):
            if gain(pres[k], u) > 0.0:
                base = START[k] + u * unit_size(k)
                z = p[base + nk]
                for i in range(nk):
                    z = z + p[base + i] * x[c[i]]
                a = gain(pres[k], u) * tanh_(z)
                h[j] = a
                sum_h2 = sum_h2 + a * a
                n_pres += 1
            j += 1
    g = 1.0 + lam * (sum_h2 / float(N_MOD * N_UNI))
    s = 0.0
    j = 0
    for k in range(N_MOD):
        nk = len(FIELDS[k])
        for u in range(N_UNI):
            if gain(pres[k], u) > 0.0:
                base = START[k] + u * unit_size(k)
                s = s + p[base + nk + 1] * h[j]
            j += 1
    return p[N_WEIGHTS - 1] + s / g, h, g, float(n_pres), s


def gradient(p, x, y, pres, lam, grad):
    output, h, g, n_pres, s = forward(p, x, pres, lam)
    err = output - y
    for i in range(N_WEIGHTS):
        grad[i] = 0.0
    grad[N_WEIGHTS - 1] = err
    d_a = lam * (0.0 - err * s / (g * g))
    j = 0
    for k in range(N_MOD):
        c = FIELDS[k]
        nk = len(c)
        for u in range(N_UNI):
            if gain(pres[k], u) > 0.0:
                base = START[k] + u * unit_size(k)
                v = p[base + nk + 1]
                a = h[j]
                grad[base + nk + 1] = err * a / g
                d_h = err * v / g + d_a * 2.0 * a / float(N_MOD * N_UNI)
                d_z = d_h * (gain(pres[k], u) - a * a / gain(pres[k], u))
                for i in range(nk):
                    grad[base + i] = d_z * x[c[i]]
                grad[base + nk] = d_z
            j += 1
    return err


def fingerprint_f64(h, x):
    return ((h ^ struct.unpack('<Q', struct.pack('<d', x))[0]) * 1099511628211) & M64


def _noise_block():
    k = N_MOD - 1
    return START[k], START[k] + N_UNI * unit_size(k), unit_size(k)


def is_fixed(i):
    begin_at, up_to, t = _noise_block()
    return begin_at <= i < up_to and (i - begin_at) % t != t - 1


def is_noise_output(i):
    begin_at, up_to, t = _noise_block()
    return begin_at <= i < up_to and (i - begin_at) % t == t - 1


def turn(s, k, n):
    return (hash4(s, 10 + k, n, 0) >> 32) % LEVELS


def fine_turn(s, k, n, parts):
    if parts == 1:
        return turn(s, k, n)
    return turn(s, k, n) * parts + (hash4(s, 20 + k, n, 0) >> 32) % parts


PARTS = 1   # en cuántas partes se divide cada cuarto de salud (2: octavos)


def present(s, health, shape_, n):
    pres = [0] * N_MOD
    for k in range(N_MOD):
        v = health[k]
        if v >= LEVELS * PARTS:
            pres[k] = N_UNI
        elif v <= 0:
            pres[k] = 0
        elif shape_ == 1:
            pres[k] = v / PARTS
        elif fine_turn(s, k, n, PARTS) < v:
            pres[k] = N_UNI
    return pres


def game_weights(s, mute=False):
    p = initial_weights(s)
    if mute:
        for i in range(N_WEIGHTS):
            if is_noise_output(i):
                p[i] = 0.0
    return p


def train(s, lam, health, shape_, p, mute=False, fixed=False):
    grad = [0.0] * N_WEIGHTS
    for n in range(STEPS):
        pres = present(s, health, shape_, n)
        x = example(s, 0, n)
        gradient(p, x, goal(x), pres, lam, grad)
        cut = STEPS - STEPS // 4
        rate = RATE if n < cut else RATE * (float(STEPS - n) / float(STEPS - cut))
        for i in range(N_WEIGHTS):
            if not is_fixed(i) and not (fixed and is_noise_output(i)):
                p[i] = p[i] - rate * grad[i]
        if mute:
            for i in range(N_WEIGHTS):
                if is_noise_output(i):
                    p[i] = 0.0


def measure(s, lam, health, shape_, p):
    fingerprint = 14695981039346656037
    measures = []
    for m in range(N_MED):
        ys = [0.0] * N_TEST
        mean_ = error = err_sum = 0.0
        for n in range(N_TEST):
            pres = present(s, health, shape_, STEPS + m * N_TEST + n)
            x = example(s, m + 1, n)
            y = goal(x)
            output = forward(p, x, pres, lam)[0]
            fingerprint = fingerprint_f64(fingerprint, output)
            ys[n] = y
            mean_ = mean_ + y
            error = error + (output - y) * (output - y)
            err_sum = err_sum + (output - y)
        mean_ = mean_ / float(N_TEST)
        var = 0.0
        for n in range(N_TEST):
            var = var + (ys[n] - mean_) * (ys[n] - mean_)
        if m == 0:
            measures.append(1.0 - error / var)
        else:
            e_mean = err_sum / float(N_TEST)
            measures.append(1.0 - (error - float(N_TEST) * e_mean * e_mean) / var)
    for v in p:
        fingerprint = fingerprint_f64(fingerprint, v)
    return measures, fingerprint


INTACT = [LEVELS] * N_MOD


def intact_(s, lam):
    p = game_weights(s)
    train(s, lam, INTACT, 0, p)
    return measure(s, lam, INTACT, 0, p)


def experiment(s, lam, health, shape_, moment, p1):
    if moment == 1:
        return measure(s, lam, health, shape_, p1)
    p = game_weights(s)
    train(s, lam, health, shape_, p)
    return measure(s, lam, health, shape_, p)


def lesions_sample():
    """Las huellas de `modulos lesiones`, en el mismo orden."""
    for lam in (0.0, 0.5):
        p1 = game_weights(0)
        train(0, lam, INTACT, 0, p1)
        for moment in (0, 1):
            print(experiment(0, lam, INTACT, 0, moment, p1)[1])
            for k in range(N_MOD):
                health = list(INTACT)
                health[k] = 0
                print(experiment(0, lam, health, 0, moment, p1)[1])
                for shape_ in (0, 1):
                    health = list(INTACT)
                    health[k] = 2
                    print(experiment(0, lam, health, shape_, moment, p1)[1])


def mute_(n):
    """Las huellas de `modulos callar` (peso de ruido fijo: muerto, intermitente)."""
    for s in range(n):
        out = []
        for health5 in (0, 2):
            health = list(INTACT)
            health[5] = health5
            p = game_weights(s)
            train(s, 0.0, health, 0, p, fixed=True)
            out.append(measure(s, 0.0, health, 0, p)[1])
        print(s, out[0], out[1])


def continuous(path_, how_many):
    """Parte 13: rehace al azar experimentos de modulos_continua.csv y compara huella y medidas."""
    global EXP, PARTS
    EXP, PARTS = rounded_exp, 2
    with open(path_, newline="") as f:
        rows = [r for r in csv.DictReader(f)]
    rnd = random.Random(23122029)
    equal = 0
    for r in rnd.sample([r for r in rows if r["momento"] == "0"], how_many) + rnd.sample([r for r in rows if r["momento"] == "1"], 2):
        s, q = int(r["individuo"]), int(r["mascara"])
        health = [int(r["abajo"]) + int(r["ancho"]) * ((q >> k) & 1) for k in range(N_MOD)]
        p1 = game_weights(s)
        if r["momento"] == "1":
            train(s, 0.0, [LEVELS * PARTS] * N_MOD, 0, p1)
        med, h = experiment(s, 0.0, health, 1 if r["forma"] == "atenuada" else 0, int(r["momento"]), p1)
        dif = max(abs(med[k] - float(r[f"m{k}"])) for k in range(N_MED))
        equal += h == int(r["huella"])
        print(s, r["momento"], r["forma"], health, h, "huella igual:", h == int(r["huella"]), f"mayor diferencia en las medidas {dif:.1e}")
    print(f"huellas iguales: {equal} de {how_many + 2}")


# --- parte 8 de INVESTIGACION.md: episodios de T pasos, objetivo TD o MC -------------------
T_EP, RATE_TD = 5, 0.1


def train_ep(s, health, shape_, p, td, base_rate=RATE_TD, t_ep=T_EP, lam=0.0):
    """Lo mismo que entrenar() de modules.scar con episodio t_ep: el ejemplo queda igual los
    t_ep pasos; el objetivo es el premio (MC) o la predicción del paso siguiente con los
    módulos presentes en ese paso (TD, semi-gradiente); en el último paso, el premio."""
    grad = [0.0] * N_WEIGHTS
    for n in range(STEPS):
        pres = present(s, health, shape_, n)
        t = n % t_ep
        x = example(s, 0, n // t_ep)
        y = goal(x)
        if td and t < t_ep - 1:
            y = forward(p, x, present(s, health, shape_, n + 1), lam)[0]
        gradient(p, x, y, pres, lam, grad)
        cut = STEPS - STEPS // 4
        rate = base_rate if n < cut else base_rate * (float(STEPS - n) / float(STEPS - cut))
        for i in range(N_WEIGHTS):
            if not is_fixed(i):
                p[i] = p[i] - rate * grad[i]


def measure_ep(s, health, shape_, p, t_ep=T_EP, lam=0.0):
    fingerprint = 14695981039346656037
    measures = []
    for m in range(N_MED):
        ys = [0.0] * N_TEST
        mean_ = error = err_sum = 0.0
        for n in range(N_TEST):
            x = example(s, m + 1, n)
            y = goal(x)
            output = forward(p, x, present(s, health, shape_, STEPS + (m * N_TEST + n) * t_ep), lam)[0]
            if t_ep > 1:
                for t in range(1, t_ep):
                    output = output + forward(p, x, present(s, health, shape_, STEPS + (m * N_TEST + n) * t_ep + t), lam)[0]
                output = output / float(t_ep)
            fingerprint = fingerprint_f64(fingerprint, output)
            ys[n] = y
            mean_ = mean_ + y
            error = error + (output - y) * (output - y)
            err_sum = err_sum + (output - y)
        mean_ = mean_ / float(N_TEST)
        var = 0.0
        for n in range(N_TEST):
            var = var + (ys[n] - mean_) * (ys[n] - mean_)
        if m == 0:
            measures.append(1.0 - error / var)
        else:
            e_mean = err_sum / float(N_TEST)
            measures.append(1.0 - (error - float(N_TEST) * e_mean * e_mean) / var)
    for v in p:
        fingerprint = fingerprint_f64(fingerprint, v)
    return measures, fingerprint


def td_sample(individuals, lesions=False):
    """Las huellas de la red sana con MC y TD (modulos td_muestra) y, con lesiones=True, las de
    ruido muerto e intermitente a 2/4 antes de aprender (las celdas de P1)."""
    for s in individuals:
        for td in (False, True):
            cases = [("sana", INTACT, 0)]
            if lesions:
                for v5 in (0, 2):
                    out_ = list(INTACT)
                    out_[5] = v5
                    cases.append(("ruido " + ("muerto" if v5 == 0 else "intermitente 2/4"), out_, 0))
            for name_, out_, shape_ in cases:
                p = game_weights(s)
                train_ep(s, out_, shape_, p, td)
                measures, fingerprint = measure_ep(s, out_, shape_, p)
                print(f"individuo {s}, {'TD' if td else 'MC'}, {name_}: huella {fingerprint}  medidas " +
                      " ".join(f"{m:.6f}" for m in measures))


if __name__ == '__main__':
    if sys.argv[1:2] == ['callar']:
        mute_(int(sys.argv[2]) if len(sys.argv) > 2 else 2)
        sys.exit(0)
    if sys.argv[1:2] == ['continua']:
        continuous(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6)
        sys.exit(0)
    if sys.argv[1:2] == ['td']:
        td_sample([int(a) for a in sys.argv[2:]] or [0], lesions=True)
        sys.exit(0)
    if sys.argv[1:2] == ['lesiones']:
        lesions_sample()
        sys.exit(0)
    individuals = [int(a) for a in sys.argv[1:]] or [0]
    for s in individuals:
        for lam in (0.0, 0.5):
            measures, fingerprint = intact_(s, lam)
            print(f"individuo {s}, variante {1 if lam == 0.0 else 2}: huella {fingerprint}  medidas " +
                  " ".join(f"{m:.6f}" for m in measures))
