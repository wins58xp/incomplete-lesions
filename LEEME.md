# Lesiones incompletas que tuercen el mapa

Un banco de pruebas con verdad conocida para el mapeo por lesiones. [English version](README.md).

Para saber qué hace una región del cerebro se mira qué se pierde cuando se daña. Aquí el daño se hace en sistemas artificiales que aprenden, donde sabemos qué hace cada parte, y así el mapa se puede comparar con la verdad.

**Qué encontramos, en simulaciones:**

- **La forma del daño tuerce el mapa.** En el circuito, una región que falla a ratos puede parecer más importante de lo que es, y una que queda débil puede parecer menos, porque el sistema aprende a compensarla.
- **Fallar a ratos puede ser peor que faltar.** Aprendiendo con diferencias temporales, en el laberinto, eso pasa solo si la región es un cuello de botella. No encontramos que alguien lo haya mostrado antes; ninguna búsqueda puede asegurarlo.
- **En pacientes, nuestra predicción principal falló.** El artículo lo dice.

**Qué no demuestra:** cómo tratar a nadie, ni cómo funciona el cerebro. Son sistemas artificiales pequeños. Este trabajo no ha pasado por revisión de pares.

## Leer

| | español | inglés |
|---|---|---|
| Artículo | [ARTICULO.md](ARTICULO.md) · [Word](ARTICULO.docx) | [ARTICLE.md](ARTICLE.md) · [Word](ARTICLE.docx) |
| Anexo: todos los métodos, resultados y controles | [ANEXO.md](ANEXO.md) · [Word](ANEXO.docx) | [SUPPLEMENT.md](SUPPLEMENT.md) · [Word](SUPPLEMENT.docx) |
| Registro, con las predicciones, también las que fallaron | [INVESTIGACION.md](INVESTIGACION.md) | |

El trabajo se hizo en un repositorio privado y esta es una copia limpia, así que las fechas del registro no se pueden comprobar desde aquí.

## Comprobar las cifras

Estos dos programas vuelven a calcular, desde los datos guardados, las cifras que citan el artículo y el anexo (Linux, Python 3.12 o posterior):

```bash
pip install numpy pandas scipy
python3 cotejo_articulo.py
python3 cotejo_anexo.py
```

## Volver a correrlo

Los modelos están escritos en [SCAR Nous](https://github.com/wins58xp/Scar) 0.6.0, y algunos en C:

```bash
git clone --branch v0.6.0 https://github.com/wins58xp/Scar scar
python3 scar/cli.py build circuito.scar -o circuito
./circuito muestra
SCAR_NOUS=$PWD/scar ./probar.sh
```

La última línea de `muestra` tiene que dar la huella `8627242947987491016`. Cada programa explica sus modos en los comentarios del comienzo. La tabla de carpetas está en el [README](README.md#run-it-again).

## Datos de pacientes

Aquí no hay datos individuales de pacientes. Son públicos y vienen de la Aphasia Recovery Cohort (Gibson y colegas, 2024); ver la sección 5 del artículo.

## Licencia

MIT, para el código, el texto, las figuras y los resultados.
