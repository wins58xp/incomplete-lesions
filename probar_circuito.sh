#!/usr/bin/env bash
# Prueba del circuito: la muestra (los pesos entrenados y 10 lesiones), el modo 357 y la
# muestra de lesiones parciales tienen que dar lo mismo que sus referencias, en el binario y
# en el intérprete; y los controles de las lesiones parciales tienen que salir todos
# verdaderos (solo en el binario). El intérprete tarda unos 15 minutos en un núcleo; corre con prioridad baja (nice) para no molestar a lo
# que esté corriendo.
#
#   ./probar_circuito.sh                      # usa ~/Documentos/SCAR Nous
#   SCAR_NOUS=/otra/ruta ./probar_circuito.sh
set -euo pipefail

aqui="$(cd "$(dirname "$0")" && pwd)"
scar="${SCAR_NOUS:-$HOME/Documentos/SCAR Nous}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

ok=1
comparar() {
    if cmp -s "$1" "$2"; then
        echo "$3: sí"
    else
        echo "$3: NO"
        ok=0
    fi
}

echo "== compilado"
nice -n 19 python3 "$scar/cli.py" build "$aqui/circuito.scar" -o "$tmp/circuito" > /dev/null
nice -n 19 "$tmp/circuito" muestra > "$tmp/muestra_bin.txt"
nice -n 19 "$tmp/circuito" 357 > "$tmp/357_bin.txt"
comparar "$tmp/muestra_bin.txt" "$aqui/muestra_referencia.txt" "muestra, binario igual a la referencia"
comparar "$tmp/357_bin.txt" "$aqui/modo357_referencia.txt" "modo 357, binario igual a la referencia"
nice -n 19 "$tmp/circuito" parciales muestra > "$tmp/parciales_bin.txt"
comparar "$tmp/parciales_bin.txt" "$aqui/muestra_parciales_referencia.txt" "muestra de parciales, binario igual a la referencia"
nice -n 19 "$tmp/circuito" atenuadas muestra > "$tmp/atenuadas_bin.txt"
comparar "$tmp/atenuadas_bin.txt" "$aqui/muestra_atenuadas_referencia.txt" "muestra de atenuadas, binario igual a la referencia"
nice -n 19 "$tmp/circuito" senales muestra > "$tmp/senales_bin.txt"
comparar "$tmp/senales_bin.txt" "$aqui/muestra_senales_referencia.txt" "muestra de señales, binario igual a la referencia"
nice -n 19 "$tmp/circuito" parciales controles > "$tmp/controles.txt"
if grep -q "false" "$tmp/controles.txt"; then
    echo "controles de las lesiones parciales: NO"
    cat "$tmp/controles.txt"
    ok=0
else
    echo "controles de las lesiones parciales: sí"
fi

echo "== intérprete (unos 15 minutos)"
nice -n 19 python3 "$scar/main.py" "$aqui/circuito.scar" -- muestra > "$tmp/muestra_int.txt"
nice -n 19 python3 "$scar/main.py" "$aqui/circuito.scar" -- 357 > "$tmp/357_int.txt"
comparar "$tmp/muestra_int.txt" "$aqui/muestra_referencia.txt" "muestra, intérprete igual a la referencia"
comparar "$tmp/357_int.txt" "$aqui/modo357_referencia.txt" "modo 357, intérprete igual a la referencia"
nice -n 19 python3 "$scar/main.py" "$aqui/circuito.scar" -- parciales muestra > "$tmp/parciales_int.txt"
comparar "$tmp/parciales_int.txt" "$aqui/muestra_parciales_referencia.txt" "muestra de parciales, intérprete igual a la referencia"
nice -n 19 python3 "$scar/main.py" "$aqui/circuito.scar" -- atenuadas muestra > "$tmp/atenuadas_int.txt"
comparar "$tmp/atenuadas_int.txt" "$aqui/muestra_atenuadas_referencia.txt" "muestra de atenuadas, intérprete igual a la referencia"
nice -n 19 python3 "$scar/main.py" "$aqui/circuito.scar" -- senales muestra > "$tmp/senales_int.txt"
comparar "$tmp/senales_int.txt" "$aqui/muestra_senales_referencia.txt" "muestra de señales, intérprete igual a la referencia"

if [ "$ok" = 1 ]; then
    echo "OK"
else
    exit 1
fi
