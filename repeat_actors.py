"""Repite una muestra de las partes 28 y 28 B (sección 3.6 del artículo; A5.6 y A5.7 del anexo) y la compara con los archivos guardados.

    python3 repeat_actors.py        # 5 individuos de cada corrida, de dos a cuatro minutos
    python3 repeat_actors.py 100    # los 100: cerca de una hora

Busca SCAR Nous en ~/Documentos/SCAR Nous; si está en otra carpeta: SCAR_NOUS=/ruta python3 repeat_actors.py

Compila circuit.scar dos veces, con 200 y con 800 ensayos de aprendizaje, en una carpeta temporal; no cambia nada del
repositorio. Cada línea que sale tiene que estar, idéntica, en corrida_actores/ (con la huella de 64 bits en los
actores).
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ORIGINAL = "fn ensayos_aprender() -> i32 { return 200 }"


def main():
    if len(sys.argv) > 2 or not all(a.isdigit() and 1 <= int(a) <= 100 for a in sys.argv[1:]):
        sys.exit(__doc__)
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    folder = os.environ.get("SCAR_NOUS") or os.path.expanduser("~/Documentos/SCAR Nous")
    cli = os.path.join(os.path.abspath(folder), "cli.py")
    if not os.path.isfile(cli):
        sys.exit(f"No se encuentra SCAR Nous en {folder}\nIndica su carpeta así: SCAR_NOUS=/ruta/a/scar python3 repeat_actors.py")
    font_ = open(os.path.join(HERE, "circuit.scar"), encoding="utf-8").read()
    if font_.count(ORIGINAL) != 1:
        sys.exit("circuit.scar cambió: no se encuentra ensayos_aprender()")
    read_in = lambda f: open(os.path.join(HERE, "corrida_actores", f), encoding="utf-8").read().split("\n")
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        for t in (200, 800):
            scar, bin_ = os.path.join(d, f"circuito_{t}.scar"), os.path.join(d, f"circuito_{t}")
            with open(scar, "w", encoding="utf-8") as f:
                f.write(font_.replace(ORIGINAL, ORIGINAL.replace("200", str(t))))
            subprocess.run([sys.executable, cli, "build", scar, "-o", bin_], check=True, stdout=subprocess.DEVNULL)
            for mode, begin_at, file in (("actores", 100, f"actores_{t}.csv"), ("solos", 200, "solos.csv")):
                sale = subprocess.run([bin_, mode, str(begin_at), str(begin_at + n)], check=True, capture_output=True, text=True).stdout
                saved = set(read_in(file))
                rows = [x for x in sale.split("\n") if x[:1].isdigit()]
                bad_ = [x for x in rows if x not in saved]
                bad += len(bad_) + (not rows)
                print(f"{mode}, {t} ensayos, {n} individuos: {len(rows) - len(bad_)} de {len(rows)} líneas idénticas", flush=True)
    print("TODO IGUAL" if not bad else "HAY DIFERENCIAS")
    sys.exit(bool(bad))


main()
