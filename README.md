# Incomplete lesions that skew the map

A ground-truth testbed for causal lesion mapping. [Versión en español](LEEME.md).

To find out what a brain region does, one looks at what is lost when it is damaged. Here the damage is done to artificial systems that learn, where we know what each part does, so the map can be compared with the truth.

**What we found, in simulations:**

- **The form of the damage skews the map.** In the circuit, a region that fails at times can look more important than it is, and one that is left weakened can look less important, because the system learns to compensate for it.
- **Failing at times can be worse than being absent.** With temporal-difference learning, in the maze, this happens only if the region is a bottleneck. We did not find that anyone had shown this before; no search can guarantee it.
- **In patients our main prediction failed.** The article says so.

**What it does not show:** how to treat anyone, or how the brain works. These are small artificial systems. This work has not been peer reviewed.

## Read

| | English | Spanish |
|---|---|---|
| Article | [ARTICLE.md](ARTICLE.md) · [Word](ARTICLE.docx) | [ARTICULO.md](ARTICULO.md) · [Word](ARTICULO.docx) |
| Supplement: every method, result and control | [SUPPLEMENT.md](SUPPLEMENT.md) · [Word](SUPPLEMENT.docx) | [ANEXO.md](ANEXO.md) · [Word](ANEXO.docx) |
| Research log, with the predictions, including those that failed | | [INVESTIGACION.md](INVESTIGACION.md) |

The work was done in a private repository and this is a clean copy, so the dates in the log cannot be checked from here.

## Check the numbers

These two programs recompute the figures quoted in the article and the supplement from the saved data (Linux, Python 3.12 or later):

```bash
pip install numpy pandas scipy
python3 cotejo_articulo.py
python3 cotejo_anexo.py
```

## Run it again

The models are written in [SCAR Nous](https://github.com/wins58xp/Scar) 0.6.0, and some in C:

```bash
git clone --branch v0.6.0 https://github.com/wins58xp/Scar scar
python3 scar/cli.py build circuito.scar -o circuito
./circuito muestra
SCAR_NOUS=$PWD/scar ./probar.sh
```

The last line of `muestra` has to give the fingerprint `8627242947987491016`. Each program explains its modes in the comments at its beginning. Comments and reports are in Spanish.

| folder or file | what it holds |
|---|---|
| `circuito.scar`, `corrida_20/`, `corrida_parciales/`, `corrida_atenuadas/` | the circuit of 12 regions and its runs |
| `modulos.scar`, `corrida_modulos/`, `corrida_td/`, `corrida_continua/` | the network of modules |
| `tercero*.scar`, `corrida_tercero*/` | the trained network |
| `laberinto.c`, `corrida_laberinto/` | the maze of 1,000 places |
| `cadena.*`, `lambda*`, `corrida_cadena/`, `corrida_lambda/`, `corrida_ciega/` | why failing at times can be worse than being dead |
| `datos_reales*` | the patients: group results only; the data are downloaded separately |
| `figuras.py`, `figuras/` | the figures |

## Patient data

No individual patient data are stored here. They are public and come from the Aphasia Recovery Cohort (Gibson et al., 2024); see section 5 of the article.

## License

MIT, for the code, the text, the figures and the results.
