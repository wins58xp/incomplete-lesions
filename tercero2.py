"""Referencia independiente de tercero2.scar (INVESTIGACION.md, parte 9, control 1 y sección 12).

Reescribe en Python, cuenta por cuenta y en el mismo orden, el tercer sistema: la tarea con
4 señales, la red actor-crítico de 10 módulos de 6 unidades y las dos reglas (TD y MC). Las
huellas tienen que ser las mismas que da `tercero2 muestra` (bit a bit). Lo distinto de
tercero.py: el reloj por señal (47 entradas) y el actor al doble.

    python3 tercero2.py [E]        # individuo 0: sana con MC y TD, y algunas lesiones, con E
                                  # episodios (para comparar con `tercero2 muestra E`)
"""
import math
import struct
import sys

M64 = (1 << 64) - 1
N_MOD, N_UNI, N_ENT = 10, 6, 47
T_EP, PASO_SENAL, VENTANA, COSTO = 20, 2, 3, 0.05
PREMIO = [1.0, 0.6, 0.3, 0.0]
RETRASO = [8, 11, 14, 0]
N_PRUEBA = 400
NIVELES = 4
TAM_UNI = N_ENT + 3                       # pesos de entrada, sesgo, salida al crítico, salida al actor
N_PESOS = N_MOD * N_UNI * TAM_UNI + 2     # más el sesgo del crítico y el del actor
EPISODIOS, TASA, F_ACTOR = 8000, 0.02, 2.0


def mezclar(h):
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
    return mezclar(h)


def uniforme(a, b, c, d):
    return float(hash4(a, b, c, d) >> 11) / 9007199254740992.0


def tanh_(z):
    a = -z if z < 0.0 else z
    t = math.exp(-2.0 * a)
    r = (1.0 - t) / (1.0 + t)
    return (0.0 - r) if z < 0.0 else r


def sigmoide(z):
    if z >= 0.0:
        return 1.0 / (1.0 + math.exp(0.0 - z))
    e = math.exp(z)
    return e / (1.0 + e)


def huella_f64(h, x):
    return ((h ^ struct.unpack('<Q', struct.pack('<d', x))[0]) * 1099511628211) & M64


# --- la tarea ---------------------------------------------------------------------------
# Ramas del hash: 0 señal de entrenamiento, 1 dado de lamer en entrenamiento, 3 dado de lamer
# en la prueba, 5 pesos iniciales, 10 + k turnos del módulo k.

def senal_entrenamiento(s, e):
    return int(uniforme(s, 0, e, 0) * 4.0)


def senal_prueba(n):
    return n % 4


def entradas(senal, t):
    x = [0.0] * N_ENT
    if t >= PASO_SENAL:
        x[senal] = 1.0
        tau = float(t - PASO_SENAL)
        for i in range(10):
            d = tau - 2.0 * float(i)
            x[4 + 10 * senal + i] = math.exp(0.0 - d * d / 4.5)
    return x


def paso_premio(senal):
    return PASO_SENAL + RETRASO[senal]


# --- la red -----------------------------------------------------------------------------

def base_unidad(k, u):
    return (k * N_UNI + u) * TAM_UNI


def pesos_iniciales(s):
    p = [0.0] * N_PESOS
    for k in range(N_MOD):
        for u in range(N_UNI):
            b = base_unidad(k, u)
            for i in range(N_ENT):
                p[b + i] = 2.0 * uniforme(s, 5, b + i, 0) - 1.0
            p[b + N_ENT + 1] = 0.2 * uniforme(s, 5, b + N_ENT + 1, 0) - 0.1
            p[b + N_ENT + 2] = 0.2 * uniforme(s, 5, b + N_ENT + 2, 0) - 0.1
    return p


def adelante(p, x, pres):
    """Devuelve V, la probabilidad de lamer y la actividad de cada unidad (0 si no está)."""
    h = [0.0] * (N_MOD * N_UNI)
    v = p[N_PESOS - 2]
    a = p[N_PESOS - 1]
    for k in range(N_MOD):
        for u in range(N_UNI):
            if u < pres[k]:
                b = base_unidad(k, u)
                z = p[b + N_ENT]
                for i in range(N_ENT):
                    z = z + p[b + i] * x[i]
                hu = tanh_(z)
                h[k * N_UNI + u] = hu
                v = v + p[b + N_ENT + 1] * hu
                a = a + p[b + N_ENT + 2] * hu
    return v, sigmoide(a), h


def actualizar(p, x, pres, delta, lamio, tasa):
    """Un paso de actor-crítico con el error delta: el crítico sube delta grad V, el actor
    delta grad log pi (escalado por F_ACTOR), y las unidades presentes reciben las dos vías."""
    v, pi, h = adelante(p, x, pres)
    g_a = F_ACTOR * ((1.0 if lamio else 0.0) - pi)
    for k in range(N_MOD):
        for u in range(N_UNI):
            if u < pres[k]:
                b = base_unidad(k, u)
                hu = h[k * N_UNI + u]
                comun = delta * (p[b + N_ENT + 1] + g_a * p[b + N_ENT + 2]) * (1.0 - hu * hu)
                for i in range(N_ENT):
                    p[b + i] = p[b + i] + tasa * comun * x[i]
                p[b + N_ENT] = p[b + N_ENT] + tasa * comun
                p[b + N_ENT + 1] = p[b + N_ENT + 1] + tasa * delta * hu
                p[b + N_ENT + 2] = p[b + N_ENT + 2] + tasa * delta * g_a * hu
    p[N_PESOS - 2] = p[N_PESOS - 2] + tasa * delta
    p[N_PESOS - 1] = p[N_PESOS - 1] + tasa * delta * g_a


# --- las lesiones -----------------------------------------------------------------------

def turno(s, k, n):
    return (hash4(s, 10 + k, n, 0) >> 32) % NIVELES


def presentes(s, salud, forma, n):
    pres = [0] * N_MOD
    for k in range(N_MOD):
        v = salud[k]
        if v >= NIVELES:
            pres[k] = N_UNI
        elif v <= 0:
            pres[k] = 0
        elif forma == 1:
            pres[k] = (v * N_UNI) // NIVELES
        elif turno(s, k, n) < v:
            pres[k] = N_UNI
    return pres


# --- un episodio ------------------------------------------------------------------------

def jugar(s, p, salud, forma, senal, rama_dado, e, paso0):
    """Juega un episodio con los pesos fijos. Devuelve las entradas, los presentes, las
    lamidas, los premios y los V de cada paso."""
    xs, ps, lam, rs, vs = [], [], [], [], []
    for t in range(T_EP):
        x = entradas(senal, t)
        for q in range(3):
            if t - 1 - q >= 0 and lam[t - 1 - q]:
                x[44 + q] = 1.0
        pres = presentes(s, salud, forma, paso0 + t)
        v, pi, _ = adelante(p, x, pres)
        lamio = uniforme(s, rama_dado, e, t) < pi
        r = 0.0
        if senal < 3 and t == paso_premio(senal):
            for q in range(t - VENTANA, t):
                if lam[q]:
                    r = PREMIO[senal]
        if lamio:
            r = r - COSTO
        xs.append(x)
        ps.append(pres)
        lam.append(lamio)
        rs.append(r)
        vs.append(v)
    return xs, ps, lam, rs, vs


def tasa_en(n, total):
    corte = total - total // 4
    if n < corte:
        return TASA
    return TASA * (float(total - n) / float(total - corte))


def entrenar(s, salud, forma, p, td):
    for e in range(EPISODIOS):
        senal = senal_entrenamiento(s, e)
        xs, ps, lam, rs, _ = jugar(s, p, salud, forma, senal, 1, e, e * T_EP)
        tasa = tasa_en(e, EPISODIOS)
        g = 0.0
        gs = [0.0] * T_EP
        for t in range(T_EP - 1, -1, -1):
            g = g + rs[t]
            gs[t] = g
        for t in range(T_EP):
            v = adelante(p, xs[t], ps[t])[0]
            if td:
                sig = 0.0
                if t < T_EP - 1:
                    sig = adelante(p, xs[t + 1], ps[t + 1])[0]
                delta = rs[t] + sig - v
            else:
                delta = gs[t] - v
            actualizar(p, xs[t], ps[t], delta, lam[t], tasa)


def medir(s, salud, forma, p):
    huella = 14695981039346656037
    ganancia = error = fuera = premios = 0.0
    for n in range(N_PRUEBA):
        senal = senal_prueba(n)
        xs, ps, lam, rs, vs = jugar(s, p, salud, forma, senal, 3, n, EPISODIOS * T_EP + n * T_EP)
        g = 0.0
        for t in range(T_EP - 1, -1, -1):
            g = g + rs[t]
            error = error + (vs[t] - g) * (vs[t] - g)
        ganancia = ganancia + g
        for t in range(T_EP):
            if lam[t]:
                en_ventana = senal < 3 and paso_premio(senal) - VENTANA <= t < paso_premio(senal)
                if not en_ventana:
                    fuera = fuera + 1.0
            if senal < 3 and t == paso_premio(senal) and rs[t] + (COSTO if lam[t] else 0.0) > 0.0:
                premios = premios + 1.0
        huella = huella_f64(huella, g)
    medidas = [ganancia / N_PRUEBA, error / (N_PRUEBA * T_EP), fuera / N_PRUEBA, premios / N_PRUEBA]
    for m in medidas:
        huella = huella_f64(huella, m)
    for w in p:
        huella = huella_f64(huella, w)
    return medidas, huella


SANA = [NIVELES] * N_MOD


def experimento(s, salud, forma, td):
    p = pesos_iniciales(s)
    entrenar(s, salud, forma, p, td)
    return medir(s, salud, forma, p)


def muestra(s=0):
    casos = [("sana", SANA, 0)]
    for k, v, f, nombre in ((0, 0, 0, "módulo 0 muerto"), (0, 2, 0, "módulo 0 intermitente 2/4"),
                            (0, 2, 1, "módulo 0 atenuado 2/4")):
        sal = list(SANA)
        sal[k] = v
        casos.append((nombre, sal, f))
    for td in (False, True):
        for nombre, sal, f in casos:
            medidas, huella = experimento(s, sal, f, td)
            print(f"individuo {s}, {'TD' if td else 'MC'}, {nombre}: huella {huella}  medidas " +
                  " ".join(f"{m:.6f}" for m in medidas))
            sys.stdout.flush()


if __name__ == '__main__':
    if len(sys.argv) > 1:
        EPISODIOS = int(sys.argv[1])
    muestra(0)
