"""Repite una muestra de la parte 30 (sección 3.3 del artículo; A4.7 del anexo) y la compara con los archivos guardados.

    python3 repetir_minusculas.py        # 5 individuos, alrededor de un minuto
    python3 repetir_minusculas.py 100    # los 100: cerca de un cuarto de hora

Solo necesita gcc. Compila minusculas.c en una carpeta temporal; no cambia nada del repositorio. A diferencia de SCAR,
C puede variar en los últimos decimales entre procesadores: se acepta una diferencia de hasta una millonésima.
"""
import csv
import os
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))


def main():
    if len(sys.argv) > 2 or not all(a.isdigit() and 1 <= int(a) <= 100 for a in sys.argv[1:]):
        sys.exit(__doc__)
    n, bien = int(sys.argv[1]) if len(sys.argv) > 1 else 5, True
    with tempfile.TemporaryDirectory() as d:
        bin_ = os.path.join(d, "minusculas")
        subprocess.run(["gcc", "-O3", "-march=native", "-o", bin_, os.path.join(AQUI, "minusculas.c"), "-lm"], check=True)
        for modo, archivo in (("correr", "precisiones.csv"), ("pareja", "pareja.csv")):
            with open(os.path.join(AQUI, "corrida_minusculas", archivo), encoding="utf-8") as f:
                guardado = {tuple(r[:5]): float(r[5]) for r in list(csv.reader(f))[1:] if int(r[0]) < 100 + n}
            sale = subprocess.run([bin_, modo, "100", str(100 + n)], check=True, capture_output=True, text=True).stdout
            nuevo = {tuple(r[:5]): float(r[5]) for r in csv.reader(sale.splitlines())}
            if nuevo.keys() != guardado.keys():
                sys.exit(f"{archivo}: no son los mismos casos")
            dif = [abs(nuevo[k] - guardado[k]) for k in nuevo]
            iguales = sum(x <= 1e-6 for x in dif)
            bien &= iguales == len(dif)
            print(f"{archivo}, {n} individuos: {iguales} de {len(dif)} iguales (mayor diferencia {max(dif):.1e})", flush=True)
    print("TODO IGUAL" if bien else "HAY DIFERENCIAS")
    sys.exit(not bien)


main()
