"""Repite una muestra de la parte 30 (sección 3.3 del artículo; A4.7 del anexo) y la compara con los archivos guardados.

    python3 repeat_lowercase.py        # 5 individuos, alrededor de un minuto
    python3 repeat_lowercase.py 100    # los 100: cerca de un cuarto de hora

Solo necesita gcc. Compila lowercase.c en una carpeta temporal; no cambia nada del repositorio. A diferencia de SCAR,
C puede variar en los últimos decimales entre procesadores: se acepta una diferencia de hasta una millonésima.
"""
import csv
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    if len(sys.argv) > 2 or not all(a.isdigit() and 1 <= int(a) <= 100 for a in sys.argv[1:]):
        sys.exit(__doc__)
    n, is_ok = int(sys.argv[1]) if len(sys.argv) > 1 else 5, True
    with tempfile.TemporaryDirectory() as d:
        bin_ = os.path.join(d, "minusculas")
        subprocess.run(["gcc", "-O3", "-march=native", "-o", bin_, os.path.join(HERE, "lowercase.c"), "-lm"], check=True)
        for mode, file in (("correr", "precisiones.csv"), ("pareja", "pareja.csv")):
            with open(os.path.join(HERE, "corrida_minusculas", file), encoding="utf-8") as f:
                saved = {tuple(r[:5]): float(r[5]) for r in list(csv.reader(f))[1:] if int(r[0]) < 100 + n}
            sale = subprocess.run([bin_, mode, "100", str(100 + n)], check=True, capture_output=True, text=True).stdout
            new = {tuple(r[:5]): float(r[5]) for r in csv.reader(sale.splitlines())}
            if new.keys() != saved.keys():
                sys.exit(f"{file}: no son los mismos casos")
            dif = [abs(new[k] - saved[k]) for k in new]
            equal = sum(x <= 1e-6 for x in dif)
            is_ok &= equal == len(dif)
            print(f"{file}, {n} individuos: {equal} de {len(dif)} iguales (mayor diferencia {max(dif):.1e})", flush=True)
    print("TODO IGUAL" if is_ok else "HAY DIFERENCIAS")
    sys.exit(not is_ok)


main()
