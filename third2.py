"""Referencia independiente de third2.scar (INVESTIGACION.md, parte 9, control 1 y sección 12).

Reescribe en Python, cuenta por cuenta y en el mismo orden, el tercer sistema: la tarea con
4 señales, la red actor-crítico de 10 módulos de 6 unidades y las dos reglas (TD y MC). Las
huellas tienen que ser las mismas que da `tercero2 muestra` (bit a bit). Lo distinto de
third.py: el reloj por señal (47 entradas) y el actor al doble.

    python3 third2.py [E]        # individuo 0: sana con MC y TD, y algunas lesiones, con E
                                  # episodios (para comparar con `tercero2 muestra E`)
"""
import math
import struct
import sys

M64 = (1 << 64) - 1
N_MOD, N_UNI, N_ENT = 10, 6, 47
T_EP, SIGNAL_STEP, WINDOW, COST = 20, 2, 3, 0.05
REWARD = [1.0, 0.6, 0.3, 0.0]
DELAY = [8, 11, 14, 0]
N_TEST = 400
LEVELS = 4
UNI_SIZE = N_ENT + 3                       # pesos de entrada, sesgo, salida al crítico, salida al actor
N_WEIGHTS = N_MOD * N_UNI * UNI_SIZE + 2     # más el sesgo del crítico y el del actor
EPISODES, RATE, F_ACTOR = 8000, 0.02, 2.0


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
        h = ((h ^ (v & M64)) * 1099511628211) & M64
    return mix(h)


def uniform(a, b, c, d):
    return float(hash4(a, b, c, d) >> 11) / 9007199254740992.0


def tanh_(z):
    a = -z if z < 0.0 else z
    t = math.exp(-2.0 * a)
    r = (1.0 - t) / (1.0 + t)
    return (0.0 - r) if z < 0.0 else r


def sigmoid(z):
    if z >= 0.0:
        return 1.0 / (1.0 + math.exp(0.0 - z))
    e = math.exp(z)
    return e / (1.0 + e)


def fingerprint_f64(h, x):
    return ((h ^ struct.unpack('<Q', struct.pack('<d', x))[0]) * 1099511628211) & M64


# --- la tarea ---------------------------------------------------------------------------
# Ramas del hash: 0 señal de entrenamiento, 1 dado de lamer en entrenamiento, 3 dado de lamer
# en la prueba, 5 pesos iniciales, 10 + k turnos del módulo k.

def training_signal(s, e):
    return int(uniform(s, 0, e, 0) * 4.0)


def test_signal(n):
    return n % 4


def inputs(signal, t):
    x = [0.0] * N_ENT
    if t >= SIGNAL_STEP:
        x[signal] = 1.0
        tau = float(t - SIGNAL_STEP)
        for i in range(10):
            d = tau - 2.0 * float(i)
            x[4 + 10 * signal + i] = math.exp(0.0 - d * d / 4.5)
    return x


def reward_step(signal):
    return SIGNAL_STEP + DELAY[signal]


# --- la red -----------------------------------------------------------------------------

def base_unit(k, u):
    return (k * N_UNI + u) * UNI_SIZE


def initial_weights(s):
    p = [0.0] * N_WEIGHTS
    for k in range(N_MOD):
        for u in range(N_UNI):
            b = base_unit(k, u)
            for i in range(N_ENT):
                p[b + i] = 2.0 * uniform(s, 5, b + i, 0) - 1.0
            p[b + N_ENT + 1] = 0.2 * uniform(s, 5, b + N_ENT + 1, 0) - 0.1
            p[b + N_ENT + 2] = 0.2 * uniform(s, 5, b + N_ENT + 2, 0) - 0.1
    return p


def forward(p, x, pres):
    """Devuelve V, la probabilidad de lamer y la actividad de cada unidad (0 si no está)."""
    h = [0.0] * (N_MOD * N_UNI)
    v = p[N_WEIGHTS - 2]
    a = p[N_WEIGHTS - 1]
    for k in range(N_MOD):
        for u in range(N_UNI):
            if u < pres[k]:
                b = base_unit(k, u)
                z = p[b + N_ENT]
                for i in range(N_ENT):
                    z = z + p[b + i] * x[i]
                hu = tanh_(z)
                h[k * N_UNI + u] = hu
                v = v + p[b + N_ENT + 1] * hu
                a = a + p[b + N_ENT + 2] * hu
    return v, sigmoid(a), h


def update(p, x, pres, delta, licked, rate):
    """Un paso de actor-crítico con el error delta: el crítico sube delta grad V, el actor
    delta grad log pi (escalado por F_ACTOR), y las unidades presentes reciben las dos vías."""
    v, pi, h = forward(p, x, pres)
    g_a = F_ACTOR * ((1.0 if licked else 0.0) - pi)
    for k in range(N_MOD):
        for u in range(N_UNI):
            if u < pres[k]:
                b = base_unit(k, u)
                hu = h[k * N_UNI + u]
                common = delta * (p[b + N_ENT + 1] + g_a * p[b + N_ENT + 2]) * (1.0 - hu * hu)
                for i in range(N_ENT):
                    p[b + i] = p[b + i] + rate * common * x[i]
                p[b + N_ENT] = p[b + N_ENT] + rate * common
                p[b + N_ENT + 1] = p[b + N_ENT + 1] + rate * delta * hu
                p[b + N_ENT + 2] = p[b + N_ENT + 2] + rate * delta * g_a * hu
    p[N_WEIGHTS - 2] = p[N_WEIGHTS - 2] + rate * delta
    p[N_WEIGHTS - 1] = p[N_WEIGHTS - 1] + rate * delta * g_a


# --- las lesiones -----------------------------------------------------------------------

def turn(s, k, n):
    return (hash4(s, 10 + k, n, 0) >> 32) % LEVELS


def present(s, health, shape_, n):
    pres = [0] * N_MOD
    for k in range(N_MOD):
        v = health[k]
        if v >= LEVELS:
            pres[k] = N_UNI
        elif v <= 0:
            pres[k] = 0
        elif shape_ == 1:
            pres[k] = (v * N_UNI) // LEVELS
        elif turn(s, k, n) < v:
            pres[k] = N_UNI
    return pres


# --- un episodio ------------------------------------------------------------------------

def play(s, p, health, shape_, signal, given_branch, e, step0):
    """Juega un episodio con los pesos fijos. Devuelve las entradas, los presentes, las
    lamidas, los premios y los V de cada paso."""
    xs, ps, lam, rs, vs = [], [], [], [], []
    for t in range(T_EP):
        x = inputs(signal, t)
        for q in range(3):
            if t - 1 - q >= 0 and lam[t - 1 - q]:
                x[44 + q] = 1.0
        pres = present(s, health, shape_, step0 + t)
        v, pi, _ = forward(p, x, pres)
        licked = uniform(s, given_branch, e, t) < pi
        r = 0.0
        if signal < 3 and t == reward_step(signal):
            for q in range(t - WINDOW, t):
                if lam[q]:
                    r = REWARD[signal]
        if licked:
            r = r - COST
        xs.append(x)
        ps.append(pres)
        lam.append(licked)
        rs.append(r)
        vs.append(v)
    return xs, ps, lam, rs, vs


def rate_at(n, total):
    cut = total - total // 4
    if n < cut:
        return RATE
    return RATE * (float(total - n) / float(total - cut))


def train(s, health, shape_, p, td):
    for e in range(EPISODES):
        signal = training_signal(s, e)
        xs, ps, lam, rs, _ = play(s, p, health, shape_, signal, 1, e, e * T_EP)
        rate = rate_at(e, EPISODES)
        g = 0.0
        gs = [0.0] * T_EP
        for t in range(T_EP - 1, -1, -1):
            g = g + rs[t]
            gs[t] = g
        for t in range(T_EP):
            v = forward(p, xs[t], ps[t])[0]
            if td:
                sig = 0.0
                if t < T_EP - 1:
                    sig = forward(p, xs[t + 1], ps[t + 1])[0]
                delta = rs[t] + sig - v
            else:
                delta = gs[t] - v
            update(p, xs[t], ps[t], delta, lam[t], rate)


def measure(s, health, shape_, p):
    fingerprint = 14695981039346656037
    gain = error = outside = rewards = 0.0
    for n in range(N_TEST):
        signal = test_signal(n)
        xs, ps, lam, rs, vs = play(s, p, health, shape_, signal, 3, n, EPISODES * T_EP + n * T_EP)
        g = 0.0
        for t in range(T_EP - 1, -1, -1):
            g = g + rs[t]
            error = error + (vs[t] - g) * (vs[t] - g)
        gain = gain + g
        for t in range(T_EP):
            if lam[t]:
                in_window = signal < 3 and reward_step(signal) - WINDOW <= t < reward_step(signal)
                if not in_window:
                    outside = outside + 1.0
            if signal < 3 and t == reward_step(signal) and rs[t] + (COST if lam[t] else 0.0) > 0.0:
                rewards = rewards + 1.0
        fingerprint = fingerprint_f64(fingerprint, g)
    measures = [gain / N_TEST, error / (N_TEST * T_EP), outside / N_TEST, rewards / N_TEST]
    for m in measures:
        fingerprint = fingerprint_f64(fingerprint, m)
    for w in p:
        fingerprint = fingerprint_f64(fingerprint, w)
    return measures, fingerprint


INTACT = [LEVELS] * N_MOD


def experiment(s, health, shape_, td):
    p = initial_weights(s)
    train(s, health, shape_, p, td)
    return measure(s, health, shape_, p)


def sample(s=0):
    cases = [("sana", INTACT, 0)]
    for k, v, f, name_ in ((0, 0, 0, "módulo 0 muerto"), (0, 2, 0, "módulo 0 intermitente 2/4"),
                            (0, 2, 1, "módulo 0 atenuado 2/4")):
        out_ = list(INTACT)
        out_[k] = v
        cases.append((name_, out_, f))
    for td in (False, True):
        for name_, out_, f in cases:
            measures, fingerprint = experiment(s, out_, f, td)
            print(f"individuo {s}, {'TD' if td else 'MC'}, {name_}: huella {fingerprint}  medidas " +
                  " ".join(f"{m:.6f}" for m in measures))
            sys.stdout.flush()


if __name__ == '__main__':
    if len(sys.argv) > 1:
        EPISODES = int(sys.argv[1])
    sample(0)
