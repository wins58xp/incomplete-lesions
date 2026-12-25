"""Referencia independiente de modulos.scar (INVESTIGACION.md, parte 6, control 9).

Reescribe en Python, cuenta por cuenta y en el mismo orden, la red de módulos: los
ejemplos, los pesos iniciales, el entrenamiento y las medidas. Imprime la huella de cada
muestra pedida; tiene que ser la misma que da `modulos muestra` (bit a bit).

    python3 modulos.py                # individuo 0, variantes 1 y 2 (lambda 0 y 0,5)
    python3 modulos.py 0 1 2 3        # varios individuos
    python3 modulos.py lesiones       # las huellas de `modulos lesiones` (individuo 0)
    python3 modulos.py continua CSV [N]   # parte 13: N experimentos al azar de modulos_continua.csv
    python3 modulos.py td [0 1 ...]   # parte 8: sana, ruido muerto e intermitente, con MC y TD
"""
import csv
import decimal
import math
import random
import struct
import sys

M64 = (1 << 64) - 1
N_MOD, N_UNI, N_ENT, N_MED, N_PRUEBA = 6, 4, 4, 4, 500
PASOS, TASA = 20000, 0.05
PI = 3.141592653589793
CAMPOS = [[0, 1], [0, 1], [2], [3], [0, 1, 3], []]
NIVELES = 4


def tam_unidad(k):
    return len(CAMPOS[k]) + 2


INICIO = [sum(N_UNI * tam_unidad(j) for j in range(k)) for k in range(N_MOD + 1)]
N_PESOS = INICIO[N_MOD] + 1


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
        h = ((h ^ v) * 1099511628211) & M64
    return mezclar(h)


def uniforme(a, b, c, d):
    return float(hash4(a, b, c, d) >> 11) / 9007199254740992.0


EXP = math.exp


def exp_redondeada(x):
    """La exponencial con redondeo correcto, la de SCAR desde el commit aefb08e (INVESTIGACION.md, parte 9)."""
    return float(CONTEXTO.exp(decimal.Decimal(x)))


CONTEXTO = decimal.Context(prec=40)


def tanh_(z):
    a = -z if z < 0.0 else z
    t = EXP(-2.0 * a)
    r = (1.0 - t) / (1.0 + t)
    return (0.0 - r) if z < 0.0 else r


def ejemplo(s, rama, n):
    x = [0.0] * N_ENT
    for i in range(4):
        x[i] = 2.0 * uniforme(s, rama, n, i) - 1.0
    if rama == 2:
        x[2] = 0.0
        x[3] = 0.0
    elif rama == 3:
        x[0] = x[1] = x[3] = 0.0
    elif rama == 4:
        x[0] = x[1] = x[2] = 0.0
    return x


def objetivo(x):
    return math.sin(PI * x[0]) * x[1] + 0.8 * tanh_(2.0 * x[2]) + 0.15 * x[3]


def pesos_iniciales(s):
    p = [0.0] * N_PESOS
    for k in range(N_MOD):
        nk = len(CAMPOS[k])
        for u in range(N_UNI):
            base = INICIO[k] + u * tam_unidad(k)
            for i in range(nk):
                p[base + i] = 2.0 * uniforme(s, 5, base + i, 0) - 1.0
            p[base + nk + 1] = 0.2 * uniforme(s, 5, base + nk + 1, 0) - 0.1
            if k == N_MOD - 1:
                p[base + nk] = 4.0 * uniforme(s, 5, base + nk, 0) - 2.0
    return p


def ganancia(cuantas, u):
    """Lo que aporta la unidad u de un módulo con `cuantas` unidades (puede no ser entero)."""
    return min(1.0, max(0.0, cuantas - u))


def adelante(p, x, pres, lam):
    h = [0.0] * (N_MOD * N_UNI)
    suma_h2 = 0.0
    n_pres = 0
    j = 0
    for k in range(N_MOD):
        c = CAMPOS[k]
        nk = len(c)
        for u in range(N_UNI):
            if ganancia(pres[k], u) > 0.0:
                base = INICIO[k] + u * tam_unidad(k)
                z = p[base + nk]
                for i in range(nk):
                    z = z + p[base + i] * x[c[i]]
                a = ganancia(pres[k], u) * tanh_(z)
                h[j] = a
                suma_h2 = suma_h2 + a * a
                n_pres += 1
            j += 1
    g = 1.0 + lam * (suma_h2 / float(N_MOD * N_UNI))
    s = 0.0
    j = 0
    for k in range(N_MOD):
        nk = len(CAMPOS[k])
        for u in range(N_UNI):
            if ganancia(pres[k], u) > 0.0:
                base = INICIO[k] + u * tam_unidad(k)
                s = s + p[base + nk + 1] * h[j]
            j += 1
    return p[N_PESOS - 1] + s / g, h, g, float(n_pres), s


def gradiente(p, x, y, pres, lam, grad):
    salida, h, g, n_pres, s = adelante(p, x, pres, lam)
    err = salida - y
    for i in range(N_PESOS):
        grad[i] = 0.0
    grad[N_PESOS - 1] = err
    d_a = lam * (0.0 - err * s / (g * g))
    j = 0
    for k in range(N_MOD):
        c = CAMPOS[k]
        nk = len(c)
        for u in range(N_UNI):
            if ganancia(pres[k], u) > 0.0:
                base = INICIO[k] + u * tam_unidad(k)
                v = p[base + nk + 1]
                a = h[j]
                grad[base + nk + 1] = err * a / g
                d_h = err * v / g + d_a * 2.0 * a / float(N_MOD * N_UNI)
                d_z = d_h * (ganancia(pres[k], u) - a * a / ganancia(pres[k], u))
                for i in range(nk):
                    grad[base + i] = d_z * x[c[i]]
                grad[base + nk] = d_z
            j += 1
    return err


def huella_f64(h, x):
    return ((h ^ struct.unpack('<Q', struct.pack('<d', x))[0]) * 1099511628211) & M64


def _bloque_ruido():
    k = N_MOD - 1
    return INICIO[k], INICIO[k] + N_UNI * tam_unidad(k), tam_unidad(k)


def es_fijo(i):
    desde, hasta, t = _bloque_ruido()
    return desde <= i < hasta and (i - desde) % t != t - 1


def es_salida_de_ruido(i):
    desde, hasta, t = _bloque_ruido()
    return desde <= i < hasta and (i - desde) % t == t - 1


def turno(s, k, n):
    return (hash4(s, 10 + k, n, 0) >> 32) % NIVELES


def turno_fino(s, k, n, partes):
    if partes == 1:
        return turno(s, k, n)
    return turno(s, k, n) * partes + (hash4(s, 20 + k, n, 0) >> 32) % partes


PARTES = 1   # en cuántas partes se divide cada cuarto de salud (2: octavos)


def presentes(s, salud, forma, n):
    pres = [0] * N_MOD
    for k in range(N_MOD):
        v = salud[k]
        if v >= NIVELES * PARTES:
            pres[k] = N_UNI
        elif v <= 0:
            pres[k] = 0
        elif forma == 1:
            pres[k] = v / PARTES
        elif turno_fino(s, k, n, PARTES) < v:
            pres[k] = N_UNI
    return pres


def pesos_de_partida(s, mudo=False):
    p = pesos_iniciales(s)
    if mudo:
        for i in range(N_PESOS):
            if es_salida_de_ruido(i):
                p[i] = 0.0
    return p


def entrenar(s, lam, salud, forma, p, mudo=False, fijo=False):
    grad = [0.0] * N_PESOS
    for n in range(PASOS):
        pres = presentes(s, salud, forma, n)
        x = ejemplo(s, 0, n)
        gradiente(p, x, objetivo(x), pres, lam, grad)
        corte = PASOS - PASOS // 4
        tasa = TASA if n < corte else TASA * (float(PASOS - n) / float(PASOS - corte))
        for i in range(N_PESOS):
            if not es_fijo(i) and not (fijo and es_salida_de_ruido(i)):
                p[i] = p[i] - tasa * grad[i]
        if mudo:
            for i in range(N_PESOS):
                if es_salida_de_ruido(i):
                    p[i] = 0.0


def medir(s, lam, salud, forma, p):
    huella = 14695981039346656037
    medidas = []
    for m in range(N_MED):
        ys = [0.0] * N_PRUEBA
        media = error = suma_err = 0.0
        for n in range(N_PRUEBA):
            pres = presentes(s, salud, forma, PASOS + m * N_PRUEBA + n)
            x = ejemplo(s, m + 1, n)
            y = objetivo(x)
            salida = adelante(p, x, pres, lam)[0]
            huella = huella_f64(huella, salida)
            ys[n] = y
            media = media + y
            error = error + (salida - y) * (salida - y)
            suma_err = suma_err + (salida - y)
        media = media / float(N_PRUEBA)
        var = 0.0
        for n in range(N_PRUEBA):
            var = var + (ys[n] - media) * (ys[n] - media)
        if m == 0:
            medidas.append(1.0 - error / var)
        else:
            e_media = suma_err / float(N_PRUEBA)
            medidas.append(1.0 - (error - float(N_PRUEBA) * e_media * e_media) / var)
    for v in p:
        huella = huella_f64(huella, v)
    return medidas, huella


SANA = [NIVELES] * N_MOD


def sano(s, lam):
    p = pesos_de_partida(s)
    entrenar(s, lam, SANA, 0, p)
    return medir(s, lam, SANA, 0, p)


def experimento(s, lam, salud, forma, momento, p1):
    if momento == 1:
        return medir(s, lam, salud, forma, p1)
    p = pesos_de_partida(s)
    entrenar(s, lam, salud, forma, p)
    return medir(s, lam, salud, forma, p)


def muestra_lesiones():
    """Las huellas de `modulos lesiones`, en el mismo orden."""
    for lam in (0.0, 0.5):
        p1 = pesos_de_partida(0)
        entrenar(0, lam, SANA, 0, p1)
        for momento in (0, 1):
            print(experimento(0, lam, SANA, 0, momento, p1)[1])
            for k in range(N_MOD):
                salud = list(SANA)
                salud[k] = 0
                print(experimento(0, lam, salud, 0, momento, p1)[1])
                for forma in (0, 1):
                    salud = list(SANA)
                    salud[k] = 2
                    print(experimento(0, lam, salud, forma, momento, p1)[1])


def callar(n):
    """Las huellas de `modulos callar` (peso de ruido fijo: muerto, intermitente)."""
    for s in range(n):
        out = []
        for salud5 in (0, 2):
            salud = list(SANA)
            salud[5] = salud5
            p = pesos_de_partida(s)
            entrenar(s, 0.0, salud, 0, p, fijo=True)
            out.append(medir(s, 0.0, salud, 0, p)[1])
        print(s, out[0], out[1])


def continua(ruta, cuantos):
    """Parte 13: rehace al azar experimentos de modulos_continua.csv y compara huella y medidas."""
    global EXP, PARTES
    EXP, PARTES = exp_redondeada, 2
    with open(ruta, newline="") as f:
        filas = [r for r in csv.DictReader(f)]
    rnd = random.Random(23122029)
    iguales = 0
    for r in rnd.sample([r for r in filas if r["momento"] == "0"], cuantos) + rnd.sample([r for r in filas if r["momento"] == "1"], 2):
        s, q = int(r["individuo"]), int(r["mascara"])
        salud = [int(r["abajo"]) + int(r["ancho"]) * ((q >> k) & 1) for k in range(N_MOD)]
        p1 = pesos_de_partida(s)
        if r["momento"] == "1":
            entrenar(s, 0.0, [NIVELES * PARTES] * N_MOD, 0, p1)
        med, h = experimento(s, 0.0, salud, 1 if r["forma"] == "atenuada" else 0, int(r["momento"]), p1)
        dif = max(abs(med[k] - float(r[f"m{k}"])) for k in range(N_MED))
        iguales += h == int(r["huella"])
        print(s, r["momento"], r["forma"], salud, h, "huella igual:", h == int(r["huella"]), f"mayor diferencia en las medidas {dif:.1e}")
    print(f"huellas iguales: {iguales} de {cuantos + 2}")


# --- parte 8 de INVESTIGACION.md: episodios de T pasos, objetivo TD o MC -------------------
T_EP, TASA_TD = 5, 0.1


def entrenar_ep(s, salud, forma, p, td, tasa_base=TASA_TD, t_ep=T_EP, lam=0.0):
    """Lo mismo que entrenar() de modulos.scar con episodio t_ep: el ejemplo queda igual los
    t_ep pasos; el objetivo es el premio (MC) o la predicción del paso siguiente con los
    módulos presentes en ese paso (TD, semi-gradiente); en el último paso, el premio."""
    grad = [0.0] * N_PESOS
    for n in range(PASOS):
        pres = presentes(s, salud, forma, n)
        t = n % t_ep
        x = ejemplo(s, 0, n // t_ep)
        y = objetivo(x)
        if td and t < t_ep - 1:
            y = adelante(p, x, presentes(s, salud, forma, n + 1), lam)[0]
        gradiente(p, x, y, pres, lam, grad)
        corte = PASOS - PASOS // 4
        tasa = tasa_base if n < corte else tasa_base * (float(PASOS - n) / float(PASOS - corte))
        for i in range(N_PESOS):
            if not es_fijo(i):
                p[i] = p[i] - tasa * grad[i]


def medir_ep(s, salud, forma, p, t_ep=T_EP, lam=0.0):
    huella = 14695981039346656037
    medidas = []
    for m in range(N_MED):
        ys = [0.0] * N_PRUEBA
        media = error = suma_err = 0.0
        for n in range(N_PRUEBA):
            x = ejemplo(s, m + 1, n)
            y = objetivo(x)
            salida = adelante(p, x, presentes(s, salud, forma, PASOS + (m * N_PRUEBA + n) * t_ep), lam)[0]
            if t_ep > 1:
                for t in range(1, t_ep):
                    salida = salida + adelante(p, x, presentes(s, salud, forma, PASOS + (m * N_PRUEBA + n) * t_ep + t), lam)[0]
                salida = salida / float(t_ep)
            huella = huella_f64(huella, salida)
            ys[n] = y
            media = media + y
            error = error + (salida - y) * (salida - y)
            suma_err = suma_err + (salida - y)
        media = media / float(N_PRUEBA)
        var = 0.0
        for n in range(N_PRUEBA):
            var = var + (ys[n] - media) * (ys[n] - media)
        if m == 0:
            medidas.append(1.0 - error / var)
        else:
            e_media = suma_err / float(N_PRUEBA)
            medidas.append(1.0 - (error - float(N_PRUEBA) * e_media * e_media) / var)
    for v in p:
        huella = huella_f64(huella, v)
    return medidas, huella


def td_muestra(individuos, lesiones=False):
    """Las huellas de la red sana con MC y TD (modulos td_muestra) y, con lesiones=True, las de
    ruido muerto e intermitente a 2/4 antes de aprender (las celdas de P1)."""
    for s in individuos:
        for td in (False, True):
            casos = [("sana", SANA, 0)]
            if lesiones:
                for v5 in (0, 2):
                    sal = list(SANA)
                    sal[5] = v5
                    casos.append(("ruido " + ("muerto" if v5 == 0 else "intermitente 2/4"), sal, 0))
            for nombre, sal, forma in casos:
                p = pesos_de_partida(s)
                entrenar_ep(s, sal, forma, p, td)
                medidas, huella = medir_ep(s, sal, forma, p)
                print(f"individuo {s}, {'TD' if td else 'MC'}, {nombre}: huella {huella}  medidas " +
                      " ".join(f"{m:.6f}" for m in medidas))


if __name__ == '__main__':
    if sys.argv[1:2] == ['callar']:
        callar(int(sys.argv[2]) if len(sys.argv) > 2 else 2)
        sys.exit(0)
    if sys.argv[1:2] == ['continua']:
        continua(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6)
        sys.exit(0)
    if sys.argv[1:2] == ['td']:
        td_muestra([int(a) for a in sys.argv[2:]] or [0], lesiones=True)
        sys.exit(0)
    if sys.argv[1:2] == ['lesiones']:
        muestra_lesiones()
        sys.exit(0)
    individuos = [int(a) for a in sys.argv[1:]] or [0]
    for s in individuos:
        for lam in (0.0, 0.5):
            medidas, huella = sano(s, lam)
            print(f"individuo {s}, variante {1 if lam == 0.0 else 2}: huella {huella}  medidas " +
                  " ".join(f"{m:.6f}" for m in medidas))
