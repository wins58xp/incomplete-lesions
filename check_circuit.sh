#!/usr/bin/env bash
# Prueba del circuito: la muestra (los pesos entrenados y 10 lesiones), el modo 357 y la
# muestra de lesiones parciales tienen que dar lo mismo que sus referencias, en el binario y
# en el intérprete; y los controles de las lesiones parciales tienen que salir todos
# verdaderos (solo en el binario). El intérprete tarda unos 15 minutos en un núcleo; corre con prioridad baja (nice) para no molestar a lo
# que esté corriendo.
#
#   ./check_circuit.sh                      # usa ~/Documentos/SCAR Nous
#   SCAR_NOUS=/otra/ruta ./check_circuit.sh
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
scar="${SCAR_NOUS:-$HOME/Documentos/SCAR Nous}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

ok=1
compare() {
    if cmp -s "$1" "$2"; then
        echo "$3: sí"
    else
        echo "$3: NO"
        ok=0
    fi
}

echo "== compilado"
nice -n 19 python3 "$scar/cli.py" build "$here/circuit.scar" -o "$tmp/circuito" > /dev/null
nice -n 19 "$tmp/circuito" muestra > "$tmp/muestra_bin.txt"
nice -n 19 "$tmp/circuito" 357 > "$tmp/357_bin.txt"
compare "$tmp/muestra_bin.txt" "$here/muestra_referencia.txt" "muestra, binario igual a la referencia"
compare "$tmp/357_bin.txt" "$here/modo357_referencia.txt" "modo 357, binario igual a la referencia"
nice -n 19 "$tmp/circuito" parciales muestra > "$tmp/parciales_bin.txt"
compare "$tmp/parciales_bin.txt" "$here/muestra_parciales_referencia.txt" "muestra de parciales, binario igual a la referencia"
nice -n 19 "$tmp/circuito" atenuadas muestra > "$tmp/atenuadas_bin.txt"
compare "$tmp/atenuadas_bin.txt" "$here/muestra_atenuadas_referencia.txt" "muestra de atenuadas, binario igual a la referencia"
nice -n 19 "$tmp/circuito" senales muestra > "$tmp/senales_bin.txt"
compare "$tmp/senales_bin.txt" "$here/muestra_senales_referencia.txt" "muestra de señales, binario igual a la referencia"
nice -n 19 "$tmp/circuito" parciales controles > "$tmp/controles.txt"
if grep -q "false" "$tmp/controles.txt"; then
    echo "controles de las lesiones parciales: NO"
    cat "$tmp/controles.txt"
    ok=0
else
    echo "controles de las lesiones parciales: sí"
fi

echo "== intérprete (unos 15 minutos)"
nice -n 19 python3 "$scar/main.py" "$here/circuit.scar" -- muestra > "$tmp/muestra_int.txt"
nice -n 19 python3 "$scar/main.py" "$here/circuit.scar" -- 357 > "$tmp/357_int.txt"
compare "$tmp/muestra_int.txt" "$here/muestra_referencia.txt" "muestra, intérprete igual a la referencia"
compare "$tmp/357_int.txt" "$here/modo357_referencia.txt" "modo 357, intérprete igual a la referencia"
nice -n 19 python3 "$scar/main.py" "$here/circuit.scar" -- parciales muestra > "$tmp/parciales_int.txt"
compare "$tmp/parciales_int.txt" "$here/muestra_parciales_referencia.txt" "muestra de parciales, intérprete igual a la referencia"
nice -n 19 python3 "$scar/main.py" "$here/circuit.scar" -- atenuadas muestra > "$tmp/atenuadas_int.txt"
compare "$tmp/atenuadas_int.txt" "$here/muestra_atenuadas_referencia.txt" "muestra de atenuadas, intérprete igual a la referencia"
nice -n 19 python3 "$scar/main.py" "$here/circuit.scar" -- senales muestra > "$tmp/senales_int.txt"
compare "$tmp/senales_int.txt" "$here/muestra_senales_referencia.txt" "muestra de señales, intérprete igual a la referencia"

if [ "$ok" = 1 ]; then
    echo "OK"
else
    exit 1
fi
