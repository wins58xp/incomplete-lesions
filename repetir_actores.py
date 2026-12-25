"""Repite una muestra de las partes 28 y 28 B (sección 3.6 del artículo; A5.6 y A5.7 del anexo) y la compara con los archivos guardados.

    python3 repetir_actores.py        # 5 individuos de cada corrida, de dos a cuatro minutos
    python3 repetir_actores.py 100    # los 100: cerca de una hora

Busca SCAR Nous en ~/Documentos/SCAR Nous; si está en otra carpeta: SCAR_NOUS=/ruta python3 repetir_actores.py

Compila circuito.scar dos veces, con 200 y con 800 ensayos de aprendizaje, en una carpeta temporal; no cambia nada del
repositorio. Cada línea que sale tiene que estar, idéntica, en corrida_actores/ (con la huella de 64 bits en los
actores).
"""
import os
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIGINAL = "fn ensayos_aprender() -> i32 { return 200 }"


def main():
    if len(sys.argv) > 2 or not all(a.isdigit() and 1 <= int(a) <= 100 for a in sys.argv[1:]):
        sys.exit(__doc__)
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    carpeta = os.environ.get("SCAR_NOUS") or os.path.expanduser("~/Documentos/SCAR Nous")
    cli = os.path.join(os.path.abspath(carpeta), "cli.py")
    if not os.path.isfile(cli):
        sys.exit(f"No se encuentra SCAR Nous en {carpeta}\nIndica su carpeta así: SCAR_NOUS=/ruta/a/scar python3 repetir_actores.py")
    fuente = open(os.path.join(AQUI, "circuito.scar"), encoding="utf-8").read()
    if fuente.count(ORIGINAL) != 1:
        sys.exit("circuito.scar cambió: no se encuentra ensayos_aprender()")
    leer = lambda f: open(os.path.join(AQUI, "corrida_actores", f), encoding="utf-8").read().split("\n")
    malas = 0
    with tempfile.TemporaryDirectory() as d:
        for t in (200, 800):
            scar, bin_ = os.path.join(d, f"circuito_{t}.scar"), os.path.join(d, f"circuito_{t}")
            with open(scar, "w", encoding="utf-8") as f:
                f.write(fuente.replace(ORIGINAL, ORIGINAL.replace("200", str(t))))
            subprocess.run([sys.executable, cli, "build", scar, "-o", bin_], check=True, stdout=subprocess.DEVNULL)
            for modo, desde, archivo in (("actores", 100, f"actores_{t}.csv"), ("solos", 200, "solos.csv")):
                sale = subprocess.run([bin_, modo, str(desde), str(desde + n)], check=True, capture_output=True, text=True).stdout
                guardadas = set(leer(archivo))
                filas = [x for x in sale.split("\n") if x[:1].isdigit()]
                mal = [x for x in filas if x not in guardadas]
                malas += len(mal) + (not filas)
                print(f"{modo}, {t} ensayos, {n} individuos: {len(filas) - len(mal)} de {len(filas)} líneas idénticas", flush=True)
    print("TODO IGUAL" if not malas else "HAY DIFERENCIAS")
    sys.exit(bool(malas))


main()
