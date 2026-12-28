#!/usr/bin/env bash
# Prueba de regresión del paso 1: el port tiene que imprimir lo mismo que el 357 de
# Scar Nous (salvo la línea de la huella), y el intérprete y el binario, lo mismo
# bit a bit. Corre con prioridad baja (nice) para no molestar a lo que esté corriendo.
#
#   ./check.sh                      # usa ~/Documentos/SCAR Nous
#   SCAR_NOUS=/otra/ruta ./check.sh
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
scar="${SCAR_NOUS:-$HOME/Documentos/SCAR Nous}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

run_it() { nice -n 19 python3 "$scar/main.py" "$@"; }
compile_it() { nice -n 19 python3 "$scar/cli.py" build "$1" -o "$2" > /dev/null; }

# La salida del ejemplo 357 de Scar Nous está guardada aquí: el alfa pública no trae ese
# ejemplo. Si la copia de SCAR lo tiene, se comprueba que siga dando lo mismo.
echo "== el 357 original (referencia)"
cp "$here/ejemplo357_referencia.txt" "$tmp/357.txt"
if [ -f "$scar/examples/357_dopamine.scar" ]; then
    run_it "$scar/examples/357_dopamine.scar" | cmp - "$tmp/357.txt" && echo "el ejemplo de esta copia da lo guardado: sí"
fi

echo "== paso 1 con el intérprete"
run_it "$here/step1_dopamine.scar" > "$tmp/int.txt"

echo "== paso 1 compilado"
compile_it "$here/step1_dopamine.scar" "$tmp/paso1"
nice -n 19 "$tmp/paso1" > "$tmp/bin.txt"

ok=1
if cmp -s "$tmp/int.txt" "$tmp/bin.txt"; then
    echo "intérprete y binario: iguales"
else
    echo "intérprete y binario: DISTINTOS"; ok=0
fi
if head -n -1 "$tmp/int.txt" | cmp -s - "$tmp/357.txt"; then
    echo "igual al 357 (salvo la huella): sí"
else
    echo "igual al 357 (salvo la huella): NO"; ok=0
fi
tail -n 1 "$tmp/int.txt"

if [ "$ok" = 1 ]; then
    echo "OK"
else
    exit 1
fi
