# Registro de la investigación

El diseño, las predicciones y los resultados de cada prueba, en el orden en que se hicieron. Las predicciones se
escribieron antes de calcular, y lo agregado después de ver un resultado está marcado; las que fallaron también están.
Es el cuaderno de trabajo: el resumen está en `ARTICULO.md` y el detalle ordenado en `ANEXO.md`.

**Qué falta aquí.** Se conserva la numeración original. No están la parte 1 (hoja de ruta) ni las partes 16 a 27, 35 y 36,
que no sostienen este artículo. El trabajo se hizo en un repositorio privado: las fechas de este registro son las que se
anotaron entonces y no se pueden comprobar desde aquí. Algunos informes guardados y comentarios del código nombran esas
partes, o usan los nombres de antes de los documentos ("fases" y "puntos"); la equivalencia está abajo.

**Una sola numeración (desde el 24-12-2026).** Todo se nombra por su **parte**, y las nuevas siguen la cuenta. Antes había además
"fases" (1 a 6) y "puntos" (1 a 15): ya no se usan, salvo en lo que imprimen los programas y en los informes guardados. Lo que decían quiere decir:
fase 1 = parte 7; fase 2 = parte 8; fase 3 = parte 9; fase 4 = parte 15; puntos 4 y 5 = parte 9, secciones 12 y 13; punto 6 = parte 11; punto 7 = parte 5, pruebas 5 y 6; punto 8 = parte 12;
punto 9 = parte 13; punto 10 = parte 14; punto 11 = parte 16; punto 12 = parte 17; punto 13 = parte 18; punto 14 = parte 20; punto 15 = parte 21. Los mensajes de los commits
anteriores también usan los nombres viejos.

| parte | qué es | estado | archivo de antes |
|---|---|---|---|
| 2 | el estudio de todo o nada | hecha | `DISENO.md` |
| 3 | la dopamina sumada | hecha | `DISENO_SUMA.md` |
| 4 | las lesiones parciales | hecha | `DISENO_PARCIALES.md` |
| 5 | peor que muerta | hecha; por qué pasa queda como pregunta abierta | `DISENO_PEOR_QUE_MUERTA.md` |
| 6 | el segundo sistema: una red de módulos | hecha | `DISENO_SEGUNDO.md` |
| 7 | comparaciones múltiples | hecha | `DISENO_ESTADISTICA.md` |
| 8 | la red de módulos con diferencias temporales | hecha | `DISENO_TD_MODULOS.md` |
| 9 | un tercer sistema, entrenado | hecha | `DISENO_TERCERO.md` |
| 10 | revisión de la literatura | hecha | `REVISION_LITERATURA.md` |
| 11 | más jugadores: Shapley por muestreo | hecha | |
| 12 | datos reales: 226 pacientes | hecha | |
| 13 | salud continua (Aumann-Shapley) | hecha | |
| 14 | dopamina con señales distintas | hecha | |
| 15 | revisión en bases bibliográficas | hecha en PubMed; la de computación es la parte 29 | |
| 28 | cuándo una parte que falla a ratos es peor que una que falta | una regla que acierta en dos sistemas simulados, y que no vale para personas ni ratones (parte 28 C). Pasada al artículo (secciones 2.8, 5.6 y 5.7). La calculadora queda en pausa | |
| 29 | antecedentes en computación | hecha en una pasada: aparecen antecedentes más cercanos y se achica lo que llamamos nuevo; faltan Scopus y Web of Science | |
| 30 | ¿sirven las lesiones muy pequeñas si la red sigue aprendiendo? | hecha: sirven si el daño hace fallar a ratos y fallan del todo si debilita; pasada al artículo (4.7) | |
| 31 | revisión de cifras y texto, con programas aparte | hecha: las cifras coinciden; cuatro frases corregidas, una de fondo (qué pasa cuando ya no se aprende) | |
| 32 | ¿por qué una región que falla a ratos deja el circuito peor que muerta? La teoría de la cadena | hecha: depende de si la muerte sale limpia, no de cuán malo es fallar a ratos; tener dueño no es la causa (la predicción principal falló). Además, con TD y entrenando mucho, los valores se disparan. Antecedentes buscados (al final de la parte 33): la idea general ya se conocía; no apareció la explicación. Pasada al artículo (3.5; A5.8) | |
| 33 | ¿cuándo aprender esconde una lesión y cuándo la destapa? | hecha: sin aprendizaje manda la aritmética del cuadrado (casi exacta); la explicación por el tiempo falló en tres de cinco pruebas | |
| 34 | revisión del anexo, cifra por cifra | hecha: 211 cifras; cuatro redondeos y una cuenta corregidos, ninguna conclusión cambia; el artículo queda igual | |
| 37 | saber cómo aprende un circuito por la forma en que se daña: teoría para la mezcla de las dos reglas | hecha: la teoría acertó (0,021 en 80 casos) y la prueba a ciegas también, pero basta la lesión permanente, así que la pregunta se abandona como estaba escrita. Refuerza la explicación de la 3.5 | |
| 38 | la explicación de la muerte limpia en un laberinto de 1.000 lugares y 500 módulos | hecha: se cumplen las seis predicciones. Con diferencias temporales, fallar a ratos es peor que estar muerta solo si la región es un cuello de botella. Pasada al artículo (3.5; A5.9) | |


# Parte 2. Lesiones a escala: qué región hace qué

*(Antes `DISENO.md`.)*

Proyecto aparte de Scar Nous, escrito en SCAR (con los nombres en inglés de la etapa 6, desde el 16-12-2026). Empezado el 07-12-2026.
Criterio de siempre: "agua, no bebida" (la solución de fondo, no el parche).

Un circuito de 12 regiones que aprende a anticipar un premio, inspirado en la dopamina.
Se lesionan **todas las combinaciones** de regiones (4.096), antes y después de aprender,
y en varios individuos (semillas). Como el circuito se conoce entero, sirve de "verdad de
base" para probar los métodos con que se mapea el cerebro a partir de lesiones. SCAR
aporta lo que hace difícil este estudio en otros lenguajes: cientos de miles de
experimentos en paralelo, cada uno con sus propias regiones, y el mismo resultado bit a
bit en el intérprete y en el binario (en las muestras) y en otra máquina (en todo).

Este documento es el estudio de **todo o nada** (una región está o no está). Las lesiones
parciales (intermitentes, atenuadas y la muerte en el ensayo k) están en
parte 4.

### Qué tenemos y qué falta (19-12-2026)

**Tenemos:**

- El ejemplo 357 portado al lenguaje de hoy, con su prueba (`paso1_dopamina.scar`).
- El circuito de 12 regiones con conducta, las 4.096 lesiones antes y después de
  aprender, Shapley exacto y la comparación con la lesión de a una (`circuito.scar`).
  `sentidos` descubre las lesiones por canales cerrados, sin conocer la máscara.
- Una semilla (8.192 experimentos), cinco (40.960) y veinte (163.840), con sus informes y
  CSV, y las respuestas a las tres preguntas, con lo que se sostuvo en veinte individuos y
  lo que no (sección 5).
- La lesión por grupos, Shapley con los grupos como jugadores y las interacciones de
  Shapley, entre grupos, entre parejas de regiones y de orden 4 (`grupos.scar`).
- El valor de Owen (`owen.scar`): reparte el valor de cada grupo entre sus regiones, con
  los grupos como bloques, comparado con su referencia en Python (`owen.py`).
- El modo 357: la tarea del ejemplo original con el circuito nuevo cumple sus seis
  afirmaciones (`circuito 357`).
- La verificación: las muestras dan lo mismo en el intérprete y en el binario, y las
  corridas, en la nube y en el PC del autor (sección 6).
- El código en los nombres en inglés de Scar Nous y el aviso de avance en las corridas
  largas (sección 9).
- Las lesiones parciales, de punta a punta, en parte 4.
- La dopamina sumada en vez de promediada (otro modelo, con el mismo circuito sano), con
  veinte semillas, en parte 3: "se cae de golpe" y la redundancia
  de orden 4 vienen de promediar; con la suma, la caída es de a poco y las cuatro se
  complementan.

**Falta:** nada del plan. En la sección 7 quedan ideas para seguir.

### 1. Archivos y cómo se corre

| archivo | qué es |
|---|---|
| **código** | |
| `paso1_dopamina.scar` | el ejemplo 357 de Scar Nous portado al lenguaje de hoy, sin cambiar el modelo |
| `circuito.scar` | el circuito, las lesiones (de todo o nada y parciales), el corredor de experimentos y Shapley |
| `grupos.scar` | grupos e interacciones: lee `resultados_semillas.csv`, no corre experimentos |
| `owen.scar` | Owen y Shapley por región: lee `resultados_semillas.csv`, no corre experimentos; escribe `owen.csv` |
| `parciales.scar` | el análisis de las lesiones parciales (parte 4) |
| **referencias en Python** | |
| `owen.py`, `comparar_owen.py`, `owen_referencia.csv` | Owen calculado por separado, y el script que lo compara con el `owen.csv` de `owen` |
| `parciales.py`, `comparar_parciales.py` | el análisis de las lesiones parciales calculado por separado, y el que lo compara |
| **pruebas** | |
| `probar.sh` | el paso 1: igual al 357, e igual en el intérprete y en el binario |
| `probar_circuito.sh` | las muestras (`muestra_referencia.txt`, `modo357_referencia.txt`, `muestra_parciales_referencia.txt`, `muestra_atenuadas_referencia.txt`) iguales a su referencia en los dos backends, y los controles de las lesiones parciales |
| **resultados de todo o nada** | |
| `informe.txt`, `resultados.csv`, `shapley.csv` | una semilla (`circuito todo`); también en `corrida/` |
| `informe_semillas.txt`, `resultados_semillas.csv`, `shapley_semillas.csv` | cinco semillas (`circuito semillas 5`); también en `corrida_semillas/` |
| `informe_grupos.txt`, `grupos.csv`, `interacciones.csv` | lo que escribe `grupos` con las cinco semillas |
| `informe_semillas_20.txt`, `shapley_semillas_20.csv` | veinte semillas (`circuito semillas 20`); su `resultados_semillas.csv` (17 MB) está en `corrida_20/` |
| `informe_grupos_20.txt`, `grupos_20.csv`, `interacciones_20.csv` | `grupos` con las veinte semillas |
| **resultados de las lesiones parciales** | |
| `corrida_parciales/`, `corrida_atenuadas/` | intermitentes (con la muerte en el ensayo k) y atenuadas, con veinte semillas, corridas en el PC |
| `corrida_parciales_1/`, `corrida_atenuadas_1/` | una semilla de cada una, corrida en la nube, para comparar con el PC |
| **la dopamina sumada** (parte 3) | |
| `corrida_suma_1/` | una semilla con la suma, corrida en la nube, para comparar con el PC |
| `corrida_suma/` | veinte semillas con la suma, corridas en el PC (con grupos y Owen) |

```bash
SCAR=~/Documentos/"SCAR Nous"
python3 "$SCAR/cli.py" build circuito.scar -o circuito
./circuito uno 4095 0     # un experimento: máscara (bit en 1 = región viva) y momento
./circuito muestra        # los pesos entrenados y 10 lesiones, con sus huellas
./circuito 357            # la tarea del ejemplo 357 con este circuito: sus seis afirmaciones
./circuito todo 4         # 8.192 experimentos con 4 trabajadores
./circuito semillas 5 4   # lo mismo con 5 semillas (40.960 experimentos)
python3 "$SCAR/cli.py" build grupos.scar -o grupos
./grupos resultados_semillas.csv   # grupos e interacciones (1 segundo)
python3 "$SCAR/cli.py" build owen.scar -o owen
./owen corrida_20/resultados_semillas.csv   # Owen y Shapley por región (escribe owen.csv)
python3 comparar_owen.py owen.csv owen_referencia.csv   # compara con la referencia en Python
```

Los modos `todo` y `semillas` escriben sus CSV en la carpeta actual: conviene correrlos en
una subcarpeta (`corrida/`, `corrida_semillas/`). Muestran el avance por la salida de
errores, así que el informe se guarda con `>` sin mezclarse. Los comandos de las lesiones
parciales están en parte 4, sección 5.

### 2. Las preguntas

- **Metodológica (la principal):** ¿qué tan bien recupera el papel de cada región
  lesionar de a una, comparado con lesionar todas las combinaciones y repartir el efecto
  con valores de Shapley? Es la pregunta de Fakhar y Hilgetag (PLOS Comp. Biol., 2022),
  aquí con regiones que son tareas de verdad.
- **Biológica 1:** ¿lesionar el reloj destruye la precisión temporal de la sorpresa pero
  no su tamaño? (Takahashi, Langdon, Niv y Schoenbaum, 2016, lo reportan para el estriado
  ventral.)
- **Biológica 2:** si la dopamina es una población redundante, ¿cuántas regiones se pueden
  perder antes de que el aprendizaje se caiga, y se cae de golpe o de a poco?

### 3. El modelo

#### La tarea

25 pasos por ensayo. La luz se prende en el paso 5 y queda prendida hasta el final. Si el
circuito lame en algún paso del 16 al 19, en el paso 20 llega un premio de 1.0. Cada
lamida cuesta 0.05. Lo que se hace en un paso tiene su consecuencia en el siguiente (la
lamida se cobra en el paso que viene). Conviene lamer justo antes del premio, y para eso
hay que saber la hora: que la luz esté prendida no lo dice, porque sigue prendida después
del premio.

#### Las regiones

El número es su bit en la máscara.

| bit | región | qué hace |
|---|---|---|
| 0 | `reloj_luz` | convierte "la luz se prendió hace k pasos" en una línea de tiempo: un vector de 25 con un 1.0 en la posición k |
| 1 | `reloj_sonido` | lo mismo con el sonido |
| 2-5 | `valor_1` a `valor_4` | cada una estima el premio que viene con su campo receptivo: las posiciones j de las dos líneas de tiempo con j % 4 igual a su número, más la presencia de la luz y del sonido (sin hora, con valor 0.5). El valor total es la suma de las vivas. Aprenden con diferencias temporales (tasa 0.1). |
| 6-9 | `dopamina_1` a `dopamina_4` | cada una calcula la sorpresa (premio + valor ahora - valor antes) más su propio ruido (±0.1). Valor y actor aprenden del promedio de las vivas; sin ninguna viva, nadie aprende. |
| 10-11 | `actor_1`, `actor_2` | en cada paso deciden si lamer (`sigmoid_f32` de sus pesos por la percepción, más su sesgo, contra `rand()`). Aprenden como actor-crítico (tasa 0.5): la sorpresa de este paso premia o castiga lo que hicieron en el anterior. El circuito lame si lame alguno vivo. |
| — | `sentidos` | no se lesiona. Arma los ensayos y solo les habla a las regiones vivas. No conoce la máscara: lo descubre por canales (abajo). |

Cada experimento es una tarea que lanza sus regiones vivas adentro; cada región es una
tarea y solo se comunica por canales.

**Cómo se descubre una lesión.** Cada región tiene un canal de pulso. Al nacer, manda su
número por él y lo cierra. Una región lesionada nunca nace, y su pulso llega cerrado y
vacío. Antes del primer ensayo, `sentidos` lee los 12 pulsos y arma con eso la lista de
regiones vivas; si no coincide con la máscara con que se armó el circuito, el programa se
detiene con un error (nunca pasó).

#### Lesiones, momentos e individuos

- **Antes de aprender:** las regiones lesionadas no se lanzan (su pulso nace cerrado). 200
  ensayos de aprendizaje.
- **Después de aprender:** el circuito completo se entrena 200 ensayos una vez (en
  memoria), cada experimento parte de esos pesos sin las regiones lesionadas, y sigue 50
  ensayos.
- En los dos casos siguen un ensayo sin premio y 100 ensayos con un sonido en el paso 2.
- **Semillas:** cada región que usa azar fija su semilla con su número y la semilla del
  individuo (`dopamina`: 1000 + k + 10000 × semilla; `actor`: 2000 + k + 10000 × semilla).
  Dentro de un individuo, el azar de cada región es el mismo en las 4.096 máscaras: lo
  único que cambia entre dos experimentos es qué regiones faltan.

#### Las medidas

Sobre los últimos 30 ensayos de aprendizaje, el ensayo sin premio y el último con sonido:

| # | medida |
|---|---|
| 0 | antes: ensayos hasta aprender (la sorpresa con la luz supera a la del premio y pasa de 0.1); después: premios en los primeros 20 ensayos |
| 1 | premios al final |
| 2 | lamidas fuera de hora por ensayo |
| 3 | caída sin premio: la sorpresa en el paso 20 del ensayo sin premio |
| 4 | precisión temporal: esa caída dividida por todo lo que se mueve la sorpresa del paso 6 al 24 |
| 5 | sorpresa con la luz en el ensayo sin premio |
| 6 | sorpresa con el sonido en el último ensayo con sonido |
| 7 | ganancia por ensayo: premios menos el costo de las lamidas |

Cada experimento deja además una huella de 64 bits (las sorpresas, las lamidas y los
premios de todos sus ensayos, y sus pesos finales).

#### El análisis

- **Shapley exacto** por región y por medida, con las 4.096 combinaciones. Es lineal en
  los resultados: los pesos de cada coalición para cada región (12 × 4.096, con signo) por
  las medidas (4.096 × 8), en una sola llamada a `accumulate_product`, en f64.
- **Lesión sola:** la diferencia con el circuito completo al quitar solo esa región.
- **Firme** (con varias semillas): el mismo signo en todas y la media a más de dos errores
  estándar de 0.
- **Grupos** (`grupos.scar`): relojes (bits 0-1), valor (2-5), dopamina (6-9) y actores
  (10-11). La lesión del grupo entero; Shapley con los 4 grupos como jugadores (las 16
  combinaciones de grupos enteros vivos o muertos, otra vez con `accumulate_product`); y la
  **interacción de Shapley** de un conjunto de jugadores: el promedio, con los pesos de
  Shapley, de su derivada discreta sobre todas las coaliciones de los demás. Positiva: se
  necesitan. Negativa: se reemplazan. Se calcula entre grupos, entre las 66 parejas de
  regiones y para las 4 dopamina juntas (orden 4). Como los CSV guardan 6 decimales, puede diferir de `circuito` en el sexto decimal.
- **Owen** (`owen.scar`): reparte el Shapley de cada grupo entre sus regiones. Es el
  promedio, sobre los órdenes en que se suman las regiones, de lo que aporta cada una, con
  la condición de que los grupos entren enteros, uno tras otro. Es lineal en los
  resultados: solo pesan las coaliciones donde cada grupo ajeno a la región está entero
  vivo o entero muerto, y se calcula con una sola llamada a `accumulate_product` (12 ×
  4.096 por 4.096 × 8). Cumple eficiencia (los 12 valores suman lo que va del circuito
  vacío al completo) y la suma de las regiones de un grupo es el Shapley de ese grupo.

### 4. Lo que usa del lenguaje

| del lenguaje | para qué |
|---|---|
| tareas livianas y concurrencia estructurada | cada experimento lanza sus regiones adentro; 40.960 experimentos repartidos en los núcleos |
| `Chan<T>` | la única comunicación entre regiones |
| `Shared` (`u64` atómicos) y `bits_f64` | la tabla de resultados: cada experimento escribe solo su fila, sin canal de vuelta |
| `accumulate_product` (f64) | Shapley y Owen de las 12 regiones y las 8 medidas de una vez |
| `dot` y `accumulate` (SIMD) | la estimación y el aprendizaje de cada región |
| `copy_from`, `vec_new(n)`, pedazos `v[a..b]` | pesos y percepciones sin copias de más |
| `lib/tensor` (`sigmoid_f32`) | la política de los actores |
| `rand()` y `seed(n)` por tarea | el azar de cada región, reproducible; el mismo generador en los dos backends |
| `bits_f32` y aritmética cíclica (`wrapping_mul`) | las huellas de 64 bits |
| `eprint` y `now()` | el aviso de avance, por la salida de errores, con el tiempo que va y el que falta |
| canales que se cierran (`close`, `recv` que devuelve `None`) | descubrir qué regiones nacieron y, con las lesiones parciales, cuáles murieron |

No se usan `lib/autodiff` (las reglas de aprendizaje son locales, como en el 357, y eso
es parte de la pregunta) ni la GPU.

### 5. Resultados

Los de todo o nada. Los de las lesiones parciales están en parte 4,
secciones 9 y 10.

Con veinte individuos (`informe_semillas_20.txt` e `informe_grupos_20.txt`), salvo donde
se dice otra cosa. Las afirmaciones que el programa comprueba con umbrales fijos están en
los informes; aquí van los números.

#### Lo que se sostiene en los veinte individuos

1. **Control:** en cada semilla, momento y medida, los Shapley suman exactamente lo que va
   del circuito vacío al completo, con 12 regiones y con 4 grupos.
2. **La dopamina invisible (el hallazgo más sólido).** Quitar las cuatro dopamina juntas
   baja la ganancia entre 0,403 y 0,642 en las veinte semillas; quitar una sola casi no la
   cambia (lesión sola media entre -0,004 y 0,003). Y la suma de los Shapley de las cuatro
   queda entre -0,088 y 0,010: **ni la lesión de a una ni Shapley por región ven a la
   población.** La razón, medida en las veinte semillas: de las 256 combinaciones de las otras ocho regiones, sumarle las cuatro dopamina ayuda en 96, perjudica en 96 y no cambia nada en 64 (las que no tienen actores); la semilla 0 es la excepción, con 64, 128 y 64. Aprender sin reloj, o sin
   actores que sepan la hora, es peor que lamer al azar, y el promedio de Shapley mezcla
   esos circuitos con los completos.
3. **Como grupo, Shapley sí la ve, aunque se queda corto:** con los 4 grupos como
   jugadores, el Shapley de la dopamina es positivo en las veinte (0,083 a 0,193, media
   0,131 ± 0,030). Es unas cuatro veces menos que la lesión del grupo, pero deja de ser cero. El umbral fijo del programa (más de 0,1 en todas las semillas) no se cumple: en cinco queda entre 0,083 y 0,098. **Para una población redundante hay que tratarla como un solo jugador.**
4. **La redundancia de la dopamina es de orden 4, no de a pares** (con la lectura promedio; con la suma, la de orden 4 se vuelve positiva). La interacción de las
   cuatro juntas es negativa en las veinte (-0,037 a -0,185); la media de sus 6 parejas
   queda entre -0,008 y 0,024, casi nada. Un análisis de parejas no la encuentra (salvo en la semilla 16, la de redundancia más débil, -0,037, donde las parejas promedian 0,024).
5. **La dopamina necesita a los relojes:** su interacción es positiva en las veinte (0,292
   a 0,448). Aprender solo sirve si se sabe la hora. Es la otra cara del hallazgo 2. (Por
   construcción es igual a la de relojes con actores: sin actores la ganancia es 0, y sin
   dopamina los relojes no sirven.)
6. **Los dos actores se reemplazan:** su interacción es negativa en las veinte (-0,133 a
   -0,568). Por separado reciben lo mismo en promedio (0,198 y 0,188), aunque dentro de
   cada individuo difieren algo (media de la diferencia, 0,040).
7. **Sin reloj_luz se pierde la hora:** la precisión cae a 0,003-0,133 (con reloj,
   0,461-0,688).
8. **El mapa recupera la verdad de base donde es clara.** La caída sin premio es el valor
   del paso 20 menos el del 19; después de aprender, el del 20 es casi 0, así que la caída
   depende del valor del paso 19. Ese paso (posición 14 de la línea de tiempo) lo ve solo
   valor_3, y es la que más pesa en la precisión (Shapley 0,161 ± 0,011). valor_1 y valor_2,
   que ven pasos anteriores por donde el valor se va armando, le siguen (0,052); valor_4,
   que ve justamente el paso 20, es la que menos pesa (0,016). reloj_sonido da 0 en todo lo
   que se mide sin sonido.
9. **Las regiones de valor hacen falta para la señal, no para la conducta:** sin las
   cuatro, la ganancia cambia entre -0,067 y +0,112 (en promedio, nada; en una semilla pasa de 0,1), pero la precisión
   cae entre 0,404 y 0,618. Sin crítico, los actores aprenden igual del premio directo; lo
   que se pierde es la sorpresa bien puesta en el tiempo.
10. **Lo aprendido se mantiene sin dopamina:** quitar las cuatro después de aprender
    cambia la ganancia a lo más en 0,090. La dopamina hace falta para aprender, no para
    seguir haciendo lo aprendido.
11. **La dopamina se cae de golpe** (con la lectura promedio; con la suma no, ver parte 3, sección 6): en las veinte semillas, con una sola viva la ganancia queda a menos de un 7 % de la que se logra con cuatro (media de las veinte antes de aprender: 0,841 con una, 0,843 con cuatro, 0,332 con ninguna). En la semilla 0: 0,860, 0,858 y 0,358.
12. **Shapley es mucho más estable entre individuos que la lesión sola.** En la ganancia
    antes de aprender, la desviación entre semillas de actor_1 es 0,059 con Shapley y 0,181
    con la lesión sola; en la precisión, valor_1 tiene 0,008 contra 0,058. Una lesión sola
    en un individuo dice mucho de ese individuo y poco de la región.
13. **Después de aprender, quién hace el trabajo depende del individuo:** los actores no
    son firmes en la ganancia (actor_1 va de -0,012 a 0,552), porque en cada individuo uno
    de los dos se queda con la conducta.
14. **El circuito nuevo reproduce el 357** (`circuito 357`): con la tarea del ejemplo
    original y las piezas nuevas (los relojes, 4 valor y 4 dopamina, sin actores) se
    cumplen sus seis afirmaciones, y los números coinciden con los del original hasta los
    2 decimales que este imprime (con medio premio, 0,938 en la luz contra 0,94).

15. **Owen reparte el valor del grupo entre sus regiones y deja ver a la dopamina**
    (`owen.scar`, veinte individuos). Controles: los 12 valores suman lo que va del
    circuito vacío al completo y los de cada grupo suman el Shapley del grupo. En la
    ganancia antes de aprender, las cuatro dopamina son positivas en las veinte semillas
    (0,013 a 0,050) y reciben partes casi iguales (0,032 a 0,033 de media; la diferencia
    media entre la mayor y la menor es 0,010); con Shapley por región eran de -0,003 a
    -0,007 y ninguna era firme. Las regiones firmes en esa medida pasan de 3 a 7
    (`reloj_luz`, las cuatro dopamina y los dos actores).
16. **Owen y la verdad de base en la precisión.** Las cuatro dopamina son firmes (0,041 a
    0,049 de media antes de aprender; con Shapley por región, ninguna). Entre las de
    valor, `valor_3` pesa 0,092, `valor_1` y `valor_2` 0,017 y 0,018, y `valor_4` -0,004,
    sin papel firme (con Shapley por región era firme, con 0,016): coincide con que
    `valor_4` ve el paso 20, donde el valor ya es casi 0. Después de aprender, en la
    ganancia, Owen y Shapley por región coinciden: solo `reloj_luz` es firme.

#### Lo que parecía y no se sostuvo

- **Con una semilla: "sin reloj se conserva la anticipación".** La sorpresa con la luz sin
  reloj_luz fue 0,267 en la semilla 0; en las veinte va de -0,084 a 0,350. Lo que queda es
  poco y depende del individuo. La respuesta a la pregunta biológica 1: se pierde la hora,
  y la anticipación queda a medias y muy variable.
- **Con una semilla: "los dos actores tienen papeles distintos"** (0,433 contra 0,096). La
  semilla 0 es la única con esa asimetría; en las otras diecinueve se parecen.
- **Con cinco semillas: "valor_1 y valor_4 tienen un papel firme en la ganancia".** Con
  veinte ya no: sus Shapley cambian de signo entre individuos. Solo reloj_luz y los dos actores son firmes en la ganancia antes de aprender (después, solo reloj_luz).
- **Con cinco semillas: "dopamina_2, 3 y 4 tienen un papel firme en la precisión".** Con
  veinte, ninguna dopamina por separado lo es antes de aprender (cada una llega a valores
  negativos en algún individuo).

Por eso hacían falta las veinte: con cinco individuos, "firme" daba falsos positivos.

### 6. Verificación

| qué | resultado |
|---|---|
| paso 1 contra el 357 | misma salida, más la huella `10644648163496216437`, igual en el intérprete y en el binario |
| muestra del circuito | los pesos entrenados y 10 lesiones dan lo mismo bit a bit en el intérprete y en el binario (`muestra_referencia.txt`) |
| `circuito todo 4` | huella `14885863535658849476` en dos corridas en la nube, con los trabajadores repartidos distinto, y la misma en el PC del autor |
| `circuito semillas 5 4` | huella `10311178758174117653`; la semilla 0 da `14885863535658849476`; `informe_semillas.txt` idéntico en la nube y en el PC del autor |
| `circuito semillas 20 4` | corrido en el PC del autor: huella `15417289575478367850`; la semilla 0 da `14885863535658849476`, y las semillas 0 a 4 dan los mismos números que la corrida de cinco |
| `circuito 357` | las seis afirmaciones se cumplen; huella `11549951783851911693`, igual en el intérprete y en el binario (`modo357_referencia.txt`) |
| `grupos` | los Shapley de los 4 grupos suman lo que va del circuito vacío al completo, en cada semilla y medida. Corrido solo con el binario (en el intérprete, leer el CSV de 4 MB tardaría mucho); `informe_grupos.txt` idéntico en la nube y en el PC del autor |
| `owen`, veinte semillas | corrido en el PC del autor, solo con el binario: los 12 Owen suman lo que va del vacío al completo y los de cada grupo suman su Shapley (`true` en ambos); las 3.840 filas de `owen.csv` coinciden con `owen_referencia.csv` (de `owen.py`) con una diferencia máxima de 1e-6 |
| `circuito parciales 20 12` | corrido en el PC: huella `18390863751038845668`; la semilla 0 es idéntica a la de la nube (`7669143772162428390`). Detalle en parte 4, sección 9 |
| `circuito atenuadas 20 12` | corrido en el PC: huella `11096472657912325524`; la semilla 0 es idéntica a la de la nube (`11206598764985691330`). Detalle en parte 4, 10.6 |

Las corridas completas solo se corren con el binario: el intérprete tardaría semanas (unos 30 s por experimento). Lo que
compara al intérprete con el binario son las muestras y el modo 357.

Tiempos medidos:

| qué | nube (2 núcleos) | PC del autor (Ryzen 5 5600X) |
|---|---:|---:|
| `circuito muestra`, binario | 1 s | |
| `circuito muestra`, intérprete | 5 min | |
| `circuito todo 4` | 3 min 50 s | 1 min 24 s |
| `circuito semillas 5 4` | 19 min | 8 min 7 s |
| `circuito semillas 20 4` | | 27 min 18 s (con el aviso de avance, 26 min 58 s) |
| `circuito parciales 1 2` / `parciales 20 12` | 10 min 22 s | 25 min 06 s |
| `circuito atenuadas 1 2` / `atenuadas 20 12` | 10 min 40 s | 25 min 03 s |
| `grupos`, binario | 1 s | |
| `circuito 357`, binario / intérprete | 0,2 s / 49 s | |

### 7. Pendiente

Nada del plan: Owen, el aviso de avance y las lesiones parciales (intermitentes, atenuadas
y la muerte en el ensayo k) están hechos. Quedan ideas, en parte 4 (secciones
8 y 10.4) y en el README:

- **El valor de Aumann-Shapley** para jugadores con nivel continuo, en parte calculable con
  las rejillas de salud ya corridas.
- **Muerte después de aprender, y recuperación.**

### 8. Límites

Es un modelo de juguete: no reemplaza datos de animales ni de pacientes. La novedad es de
método (una verdad de base exacta y reproducible, con regiones que son tareas de verdad,
para probar las técnicas de mapeo por lesiones), no un descubrimiento sobre el cerebro.

Si algo de esto pide un cambio en el lenguaje, se anota y se decide en Scar Nous, no se
rodea aquí.

### 9. De dónde viene

#### El 357

`examples/357_dopamine.scar` de Scar Nous (antes `357_dopamina.scar`) replica a Schultz, Dayan y Montague (Science,
1997): la señal de dopamina se comporta como el error de diferencias temporales, con tres
regiones que solo se hablan por canales y una regla de aprendizaje local. Como estudio de
lesiones le faltaba casi todo: tres regiones y una sola lesión que importa (la de la
dopamina, cuya afirmación se cumple por construcción), sin conducta, con el tiempo dado a
mano y la lesión solo después de aprender.

#### Decisiones (07-12-2026)

12 regiones lesionables, conducta desde el inicio, lesión antes y después de aprender, y
proyecto aparte con todo en SCAR, también el análisis.

#### Ajustes al construirlo, y por qué

- **La luz queda prendida hasta el final:** si se apagaba en el paso del premio, apagarse
  ya marcaba la hora y el reloj casi no hacía falta.
- **Las consecuencias llegan un paso después:** el actor aprende de la sorpresa de este
  paso para lo que hizo en el anterior; con el costo en el mismo paso, castigaba la acción
  equivocada.
- **La presencia de una señal vale 0.5:** la ven las cuatro valor, y con 1.0 el valor total
  aprendía cuatro veces más rápido en ese rasgo y se volvía inestable.
- **La ganancia por ensayo como medida principal:** sin dopamina, el circuito gana el 93 %
  de los premios lamiendo al azar todo el tiempo, así que los premios solos engañan.
- **`accumulate_product` va en Shapley y no adentro de cada región:** cada región de valor
  es un producto punto; juntar unidades en una matriz habría sido inventarles una
  población que el modelo no pide.
- **`sentidos` descubre las lesiones por canales cerrados** (el pulso de cada región).
  Primero conocía la máscara, por simplicidad; con el pulso, la lesión es de verdad la
  ausencia de una tarea. Los resultados no cambiaron: la muestra, el modo 357 y los 8.192
  experimentos dan lo mismo que antes.
- **Los pesos entrenados se pasan en memoria** a cada experimento: no hizo falta
  guardarlos en un archivo.
- **La tarea es una configuración (`Tarea`)** y no un conjunto de constantes: así el mismo
  circuito corre la tarea de este estudio y la del 357. Los modos de siempre dan
  exactamente lo mismo que antes del cambio (`muestra_referencia.txt`).
- **Owen va en un programa aparte (`owen.scar`)** y no dentro de `grupos.scar`: `grupos`
  ya tiene su informe de referencia verificado en la nube y en el PC del autor, y así no
  se toca. Las utilidades se copian de `grupos.scar`.
- **Owen con una sola llamada a `accumulate_product`:** solo tienen coeficiente las
  coaliciones donde cada grupo ajeno a la región está entero vivo o entero muerto; el
  resto pesa 0. La referencia en Python (`owen.py`) sirve de control si el programa se
  toca.
- **Los nombres en inglés (19-12-2026).** La etapa 6 de Scar Nous (16-12-2026) quitó los
  nombres en español (`use "texto"`, `Compartida`, `.poner()`, `acumular_producto`...), y
  el proyecto ya no compilaba. Los cuatro `.scar` se pasaron a los nombres nuevos con las
  tablas de `old_names.py`, sin tocar textos ni comentarios; los nombres propios del
  proyecto (regiones, medidas, funciones) siguen en español. Nada cambió: la muestra y el
  modo 357 dan lo mismo que sus referencias, el paso 1 da la huella de siempre en el
  intérprete y en el binario, y `grupos` y `owen` escriben los mismos CSV bit a bit.
- **El aviso de avance (19-12-2026).** Los modos `todo` y `semillas` avisan por la salida
  de errores, con el `eprint` que se agregó a Scar Nous para esto (commit `eab02db`):
  `entrenando: semilla s de n` y, después, `experimentos: hechos de total (pct %), van
  ..., faltan ...`, cada 1 % y a lo más una vez cada 2 segundos. Cada trabajador manda un
  1 por un canal cuando termina un experimento, y el hilo principal los cuenta mientras
  espera. El informe sigue saliendo por la salida normal, sin esas líneas. No cambia
  ningún resultado: la muestra y el modo 357 dan lo mismo que sus referencias, `todo`
  escribe el mismo `resultados.csv` y la misma huella, y `semillas 2` escribe las mismas
  filas que las dos primeras semillas de `corrida_20`. En el PC del autor, `semillas 20 4` con el
  aviso tardó 26 min 58 s (antes, 27 min 18 s) y dio la misma huella de todo,
  `15417289575478367850`, y la misma de la semilla 0, `14885863535658849476`.

# Parte 3. La dopamina sumada: diseño, predicciones y resultados

*(Antes `DISENO_SUMA.md`.)*

Sigue a parte 2 (todo o nada) y a parte 4
(lesiones parciales). Del 19-12-2026. Criterio de siempre: "agua, no bebida".

### 1. La pregunta

En todo lo medido hasta ahora, `sentidos` **promedia** las sorpresas de las dopamina que
están vivas. Con eso, una sola dopamina da la misma señal que cuatro, y de ahí salen
varios resultados: "la dopamina se cae de golpe" (una sola sostiene casi toda la ganancia),
que sea invisible para la lesión de a una, y que la dopamina atenuada no cambie nada. ¿Cuánto
de "la dopamina es redundante" es del circuito, y cuánto de la decisión de promediar?

En el cerebro, lo que llega a los blancos de la dopamina se parece más a una **suma**: con
menos neuronas, menos dopamina liberada. Por eso se compara con una lectura sumada.

### 2. Qué es

`sentidos` suma las sorpresas de las dopamina presentes (pesadas por sus unidades, si están
atenuadas) y divide por **4**, las de un circuito sano:

| dopamina | promedio (el modelo de siempre) | suma |
|---|---|---|
| las 4 sanas | (d1 + d2 + d3 + d4) / 4 | (d1 + d2 + d3 + d4) / 4: **lo mismo** |
| 3 vivas | (d1 + d2 + d3) / 3 | (d1 + d2 + d3) / 4: tres cuartos |
| 1 viva | d1 | d1 / 4 |
| ninguna | nadie aprende | nadie aprende |

**Por qué así y no de otra forma (el agua):** con las cuatro vivas la suma da exactamente lo
mismo que el promedio, así que el circuito sano es idéntico bit a bit en los dos modelos, y
también sus pesos entrenados. Lo único que cambia es qué pasa al lesionar. Una suma sin
dividir por 4 haría que el circuito sano aprendiera cuatro veces más rápido, y la
comparación mezclaría dos cosas. `sentidos` sigue sin conocer las lesiones: conoce el
diseño del circuito (que tiene 4 dopamina), no cuáles faltan.

La lectura es parte del modelo (`Tarea.lectura`), no una constante suelta. Los archivos de
una corrida con la suma llevan `_suma` en el nombre (`resultados_semillas_suma.csv`) y el
informe lo dice en su primera línea, para que nunca se confunda con el modelo de siempre.

### 3. Lo que se espera, escrito antes de correr

- **S1.** Sin una dopamina, aprender es más lento (la señal es 3/4): la lesión sola de cada
  dopamina en "ensayos hasta aprender" pasa a ser firme, en las veinte semillas.
- **S2.** En la ganancia final, la dopamina **sigue casi invisible** región por región: la
  causa del hallazgo 2 de la parte 2 (sin reloj, aprender daña; Shapley promedia esos
  circuitos con los completos) no depende de la lectura.
- **S3.** "Se cae de golpe" se vuelve **de a poco** en la velocidad de aprender: los ensayos
  hasta aprender crecen al quitar cada dopamina. En la ganancia final, con una sola viva,
  queda bajo el 93 % de la de cuatro (con el promedio, sobre el 93 %).
- **S4.** La redundancia de orden 4 se debilita: la interacción de las cuatro dopamina
  juntas en la ganancia queda más cerca de 0 que con el promedio (−0,037 a −0,185).
- **S5.** "Lo aprendido se mantiene sin dopamina" (parte 2, hallazgo 10) **no cambia**:
  después de aprender, la lectura no importa si no hay dopamina.

### 4. Lo que se corre

`circuito semillas 20 12 suma`: las 4.096 lesiones de todo o nada antes y después de
aprender, en las mismas 20 semillas (163.840 experimentos, unos 25 minutos en el PC).
Escribe `resultados_semillas_suma.csv` y `shapley_semillas_suma.csv`. `grupos` y `owen` lo
leen sin cambios, porque tiene el mismo formato.

Las lesiones parciales con la suma (`parciales 20 12 suma`, `atenuadas 20 12 suma`) quedan
listas en el código, pero no son parte de esta etapa: primero, todo o nada.

### 5. Lo que se verificó

| qué | resultado |
|---|---|
| lo de antes | `muestra`, `357`, `parciales muestra` y `atenuadas muestra` dan lo mismo bit a bit que sus referencias |
| `parciales controles` | los 11 en verdadero: los 8 de antes y tres de la suma. 9: el circuito sano da lo mismo que con el promedio, antes y después de aprender. 10: sin ninguna dopamina, lo mismo que con el promedio. 11: sin una dopamina (cada una de las 4), algo distinto |
| `todo 2 suma` (una semilla, en la nube) | huella `7640677035559929524`, en `corrida_suma_1/`. En las 8.192 lesiones de esa semilla: las 512 máscaras con las cuatro dopamina y las 512 sin ninguna dan **la misma huella** que con el promedio; las 7.168 con 1 a 3 dopamina dan otra. La suma cambia solo lo que tiene que cambiar |

Con una semilla no se afirma nada de S1 a S5; eso lo dice la corrida de veinte, abajo.
| `semillas 20 12 suma` (PC del autor) | 163.840 experimentos en 11 min 28 s con 12 trabajadores (la de promedio tardó 27 min porque usó 4). Huella de la semilla 0 `7640677035559929524`, la misma que en la nube; huella de todo `14007126937385208604`. Owen igual a la referencia en Python (3.840 filas, diferencia 0). Está en `corrida_suma/` |
| las 5.120 máscaras sin dopamina después de aprender | la misma huella que con el promedio, en las veinte semillas |
| grupos como jugadores | el Shapley del grupo dopamina es el mismo que con el promedio (0,083 a 0,193): con grupos, la dopamina está entera o no está, y en esos dos casos las lecturas coinciden |

### 6. Resultados (veinte semillas), contra lo que se esperaba

Comparación con `corrida_20/` (el promedio, las mismas semillas). Los números salen de
`informe_suma_20.txt`, `informe_grupos_suma.txt`, `informe_owen_suma.txt` y de comparar los
dos `resultados_semillas*.csv`.

**S1, en parte.** Sin una dopamina, aprender nunca es más rápido y en promedio es más
lento (de 2,2 a 3,9 ensayos más según cuál falte; con el promedio, de 0,05 a 0,35). Pero
**no es firme**: en 8 a 11 de las 20 semillas tarda lo mismo, porque esas aprenden en pocos
ensayos y la señal a 3/4 no alcanza a mover el ensayo en que se cruza el criterio. La
predicción de "en las veinte" fue demasiado fuerte.

**S2, no.** Se esperaba que la dopamina siguiera invisible región por región en la
ganancia. Con la suma, cada dopamina recibe un Shapley chico pero positivo (media 0,015 a
0,017; dos de las cuatro son firmes) y la suma de las cuatro pasa a ser positiva en 19 de 20
(-0,018 a 0,101; con el promedio, -0,088 a 0,010). Sigue viendo menos de un cuarto de lo que
hace la lesión del grupo (0,403 a 0,642, igual que antes), así que la causa principal sí se
mantiene: sin reloj, aprender daña, y Shapley promedia esos circuitos con los completos. Lo
que cambió es que, al sumar, cada dopamina aporta algo propio (velocidad de aprendizaje), y
eso Shapley sí lo ve.

**S3, sí, y más fuerte de lo esperado.** Con todo lo demás vivo:

| dopamina vivas | ensayos hasta aprender (promedio → suma) | ganancia (promedio → suma) |
|---|---|---|
| 4 | 7,5 → 7,5 | 0,843 → 0,843 |
| 3 | 7,7 → 10,2 | 0,844 → 0,800 |
| 2 | 7,8 → 17,6 | 0,844 → 0,721 |
| 1 | 7,7 → 59,1 | 0,841 → 0,493 |
| 0 | nunca → nunca | 0,332 → 0,332 |

Con una sola viva, la ganancia queda entre el 41 % y el 72 % de la de cuatro (media 59 %),
bajo el 93 % en las veinte semillas. Con el promedio, entre el 94 % y el 107 %. **"La
dopamina se cae de golpe" (hallazgo 11 de la parte 2) es de la lectura promedio, no del
circuito**: con la suma la caída es de a poco.

**S4, más allá de lo esperado.** Se esperaba que la interacción de orden 4 de la dopamina
se acercara a 0. Cambió de signo: con la suma es positiva en 18 de 20 semillas (media
0,098, de -0,125 a 0,229); con el promedio era negativa en las veinte (media -0,132). Con el
promedio, las cuatro eran **redundantes** (con una basta); con la suma se **complementan**
(cada una que se agrega ayuda más cuando ya están las otras, porque la señal crece y el
aprendizaje alcanza a terminar en los 200 ensayos). Las parejas siguen casi en 0 (media de
las 6 entre -0,033 y 0,017).

**S5, sí, por construcción.** Después de aprender, sin ninguna dopamina, las 5.120 máscaras
dan la misma huella con las dos lecturas, y quitar las cuatro cambia la ganancia a lo más en
0,090, como antes.

**Owen.** Las cuatro dopamina siguen firmes con Owen en la ganancia (0,032 a 0,034 de media,
casi lo mismo que con el promedio), y ahora también por región en la precisión (las cuatro
firmes con Shapley por región: 0,019 a 0,025).

#### Lo que queda

- **La redundancia de la dopamina en este circuito depende de cómo se lee su señal.** Con el
  promedio, es redundante de orden 4 y se cae de golpe; con la suma, sus partes se
  complementan y cae de a poco. Los dos resultados vienen del mismo circuito sano, idéntico
  bit a bit; lo único que cambió es lo que pasa al lesionar. Un mapa por lesiones de la
  dopamina dice tanto de la lectura que se supuso como del circuito.
- Lo que no cambia: la lesión del grupo, el Shapley del grupo, que la dopamina necesita a
  los relojes y que lo aprendido se mantiene sin ella.
- Para el cerebro: la pérdida de neuronas de dopamina (en el Parkinson, los síntomas motores
  aparecen recién con una gran parte perdida) se parece más a "se cae de golpe" que a "de a
  poco". En este modelo, eso sale con el promedio (una señal que se compensa sola) y no con
  la suma. No es una prueba, pero sugiere que el sistema real compensa la señal de alguna
  forma, y es un ejemplo de cómo la lectura cambia la conclusión.

# Parte 4. Lesiones parciales: diseño, verificación y resultados

*(Antes `DISENO_PARCIALES.md`.)*

Sigue a parte 2 (el estudio de todo o nada, terminado) y no cambia nada
de lo que ya está medido. Criterio de siempre: "agua, no bebida".

Todo del 19-12-2026: diseñado, construido, verificado y corrido con veinte individuos en el
PC, en dos formas de lesión parcial. Las predicciones se escribieron antes de correr.

| | dónde |
|---|---|
| qué es una lesión parcial, y las decisiones | secciones 0 a 1 |
| las preguntas y lo que se esperaba | sección 2 |
| los experimentos, el código y los pasos, con lo que se verificó | secciones 4 a 6 |
| **los resultados de la forma intermitente** (y la muerte en el ensayo k) | **sección 9** |
| **la forma atenuada, con sus resultados** | **sección 10** |
| lo que queda para después | secciones 8 y 10.4 |

### 0. En una página

Hasta ahora una región estaba viva o no existía. En un paciente o en un animal casi
nunca es así: la lesión deja parte del tejido, o la región se pierde de a poco, o se
pierde cuando lo aprendido ya está aprendido. Esta etapa agrega dos ejes:

- **Salud:** cada región queda a 4/4, 3/4, 2/4, 1/4 o 0/4. Con 4/4 es la región de siempre;
  con 0/4, la lesión de siempre. Hay dos formas: **intermitente** (funciona en una fracción
  de los pasos; secciones 1 a 9) y **atenuada** (funciona siempre, con una fracción de sus
  unidades; sección 10).
- **Tiempo:** una región puede morir en el ensayo k del aprendizaje.

Con eso se responden cuatro preguntas nuevas (sección 2), con tres familias de experimentos
(sección 4): 10.872 por individuo con la forma intermitente y 10.792 con la atenuada, unos
25 minutos cada una con veinte individuos en el PC. Se hizo en 7 pasos, cada uno con su
prueba (sección 6).

Las tres decisiones de diseño (marcadas **[decidir]** más abajo) se tomaron el mismo día
por "el camino del agua": la forma intermitente primero, los niveles como dato (cuartos) y
Shapley solo a 2/4.

### 0.1 Agua y bebida en este diseño

Las dos quitan la sed: cualquiera de las dos versiones "funcionaría" hoy. La bebida es la
que obliga a parchar después.

| decisión | agua (de fondo) | bebida (parche) |
|---|---|---|
| qué es "a medias" | intermitente: una sola regla para las 12 regiones, sin tocar el modelo ya medido | atenuada: obliga a cambiar el promedio de la dopamina (y con eso, todo lo medido) o a inventar una excepción para el actor |
| quién decide si participa | una función pura de (semilla, región, paso): no mueve ningún dado | `rand()`: corre el azar de la región y ya nada se puede comparar bit a bit |
| cómo se entera `sentidos` | por los canales (la dopamina dice "no estuve"; la muerta cierra su canal) | darle a `sentidos` la tabla de salud, o esperar con un tiempo límite |
| los niveles | el número de niveles es un dato (`niveles() = 4`): pasar a octavos es cambiar un número | los cuartos repartidos por todo el código |
| el Shapley de P1 | el mismo Shapley de siempre, con el nivel de "lesionada" como dato | una copia de la función para el caso a 2/4 |
| lo que el lenguaje no tiene | se pide en SCAR Nous (como `eprint`) | se rodea aquí |

Cuartos u octavos, y Shapley solo a 2/4 o en tres niveles, no son agua ni bebida: son
cuánto se mide ahora. Con los niveles y el nivel de "lesionada" como datos, medir más
después es correr de nuevo, no reescribir.

Una advertencia honesta: la forma atenuada, bien hecha, también es agua. Habría que
modelar cada región como una población de unidades y quitarle unidades. Así se hizo después
(sección 10): la tabla de arriba describe la atenuada mal hecha, la que cambia el promedio
de la dopamina; la de la sección 10 no lo cambia.

### 1. Qué es una lesión parcial

#### 1.1 Las dos formas posibles

**(a) Intermitente: la región funciona en una fracción de los pasos. [recomendada]**
En cada paso, una región con salud s/4 participa con probabilidad s/4. En un paso en que
no participa, su salida falla: no responde, no aprende y no usa su azar. La entrada le
sigue llegando, así que no pierde la cuenta de lo que pasa.

**(b) Atenuada: la región funciona siempre, pero más débil.** La salida se multiplica por
s/4.

**[decidir 1, decidido: (a) primero]** Recomiendo (a). Las razones:

1. **Es una sola regla para las cuatro clases de región.** Con (b), "la mitad de un actor"
   no tiene un significado claro, porque su salida es lamer o no lamer. Y la dopamina se
   promedia entre las que están vivas, así que una dopamina atenuada no se puede
   distinguir de una sana a menos que se cambie cómo se promedia. Cambiar eso cambiaría
   el modelo ya medido.
2. **Los dos extremos son exactos.** Con 4/4 la región no tira ningún dado de más, así que
   el circuito da lo mismo bit a bit que hoy. Con 0/4 la región no nace, y es la lesión de
   siempre; a 1/4 ya se ve qué tan cerca queda de eso. Con (b), 0/4 sería una región que existe y aprende pero no se oye.
3. **Tiene una lectura biológica.** Se parece a una región con fallas de conducción o con
   neuronas que se disparan de forma irregular. La forma (b) se parece más a perder
   neuronas, pero en este modelo, con la dopamina promediada, perder neuronas de una
   población casi no cambia la señal. Eso ya lo muestra el hallazgo 11 de la parte 2.

(b) se hizo después, como población de unidades: sección 10.

#### 1.2 La regla exacta, región por región

"Participa en el paso n" lo decide la propia región con una función pura de (semilla del
individuo, bit de la región, n), sin usar `rand()`. Así el azar de la región, el ruido de
la dopamina y las lamidas del actor no se mueven por decidir si participa. Con salud 4/4 la
función ni se llama.

| región | cuando no participa en un paso |
|---|---|
| `reloj` | manda la línea de tiempo en ceros (es lo mismo que si no existiera ese paso) |
| `valor` | responde 0.0. Aprende de la sorpresa del paso n solo si participó en n − 1 y en n: esa sorpresa usa lo que predijo en los dos pasos (ver 1.3) |
| `dopamina` | responde "no estuve" y no tira su dado de ruido. Igual anota el valor de ese paso (`antes`), para que su sorpresa siguiente no salga inflada. Se queda fuera del promedio de ese paso; si ninguna participa, ese paso nadie aprende (como hoy sin dopamina) |
| `actor` | no lame y no tira su dado. La sorpresa del paso n juzga lo que hizo en n − 1: si en n − 1 no participó, anotó que no lamió y el crédito sale 0; si participó, aprende aunque en n no participe |

El único cambio de forma es la respuesta de la dopamina: pasa de `f32` a
`Sorpresa { d: f32, estuvo: bool }`. `sentidos` sigue sin conocer la salud de nadie: suma
lo que llega y cuenta a las que estuvieron.

La regla de fondo: **una región aprende de una sorpresa solo si esa sorpresa se calculó
con lo que ella hizo.**

#### 1.3 Un error que se encontró al construirlo (19-12-2026)

La primera versión hacía que una región de valor aprendiera en todos los pasos en que
participaba, aunque no hubiera participado en el anterior. Con una semilla, `valor_3` a 3/4
llevó la ganancia a −0,25, peor que sin la región (0,89). Mirando paso a paso
(`circuito parciales ver 4 3`), los valores llegaban a 1,8 millones en el ensayo 200: su
propia ausencia inflaba la sorpresa, la región subía sus pesos, y la ausencia siguiente
la inflaba más. No era un hallazgo, era un error de la regla. Con la regla de arriba,
los valores quedan cerca de 1 en todos los niveles.

Para que no vuelva a pasar sin que se note, hay un control de estabilidad (paso 1): con
cada región y cada grupo a cada salud intermedia, ningún valor ni ninguna sorpresa puede
pasar de 5 en los 200 ensayos (en el circuito sano, el mayor es 1,449).

#### 1.4 Morir en el ensayo k

Una región con `muere_en = k` funciona normal y, al empezar el ensayo k+1 del
aprendizaje, cierra sus canales de salida y termina. `sentidos` lo descubre igual que
descubre las lesiones al nacer: el canal le llega cerrado. Desde ahí la saca de su lista
de vivas y deja de hablarle. Sus pesos finales quedan como estaban al empezar, igual que
los de una región que nunca nació.

- `muere_en = 0`: nace, late y muere antes del primer paso. Tiene que dar lo mismo, bit a
  bit, que la región lesionada de hoy. Es la prueba del mecanismo.
- `muere_en = -1`: no muere. Es la región de hoy.
- Solo en el momento "antes de aprender" (200 ensayos), con k ∈ {10, 25, 50, 100, 150}.

### 2. Las preguntas

Cada una con lo que espero y por qué, escrito antes de correr nada. Si el resultado sale
distinto, se dice tal cual.

**P1, metodológica: ¿el mapa de Shapley sobrevive a lesiones incompletas?** En la clínica
las lesiones casi nunca son completas. Se calcula Shapley con las 4.096 combinaciones, pero
"lesionada" ahora quiere decir "a 2/4" en vez de "a 0/4", y se compara con el Shapley de
siempre (ya está en `corrida_20`).
- Se mide: la correlación de rangos (Spearman) entre los dos mapas, por medida y por
  individuo; qué regiones siguen siendo firmes; la suma de las cuatro dopamina; y la
  lesión sola a 2/4 contra la lesión sola a 0/4.
- Espero: el orden se mantiene en la ganancia (ρ > 0,8, con `reloj_luz` y los actores
  arriba), todo se achica y la dopamina se vuelve todavía más invisible. Tres dopamina
  sanas tapan a una intermitente aún mejor que a una muerta.

**P2, biológica: ¿qué daña más, perder dopaminas enteras o que todas queden a medias?**
Es la pregunta con forma de Parkinson, con el mismo daño total: n dopaminas a 0/4 (las
demás sanas) contra las cuatro a (4−n)/4, para n = 1, 2, 3. Para las enteras se promedian
todas las formas de elegir las n. Se hace lo mismo con las cuatro valor, como contraste.
- Se mide: la diferencia, individuo por individuo, en la ganancia y en los ensayos hasta
  aprender; es firme si tiene el mismo signo en los veinte y la media está lejos de 0.
- Espero, para la dopamina: con n = 3, el daño repartido es peor. Con una entera viva,
  siempre hay sorpresa. Con las cuatro a 1/4, en un 32 % de los pasos no participa
  ninguna ((3/4)^4) y ese paso no se aprende. Con n = 1 no espero diferencia (0,4 % de
  pasos sin nadie).
- Espero, para las valor: lo contrario cuando entre las enteras está `valor_3`, la única
  que ve el paso 19. Perderla entera borra esa hora; dejarla intermitente no.

**P3: ¿cómo cae cada región, de a poco o de golpe?** Es la curva dosis-respuesta de cada
región sola, con las demás sanas, de 4/4 a 0/4.
- Se mide la forma de la curva: **de golpe** si un solo escalón de 1/4 se lleva más del
  70 % de la caída total, **gradual** si ningún escalón pasa del 40 %, e **intermedia** en
  el resto. También se marca si la curva no es monótona.
- Espero: `reloj_luz` cae de forma gradual en la precisión (una línea de tiempo con huecos
  se aprende peor, pero se aprende), una dopamina o un actor sola da una meseta (las
  otras la cubren), y `valor_3` es gradual en la precisión.

**P4: ¿hasta cuándo hace falta cada región?** Una región, o un grupo entero, muere en el
ensayo k del aprendizaje.
- Se mide: k*, el primer k desde el que la ganancia queda a menos del 10 % del camino
  entre "lesionada desde el principio" y "sana", y es firme en los veinte individuos.
- Espero: la dopamina (el grupo) tiene k* antes de 200, porque hace falta para aprender y
  no para mantener (hallazgo 10 de la parte 2, ahora medido en el tiempo). `reloj_luz` no
  tiene k*: los actores leen la hora para lamer, así que hace falta hasta el final. Los
  actores tampoco tienen k*, como grupo.

### 3. Lo que no cambia

- El modelo, la tarea, las medidas, las semillas y las huellas de parte 2.
- `sentidos` no conoce la máscara ni la salud: descubre quién nace y quién muere por los
  canales.
- Con salud 4/4 y sin muerte, todo sale bit a bit igual que hoy. Esa es la primera prueba
  de cada paso.

### 4. Los experimentos

Por individuo:

| familia | qué | cuántos |
|---|---|---:|
| **R, rejilla por grupo** | cada grupo con todas las combinaciones de salud de sus regiones (5 niveles cada una) y los otros grupos sanos, antes y después de aprender: dopamina 5⁴, valor 5⁴, relojes 5², actores 5² | 2.600 |
| **S, Shapley a 2/4** | las 4.096 máscaras con "lesionada" a 2/4, antes y después de aprender | 8.192 |
| **M, muerte en k** | cada región sola y cada grupo entero muere en k ∈ {10, 25, 50, 100, 150}, antes de aprender | 80 |
| | **total** | **10.872** |

- La rejilla R ya contiene la curva de cada región sola (P3) y todas las comparaciones de
  P2. Para n dopaminas enteras contra las cuatro a (4−n)/4 no hace falta nada aparte.
- El circuito sano aparece varias veces (una por rejilla y momento) y en S. Todas esas
  copias tienen que dar la misma huella: es un control gratis.
- Para P4, "lesionada desde el principio" sale de `corrida_20`, y también la prueba con
  `muere_en = 0`.

**Costo (corregido el 19-12-2026, después de medirlo):** la primera cuenta, 36 minutos, estaba
mal. Suponía que cada experimento cuesta lo mismo que en `semillas`, pero ahí el circuito
lesionado tiene en promedio 6 regiones vivas, y aquí casi siempre nacen las 12 (en la
familia S, "lesionada" es a 2/4, no muerta). Medido en la nube con 2 trabajadores: una
semilla de `parciales` tardó 10 min 22 s, y una de `todo`, 3 min 26 s (unas 3 veces más
por semilla). En el PC, una semilla de `semillas` tarda unos 82 s con 4 trabajadores, así
que 20 semillas de `parciales` serían unos 80 minutos con 4 trabajadores, y menos con más
(el Ryzen 5 5600X tiene 6 núcleos y 12 hilos; la huella no depende de cuántos trabajadores
haya). **Medido: 25 min 06 s con 12 trabajadores.**

**[decidir 2, decidido] Niveles: cuartos (5 niveles), con el número de niveles como dato.** Más niveles hacen crecer la rejilla de la
dopamina como n⁴: con octavos serían 9⁴ = 6.561 por momento, y el total pasaría de dos
horas. Recomiendo cuartos ahora; si una curva lo pide, se afina solo esa.

**[decidir 3, decidido] El Shapley de P1, solo a 2/4.** Con 1/4 y 3/4 serían 16.384 experimentos más
por individuo (más de una hora en total). Recomiendo solo 2/4: con eso ya se ve si el mapa
cambia. Los otros niveles quedan para después, solo si hace falta.

### 5. Qué se escribe

- **`circuito.scar`:** el circuito recibe una `Lesion` (salud y muerte de las 12 regiones,
  y la forma) en vez de una máscara. `armar(mascara, ...)` arma la `Lesion` de siempre (4/4
  o 0/4, sin muerte), así que los modos que ya existen no cambian. Los modos nuevos:
  - `parciales controles`: los 8 controles (solo con el binario);
  - `parciales muestra` y `atenuadas muestra`: 8 y 5 experimentos, para comparar el
    intérprete con el binario;
  - `parciales N TRAB` (familias R, S y M, intermitentes; escribe `parciales.csv`) y
    `atenuadas N TRAB` (familias R y S, atenuadas; escribe `atenuadas.csv`), con el aviso
    de avance y la huella de todo;
  - `parciales ver BIT SALUD [atenuada]`: el valor, la sorpresa y las lamidas paso a paso de
    algunos ensayos, con una región a esa salud. Es para mirar por dentro cuando un número
    sorprende (así se encontró el error de 1.3).
- **`parciales.csv` y `atenuadas.csv`:** semilla, familia, momento, las 12 saludes, las 12
  muertes, la huella y las 8 medidas. La familia dice la forma (`R_...`, `S` y `M`, o
  `Ra_...` y `Sa`). Con veinte individuos, unos 40 MB cada uno, en `corrida_parciales/` y
  `corrida_atenuadas/`.
- **`parciales.scar`:** lee uno de los dos CSV y `corrida_20/resultados_semillas.csv` (como
  `grupos` y `owen`, sin correr experimentos), responde P1 a P4 (P4 solo con la forma
  intermitente) con el criterio de "firme" de siempre, y escribe el informe en la salida y
  todos sus números en `analisis_parciales.csv`. No mezcla las dos formas.
- **`parciales.py` y `comparar_parciales.py`:** el mismo análisis, escrito por separado en
  Python, y el script que compara los dos `analisis_parciales*.csv` número por número.

Para correrlo:

```bash
./circuito parciales controles
mkdir -p corrida_parciales && cd corrida_parciales
../circuito parciales 20 12 > informe_corrida.txt
../parciales parciales.csv ../corrida_20/resultados_semillas.csv > informe_parciales.txt
python3 ../parciales.py parciales.csv ../corrida_20/resultados_semillas.csv && python3 ../comparar_parciales.py analisis_parciales.csv analisis_parciales_referencia.csv
```

(Con la forma atenuada: `atenuadas 20 12` y `atenuadas.csv`, en `corrida_atenuadas/`.)

### 6. Paso a paso

Cada paso terminó con su prueba en verde antes de seguir. Los siete están hechos.

1. **La salud (intermitencia).** Se agregan `Lesion`, la función de participación y la
   regla de la tabla 1.2, y la dopamina pasa a responder con `Sorpresa`.
   - Prueba: `muestra`, `357` y `todo` dan lo mismo bit a bit que sus referencias (salud
     4/4).
   - Prueba: para varias máscaras, armarlas como `Lesion` con salud 0/4 da la misma huella
     que la máscara (el armado nuevo respeta el viejo).
   - Prueba: la fracción de pasos en que participa una región a s/4 es la del azar. Cada
     fracción sale de 7.525 pasos; con 720 fracciones (20 semillas, 12 regiones, 3 niveles),
     la mayor desviación tiene que quedar bajo 4,5 desviaciones estándar de una binomial, y
     el promedio a menos de 0,002 de s/4. (El primer umbral, ±1 % para cada una, estaba mal
     puesto: la mayor de 720 fracciones se aleja más que eso por puro azar.)
   - Prueba: estabilidad (1.3).
2. **La muerte en el ensayo k.** La región cierra su salida al llegar a k; `sentidos` la
   saca de la lista al encontrar el canal cerrado.
   - Prueba: `muere_en = 0` da la misma huella que la máscara, para cada región y para
     cada grupo.
   - Prueba: `muere_en = -1` da la de siempre.
   - Prueba: una región que muere en el ensayo 100 da las mismas sorpresas que la sana en
     los ensayos 1 a 100 (huella parcial).
3. **`parciales muestra`.** Ocho experimentos (el circuito sano, una dopamina a 2/4,
   `reloj_luz` a 1/4, las cuatro dopamina a 1/4, la dopamina muriendo en el 50, `reloj_luz`
   muriendo en el 25, `valor_3` a 2/4 después de aprender y los dos actores a 3/4 y 1/4). Se guarda `muestra_parciales_referencia.txt` y se compara en los dos backends
   (lo agrega `probar_circuito.sh`).
4. **`parciales [N]`.** Las familias R, S y M, el CSV, el aviso de avance y la huella de
   todo.
   - Prueba: todas las copias del circuito sano dan la misma huella, y es la de `todo`
     (comprobado en la semilla 0, en los dos momentos).
   - Prueba: la semilla 0 da la misma huella con 2 y con 4 trabajadores.
   - Prueba: una semilla en la nube contra la misma en el PC.
5. **`parciales.scar`, el análisis.**
   - Prueba: el Shapley a 2/4 suma lo que va de "todas a 2/4" a "todas sanas" (es el
     control de eficiencia de siempre, con el otro extremo).
   - Prueba: los números de P1 a P4 coinciden con `parciales.py` a 1e-6 (salió con
     diferencia 0).
6. **La corrida de veinte individuos en el PC.** 25 min 06 s, con la huella anotada en la
   sección 6 de parte 2 y la semilla 0 idéntica a la de la nube.
7. **Contarlo.** Los resultados de P1 a P4, con lo que se sostuvo y lo que no, aquí
   (sección 9), en el README y en el informe en Word.

#### Lo que se verificó (19-12-2026, una semilla, en la nube, antes de la corrida de veinte)

(Después, con la forma atenuada, los controles pasaron a ser 8: 10.5.)

| qué | resultado |
|---|---|
| lo de siempre | `muestra`, `357` y `todo` dan lo mismo bit a bit que sus referencias (`todo`: el mismo `resultados.csv`) |
| `parciales controles` | los 6 en verdadero: participación (mayor z = 3,73 en 720 fracciones), morir en el ensayo 0 = lesión (32 casos, huella y medidas), salud 0 = lesión, morir en el ensayo 100 = sana hasta el 100 (dopamina y actor_1), estabilidad (mayor 2,267 en 48 casos; el sano, 1,449), Lesion sana = máscara completa |
| `parciales muestra` | igual en el intérprete y en el binario (`muestra_parciales_referencia.txt`) |
| `parciales 1 2` y `parciales 1 4` | huella `7669143772162428390` con 2 y con 4 trabajadores, y el mismo `parciales.csv` bit a bit; las 10 copias del circuito sano dan la misma huella |
| `parciales` (el análisis) | Shapley a 2/4 cumple eficiencia; los 312 números de `analisis_parciales.csv` coinciden con `parciales.py` (diferencia máxima 0 a 9 decimales) |

### 7. Lo que puede salir mal, y qué se hace

- **Que la intermitencia desordene el azar.** Por eso la participación no usa `rand()`: es
  una función pura y no mueve los dados de nadie. Se prueba en el paso 1 con la salud
  4/4.
- **Que `sentidos` cuelgue esperando a una región muerta.** Un canal cerrado devuelve
  `None` al instante. Si se cuelga, es un error del paso 2 y se arregla ahí, no con un
  tiempo de espera.
- **Que con 2/4 el Shapley no muestre nada.** Eso también es una respuesta a P1, y se
  informa así.
- **Que una pregunta necesite algo que SCAR Nous no tiene.** Se anota y se pide en el
  lenguaje, como con `eprint`; no se rodea aquí.

### 8. Lo que queda fuera de esta etapa

- ~~La lesión atenuada (1.1 b)~~: hecha, en la sección 10.
- La dopamina sumada en vez de promediada (10.4).
- El valor de Aumann-Shapley: el reparto para jugadores con nivel continuo, el pariente de
  los "gradientes integrados" en IA. Se puede sacar en parte de la rejilla R.
- Muerte después de aprender, y recuperación (una región que vuelve).
- Más niveles (octavos) donde una curva lo pida.

### 9. Resultados con veinte individuos (19-12-2026)

Corrida en el PC: `circuito parciales 20 12`, 217.440 experimentos en 25 min 06 s.
Huella de todo `18390863751038845668`; la semilla 0 da `7669143772162428390`, la misma que
en la nube, y sus 10.872 filas son idénticas bit a bit a `corrida_parciales_1/`. Las 200
copias del circuito sano dan la misma huella. Los 6.240 números del análisis coinciden con
`parciales.py` (diferencia 0 a 9 decimales). "Firme" es lo de siempre: el mismo signo en las
veinte semillas y la media a más de dos errores estándar de 0.

#### Lo que se esperaba y lo que salió

| | se esperaba | salió |
|---|---|---|
| P1 | el orden del mapa se mantiene (Spearman > 0,8) y la dopamina se vuelve más invisible | **no se mantiene**: Spearman medio 0,57 en la ganancia antes de aprender (mínimo 0,07). La dopamina sí se esconde más, pero por otra razón: con las cuatro a 2/4, la ganancia casi no cambia (0,015, contra 0,512 con las cuatro muertas), así que no hay nada que repartirle |
| P2, dopamina | con n = 3, el daño repartido es peor | **en la dirección esperada, pero no firme**: −0,061 de ganancia, peor en 19 de las 20 semillas (en una, +0,024) |
| P2, valor | perder `valor_3` entera es peor que repartir el daño | **no**: la ganancia final queda igual. Lo que cambia es la velocidad: con las cuatro a 1/4 se tarda en aprender 79,8 ensayos en promedio, contra 17,4 con tres muertas (más lento en 19 de 20, no firme) |
| P3 | `reloj_luz` gradual; una dopamina o un actor solos, meseta; `valor_3` gradual en la precisión | **sí** para `reloj_luz` en la ganancia (0,843 → 0,640 → 0,470 → 0,173 → 0,081, gradual), para las dopamina (sin efecto) y para los actores en la precisión. En la precisión, `reloj_luz` pierde más de la mitad con el primer cuarto (0,575 → 0,250). `valor_3` cae hasta 0,023, sin subir en el camino. Y lo que no se esperaba: el hallazgo 1 de abajo |
| P4 | la dopamina deja de hacer falta antes de terminar de aprender; `reloj_luz` y los actores hacen falta siempre | **sí**: si la dopamina muere en el ensayo 150, se recupera el 94 % (en el 100, el 76 %, con una pérdida firme de 0,121); `reloj_luz` y los actores, nunca. Y lo que no se esperaba: el hallazgo 2 de abajo |

#### Lo nuevo

1. **Una región que falla a ratos puede dañar más que una que falta.** `valor_4` a 2/4 deja
   la precisión temporal en 0,233; muerta, en 0,396. Es peor a medias en las 20 semillas
   (diferencia media −0,163, firme). Es justamente la región cuyo trabajo de verdad es menor:
   ve el paso 20, donde el valor ya es casi 0 (parte 2, hallazgo 8). Cuando funciona casi
   no aporta; cuando funciona a ratos, mete ruido en la sorpresa de todos. `valor_1` y
   `valor_2` van en la misma dirección (peores a medias en 17 y 15 de 20), sin ser firmes.
   `valor_3`, la que sí hace falta, es al revés: muerta es peor que a medias.
2. **Perder un actor tarde es peor que no haberlo tenido nunca.** Si `actor_1` falta desde el
   principio, la ganancia queda en 0,831: `actor_2` aprende la tarea. Si muere en el ensayo
   150, queda en 0,466: peor que desde el principio en 19 de 20 semillas y en ninguna mejor
   (diferencia media −0,365). El otro actor solo aprende si tiene que hacerlo desde el
   principio; si el primero ya hacía el trabajo, el segundo no aprendió y, al quedar solo,
   no sabe. Con `actor_2`, lo mismo y más débil (peor en 15 de 20 en el ensayo 150). Es la
   forma más simple de una idea conocida en neurología: la misma lesión no tiene las mismas
   consecuencias según cuándo ocurre.
3. **El mapa con lesiones incompletas mezcla "hace falta" con "estorba cuando falla".** Con
   "lesionada" a 2/4, en la precisión antes de aprender, el Shapley de `valor_4` sube de
   0,016 a 0,084 (más de cinco veces), por el hallazgo 1. Al mismo tiempo, los dos actores
   dejan de ser firmes en la ganancia (son redundantes: uno a medias lo cubre el otro sano).
   Solo `reloj_luz`, que no tiene a nadie que la reemplace, sigue firme en todo.

#### Cuidado al leerlo

- Todo esto es para lesiones **intermitentes** (1.1 a). Con la forma atenuada (sección 10)
  el hallazgo 1 desaparece: viene de que la salida falla por completo en algunos pasos.
- El Spearman de P1 se calcula sobre 12 regiones, varias con Shapley cerca de 0 en los dos
  mapas; ahí el orden es casi ruido, y eso baja la correlación. Lo que no depende de eso:
  qué regiones son firmes en cada mapa y el salto de `valor_4`.
- "Peor en 19 de 20, pero no firme" es lo que el criterio de siempre dice: no alcanza. Se
  informa como tendencia, no como resultado.

### 10. La lesión atenuada (19-12-2026)

La pregunta que deja la sección 9: ¿"una región que falla a ratos daña más que una que
falta" depende de que falle **a ratos**? Para saberlo, la misma rejilla y el mismo Shapley
con la otra forma de lesión parcial.

#### 10.1 Qué es

Una región atenuada es una **población a la que le quedan s de 4 unidades**. Funciona en
todos los pasos, pero lo que aporta a los demás vale s/4 de lo normal, y aprende con el
gradiente de ese aporte (la misma regla de siempre, sobre una señal más débil).

| región | atenuada a s/4 |
|---|---|
| `reloj` | la línea de tiempo vale s/4 en vez de 1.0 |
| `valor` | responde s/4 por su estimación, y su paso de aprendizaje es s/4 del de siempre (el gradiente de lo que aporta) |
| `dopamina` | su sorpresa viaja con un peso s/4, y `sentidos` promedia las dopamina pesándolas por eso |
| `actor` | lo aprendido empuja s/4 (p = sigmoide(s/4 · w·x + b); el sesgo no cambia) y aprende con el gradiente de eso |

Con 4/4, todas las multiplicaciones son por 1.0 (exactas), así que el circuito da lo mismo
bit a bit que antes; con 0/4, la región no nace. Se comprueba (controles 7 y 8).

**Lo que esta forma no cambia, a propósito: el promedio de la dopamina.** El modelo ya
medido promedia las sorpresas de las dopamina vivas, en vez de sumarlas. Con el promedio
pesado, una población de dopamina atenuada da la misma sorpresa media que una sana (solo
cambia cuánto pesa el ruido de cada una). Es la razón de fondo de "una sola dopamina
sostiene casi todo" (parte 2, hallazgo 11). Cambiar el promedio por una suma sería otro
modelo, con otros resultados en todo lo anterior; queda anotado como su propia pregunta
(10.4), no como un ajuste de este.

**El agua y la bebida aquí:** el aporte viaja en los mensajes (la dopamina dice cuánto
pesa), `sentidos` sigue sin conocer la salud de nadie, y la forma de la lesión queda escrita
en los datos: las familias se llaman `Ra_...` y `Sa` en `atenuadas.csv`, y el análisis
rehúsa mezclar las dos formas.

#### 10.2 Los experimentos

`circuito atenuadas N TRAB`: las familias R (2.600) y S (8.192) con la lesión atenuada,
10.792 por individuo. La muerte en el ensayo k no depende de la forma, así que no se
repite. `parciales atenuadas.csv corrida_20/resultados_semillas.csv` responde P1 a P3 con
esta forma.

#### 10.3 Lo que se espera, escrito antes de correr

- **A1, la pregunta de fondo:** `valor_4` atenuada a 2/4 **no** deja la precisión peor que
  muerta. Sin huecos no hay ruido: una región más débil, que además aprende pesos más
  grandes para compensar. Si sale peor, el hallazgo 1 de la sección 9 no depende de la
  intermitencia.
- **A2:** el mapa de Shapley a 2/4 se parece más al de siempre que el intermitente
  (Spearman medio mayor que 0,57), y el Shapley de `valor_4` en la precisión no salta.
- **A3:** la dopamina atenuada no cambia casi nada en ningún nivel, ni una sola ni las
  cuatro juntas (por el promedio pesado). Es una prueba del supuesto del promedio: si
  cambia, algo está mal.
- **A4:** `reloj_luz` atenuado cae menos que el intermitente: a 3/4, la precisión queda por
  sobre 0,4 (la intermitente da 0,250), porque los demás aprenden pesos más grandes.
- **A5:** un actor atenuado solo, meseta, como el intermitente: el otro lo cubre, y el
  sesgo (que aprende completo) le permite dejar de lamer al azar.

#### 10.4 Lo que queda para después

- **La dopamina sumada en vez de promediada.** Otro modelo: cambiaría también los
  resultados de todo o nada. Diría cuánto de "la dopamina es redundante" viene del
  promedio.

#### 10.5 Lo que se verificó (19-12-2026, una semilla, en la nube)

| qué | resultado |
|---|---|
| lo de antes | `muestra`, `357` y `parciales muestra` dan lo mismo bit a bit que sus referencias, y `todo` el mismo `resultados.csv` (el promedio pesado de la dopamina, con pesos 1.0, es el de siempre) |
| `parciales controles` | los 8 en verdadero; el 5 (estabilidad) ahora con las dos formas (96 casos, mayor 2,267); el 7, atenuada con salud completa = sano y con salud 0 = lesión (4 grupos, 2 momentos); el 8, `reloj_luz` atenuado a 1/4, 2/4 y 3/4 da algo distinto del sano |
| `atenuadas muestra` | igual en el intérprete y en el binario (`muestra_atenuadas_referencia.txt`) |
| `atenuadas 1 2` | huella `11206598764985691330`; las 10 copias del circuito sano dan la misma huella |
| el análisis | con `atenuadas.csv`, los 232 números coinciden con `parciales.py`; con `parciales.csv`, el informe y los números de la sección 9 no cambian |

Corrida de veinte en el PC el mismo día: resultados en 10.6.

#### 10.6 Resultados con veinte individuos (19-12-2026)

Corrida en el PC: `circuito atenuadas 20 12`, 215.840 experimentos en 25 min 03 s. Huella
de todo `11096472657912325524`; la semilla 0 da `11206598764985691330`, la misma que en
la nube, con sus 10.792 filas idénticas bit a bit. Las 200 copias del circuito sano dan la
misma huella. Los 4.640 números del análisis coinciden con `parciales.py` (diferencia 0).

| | se esperaba | salió |
|---|---|---|
| **A1** | `valor_4` atenuada a 2/4 no deja la precisión peor que muerta | **sí, firme**: mejor que muerta en las 20 semillas (+0,103), y mejor que la intermitente al mismo nivel en las 20 (+0,266). Lo mismo con `valor_1` y `valor_2` |
| A2 | el mapa a 2/4 se parece más al de siempre que el intermitente | **no**: Spearman medio 0,596 en la ganancia (intermitente 0,570) y 0,485 en la precisión (intermitente 0,609). `valor_4` sí salta menos (0,031, contra 0,084) |
| A3 | la dopamina atenuada no cambia casi nada | **sí**: las cuatro a 2/4 cambian la ganancia en 0,000, y ninguna sola se aleja más de 0,01 de la sana |
| A4 | `reloj_luz` a 3/4 conserva una precisión mayor que 0,4 | **sí**: 0,501 de media, sobre 0,4 en 19 de 20 (intermitente: 0,250) |
| A5 | un actor atenuado solo, meseta | **no del todo**: a 1/4 deja la ganancia en 0,728, peor que muerto (0,831) en 17 de 20 semillas, sin ser firme |

**La respuesta a la pregunta de la sección 10: el hallazgo 1 de la sección 9 viene de la
intermitencia.** Una región de valor que funciona siempre, aunque más débil, nunca deja peor
que muerta; una que falla a ratos sí, porque sus huecos meten ruido en la sorpresa. No es la
debilidad lo que daña, son los huecos.

**Dos cosas nuevas:**

1. **La lesión atenuada esconde a una región que sí hace falta.** En la precisión, el
   Shapley de `valor_3` (la región que ve el paso clave) baja de 0,161 a 0,014 con
   "lesionada" a 2/4 atenuada, y deja de ser firme. A 2/4, la precisión casi no cambia
   (0,556 contra 0,575 sana), porque la región aprende pesos más grandes y compensa; recién a
   0/4 cae a 0,023. Un mapa hecho con lesiones incompletas y compensables subestima justo a
   las regiones que se adaptan. Con la intermitente pasaba lo contrario: el mapa
   sobrestimaba a `valor_4`. Las dos formas de lesión incompleta tuercen el mapa, en
   direcciones distintas.
2. **Un actor débil tiende a estorbar más que uno muerto** (17 de 20 a 1/4, no firme): es
   la misma tendencia que con la intermitente (sección 9) y con la muerte tarde (hallazgo 2):
   mientras un actor hace parte del trabajo, el otro no aprende a hacerlo entero.

**Cuidado al leerlo:** todo esto es con el promedio de la dopamina del modelo ya medido
(10.1); con una suma, la dopamina atenuada sí cambiaría la señal (10.4).

# Parte 5. ¿Cuándo una región que falla a ratos deja peor que muerta?

*(Antes `DISENO_PEOR_QUE_MUERTA.md`.)*

Sigue a parte 4 (sección 9) y a
parte 6 (sección 11). Del 20-12-2026. Diseño escrito antes de
tocar código; las predicciones no se cambian después de correr.

### 0. La pregunta y por qué ir a la raíz

En el circuito de dopamina, `valor_4` intermitente a 2/4 deja la precisión temporal peor que
muerta, en los 20 individuos. En la red de módulos, ningún módulo intermitente deja el error
cuadrático peor que muerto. Hay dos maneras de seguir:

- **La bebida:** buscar parámetros (una normalización más fuerte, otra tarea) hasta que el
  efecto aparezca en la red de módulos. Saldría, pero no sabríamos por qué, y el próximo
  sistema habría que volver a ajustarlo.
- **El agua:** entender qué condición lo produce, escribirla antes de correr, y probarla
  cambiando una sola cosa a la vez en los sistemas que ya tenemos.

Este diseño es el segundo camino.

### 1. La teoría

Un sistema aprende bajando un error. Si un módulo falla a ratos, siempre existe una salida
fácil: **callarlo** (que su aporte sea 0 cuando está). Callado, un módulo intermitente es igual
a uno muerto. Entonces, si el aprendizaje encuentra lo mejor que puede hacer, lo intermitente
nunca puede terminar peor que lo muerto: en el peor caso, lo calla.

Ese argumento tiene tres supuestos. Cada uno, si falla, abre la puerta a "peor que muerto":

1. **Que se pueda callar.** Si el módulo tiene actividad propia que nadie controla y una salida
   fija, cuando falla saca algo que nadie puede compensar: se prende y se apaga.
2. **Que el aprendizaje baje un error fijo.** El aprendizaje por diferencias temporales (el del
   circuito) no baja un error fijo: su objetivo es su propia predicción del paso siguiente. Si
   un módulo falla a ratos, el objetivo de todos se mueve con él, y no hay garantía de llegar a
   "callarlo".
3. **Que lo que se mide sea lo mismo que se aprende.** El circuito aprende a predecir el premio
   (el valor), pero lo que se mide es la **forma en el tiempo** de la sorpresa (la precisión
   temporal). Un módulo puede ayudar a predecir el premio cuando está y, a la vez, al
   prenderse y apagarse, meter saltos en la sorpresa. La red de módulos lo mostró ya: en las
   medidas de una parte (que no son el error que se aprende), después de aprender, hubo
   módulos intermitentes peor que muertos (parte 6, Q3).

**La predicción general:** "peor que muerto" aparece solo si se rompe alguno de los tres. Y
cada uno se puede romper o arreglar cambiando una sola cosa.

### 2. Las tres pruebas

#### Prueba 1, en la red de módulos: que no se pueda callar

Lo único que cambia: el peso de salida de `ruido` queda **fijo** (no aprende), en el valor con
que nace. Su actividad ya era fija (su sesgo). Sin normalización (variante 1).

- **P1.** Antes de aprender, `ruido` intermitente a 2/4 deja la precisión total peor que
  muerto, firme en los 20 individuos. Con su peso de salida aprendiendo (lo que ya se corrió),
  no (ya visto: 12 de 20, mediana 0).
- **P1b, el tamaño.** La diferencia se puede calcular sin correr nada: si `c` es lo que suma
  `ruido` a la salida cuando está, la red sin `ruido` aprende la constante justa, y con `ruido`
  a 2/4 queda un error extra de varianza `q (1 - q) c²` (con q = 1/2). La precisión debe bajar
  en `q (1 - q) c² / var(y)`, con un error de menos de un 20 % en cada individuo. Si el número
  no coincide, el argumento no explica lo que pasa, aunque P1 salga.

#### Prueba 2, en el circuito: qué supuesto rompe `valor_4`

Lo único que cambia: cómo aprenden las regiones de valor. Hoy, con diferencias temporales
(TD): el objetivo del valor en el paso n es el premio más el valor del paso n + 1. La
alternativa es **Monte Carlo (MC)**: el objetivo del valor en el paso n es el premio que de
verdad llegó desde ese paso hasta el final del ensayo. MC sí baja un error fijo (supuesto 2
arreglado). La dopamina, la sorpresa y los actores no cambian: siguen con la sorpresa de
siempre.

Se mide, en las regiones de valor sanas, muertas y a 2/4 intermitentes, antes de aprender:

- la **precisión temporal** (lo de siempre: supuesto 3 roto, porque no es lo que se aprende);
- el **error del valor**: el error cuadrático medio entre el valor de cada paso y el premio
  que llegó después, en ensayos de prueba (es lo que MC aprende: supuesto 3 arreglado para
  esta medida).

Lo que decide cada resultado (escrito antes de correr):

| con MC, `valor_4` intermitente a 2/4 contra muerta | qué supuesto explica lo del circuito |
|---|---|
| deja de ser peor en la precisión | el 2 (las diferencias temporales) |
| sigue peor en la precisión, pero no en el error del valor | el 3 (se mide otra cosa que lo que se aprende) |
| sigue peor también en el error del valor | ninguno de los dos: la teoría está incompleta |

- **P2.** Con MC, en el error del valor, `valor_4` intermitente **no** es firme peor que muerta
  (es lo que dice el argumento cuando se baja un error fijo y lo que se mide es ese error).
- **P2b.** Con TD (lo de siempre), en la precisión, `valor_4` intermitente sigue firme peor que
  muerta (reproduce lo ya visto con el código nuevo; es un control).
- Cuál de las dos primeras filas sale no se predice: es lo que el experimento responde.

Las otras tres regiones de valor se corren igual y se informan, sin predicción.

#### Prueba 3, en la red de módulos: lo que se mide contra lo que se aprende

Ya está corrida (`corrida_modulos/`). Se ordena como prueba del supuesto 3:

- en la precisión total (el error que se aprende), ningún intermitente peor que muerto
  (Q3, en la precisión total: sí);
- en las medidas de una parte, después de aprender, 8 casos firmes peor que muerto.

No se corre nada nuevo; se escribe así en los resultados.

### 3. Controles

1. **Prueba 1:** con el peso de salida de `ruido` libre, el código nuevo da las mismas huellas
   que antes (`muestra_modulos_referencia.txt` y `lesiones_modulos_referencia.txt`).
2. **Prueba 2:** con TD, las huellas de las muestras de siempre no cambian (`muestra`,
   `parciales muestra`, `atenuadas muestra`).
3. **Prueba 2:** con MC, el circuito sano aprende: la sorpresa con la luz sube y la del premio
   baja, como con TD (si no aprende, no se mira ninguna lesión: se revisa el MC).
4. **Prueba 2:** con MC, la regla de fondo se mantiene: una región aprende de un error solo si
   ese error usa lo que ella hizo (si no estuvo en el paso n, no aprende de ese paso).
5. **Prueba 2:** estabilidad, como el control 5 de las lesiones parciales.
6. Referencias: la muestra de MC queda como referencia nueva, en binario e intérprete.

### 4. Cuánto cuesta

- Prueba 1: por individuo, 2 experimentos (`ruido` muerto e intermitente, antes de aprender)
  más el sano. Con 20 individuos, unos segundos.
- Prueba 2: por individuo y regla (TD, MC), el sano, las 4 regiones de valor muertas y las 4 a
  2/4 intermitentes: 9 experimentos. Con 20 individuos y 2 reglas, 360: un par de minutos.

### 5. Pasos

1. Prueba 1 en `modulos.scar` (`modulos callar N T`), con P1 y P1b impresos como verdadero o
   falso, y su referencia en `modulos.py`.
2. MC en `circuito.scar` como dato de la tarea (`Tarea.aprendizaje`), sin tocar el TD; los
   controles 2 a 5.
3. `circuito peor N T`: la prueba 2, con P2 y P2b.
4. Verificar de punta a punta con una semilla en la nube; después, el comando para el PC.
5. Resultados aquí, en el README y en el Word.

### 6. Resultados

#### Prueba 1 (20-12-2026, en la nube; `corrida_peor/callar_20.txt`; repetida en el PC del autor, igual byte a byte)

`modulos callar 20`, en 18 s. Las huellas de los individuos 0 y 1 coinciden con `modulos.py`, y
con el peso libre el código da las mismas referencias que antes (control 1).

| | peso de salida de `ruido` libre | peso fijo (no se puede callar) |
|---|---|---|
| intermitente menos muerto, precisión total | media -0,000; peor en 12 de 20 | media -0,004 (hasta -0,019); **peor en 19 de 20** |

- **P1, como estaba escrita: no.** Con el peso fijo, intermitente es peor que muerto en 19 de
  20, pero no en los 20, así que no es "firme". El individuo que falta es el 9, donde `ruido`
  suma casi nada a la salida (c = -0,001): ahí la teoría predice una diferencia de 0, y da 0.
- **P1b, como estaba escrita: no.** El criterio era un error relativo bajo 20 % en cada
  individuo, y en el individuo 9 lo predicho es casi 0, así que el error relativo se dispara
  (922 %). El criterio estaba mal planteado para los individuos donde `c` es casi 0.
- **Lo que sí muestran los números** (descriptivo, calculado después de correr): lo medido
  sigue a lo predicho con una pendiente de 1,05 y un error absoluto máximo de 0,0022, en un
  rango de 0 a -0,019. Individuo 0: predicho -0,019, medido -0,019; individuo 19: -0,011 y
  -0,011; individuo 17: -0,008 y -0,008.

Lectura: el supuesto 1 se comporta como dice la teoría, y el tamaño del efecto sale de la
fórmula sin ajustar nada. Pero las dos predicciones, tal como se escribieron, no se cumplen, y
así quedan: el error fue escribir criterios que no contemplaban un individuo donde el módulo
casi no suma nada. Para las predicciones que siguen, cuando un efecto depende de un tamaño que
puede ser 0, el criterio se escribe sobre el tamaño (pendiente y error absoluto), no sobre el
signo en cada individuo ni sobre el error relativo.

#### Prueba 2: los criterios, reescritos antes de correr (20-12-2026)

Con la lección de la prueba 1, cada criterio de la prueba 2 mira también el tamaño, no solo el
signo en cada individuo. D es "`valor_4` a 2/4 intermitente menos muerta", antes de aprender,
en los 20 individuos.

- **P2b (control, TD, precisión):** D firme negativa (ya se vio: -0,163, 20 de 20).
- **P2 (MC, error del valor):** D **no** firme en la dirección "peor" (error más alto), y su
  media menor que 0,1 veces el error medio del valor del circuito sano con MC.
- **La decisión (MC, precisión), comparando con el TD de la misma corrida:**
  - "deja de ser peor" (supuesto 2): D no firme negativa **y** su media es menos de 1/4 de la
    de TD;
  - "sigue peor" (supuesto 3): D firme negativa **y** su media es más de 1/4 de la de TD;
  - cualquier otra cosa: no decide, y se informa así.
- **Control 3 (MC aprende):** con MC, el circuito sano aprende en los 20 individuos (la
  sorpresa con la luz pasa a la del premio antes del ensayo 200) y su precisión temporal media
  es al menos la mitad de la de TD. Si no, no se mira ninguna lesión.
- **Control 5 (estabilidad, MC):** con cada región de valor a 1/4, 2/4 y 3/4 intermitente, en
  los individuos 0 y 1, ningún valor ni sorpresa pasa de 5 en 200 ensayos.

#### Prueba 2 (20-12-2026, en la nube; `corrida_peor/peor_20.txt`; repetida en el PC del autor, igual byte a byte)

`circuito peor 20`: 360 experimentos en 71 s. Huella de la prueba `6330227093369277879`.
Controles: con TD, `muestra`, `357`, `parciales muestra` y `atenuadas muestra` dan lo mismo
que sus referencias (el código nuevo no toca el TD); con MC, estabilidad bajo 5 en los 24
casos (mayor 1,110).

**La tasa de MC, elegida con el circuito sano.** Con la misma tasa que TD (0,1), el circuito
sano con MC se disparó (valores de 5e7): MC junta al final del ensayo las correcciones de los
25 pasos, que comparten los rasgos de presencia, y con esa tasa se pasa de largo. Se probaron
0,05, 0,02, 0,01 y 0,005 mirando solo el circuito sano en 3 individuos, y quedó la de menor
error del valor: **0,02**. Antes de eso se había corrido una prueba de 2 individuos con la tasa
que se disparaba; sus números no valen y no se usaron.

| | TD (lo de siempre) | MC |
|---|---|---|
| control 3: el sano aprende | 7,5 ensayos; precisión 0,575 | 7,2 ensayos; precisión 0,679 |
| error del valor del sano | 0,201 | 0,181 |
| `valor_4` a 2/4 intermitente menos muerta, **precisión temporal** | **-0,163, peor en 20 de 20 (firme)** | **+0,161, mejor en 19 de 20** |
| lo mismo, **error del valor** | -0,096 (intermitente con menos error en 19 de 20) | -0,016 (18 de 20) |

- **P2b: sí.** Con TD, `valor_4` intermitente es firme peor que muerta (se reproduce lo ya visto).
- **P2: sí.** Con MC, en el error del valor, intermitente no es peor (es algo mejor).
- **La decisión: "deja de ser peor".** Con MC, la diferencia en la precisión es -0,99 veces la
  de TD: no solo deja de ser peor, se da vuelta. **Lo que hace que `valor_4` intermitente deje
  peor que muerta es el supuesto 2: las diferencias temporales.** No basta con que se mida otra
  cosa que lo que se aprende (supuesto 3): con MC se sigue midiendo la forma de la sorpresa, que
  no es lo que MC aprende, y el efecto desaparece.
- Las otras tres regiones de valor van en la misma dirección: con MC, intermitente es mejor que
  muerta en la precisión en las cuatro (`valor_1` y `valor_3`, firmes).

**Un control agregado después de ver esto** (`corrida_peor/peor_tasa_20.txt`): MC usa una tasa
más chica que TD, así que podría ser la tasa y no la regla. Con TD y la tasa de MC (0,02),
`valor_4` intermitente sigue peor que muerta en los 20 (-0,069, firme): más chico, pero en la
misma dirección. **Es la regla, no la tasa.**

#### Lo que queda

"Peor que muerta" en el circuito viene de aprender con diferencias temporales: el objetivo de
cada paso es la predicción del paso siguiente, y cuando una región falla a ratos ese objetivo
salta con ella, así que el resto aprende de saltos que nadie puede callar. Con un aprendizaje
que persigue el premio que de verdad llegó, la misma región, en el mismo circuito, con la misma
falla, deja de estorbar y hasta ayuda.

Junto con la prueba 1, la teoría de la sección 1 queda así: una región que falla a ratos deja
peor que muerta cuando el sistema **no puede callarla** (prueba 1: sale, y con el tamaño que
predice la fórmula) o cuando **aprende persiguiendo su propia predicción** (prueba 2: sale con TD,
se da vuelta con MC, y no es la tasa). Que se mida otra cosa que lo que se aprende no alcanza
por sí solo en el circuito.

Para un mapa por lesiones: una región que falla a ratos parece más importante de lo que es
cuando el resto del sistema aprende con diferencias temporales, que es como se cree que
aprende el circuito de la dopamina del cerebro (Schultz, Dayan y Montague, 1997).


### Prueba 5: un peso de salida que pueda callar a la región (escrito el 23-12-2026, antes de correr)

**La pregunta.** En el circuito, `valor_4` intermitente es peor que muerta con diferencias temporales
(TD). En la red de módulos y en el tercer sistema, también con TD, nada es peor que muerto. ¿Qué
tiene el circuito que no tienen los otros?

**La idea.** En el circuito, el valor es la **suma directa** de lo que sacan las regiones de valor, y
cada región aprende **solo en los pasos en que estuvo**. Nadie aprende, mirando todos los pasos, que
esa región mete saltos: cuando falla, el valor cae de golpe y la sorpresa salta. En los otros dos
sistemas, la salida de cada módulo pasa por un **peso de salida** que aprende en todos los pasos
(también en los que el módulo no estuvo, porque entonces su actividad es 0 y el peso ve la
diferencia). Ese peso puede bajarle el volumen a lo que falla: es la forma de "callarlo" del
supuesto 1 de la teoría.

**Lo único que cambia.** Una opción de la tarea: el valor pasa a ser V = Σ g_k · y_k, con una
ganancia g_k por región de valor que empieza en 1 y aprende en cada paso con la misma regla de TD
que las regiones: g_k ← g_k + tasa · d · y_k(paso anterior), con y_k = 0 si la región no estuvo. Lo
demás (regiones, dopamina, actores, tasa 0,1, TD) no cambia. Con la opción apagada, el circuito es el
de siempre.

**Lo que se corre.** Como la prueba 2: 20 individuos, lesión antes de aprender, cada región de valor
muerta y a 2/4 intermitente, con TD, con la salida directa (la de siempre) y con la salida aprendida
(360 experimentos). D = intermitente − muerta en la precisión temporal.

**Predicciones.**
- **S1 (control).** Con la salida directa, `valor_4` intermitente sigue firme peor que muerta en la
  precisión temporal (repite lo ya visto).
- **S2 (la principal).** Con la salida aprendida, `valor_4` intermitente **no** es firme peor que
  muerta, y la D media es menos de un cuarto de la D con salida directa (el mismo criterio que en la
  prueba 2).
- **S3 (control).** Con la salida aprendida, el circuito sano aprende en los 20 individuos (antes de
  los 200 ensayos) y su precisión temporal es al menos la mitad de la de siempre.
- **Control de código.** Con la opción apagada, las huellas de las muestras de siempre no cambian.

**Qué significaría.** Si S2 se cumple, "peor que muerta" en el circuito no viene solo de TD: viene
de TD **más** que no haya un peso que pueda callar a la región que falla, y eso explica por qué no
aparece en los otros dos sistemas, que sí lo tienen. Si no se cumple, la idea es falsa y la causa
sigue abierta.

**Resultados de la prueba 5 (23-12-2026, en la nube, `circuito salida 20`, 58 s; `corrida_salida/`).**
Huella 13667163687048053275. Control de código: con la opción apagada, `circuito muestra` y
`circuito peor 20` dan las mismas huellas de antes (8627242947987491016 y 6330227093369277879).

| D = intermitente − muerta, precisión temporal | salida directa | salida aprendida |
|---|---|---|
| `valor_4` | −0,163 (20 de 20 negativos) | −0,152 (20 de 20 negativos) |
| `valor_3` | +0,211 (0 de 20) | +0,188 (0 de 20) |
| circuito sano: ensayos hasta aprender / precisión | 7,5 / 0,575 | 7,3 / 0,561 |

- **S1 se cumple** (control): con la salida directa, `valor_4` intermitente es firme peor que muerta.
- **S2 no se cumple:** con la salida aprendida, `valor_4` intermitente **sigue** firme peor que muerta,
  con casi la misma D (razón 0,93).
- **S3 se cumple:** el circuito sano aprende igual.
- **Mirado por dentro** (2 individuos, copia de prueba que imprime las ganancias): las ganancias sí
  aprenden (terminan entre 0,4 y 1,4), pero con TD no van a 0 en la región que falla: la de `valor_4`
  intermitente sube a 1,44 en un individuo y baja a 0,50 en otro.

**Conclusión.** La idea era falsa: tener un peso que pueda callar a la región no basta, porque con
TD el aprendizaje no lo lleva a callarla. Junto con la prueba 2 (con Monte Carlo desaparece), lo que
queda es que en el circuito "peor que muerta" viene de TD, con o sin peso de salida. **Lo que sigue
abierto** es por qué TD no lo produce en los otros dos sistemas. Una idea nueva, sin comprobar: en el
circuito, lo que se mide (la precisión temporal) es la forma en el tiempo de la **propia sorpresa**,
que es el error de TD; en los otros dos sistemas se midieron la ganancia y el error, no la forma de la
sorpresa. Se probaría midiendo, en el tercer sistema con TD, la precisión temporal de su sorpresa.

### Prueba 6: la forma de la sorpresa en el tercer sistema (escrito el 23-12-2026, antes de correr)

**La idea (de la prueba 5).** En el circuito se mide la forma en el tiempo de la propia sorpresa,
que es el error de TD; en los otros sistemas se midieron la ganancia y el error. Si "peor que muerta"
viene de cómo TD deforma su propia sorpresa, debería aparecer también en el tercer sistema **cuando
se mide lo mismo**.

**La medida (la del circuito, llevada al tercer sistema).** En los episodios de prueba de las señales
con premio (0, 1 y 2), la sorpresa de cada paso es δ_t = r_t + V(t+1) − V(t) (V después del último
paso = 0), con el premio **omitido** (r sin el premio, con el costo de lamer; omitirlo no cambia V,
porque el premio no entra a la red). Precisión temporal = |δ en el paso del premio| / Σ |δ_t| desde el
paso siguiente a la señal hasta el final, promediada sobre los episodios.

**Lo que se corre.** `tercero2.scar`, red bien entrenada (sección 12 de la parte 9), con TD y con MC;
20 individuos; antes de aprender: cada uno de los 10 módulos muerto y a 2/4 intermitente (840
entrenamientos, en la nube). D = precisión(intermitente) − precisión(muerto). Como en este sistema el
módulo k no tiene el mismo papel en todos los individuos, la prueba se hace con el **promedio de D
sobre los 10 módulos de cada individuo** (20 valores independientes, prueba del signo).

**Predicciones.**
- **Q1.** Con TD, el promedio de D es negativo: media < 0 y p < 0,05 (prueba del signo, 20 individuos).
- **Q2.** Con MC, no: el promedio de D no es negativo con p < 0,05.
- Se informan también la precisión del sistema sano con cada regla y cuántos pares (individuo,
  módulo) tienen D < 0.

**Qué significaría.** Si Q1 y Q2 se cumplen, "peor que muerta" depende de **qué se mide**: aparece en
la forma de la sorpresa cuando se aprende con TD, en cualquier sistema; no en la ganancia ni en el error.
Si Q1 no se cumple, la diferencia está en el circuito mismo y la causa sigue abierta.

**Resultados de la prueba 6 (23-12-2026, en la nube, `tercero2 forma 20 2`, unos 15 min;
`corrida_forma/`).** Huella 1964575507857173711.

| | precisión del sano | D promedio por individuo | individuos con D < 0 | p | pares con D < 0 |
|---|---|---|---|---|---|
| MC | 0,392 | +0,003 | 11 de 20 | 0,82 | 98 de 200 |
| TD | 0,367 | +0,002 | 9 de 20 | 0,82 | 112 de 200 |

- **Q1 no se cumple:** con TD, midiendo la forma de la sorpresa como en el circuito, un módulo
  intermitente no deja el tercer sistema peor que muerto.
- **Q2 se cumple** (con MC tampoco).

**Conclusión.** La idea nueva también era falsa: no es solo qué se mide. Con TD y midiendo la forma de
la sorpresa, el tercer sistema no muestra "peor que muerto". Lo descartado hasta ahora: no es TD por
sí solo, ni la falta de un peso de salida, ni la medida. Lo que queda, sin comprobar: algo propio del
circuito, que en el tercer sistema no está, como que cada región de valor sea una tarea separada que
aprende **solo en los pasos en que estuvo**, o que la sorpresa sea el **promedio de cuatro dopamina**
que también fallan por su cuenta. Queda como pregunta abierta en el artículo.

# Parte 6. El segundo sistema: una red de módulos

*(Antes `DISENO_SEGUNDO.md`.)*

Sigue a parte 4 y a
parte 10. Del 19-12-2026. Diseño escrito antes de
tocar código; las predicciones de la sección 6 no se cambian después de correr.

### 0. Para qué

En el circuito de dopamina apareció algo que la revisión de la literatura no encontró hecho:
con lesiones incompletas, **el mapa se tuerce distinto según la forma de la lesión**. La
intermitente (la región falla a ratos) sobrestima a una región que casi no aporta pero
estorba cuando falla (`valor_4`); la atenuada (a la región le quedan menos unidades)
subestima a una región que hace falta pero puede compensar (`valor_3`).

Un solo sistema no basta para llamarlo descubrimiento: puede ser una rareza de ese circuito.
Este segundo sistema es distinto a propósito (otra tarea, otra forma de aprender, sin
dopamina ni diferencias temporales), con una verdad de base puesta a mano, y con dos
preguntas que el primero no podía separar: **qué mecanismo produce cada torcedura**.

### 1. Lo que dice la teoría antes de correr

Dos argumentos, para que las predicciones salgan de algo y no de la intuición.

**La subestimación de la atenuada necesita aprendizaje después de la lesión.** Si a un módulo
le quedan 2 de sus 4 unidades y la red sigue aprendiendo, las que quedan pueden aprender pesos
más grandes y hacer el trabajo de las cuatro. Entonces "atenuado a 2/4" se parece a "sano", y
el mapa le da poco al módulo aunque haga falta. Si la lesión llega **después** de aprender y
ya no se aprende, no hay con qué compensar, y esa subestimación debería desaparecer.

**"Intermitente peor que muerta" necesita algo que el resto no pueda aprender a ignorar.** Si
lo único que conecta a un módulo con la salida es un peso que se aprende, la red siempre puede
llevar ese peso a 0, y con peso 0 un módulo intermitente es exactamente un módulo muerto (no
aporta y no aprende, porque su gradiente pasa por ese peso). Así que, si el aprendizaje llega
cerca del óptimo, **un módulo intermitente no puede dejar la red peor que muerto**, salvo por
lo que falte para llegar al óptimo. En el circuito de dopamina sí pasó porque la suma de las
regiones de valor es fija (nadie aprende a ignorar a `valor_4`) y porque su sorpresa vuelve
como señal de aprendizaje para todas.

Un mecanismo del cerebro que nadie aprende a ignorar es la **normalización divisiva**: la
actividad de cada grupo de neuronas se divide por la actividad total de sus vecinos (Carandini
y Heeger, 2012). Un módulo que se prende y se apaga cambia ese total y mete ruido
multiplicativo en todos los demás, aunque lo que él dice no le importe a nadie.

Por eso el sistema se corre en dos variantes, con el mismo código: **sin normalización**
(la teoría dice que no debería haber "peor que muerta") y **con normalización** (debería
haberla, y el mapa intermitente debería sobrestimar al módulo que estorba).

### 2. La tarea

Aprender una función de 5 entradas, con aprendizaje supervisado (el error es la diferencia
con la respuesta correcta; no hay premio ni sorpresa):

    y = sin(π·a)·b + 0,8·tanh(2·c) + 0,15·d

- `a`, `b`, `c`, `d`: números entre -1 y 1. (La primera versión tenía una quinta entrada `e`
  que no entraba en `y`; se quitó, ver la sección 10, paso 2.)
- Tres partes con papeles distintos: una que necesita dos entradas a la vez (`a` y `b`), una
  fuerte de una entrada (`c`) y una débil (`d`).
- Los ejemplos salen de una función pura de (individuo, paso), con el mismo hash y
  finalizador `mezclar` que el circuito: no se usa `rand()`, y el ejemplo del paso k es el
  mismo en cualquier lesión.

### 3. La red

Seis módulos (los jugadores de Shapley), cada uno con 4 unidades `tanh`. Cada módulo ve solo
algunas entradas (su campo receptivo, fijo). Lo que sale de los módulos llega a una salida
lineal con un peso aprendido por unidad, más un sesgo.

| # | módulo | ve | papel en la verdad de base |
|---|---|---|---|
| 0 | `par_1` | a, b | junto con `par_2`, el único que puede calcular sin(π·a)·b: **pareja redundante** |
| 1 | `par_2` | a, b | copia de `par_1`, solo cambia la semilla |
| 2 | `fuerte` | c | el único especialista en `c`: **hace falta y puede compensar** |
| 3 | `debil` | d | la parte chica (0,15·d): **aporta poco** |
| 4 | `general` | a, b, d | ve casi todo con solo 4 unidades: **comodín** que cubre a medias a los demás (no ve `c`, para que `fuerte` sea el único que la ve) |
| 5 | `ruido` | nada | un vecino con actividad propia y estable (su sesgo, fijo, que esta tarea no aprende); solo se aprende su peso de salida. No tiene nada que aportar: **el que estorba** si hay normalización |

`tanh` se calcula con `exp` en forma estable (`t = exp(-2|x|)`, `signo · (1 - t)/(1 + t)`).
Scar Nous tiene `exp`, `sin` y `sqrt`; no hace falta cambiar el lenguaje.

**Aprendizaje:** descenso por el gradiente, un ejemplo por paso, 20.000 pasos, tasa fija
0,05 (se partió de 4.000 y 0,02; ver la sección 10, paso 1). Quedó fija antes de mirar
ninguna lesión. Los pesos iniciales salen del hash del individuo.

**La normalización (variante 2):** cada unidad se divide por `1 + λ·A`, donde `A` es la
suma de h² de las unidades presentes en ese paso dividida por 24 (las de la red sana): con
menos unidades activas, menos normalización. λ = 0,5. Con λ = 0 es la variante 1 (es un
control). El gradiente pasa también por `A`. (Lo que cambió desde la primera versión y por
qué está en la sección 10, paso 2.)

**La regla de fondo, la misma del circuito:** un módulo aprende de un error solo si ese error
se calculó con lo que él hizo. Aquí sale sola: un módulo ausente en un paso tiene salida 0 y
gradiente 0 en ese paso.

### 4. Las lesiones

Con la misma salud por niveles del circuito (`niveles() = 4`):

- **Todo o nada:** el módulo no existe (sus unidades no están, ni en la salida ni en `A`).
- **Intermitente, salud s/4:** el módulo entero participa en cada paso con probabilidad s/4,
  con la misma función pura del circuito (individuo, módulo, paso), en el entrenamiento y en
  la prueba. Cuando no participa, sus 4 unidades dan 0 y no cuentan en `A`.
- **Atenuada, salud s/4:** le quedan s de sus 4 unidades (las primeras s), siempre. Las que
  faltan no existen. Es la "población de unidades" literal: ahora hay unidades de verdad.

Dos momentos, como en el circuito:

- **Antes de aprender:** la red se entrena desde cero con la lesión puesta.
- **Después de aprender:** se entrena sana y la lesión se pone solo en la prueba, sin
  volver a entrenar.

### 5. Lo que se mide

En conjuntos de prueba fijos de 500 ejemplos (otra rama del hash, que no se usa para entrenar):

| # | medida | conjunto |
|---|---|---|
| 0 | precisión total: 1 - error cuadrático medio / varianza de y | a, b, c, d, e al azar |
| 1 | precisión en la parte de a y b: 1 - varianza del error / varianza de y | solo a y b varían (c = d = 0); e al azar |
| 2 | precisión en la parte de c | solo c varía; e al azar |
| 3 | precisión en la parte de d | solo d varía; e al azar |

Cada experimento deja una huella de 64 bits (sus predicciones de prueba y sus pesos finales),
como en el circuito.

**Los mapas** (Shapley exacto, 2⁶ = 64 combinaciones):

- **de todo o nada:** el jugador ausente no existe (el mapa de siempre);
- **intermitente a 2/4:** el jugador ausente está intermitente a 2/4;
- **atenuado a 2/4:** el jugador ausente está atenuado a 2/4.

Como una lesión a 2/4 es más chica que la muerte, los mapas parciales dan valores más chicos
en general. Para compararlos se usa la **razón** de cada jugador: r = φ(forma) / φ(todo o
nada). Lo que importa es si una forma le baja o le sube la razón a un jugador respecto de la
otra forma, no el tamaño de los números.

**Curvas:** cada módulo solo, a 1/4, 2/4 y 3/4, en las dos formas y los dos momentos.

**Cuántos:** por individuo y variante, 64 × 2 momentos × 3 mapas + 6 × 3 × 2 × 2 curvas = 456
experimentos. Con 20 individuos y 2 variantes, 18.240. Cada uno son 4.000 pasos de una red
de 24 unidades: unos minutos en el PC.

### 6. Lo que se espera, escrito antes de correr

"Firme", como siempre: el mismo signo en los 20 individuos y la media a más de dos errores
estándar de 0.

- **Q1. La atenuada subestima al que compensa.** Antes de aprender, en la precisión en c
  (medida 2), la razón de `fuerte` es más baja en el mapa atenuado que en el intermitente
  (r atenuada < r intermitente), firme, **en las dos variantes**.
- **Q2. Sin aprendizaje después de la lesión, eso desaparece.** Después de aprender, la
  diferencia de Q1 se achica a menos de la mitad y deja de ser firme.
- **Q3. Sin normalización, nadie intermitente deja peor que muerto.** En la variante 1, ningún
  módulo a 2/4 intermitente es firme "peor que muerto", en ninguna medida ni momento.
- **Q4. Con normalización, `ruido` intermitente deja peor que muerto.** En la variante 2,
  `ruido` a 2/4 intermitente deja la precisión total (medida 0) más baja que sin `ruido`,
  firme, después de aprender. Antes de aprender, en la misma dirección pero menos (puede
  aprender a callarse).
- **Q5. Con normalización, el mapa intermitente sobrestima a `ruido`.** En la variante 2, en
  la precisión total, φ de `ruido` es mayor en el mapa intermitente que en el de todo o nada,
  firme, y en el atenuado no (el atenuado no cambia el total `A` de golpe).
- **Q6. La pareja redundante.** En el mapa de todo o nada, la interacción de `par_1` con
  `par_2` en la precisión en a y b es negativa en los 20 (una basta).

Si Q1, Q2, Q4 y Q5 se cumplen, el candidato A queda como un resultado general con su
mecanismo: **la atenuada esconde a quien compensa aprendiendo, y la intermitente infla a quien
mete ruido por un camino que nadie aprende a ignorar.** Si Q3 falla, el argumento de la
sección 1 está mal o el aprendizaje no llega cerca del óptimo, y hay que entender cuál antes
de seguir. Si falla Q1, la subestimación del circuito era propia del circuito.

### 7. Controles (antes de cualquier corrida larga)

1. **Salud 4 es el sano** bit a bit, en las dos formas; **salud 0 es la lesión** bit a bit.
2. **Participación:** en los 20 individuos, la fracción de pasos en que participa un módulo
   intermitente a s/4 está a menos de 4,5 errores estándar de s/4.
3. **El gradiente** coincide con diferencias finitas (error relativo bajo 1e-6), con y sin
   normalización, en varios pasos.
4. **λ = 0 es la variante 1** bit a bit.
5. **El argumento de la sección 1, en código:** sin normalización y con el peso de salida de
   `ruido` fijo en 0, `ruido` intermitente da las mismas predicciones que `ruido` muerto.
6. **Estabilidad:** ningún peso ni predicción pasa de un límite fijo en ningún experimento.
7. **Eficiencia de Shapley:** los 6 valores suman lo que va de la red vacía a la completa, en
   cada mapa.
8. **La red sana aprende:** precisión total sobre 0,9 en los 20 individuos (si no, se ajusta
   la tasa o los pasos en el paso 1, antes de mirar ninguna lesión).
9. **Referencia en Python** (`modulos.py`): reproduce el entrenamiento de varias muestras con
   la misma huella, y el análisis con los mismos números.
10. **Reproducible:** la misma huella con distinto número de trabajadores y en la nube y el PC.

### 8. Cómo se construye, paso a paso

Un programa nuevo, `modulos.scar`, en este mismo repo, con el estilo del circuito (tasks y
canales para repartir experimentos, tabla compartida, aviso de avance con `eprint`).

1. **La red sana.** Datos, módulos, entrenamiento, medidas, huella. `modulos muestra` imprime
   un individuo. Controles 3 y 8; ajuste de tasa y pasos si hace falta, y se congelan.
   Referencia en Python de la muestra (control 9, entrenamiento).
2. **Las lesiones.** Todo o nada, intermitente y atenuada, los dos momentos. `modulos
   controles` con los controles 1, 2, 5 y 6.
3. **La normalización.** Como dato de la tarea (`Tarea.lambda`), no como constante suelta.
   Control 4, y el control 3 con normalización.
4. **Los mapas y las curvas.** `modulos semillas N TRAB` escribe `modulos_resultados.csv`
   (cada experimento con su huella) y `modulos_shapley.csv`. Control 7 y 10.
5. **El análisis.** `modulos_analisis.scar` evalúa Q1 a Q6 sobre el CSV e imprime cada una
   como verdadero o falso con sus números; `modulos.py` lo repite (control 9, análisis).
6. **Verificación de punta a punta** con una semilla en la nube, mirando que haga lo que se
   busca (que la red sana aprenda, que cada forma de lesión haga lo que dice), no solo que
   corra. Después, el comando de 20 individuos para el PC.
7. **Resultados** en este archivo, en el README y en el Word, contra las predicciones de la
   sección 6.

### 9. Límites que se saben de antemano

- Es otro sistema, pero chico y hecho a mano. Si el resultado se sostiene aquí y en el
  circuito, todavía falta verlo en datos reales (lesiones o inactivaciones en animales, o
  redes grandes ya entrenadas).
- La verdad de base la pone el diseño: sirve para saber si el mapa acierta, no para decir
  cómo es el cerebro.
- La normalización es una forma simple de un mecanismo real. Otras formas podrían dar otro
  tamaño de efecto.

### Referencias

- Carandini, M. y Heeger, D. J. (2012). Normalization as a canonical neural computation.
  *Nature Reviews Neuroscience*, 13, 51-62. https://doi.org/10.1038/nrn3136
- Las de parte 10.

### 10. Lo que se hizo

#### Paso 1: la red sana (19-12-2026)

`modulos.scar` con la tarea, los seis módulos, el entrenamiento y las medidas; `modulos.py`
la reescribe en Python cuenta por cuenta.

| control | resultado |
|---|---|
| 3. gradiente | contra diferencias finitas centradas (ε = 1e-6), en los pasos 0, 1.000 y 19.999, con λ = 0 y 1: mayor error relativo 6,5e-8 (absoluto 6e-11). Bajo 1e-6: sí |
| 8. la red sana aprende | con 4.000 pasos y tasa 0,02 no (peor precisión total 0,756 con λ = 0 y 0,699 con λ = 1). Se probaron 20.000 y 40.000 pasos con tasas 0,02 a 0,05, mirando solo la red sana, y quedó 20.000 y 0,05: peor precisión total 0,983 (λ = 0) y 0,972 (λ = 1) en los 20 individuos |
| 9. referencia en Python (entrenamiento) | huella y medidas de los individuos 0, 1 y 2, con λ = 0 y 1, **idénticas** en el binario y en `modulos.py`; el individuo 0 también en el intérprete |

Un ajuste a las medidas antes de mirar lesiones: en la parte de `d` (0,15·d, varianza 0,0075),
la precisión con el error cuadrático daba -8,8 en una red que aprende bien, porque cualquier
constante en la salida cuando c = d = 0 pesa más que la parte misma. Las medidas 1 a 3 usan
la **varianza** del error (se le quita su promedio): miden si la red sigue a esa entrada, no
su constante. La medida 0 sigue con el error cuadrático.

`muestra_modulos_referencia.txt` es la salida de `modulos muestra` (individuo 0: precisión
total 0,983, en a y b 0,953, en c 0,999, en d 0,958; huella `17542636454308608971`).

#### Paso 2: las lesiones (20-12-2026)

Las tres formas (todo o nada, intermitente, atenuada) y los dos momentos, en `modulos.scar` y
en `modulos.py`.

| control | resultado |
|---|---|
| 1. salud completa = sano, salud 0 = lesión | bit a bit, en las dos formas, los dos momentos y las dos variantes (56 casos) |
| 2. participación | en 20 individuos, 6 módulos y salud 1 a 3: mayor \|z\| 3,14 (bajo 4,5); diferencia media con s/4, -0,00014 |
| 4. λ = 0 | la normalización vale exactamente 1 |
| 5. el argumento de la sección 1 | sin normalización y con la salida de `ruido` fija en 0, `ruido` a 1/4, 2/4 y 3/4 da **las mismas predicciones** que muerto (3 individuos, 2 formas, 2 momentos); con normalización ya no |
| 6. estabilidad | en 144 casos, mayor \|peso\| 2,92 (sano: 2,38) |
| 9. referencia en Python (lesiones) | las 76 huellas de `modulos lesiones` (individuo 0) son idénticas en `modulos.py` |

`lesiones_modulos_referencia.txt` es la salida de `modulos lesiones`.

**Lo que se cambió del diseño, y por qué.** Todo esto se decidió mirando la red sana (control 8),
el tamaño de la normalización, y la muestra de lesiones del individuo 0 para ver que cada módulo
haga el papel que dice la sección 3. No se miró ninguna corrida de 20 individuos con lesiones.

1. **`general` ya no ve `c`.** En la muestra, sin `fuerte` la precisión en c seguía en 0,999:
   `general` la cubría entera, y `fuerte` no era "el único especialista" de la tabla. Ahora,
   sin `fuerte`, la precisión en c cae a 0,000.
2. **`ruido` no aprende su actividad.** En la primera versión aprendía a callarse (su actividad
   media bajó a 0,08 con λ = 1 y a 0,02 con λ = 4), y entonces no tenía con qué estorbar. Un
   vecino con su propia función no se calla porque a esta tarea le convenga: su actividad la
   pone su sesgo (fijo, en [-2, 2)) y esta tarea solo aprende su peso de salida.
3. **`ruido` no ve ninguna entrada.** Con `e` como entrada y pesos fijos, su actividad cambiaba
   en cada ejemplo y metía ruido en la normalización también en la red sana: con λ = 1, dos
   individuos sanos no aprendían. Ahora su actividad es estable; lo que la mueve es solo la
   lesión. Sin `e`, la entrada se quitó.
4. **La normalización divide por un total fijo (24), no por el promedio de los presentes.** Con
   el promedio, un módulo callado que falta **sube** la normalización de los demás: es el mismo
   problema de la dopamina promediada (parte 3). Con un total fijo, menos unidades
   activas dan menos normalización, como en el cerebro.
5. **λ = 0,5, no 1.** Con λ = 1 dos de los 20 individuos sanos no aprendían la parte de a y b
   (precisión total 0,824 y 0,875; con más pasos o otra tasa tampoco). Con 0,5, la peor es
   0,977, y que falte `ruido` cambia la normalización en un 4 % (con 1, en un 7 %).

**Una corrección a la teoría, antes de correr los 20.** La predicción Q4 dice que `ruido`
intermitente deja peor que muerto **después de aprender**. Eso no puede pasar: si después de
la lesión no se aprende, cada ejemplo de la prueba ve o la red sana o la red sin `ruido`, y el
error medio es una mezcla de los dos, siempre menor que el de la red sin `ruido` (a 2/4, la
mitad). Vale para cualquier módulo, con o sin normalización. "Peor que muerto" solo puede salir
**antes de aprender**: muerto, la red aprende con la normalización más baja y se ajusta;
intermitente, la normalización salta de un ejemplo a otro y nadie puede ajustarse a eso. Q4 se
deja como estaba (se espera que falle por esta razón) y se agrega:

- **Q4b.** En la variante 2, antes de aprender, `ruido` a 2/4 intermitente deja la precisión
  total más baja que sin `ruido`, firme; en la variante 1, no (Q3).

Esta corrección se escribió después de ver la muestra del individuo 0, donde `ruido` después
de aprender da 0,964 intermitente y 0,940 muerto (lo que dice el argumento), y antes de
aprender 0,982 y 0,983 (una diferencia de 0,001, en la dirección de Q4b). Con un individuo no se
afirma nada; Q4b se decide con los 20.

En la misma muestra se ve que la atenuada a 2/4 puede no cambiar nada **aun después de
aprender** (`fuerte`: precisión en c 1,000): si dos de las cuatro unidades bastan, quitar las
otras dos no cuesta nada aunque no se aprenda. Eso va contra Q2, que se deja como estaba.

#### Pasos 3 a 5: la normalización, los mapas y el análisis (20-12-2026)

- **Paso 3.** La normalización es un dato de la tarea (`Tarea.lambda`, con `lambda_de(variante)`),
  hecha en el paso 2. Control 4: con λ = 0 vale exactamente 1.
- **Paso 4.** `modulos semillas N T` corre los 456 experimentos de cada individuo en las dos
  variantes, repartidos entre T trabajadores, con aviso de avance. Escribe
  `modulos_resultados.csv` (cada experimento con su huella y sus 4 medidas),
  `modulos_shapley.csv` (los Shapley de los tres mapas) y `modulos_q.csv` (los números de las
  predicciones). Control 7: los Shapley suman lo que va de la red vacía a la completa (mayor
  diferencia 7e-15). Control 10: con 1 y 2 trabajadores, el mismo CSV y la misma huella; el
  individuo 0 da la misma huella corrido solo o con otros.
- **Paso 5.** El análisis de Q1 a Q6 está en el mismo `modulos semillas` (no en un programa
  aparte: los datos ya están en memoria). `modulos_analisis.py` lo repite desde el CSV: los 62
  números coinciden hasta 1e-6 (el redondeo del CSV a 6 decimales).
- **Paso 6, en la nube.** Un individuo, en `corrida_modulos_1/` (huella del individuo 0,
  variante 1: `5243028291577015640`; 912 experimentos en 37 s con 2 trabajadores). Con un
  individuo no se afirma nada.

**Un cambio más, antes de los 20: la tasa baja en el último cuarto.** Con la tasa fija hasta el
final, la red terminaba en el ruido de los últimos ejemplos. Se vio en el mapa de todo o nada
del individuo 0: `ruido`, que sin normalización no aporta nada, tenía un Shapley de -0,198 en
la precisión total. La razón: su actividad fija es una dirección más para la constante de la
salida, así que con `ruido` la constante se aprende más rápido y queda más ruidosa al final
(la red vacía da -0,02 y con `ruido`, -0,45). Eso no es un papel de `ruido` sino del
aprendizaje sin terminar, y además va contra lo que supone el argumento de la sección 1 (que
el aprendizaje llegue cerca del óptimo). Ahora la tasa es fija en los primeros 3/4 y baja en
línea recta hasta 0 en el último cuarto. Con la tasa bajando desde el principio, dos
individuos sanos quedaban en 0,898 y 0,856; con la de ahora, la peor red sana es 0,985 (sin
normalización) y 0,962 (con), y el Shapley de `ruido` sin normalización pasó a -0,001.

**Dos precisiones de lectura, escritas antes de correr los 20:**

- **Q3.** El argumento de la sección 1 habla del error cuadrático (la medida 0). Las medidas 1
  a 3 le quitan al error su promedio: un módulo muerto deja una constante que esas medidas no
  cuentan, y uno intermitente deja una constante que se prende y se apaga, que sí cuentan.
  Ahí "intermitente peor que muerto" puede salir sin contradecir el argumento. Q3 se responde
  como está escrita (todas las medidas) y también solo en la precisión total.
- **Q5** no decía en qué momento. Se responde antes de aprender, como Q1 y Q4b (es donde el
  argumento dice que puede aparecer); el programa imprime también el otro momento.

### 11. Resultados (20 individuos, PC del autor)

`corrida_modulos/`: 18.240 experimentos en 7 min 57 s con 12 trabajadores. Huella del
individuo 0 `5243028291577015640` (la misma que en la nube); huella de todo
`1546395933863943128`. Control 7: mayor diferencia 2,8e-14. `modulos_analisis.py`: los 62
números coinciden hasta 6,9e-7, sin diferencias en conteos ni en "firme" (6 casos con valores
que el CSV redondea a 0).

| predicción | se esperaba | salió |
|---|---|---|
| **Q1** la atenuada subestima al que compensa | razón de `fuerte` (precisión en c), atenuada menos intermitente, negativa y firme antes de aprender, en las dos variantes | **Sí.** -0,504 y -0,503, negativa en los 20 individuos de cada variante. Atenuado a 2/4, `fuerte` recibe Shapley 0,000 en la precisión en c; muerto, 1,000 |
| **Q2** sin aprendizaje después de la lesión, eso se achica | menos de la mitad y no firme, después de aprender | **Sí.** -0,032 y -0,093, negativa en 11 y 12 de 20, no firme. Pero con mucha variación (de -0,52 a +0,92): en algunos individuos la atenuada sigue escondiendo a `fuerte` sin aprender, porque dos de sus cuatro unidades le bastan |
| **Q3** sin normalización, nadie intermitente peor que muerto | ninguno firme, en ninguna medida | **En la precisión total, sí** (ninguno de los 6 módulos, en los dos momentos). En las medidas de una parte, después de aprender, 8 casos firmes: lo que se anticipó en el paso 4 (la constante que se prende y se apaga) |
| **Q4** `ruido` intermitente peor que muerto, después de aprender | (se esperaba false por el argumento del paso 2) | **No**, como dice el argumento: intermitente es mejor que muerto en los 20 (0,006 de media) |
| **Q4b** lo mismo, antes de aprender, con normalización | firme, y sin normalización no | **No.** Con normalización, peor en 15 de 20, pero por muy poco (mediana -0,0003) y un individuo al revés (+0,084, el que aprende peor con normalización): no firme. Sin normalización, 12 de 20, mediana 0,000 |
| **Q5** el mapa intermitente sobrestima a `ruido` | firme antes de aprender | **No.** -0,001 de media, 13 de 20 negativos |
| **Q6** la pareja redundante | interacción negativa en los 20 | **Sí.** -0,320 de media, negativa en los 20, en las dos variantes |

#### Qué queda

1. **La mitad del candidato A se sostiene en un sistema distinto, con su mecanismo:** la lesión
   atenuada esconde a un módulo que hace falta (Shapley de 1,000 a 0,000, en los 20
   individuos) cuando el resto puede compensar aprendiendo, y casi todo eso desaparece si la
   lesión llega cuando ya no se aprende. Lo que queda después de aprender viene de unidades de
   sobra dentro del módulo.
2. **La otra mitad no salió con la normalización:** `ruido` intermitente no deja peor que
   muerto ni el mapa intermitente lo sobrestima. Con λ = 0,5, que falte `ruido` mueve la
   normalización un 4 %, y la red casi no lo nota (va en la dirección esperada en 15 de 20,
   con un tamaño de 3 diezmilésimas). El efecto del circuito (`valor_4`) necesita algo más
   fuerte que esto: allí la suma de las regiones de valor es fija y su sorpresa vuelve como
   señal de aprendizaje para todas.
3. **El argumento teórico se confirma:** con una salida que se aprende y un aprendizaje que
   llega cerca del óptimo, ningún módulo intermitente deja la red peor que muerto en el error
   cuadrático, en ningún momento; y después de aprender, sin volver a aprender, no puede
   pasar nunca (Q4). "Peor que muerto" es una señal de que algo en el sistema no puede
   aprender a ignorar al que falla.

#### Lo que no se esperaba

Después de aprender, los dos mapas parciales cambian mucho respecto del de todo o nada, en
direcciones que no se predijeron: en la precisión total, `par_1` pasa de 0,124 (todo o nada) a
0,491 (intermitente) y 0,758 (atenuado), y `general` de 0,076 a 0,292 y 0,214; casi nada es
firme, porque depende de cuál de los módulos redundantes se quedó con el trabajo en cada
individuo. Queda como observación, no como resultado.

# Parte 7. Comparaciones múltiples

*(Antes `DISENO_ESTADISTICA.md`.)*

Escrito el 20-12-2026, **antes de calcular ningún valor p**. Viene de la hoja de ruta (parte 1).

### 1. La pregunta

En todo el proyecto, un resultado es "firme" si tiene el mismo signo en los 20 individuos y la
media a más de 2 errores estándar de 0 (`firme_signo` en `circuito.scar`; `firme` en
`modulos.scar` y `modulos_analisis.py`). Se miran muchos resultados a la vez (cada mapa de
Shapley del circuito tiene 192 celdas) y no se corrige por comparaciones múltiples. ¿Cuáles de
las afirmaciones del artículo sobreviven a una corrección?

No se corre nada nuevo: solo se analizan los archivos que ya existen.

### 2. La prueba

- **Prueba del signo exacta, bilateral**, sobre los 20 individuos de cada celda. Con n valores
  distintos de 0, de los que k tienen el signo menos frecuente,
  p = mín(1, 2 · P(X ≤ k)), con X ~ Binomial(n, 1/2).
- **Ceros:** los valores exactamente 0 no cuentan (se baja n). Una celda con los 20 en 0 tiene
  p = 1. Así lo hace la prueba del signo de siempre.
- **Por qué esta prueba:** no supone nada sobre la forma de la distribución, coincide con la
  primera mitad de "firme" (el signo en cada individuo) y con 20 de 20 da p = 2 · 0,5²⁰ ≈
  1,9 × 10⁻⁶.
- La segunda mitad de "firme" (la media a más de 2 errores estándar) no se cambia: se sigue
  informando, pero la corrección se hace sobre la prueba del signo.

### 3. Las familias

Una celda es una cantidad con un valor por individuo. Las familias son:

| familia | archivo | celdas |
|---|---|---|
| `shapley` | `corrida_20/shapley_semillas.csv` (Shapley) | región × medida × momento |
| `lesion_sola` | el mismo archivo (lesión sola) | región × medida × momento |
| `grupos` | `corrida_20/grupos.csv` (lesión del grupo, Shapley del grupo, suma de los Shapley) | grupo × medida × momento × cantidad |
| `interacciones` | `corrida_20/interacciones.csv` | tipo × pareja × medida × momento |
| `owen` | `owen.csv` | región × medida × momento |
| `suma_*` | lo mismo con la dopamina sumada (`corrida_suma/`) | igual |
| `parciales` | `corrida_parciales/parciales.csv`: cada región a 1/4, 2/4 y 3/4 menos la misma región muerta, y la muerte en el ensayo k menos la región ausente desde el principio | región × salud (o k) × medida × momento |
| `atenuadas` | `corrida_atenuadas/atenuadas.csv`: igual, con la forma atenuada, y además atenuada menos intermitente al mismo nivel | igual |
| `modulos` | `corrida_modulos/modulos_shapley.csv` | variante × mapa × momento × módulo × medida |
| `pruebas` | `corrida_peor/*.txt`: los conteos de signos que ya imprimen | uno por línea |

Las celdas de `parciales` y `atenuadas` se arman con todo lo demás sano (salud 4/4 y sin muerte
en las otras 11 regiones), igual que en los análisis que ya se publicaron.

Se corrige de dos formas:

1. **Por familia** (Holm-Bonferroni dentro de cada familia, α = 0,05): la forma habitual.
2. **Familia única** (Holm-Bonferroni sobre todas las celdas de todas las familias juntas): la
   forma más dura. El artículo informa las dos.

### 4. Controles

1. Para cada celda que ya aparece en un informe, el conteo de signos debe coincidir con el que
   imprime el informe de SCAR (`negativos N de 20`). Se comparan al menos las de la sección 7.
2. El número total de celdas se imprime por familia, antes de corregir.
3. La referencia: la prueba del signo se escribe a mano (combinatoria exacta con enteros) y se
   comprueba contra tres valores calculados a mano: 20 de 20 → 1,907 × 10⁻⁶; 19 de 20 →
   4,005 × 10⁻⁵; 18 de 20 → 4,025 × 10⁻⁴.

### 5. Predicciones (antes de calcular)

- **E1.** Todas las celdas "firmes" (20 de 20 con el mismo signo) sobreviven a Holm **por
  familia**, porque 1,9 × 10⁻⁶ queda bajo 0,05 / (número de celdas de cualquier familia).
- **E2.** Todas las celdas firmes sobreviven también a Holm con la **familia única**, siempre que
  el total de celdas sea menor que 26.214 (= 0,05 / 1,9 × 10⁻⁶). Se predice que el total queda
  bajo ese número.
- **E3.** Las tendencias "19 de 20" (p ≈ 4,0 × 10⁻⁵) sobreviven por familia en las familias de
  menos de unas 1.250 celdas, y **no** sobreviven con la familia única si el total pasa de 1.250.
- **E4.** Las tendencias "18 de 20" o menos (p ≥ 4,0 × 10⁻⁴) no sobreviven con la familia única.

Cuál de las afirmaciones "N de 20" del artículo cae en cada caso no se predice una por una: es lo
que responde el cálculo.

### 6. Las afirmaciones del artículo que se revisan una por una

| | afirmación | celda |
|---|---|---|
| A1 | quitar las cuatro dopamina baja la ganancia | `grupos`: lesión del grupo dopamina, ganancia, antes |
| A2 | el Shapley del grupo dopamina es positivo | `grupos`: Shapley del grupo dopamina, ganancia, antes |
| A3 | Owen de cada dopamina positivo (cuatro celdas) | `owen`: dopamina_1..4, ganancia, antes |
| A4 | interacción de orden 4 de la dopamina negativa | `interacciones`: orden 4, ganancia, antes |
| A5 | dopamina con relojes, positiva; los dos actores, negativa | `interacciones` |
| A6 | `valor_3` y `valor_4` firmes en la precisión | `shapley`: precisión, antes |
| A7 | con la suma, la interacción de orden 4 es positiva (18 de 20) | `suma_interacciones` |
| A8 | `valor_4` intermitente a 2/4 peor que muerta (20 de 20) | `parciales` |
| A9 | `actor_1` muerto en el ensayo 150 peor que ausente (19 de 20) | `parciales` |
| A10 | `valor_4` atenuada a 2/4 mejor que muerta y que intermitente (20 de 20) | `atenuadas` |
| A11 | Q1: atenuado menos intermitente, negativo en cada variante (20 de 20) | `modulos` |
| A12 | prueba 1: `ruido` con el peso fijo peor que muerto (19 de 20) | `pruebas` |
| A13 | prueba 2: TD 20 de 20; MC 19 de 20; TD con la tasa de MC 20 de 20 | `pruebas` |
| A14 | Q4b: `ruido` intermitente peor que muerto (15 de 20) | `modulos` (variante 2) |

### 7. Pasos

1. `estadistica.py`: lee los archivos, arma las celdas, imprime cuántas hay por familia,
   calcula p y Holm (por familia y con la familia única), escribe `estadistica.csv` (una fila por
   celda) e `informe_estadistica.txt` (resumen, E1 a E4 y A1 a A14).
2. Controles de la sección 4.
3. Resultados aquí, en el artículo (2.3 y al lado de cada resultado clave) y en parte 1.

### 8. Resultados (20-12-2026, en la nube; `estadistica.py`, `estadistica.csv`, `informe_estadistica.txt`; repetido en el PC del autor con el mismo informe)

**Controles.** La prueba coincide con los valores a mano (20/20 → 1,907 × 10⁻⁶; 19/20 →
4,005 × 10⁻⁵; 18/20 → 4,025 × 10⁻⁴). Los conteos de signos coinciden con los que ya imprimía
SCAR en todas las celdas comparadas: seis de la red de módulos (`modulos_q.csv`: `ruido` en las
dos variantes y momentos, Q1 y Q2) y cuatro de las parciales (`actor_1` a 1/4: 17 de 20;
`valor_1`, `valor_2` y `valor_4` a 2/4: 17, 15 y 20 de 20, con las mismas medias).

**Celdas:** 6.649 en 14 familias (entre 19 y 1.200 por familia).

| predicción | resultado |
|---|---|
| E1. Las celdas 20 de 20 sobreviven por familia | **sí**: 1.620 de 1.620 |
| E2. También con la familia única (6.649 < 26.214) | **sí**: 1.620 de 1.620 |
| E3. Las 19 de 20 sobreviven por familia, no con la familia única | **sí**: 283 de 283 por familia; 0 con la familia única |
| E4. Las 18 de 20 no sobreviven con la familia única | **sí**: 0 de 227 |

**Las afirmaciones del artículo** (p sin corregir; p de Holm por familia / con la familia única):

| | afirmación | signos | p | por familia | familia única |
|---|---|---|---|---|---|
| A1 | quitar las cuatro dopamina baja la ganancia | 20 de 20 | 1,9 × 10⁻⁶ | 3,7 × 10⁻⁴ sí | 0,013 sí |
| A2 | Shapley del grupo dopamina positivo | 20 de 20 | 1,9 × 10⁻⁶ | 3,7 × 10⁻⁴ sí | 0,013 sí |
| A3 | Owen de cada dopamina positivo (las cuatro) | 20 de 20 | 1,9 × 10⁻⁶ | 3,7 × 10⁻⁴ sí | 0,013 sí |
| A4 | orden 4 de la dopamina negativa | 20 de 20 | 1,9 × 10⁻⁶ | 2,2 × 10⁻³ sí | 0,013 sí |
| A5 | dopamina con relojes positiva; actores negativa | 20 de 20 | 1,9 × 10⁻⁶ | 2,2 × 10⁻³ sí | 0,013 sí |
| A6 | `valor_3` y `valor_4` en la precisión | 20 de 20 | 1,9 × 10⁻⁶ | 3,7 × 10⁻⁴ sí | 0,013 sí |
| A7 | con la suma, orden 4 positiva | **18 de 20** | 4,0 × 10⁻⁴ | **0,31 no** | **1 no** |
| A8 | `valor_4` intermitente 2/4 peor que muerta | 20 de 20 | 1,9 × 10⁻⁶ | 2,1 × 10⁻³ sí | 0,013 sí |
| A9 | `actor_1` muerto en 150 peor que ausente | 19 de 19 (un empate) | 3,8 × 10⁻⁶ | 4,1 × 10⁻³ sí | 0,019 sí |
| A10 | `valor_4` atenuada mejor que muerta y que intermitente | 20 de 20 | 1,9 × 10⁻⁶ | 2,3 × 10⁻³ sí | 0,013 sí |
| A11 | Q1 en las dos variantes | 20 de 20 | 1,9 × 10⁻⁶ | 9,2 × 10⁻⁴ sí | 0,013 sí |
| A12 | prueba 1, peso fijo | 19 de 20 | 4,0 × 10⁻⁵ | 5,2 × 10⁻⁴ sí | **0,20 no** |
| A13 | prueba 2: TD | 20 de 20 | 1,9 × 10⁻⁶ | 3,6 × 10⁻⁵ sí | 0,013 sí |
| A13 | prueba 2: MC mejor | 19 de 20 | 4,0 × 10⁻⁵ | 5,2 × 10⁻⁴ sí | **0,20 no** |
| A13 | prueba 2: TD con la tasa de MC | 20 de 20 | 1,9 × 10⁻⁶ | 3,6 × 10⁻⁵ sí | 0,013 sí |
| A14 | Q4b (ya se informaba como no firme) | 15 de 20 | 0,041 | 1 no | 1 no |

**Lectura.**

1. Todo lo que el artículo llama "firme" sobrevive a Holm, también en la forma más dura (las
   6.649 celdas juntas). La debilidad que se temía no cambia ninguna conclusión firme.
2. Las tendencias "19 de 20" sobreviven dentro de su familia, pero no con la familia única. Eso
   toca a dos afirmaciones de la sección 5: la prueba 1 (`ruido` con el peso fijo) y que con MC
   `valor_4` intermitente sea **mejor** que muerta. Lo central de la prueba 2 (con TD es peor, 20
   de 20, y con la tasa de MC sigue peor, 20 de 20) sobrevive a todo.
3. **Lo que no sobrevive:** con la dopamina sumada, que la interacción de orden 4 sea positiva (18
   de 20) no pasa la corrección ni dentro de su familia. Lo que sigue en pie de "con la suma, las
   cuatro se complementan" es la caída gradual (una sola dopamina viva sostiene menos del 93 % en
   los 20 individuos); el cambio de signo de la interacción hay que presentarlo como tendencia.
4. En A12 el individuo que no es negativo da 0,000 a tres decimales; se contó como positivo, que
   es la opción conservadora (como empate, p bajaría a 3,8 × 10⁻⁶).
5. Además de lo que listaba la sección 3, las familias `parciales` y `atenuadas` incluyen los
   mapas de Shapley a 2/4 que ya había calculado SCAR (`P1_shapley_s`); se agregaron para que
   esos mapas también queden corregidos.

# Parte 8. La red de módulos aprendiendo con diferencias temporales

*(Antes `DISENO_TD_MODULOS.md`.)*

Escrito el 20-12-2026, **antes de escribir código y antes de correr**. Viene de la hoja de ruta (parte 1).

### 1. La pregunta

En el circuito, una región de valor que falla a ratos (`valor_4`) deja peor que muerta, y el mapa
intermitente la sobrestima. La prueba 2 mostró que la causa es aprender con diferencias
temporales (TD): con Monte Carlo (MC) el efecto se da vuelta. En la red de módulos, que aprende
con el error de cada ejemplo, el efecto no apareció (parte 6, Q4b y Q5).

**Si la teoría es correcta, debería bastar con que la red de módulos aprenda con TD para que
aparezca, y no debería aparecer con MC.** Es el mismo cambio de una sola cosa que la prueba 2,
pero en otro sistema.

### 2. Qué cambia y qué no

No cambia nada de la red (parte 6, sección 3): los seis módulos, sus campos
receptivos, las 4 unidades `tanh` por módulo, la salida lineal con pesos aprendidos, el sesgo
fijo de `ruido`, los pesos iniciales, la tasa (0,05) y el total de actualizaciones (20.000). Se
usa solo la **variante 1** (sin normalización), porque es en la que la teoría dice que, con el
error de cada ejemplo, no puede haber "peor que muerto".

Cambia la tarea, para que haya un tiempo en el que predecir:

- **Un episodio** son T = 5 pasos. Al empezar se sortea un ejemplo (a, b, c, d) con la misma
  función pura de siempre; la entrada queda igual los 5 pasos (como la luz del circuito, que
  queda prendida).
- **El premio** llega al final del último paso y vale y(a, b, c, d) (la función de siempre). En
  los otros pasos no hay premio.
- **Lo que aprende la red:** en cada paso t, su salida V_t es la predicción del premio que viene.
  El valor verdadero es y en todos los pasos.
- **El objetivo de cada paso:**
  - **TD:** el objetivo de V_t es V_{t+1}, calculado en el paso siguiente con los módulos que
    estén presentes en ese paso; en el último paso, el premio. Es TD(0) con γ = 1: el gradiente
    pasa solo por V_t (semi-gradiente), como en el circuito.
  - **MC:** el objetivo de V_t es el premio del episodio (y), en todos los pasos.
- **Actualizaciones:** una por paso, 4.000 episodios × 5 pasos = 20.000, la misma cantidad que la
  red original.
- **La intermitencia** se decide por paso, con la misma función pura (individuo, módulo, paso
  global), en el entrenamiento y en la prueba. Un módulo ausente en el paso t da 0 en V_t y no
  aprende de ese paso (la regla de fondo de siempre).

Con MC, la tarea es la misma red original repetida 5 veces por ejemplo: un control interno.

### 3. Qué se mide

Las mismas cuatro precisiones de siempre (total, parte de a y b, parte de c, parte de d), en los
mismos conjuntos de prueba de 500 ejemplos. Para cada ejemplo de prueba se corre un episodio con
la intermitencia de esos pasos, y la predicción que se mide es la media de V_t en los 5 pasos.
También se informa el error del valor de cada paso, como descripción.

Los experimentos, por individuo y regla (TD, MC), en los dos momentos (antes y después de
aprender):

- la red sana;
- cada módulo muerto, intermitente a 2/4 y atenuado a 2/4 (6 × 3);
- los mapas de Shapley de todo o nada e intermitente a 2/4 (64 combinaciones cada uno).

Por individuo: 2 reglas × 2 momentos × (64 + 64 + 18) = 584 experimentos (las combinaciones
repetidas, como la red sana, se calculan una vez). Con 20 individuos, unos 11.680.

### 4. Predicciones (antes de correr)

Con la lección de la prueba 1, cada criterio mira el tamaño, y la significación se toma de la
prueba del signo de la parte 7, con Holm sobre las predicciones principales (P1 y P2: 4 pruebas).

- **P0 (control).** La red sana aprende con las dos reglas: precisión total final mayor que 0,9
  en los 20 individuos, con TD y con MC. Si con TD no aprende, se elige otra tasa mirando solo la
  red sana (como en la prueba 2), se anota y se dice.
- **P1 (la principal).** Con **TD**, antes de aprender, `ruido` intermitente a 2/4 deja la
  precisión total **peor que muerto**: negativo con p corregido < 0,05 y la media de la
  diferencia por debajo de −0,005.
- **P1b.** Con **MC**, lo mismo **no** pasa: la diferencia no es negativa con p corregido < 0,05,
  o su media queda por encima de −0,005.
- **P2.** Con **TD**, el mapa intermitente **sobrestima** a `ruido` en la precisión total: su
  Shapley intermitente menos su Shapley de todo o nada es positivo con p corregido < 0,05.
  **P2b.** Con **MC**, no.
- **P3 (consecuencia de la teoría, sección 5.1 del artículo).** Después de aprender, sin seguir
  aprendiendo, ningún módulo intermitente a 2/4 deja la precisión total peor que muerto, con
  ninguna regla: cada paso de prueba ve el sistema sano o el sistema sin el módulo, y el error
  medio es una mezcla de los dos.
- **Sin predicción** (se informa): `debil` (aporta poco) con TD; los otros módulos; las otras
  medidas.

### 5. Controles

1. **Que no se rompió nada:** con T = 1 y MC, la red tiene que dar exactamente las huellas de la
   red original (`modulos muestra`, individuo 0: 7623456297286534261), porque es la misma cuenta.
2. **Referencia independiente:** la regla TD y la tarea por episodios se escriben también en
   `modulos.py`, y la huella del individuo 0 (sano, TD y MC) tiene que coincidir bit a bit.
3. **Estabilidad:** el mayor peso absoluto al final queda bajo 50 en todos los experimentos; si
   no, el experimento se informa como divergente y no se usa en las predicciones.
4. **La regla de fondo:** un módulo ausente en el paso t no cambia sus pesos en ese paso (se
   comprueba en la muestra).

### 6. Pasos

1. Tarea por episodios y regla TD/MC en `modulos.scar`, como dato (como `Tarea.aprendizaje` en el
   circuito), sin tocar la red original; controles 1 y 4.
2. Lo mismo en `modulos.py`; control 2.
3. `modulos td N T`: los experimentos de la sección 3, con P0 a P3 impresos como verdadero o
   falso; análisis con la prueba del signo y Holm.
4. Una semilla en la nube; después los 20 individuos (en la nube si el tiempo lo permite, y
   repetido en el PC del autor).
5. Resultados aquí, en el artículo y en parte 1.

### 7. Límites que se saben de antes

- Es la misma red de la fase anterior: lo que se prueba es la regla de aprendizaje en otro
  sistema, no otra arquitectura (eso es la parte 9).
- Con la entrada fija durante el episodio, el valor verdadero es el mismo en todos los pasos; la
  única diferencia entre TD y MC es de dónde sale el objetivo. Es a propósito: aísla el supuesto 2.
- Con T = 5 y γ = 1, el objetivo de TD encadena 4 predicciones antes del premio; otro T podría
  dar otro tamaño. T se fija aquí y no se cambia después de ver lesiones.

### 8. Lo que se hizo

#### Pasos 1 y 2 en SCAR (20-12-2026, en la nube)

- `modulos.scar` tiene ahora en `Tarea` los datos `episodio` (pasos por episodio; 1 = la tarea
  original) y `td`. Con episodio 1 y sin TD, la cuenta es la misma: **control 1**, `modulos
  muestra` da la huella de siempre (7623456297286534261) y `modulos lesiones` da un archivo
  idéntico byte a byte a `lesiones_modulos_referencia.txt`.
- **Control 4:** `modulos td_muestra` entrena 500 pasos con TD, `par_1` muerto y `ruido`
  intermitente a 2/4; los pesos de `par_1` no se mueven y los de `ruido` no cambian en los pasos
  en que no está: verdadero.

#### La tasa, elegida mirando solo la red sana (20-12-2026, antes de correr ninguna lesión)

Con la tasa de siempre (0,05), la red sana con TD aprende peor que con MC y no cumple P0:

| tasa | MC: precisión total media (la menor) | TD: media (la menor) |
|---|---|---|
| 0,02 | 0,953 (0,853) | 0,825 (0,699) |
| 0,05 | 0,980 (0,935) | 0,918 (0,848) |
| **0,10** | **0,983 (0,940)** | **0,957 (0,855)** |
| 0,15 | 0,941 (0,829) | 0,935 (0,852) |
| 0,20 | 0,743 (0,642) | 0,762 (0,645) |

(`modulos td_sanos 20 T`, 20 individuos sanos, 20.000 pasos.)

- **P0, como estaba escrito, no se cumple con ninguna tasa:** con TD siempre hay algún individuo
  sano por debajo de 0,9 (el menor queda entre 0,85 y 0,86). Se informa así.
- **Decisión:** la tasa es **0,10** para las dos reglas (la misma para las dos, para que lo único
  que cambie sea la regla). Es la que da la mayor precisión media a la red sana con las dos
  reglas. Se eligió sin mirar ninguna lesión, como la tasa de MC en la prueba 2 del circuito.
- Lo que no se cambió: T, la cantidad de pasos, la red y los criterios de P1 a P3.

#### Resultados (20-12-2026, en la nube; `corrida_td/td_20.txt`, `modulos_td_resultados.csv`, `modulos_td_shapley.csv`)

`modulos td 20 2`: 10.720 experimentos en 9 min 50 s. Huella de todo: `15386673448290862625`.
Repetida en el PC del autor con 12 trabajadores (5 min 13 s): `modulos_td_resultados.csv` y
`modulos_td_shapley.csv` idénticos byte a byte, y la misma huella de todo.

**Controles.**

- Control 1 y control 4: verdaderos (arriba).
- **Control 2:** `python3 modulos.py td 0` da, bit a bit, las seis huellas del individuo 0 que
  escribe SCAR: la red sana, `ruido` muerto y `ruido` intermitente a 2/4, con MC y con TD
  (8387496253802783365, 17468877150006773992, 15746469046896805106; 383041222946838436,
  5448676116351470865, 9474762999024196526).
- **Control 3:** el mayor peso de los 10.720 experimentos es 3,50; ninguno diverge.
- El análisis de P1 y P2 se recalculó en Python desde los CSV (Shapley exacto, prueba del signo y
  Holm): los mismos números.

**Las predicciones** (p de la prueba del signo; p corregido con Holm sobre las 4 pruebas):

| | predicción | resultado | p corregido | |
|---|---|---|---|---|
| P0 | la red sana aprende (> 0,9 en los 20) | MC: menor 0,940; TD: menor 0,855 | | **no** (ya se sabía, sección 8) |
| P1 | TD: `ruido` intermitente peor que muerto | media −0,0001 [−0,044; 0,066], negativa en 15 de 20 | 0,083 | **no** |
| P1b | MC: no | media −0,0006, negativa en 13 de 20 | 0,26 | sí |
| P2 | TD: el mapa intermitente sobrestima a `ruido` | +0,0067, positiva en 16 de 20 | 0,047 | sí (justo) |
| P2b | MC: no | −0,0202, negativa en 16 de 20 | 0,047 | sí |
| P3 | después de aprender, ningún intermitente firme peor que muerto | ninguno, con ninguna regla | | sí |

**Lo comprobado.**

1. **"Peor que muerto" no aparece en la red de módulos con TD.** `ruido` intermitente a 2/4 queda
   prácticamente igual que muerto (media −0,0001; el criterio pedía menos de −0,005 y no llega
   a ser significativo). La predicción principal no se cumple.
2. **El mapa sí cambia de dirección con la regla**, aunque poco: con TD, el Shapley de `ruido` en
   el mapa intermitente queda algo por encima del de todo o nada (+0,007, en 16 de 20); con MC,
   por debajo (−0,020, en 16 de 20). Las dos pasan la corrección por muy poco (0,047).
3. La consecuencia de la teoría para después de aprender (P3) se cumple con las dos reglas.
4. Sin predicción: `fuerte` intermitente es mucho mejor que muerto con las dos reglas (+0,46
   con MC y +0,20 con TD), porque es el único que ve c; `debil`, `general` y la pareja quedan
   cerca de 0 con las dos reglas.

**Lo que es solo una idea (no se probó).** En la red de módulos, `ruido` llega a la salida por un
peso que se aprende, así que se puede callar (el supuesto 1 se cumple), y el error de TD solo
mueve la predicción de la salida. En el circuito, el error de TD es además la señal de
aprendizaje de todos (la sorpresa de la dopamina, que también usan los actores). Una explicación
posible es que TD solo no basta, y que hace falta además que el error sea la señal de todos o que
la pieza no se pueda callar. Para probarla habría que cambiar una de esas cosas a la vez.

**Qué cambia en el artículo.** La teoría de la sección 5 decía que "peor que muerta" aparece si
el sistema no puede callar a la región **o** si aprende con diferencias temporales. La prueba 2
mostró que, en el circuito, TD es necesario (con MC el efecto se da vuelta). Esta fase muestra
que **TD no es suficiente en general**: en la red de módulos, con TD y un módulo que se puede
callar, no aparece. Lo que sí se repite, en pequeño, es que la regla de aprendizaje cambia la
dirección en que el mapa intermitente se equivoca con la pieza que no aporta.

# Parte 9. Un tercer sistema, entrenado y sin papeles puestos a mano

*(Antes `DISENO_TERCERO.md`.)*

Escrito el 20-12-2026, **antes de escribir código y antes de correr**. Viene de la hoja de ruta (parte 1).
Elección del autor: una red actor-crítico grande en la que el error de TD entrena a todos.

### 1. Las preguntas

1. **Generalidad.** En los dos sistemas anteriores, hechos a mano, las dos formas de lesión
   incompleta tuercen el mapa en direcciones opuestas: la atenuada subestima a quien hace falta
   pero puede compensar aprendiendo, y (en el circuito) la intermitente sobrestima a quien
   estorba cuando falla. ¿Pasa lo mismo en una red entrenada de forma estándar, donde nadie le
   puso un papel a cada módulo?
2. **La explicación pendiente de la parte 8.** En la red de módulos, aprender con TD no bastó para
   que un módulo intermitente dejara la red peor que muerto. Una explicación posible es que en el
   circuito el error de TD es la señal de aprendizaje de todos (la dopamina), y en la red de
   módulos solo movía la salida. **En este sistema el error de TD entrena a todos**: si la
   explicación es correcta, aquí sí debería aparecer "peor que muerto" con TD y no con MC.

### 2. La tarea

Una versión más rica de la tarea del circuito, con varias señales y tiempos.

- **Episodio:** 20 pasos. En el paso 2 aparece una de 4 señales (al azar, función pura de
  individuo y episodio) y queda prendida hasta el final.
- **Premios:** cada señal anuncia un premio de distinto tamaño a distinto tiempo: la señal 0, 1,0
  a los 8 pasos; la 1, 0,6 a los 11; la 2, 0,3 a los 14; la 3, nada. El premio llega solo si la
  red "lamió" en alguno de los 3 pasos anteriores. Cada lamida cuesta 0,05.
- **La mejor ganancia posible** por episodio, en promedio: (1,0 + 0,6 + 0,3 + 0) / 4 − 0,05 × 3/4
  = 0,4375 (una lamida justa en cada episodio con premio, ninguna con la señal 3).
- **Entradas (14):** qué señal está prendida (4, una por señal) y el tiempo desde la señal en 10
  campanas gaussianas (centros 0, 2, ..., 18; ancho 1,5; todas en 0 antes de la señal). El tiempo
  llega como entrada, no como un módulo.

### 3. La red

- **10 módulos de 6 unidades `tanh`** (60 unidades). **Todos ven las 14 entradas**: nadie les
  da un campo receptivo ni un papel. Los papeles, si aparecen, salen del entrenamiento.
- **Crítico:** V = una salida lineal de las 60 unidades. **Actor:** la probabilidad de lamer es
  una sigmoide de otra salida lineal de las 60 unidades. Lamer o no se decide con un número al
  azar que es función pura de (individuo, episodio, paso), como todo el azar del proyecto.
- **Aprendizaje (el error entrena a todos):** con el error δ de cada paso, se actualizan la
  salida del crítico (δ ∇V), la del actor (δ ∇ log π de lo que hizo) y **los pesos de entrada de
  todas las unidades**, por las dos vías (retropropagación desde el crítico y desde el actor).
  - **TD:** δ = r + V(t+1) − V(t), con V(t+1) calculado con los módulos presentes en el paso
    t+1 (semi-gradiente).
  - **MC (el control):** δ = G(t) − V(t), con G(t) el premio total que de verdad llegó desde t
    hasta el final del episodio (la actualización se hace al final de cada episodio, paso por
    paso, con los pesos de ese momento).
  - Lo único que cambia entre las dos reglas es δ. La tasa, la cantidad de episodios y todo lo
    demás es igual.
- **Los pesos iniciales** salen del hash del individuo, como siempre.
- **La regla de fondo:** un módulo ausente en un paso da 0 en las dos salidas y no aprende de ese
  paso (su gradiente es 0).

### 4. Las lesiones y los mapas

- Las tres formas de siempre: **todo o nada**, **intermitente** a 2/4 (el módulo entero participa
  en cada paso con probabilidad 1/2, función pura de individuo, módulo y paso) y **atenuada** a
  2/4 (le quedan 3 de sus 6 unidades).
- Dos momentos: **antes de aprender** (se entrena con la lesión puesta) y **después** (la lesión
  se pone sobre la red sana ya entrenada, solo en la prueba).
- **Mapas de Shapley exactos** con los 10 módulos como jugadores: 2¹⁰ = 1.024 combinaciones por
  mapa. Tres mapas (todo o nada, intermitente a 2/4, atenuado a 2/4), dos momentos, dos reglas.
- **Por qué 10 jugadores y no más:** con 12 serían 4.096 combinaciones por mapa, y el costo de
  entrenar cada una lo hace inviable; con más, habría que estimar Shapley por muestreo y sumar
  ese error. Se prefiere el valor exacto. El sistema es más grande que los anteriores en unidades
  (60) y en conexiones (todos ven todo), no en jugadores; y no tiene papeles puestos a mano.

### 5. Lo que se mide

En 400 episodios de prueba (otra rama del hash, 100 por señal), con la lesión puesta:

- **m0, ganancia** por episodio (premios menos el costo de las lamidas). Es la medida principal.
- **m1, error del valor:** la media de (V(t) − G(t))², sin la parte que no depende de la red.
- m2, lamidas fuera de la ventana; m3, premios por episodio (descriptivas).

### 6. Predicciones (antes de correr)

La significación es la prueba del signo de la parte 7 sobre los 20 individuos, con Holm sobre las
seis pruebas principales (A, C y D, con TD y con MC). Los criterios miran el tamaño (lección de
la prueba 1).

- **P0 (control).** La red sana aprende con las dos reglas: la ganancia media de los 20
  individuos es al menos el 80 % de la mejor posible (0,35), en cada regla. Si no, se cambia la
  tasa o la cantidad de episodios mirando solo la red sana, se anota y se dice, antes de correr
  ninguna lesión.
- **A (la atenuada subestima a quien compensa).** Antes de aprender, para cada individuo, la
  media sobre los módulos con Shapley de todo o nada positivo (en la ganancia) de
  r_aten − r_inter, donde r = φ(forma) / φ(todo o nada), es **negativa**: p corregido < 0,05 y
  media por debajo de −0,05. Se predice con las **dos reglas** (no depende de TD).
- **B (la atenuada necesita aprendizaje después).** Después de aprender, esa misma diferencia es
  menos de la mitad (en valor absoluto) que antes, con las dos reglas. Descriptiva, como Q2.
- **C (peor que muerto con TD).** Antes de aprender, sea el tercio de módulos de cada individuo
  con el Shapley de todo o nada más chico en la ganancia (3 módulos). La media de (intermitente
  − muerto) en la ganancia de esos módulos es **negativa con TD** (p corregido < 0,05 y media por
  debajo de −0,005) y **no con MC**.
- **D (el mapa intermitente sobrestima a los que menos aportan, con TD).** Para esos mismos
  módulos, la media de φ_inter − φ_todo (la diferencia y no la razón, porque φ_todo puede ser
  casi 0) es **positiva con TD** (p corregido < 0,05) y **no con MC**.
- **E (consecuencia de la teoría).** Después de aprender, ningún módulo intermitente deja la
  ganancia firme peor que muerto, con ninguna regla. (Con un actor que elige, la mezcla de
  sistemas no garantiza esto como en la red de módulos; se predice igual y se informa.)
- **Sin predicción:** qué papeles toman los módulos, las otras medidas, la interacción de las
  parejas.

**Qué significaría cada resultado.** Si A se cumple, la mitad "la atenuada esconde a quien
compensa" generaliza a una red entrenada. Si C y D se cumplen con TD y no con MC, la explicación
de la parte 8 gana apoyo (el error de TD que entrena a todos produce "peor que muerto"). Si C no se
cumple con TD, la explicación pierde apoyo y el artículo lo dice.

### 7. Controles

1. **Referencia independiente:** la tarea, la red y las dos reglas, reescritas en `tercero.py`;
   las huellas del individuo 0 (sano con TD y MC, y algunos módulos muertos, intermitentes y
   atenuados) tienen que coincidir bit a bit con SCAR.
2. **La regla de fondo:** un módulo ausente en un paso no cambia sus pesos en ese paso.
3. **Eficiencia:** en cada mapa, los 10 Shapley suman lo que va de la red vacía a la completa
   (error bajo 1e-9).
4. **Estabilidad:** el mayor peso absoluto queda bajo 50 en todos los experimentos.
5. **El costo**, medido con un individuo antes de decidir si los 20 corren en la nube o en el PC.

### 8. Cuántos experimentos

Por individuo y regla: 3 mapas × 1.024 combinaciones antes de aprender (cada una entrena una red)
más 1 red sana para el después (y 3 × 1.024 pruebas sin entrenar). Con 20 individuos y 2 reglas,
unas 123.000 redes entrenadas. El tamaño exacto de cada entrenamiento (episodios) se fija con la
red sana (P0) y el costo medido (control 5), antes de correr ninguna lesión.

### 9. Pasos

1. `tercero.scar`: la tarea, la red, las dos reglas, las lesiones; `tercero muestra` (sana, TD y
   MC); controles 2 y 4.
2. `tercero.py`: la referencia; control 1.
3. `tercero sanos N`: P0 y el costo; si hace falta, la tasa o los episodios, anotados antes de
   las lesiones.
4. `tercero semillas N T`: los mapas, con A a E impresos como verdadero o falso; CSV.
5. Un individuo en la nube; los 20 donde el costo lo permita, y repetido en el otro lado.
6. Resultados aquí, en el artículo y en parte 1.

### 10. Límites que se saben de antes

- No hay una verdad de base puesta a mano: las predicciones son sobre cómo se relacionan los
  mapas entre sí (la atenuada contra la intermitente; los que menos aportan), no sobre si el
  mapa acierta el papel de cada módulo.
- 10 jugadores, no más, para tener Shapley exacto.
- El tiempo llega como entrada (campanas gaussianas): la red no tiene que inventar un reloj.

### 11. Lo que se hizo

#### Cambios al diseño, mirando solo redes sanas (20-12-2026, antes de correr ninguna lesión)

Con la tarea y el aprendizaje tal como estaban escritos, la red sana no aprendía: con 2.000
episodios y tasa 0,05, MC llegaba al 39 % de la mejor ganancia, y TD dejaba de lamer del todo
(ganancia −0,003). Cambiar solo la tasa y los episodios, que era lo que el diseño permitía, no
alcanzó (TD quedó cerca de 0 en todas las combinaciones probadas). Se hicieron tres cambios,
cada uno con su razón, mirando solo redes sanas (`tercero sanos N T E A`):

1. **La red sabe si lamió (cambio de la tarea).** El premio depende de haber lamido en los 3
   pasos anteriores, pero eso no estaba en las entradas: el crítico veía lo mismo haya lamido o
   no, y con TD no podía darle crédito a la lamida (el estado no era de Markov). Se agregaron 3
   entradas: si lamió en cada uno de los 3 pasos anteriores (17 entradas en total). Con esto TD
   pasó de 0 a cerca del 50 %.
2. **El actor aprende a la mitad de la velocidad del crítico** (actor-crítico de dos escalas de
   tiempo, una práctica común). Afecta igual a las dos reglas: lo único que cambia entre TD y MC
   sigue siendo δ.
3. **8.000 episodios y tasa 0,02.**

La combinación se eligió con un criterio fijado antes de comparar: **la que da la mayor ganancia
a la peor de las dos reglas**, con 10 individuos sanos:

| tasa | episodios | actor | MC | TD | la peor |
|---|---|---|---|---|---|
| 0,03 | 4.000 | 1 | 51,4 % | 42,6 % | 42,6 % |
| 0,03 | 8.000 | 1 | 54,9 % | 53,4 % | 53,4 % |
| 0,02 | 8.000 | 1 | 65,6 % | 51,7 % | 51,7 % |
| 0,05 | 4.000 | 0,3 | 38,4 % | 54,6 % | 38,4 % |
| 0,05 | 8.000 | 0,3 | 37,1 % | 64,3 % | 37,1 % |
| 0,03 | 8.000 | 0,3 | 48,4 % | 64,2 % | 48,4 % |
| **0,02** | **8.000** | **0,5** | **58,8 %** | **58,2 %** | **58,2 %** |
| 0,03 | 8.000 | 0,5 | 56,1 % | 57,6 % | 56,1 % |
| 0,02 | 6.000 | 0,5 | 56,0 % | 51,6 % | 51,6 % |

(Con tasa 0,1 la red diverge.) Con los 20 individuos, la elegida da: **MC 59,9 %** (la menor
0,210) y **TD 61,2 %** (la menor 0,156) de la mejor ganancia posible.

- **P0, como estaba escrito (80 %), no se cumple.** Las dos reglas aprenden la tarea a medias y
  parejo, lo que permite compararlas, pero ninguna llega a la mejor conducta. Se informa así.
- **El costo:** 0,51 s por red con MC y 0,63 s con TD. Las ~123.000 redes de la corrida completa
  son unas 19 horas de procesador: en la nube (2 núcleos) no es viable; en el PC del autor (12
  hilos), unas 2 a 3 horas.
- **El control 2** (un módulo ausente no aprende de ese paso) sigue verdadero con las 17
  entradas.

#### Control 1 y una corrección de A (20-12-2026, antes de la corrida real)

- **Control 1:** con el individuo 0, las 8 huellas de `tercero muestra` (sana, y el módulo 0
  muerto, intermitente y atenuado, con MC y con TD) son iguales bit a bit a las de
  `python3 tercero.py`, con 200 episodios y con los 8.000 de siempre.
- **Corrección de A, vista en una prueba del flujo con redes de 20 episodios** (que no aprenden
  nada y no dicen nada de las predicciones): la media de las razones φ(forma) / φ(todo o nada)
  se dispara cuando un módulo tiene φ(todo o nada) positivo pero casi 0 (salieron valores de
  16). A se calcula ahora como **la razón de las sumas** sobre los módulos con φ(todo o nada)
  positivo: (Σ φ_aten − Σ φ_inter) / Σ φ_todo. Mide lo mismo (cuánto le baja la atenuada al mapa,
  respecto de la intermitente, en proporción al mapa de todo o nada) y no se dispara. B usa la
  misma cuenta. El criterio (negativa, p corregido < 0,05, media por debajo de −0,05) no cambia.

#### Resultados (22-12-2026, en el PC del autor; `corrida_tercero/tercero_20.txt`)

`tercero semillas 20 12`: 245.760 experimentos en 4 h 17 min (12 trabajadores). Huella de todo:
`14281241665172015275`.

**Verificación (22-12-2026, en la nube, con los CSV del PC).**

- `python3 tercero_analisis.py corrida_tercero` rehace los 61.440 Shapley desde
  `tercero_resultados.csv` y las predicciones A a E: las mismas medias, conteos, p y p corregidos
  que imprime SCAR.
- Las 8 huellas del individuo 0 que la nube había calculado con SCAR y con Python (control 1, con
  8.000 episodios) son iguales a las filas del CSV del PC.
- 12 filas elegidas al azar (semilla 20261222; 9 individuos, los 3 mapas, los 2 momentos y las 2
  reglas), recalculadas en la nube con `tercero uno`: las 12 huellas, iguales.

**Controles.** Eficiencia: error máximo 4,0 × 10⁻¹⁵. Estabilidad: el mayor peso es 4,17; ninguna
red diverge. P0: no (ya se sabía, sección 11).

| | predicción | MC | TD | |
|---|---|---|---|---|
| A | la atenuada subestima a quien compensa, antes de aprender | −0,101, negativa en 19 de 20, p corr. 0,00016 | −0,534, negativa en 20 de 20, p corr. 0,000011 | **sí, con las dos** |
| B | después de aprender, menos de la mitad | +0,031 | +0,013 | **sí, con las dos** |
| C | TD: intermitente peor que muerto (los 3 que menos aportan) | −0,002 (13 de 20), p corr. 0,53 | +0,0005 (9 de 20), p corr. 0,82 | **no** (con TD no aparece) |
| D | TD: el mapa intermitente los sobrestima | −0,018, negativa en 20 de 20, p corr. 0,000011 | +0,004, positiva en 15 de 20, p corr. 0,12 | **no** con TD; con MC, lo contrario y firme |
| E | después de aprender, ningún intermitente firme peor que muerto | | | sí |

**Lo comprobado.**

1. **La atenuada vuelve a esconder a quien compensa**, en una red entrenada sin papeles puestos a
   mano, con las dos reglas, y el efecto desaparece si la lesión llega cuando ya no se aprende.
   Es el tercer sistema en que pasa (el circuito, la red de módulos y este).
2. **"Peor que muerto" no aparece**, ni siquiera con TD y el error entrenando a todos. La
   explicación propuesta en la parte 8 (que hace falta que el error de TD sea la señal de todos)
   **pierde apoyo**: aquí esa condición se cumple y el efecto no está.
3. **La regla cambia la dirección del error del mapa intermitente con los que menos aportan:** con
   MC los subestima, firme (20 de 20); con TD queda apenas por encima de 0 y no significativo.
   Mismo patrón que la parte 8 (MC por debajo, TD por encima), más claro del lado de MC.

**Qué cambia en el artículo.** El resultado central (la atenuada esconde a quien compensa, si el
resto sigue aprendiendo) pasa de dos sistemas hechos a mano a tres, uno entrenado de forma
estándar. "Peor que muerta" queda como un fenómeno del circuito: TD es necesario allí, pero ni TD
solo (parte 8) ni TD con el error entrenando a todos (parte 9) lo producen en otros sistemas.

### 12. La red mejor entrenada (escrito el 22-12-2026, antes de correr ninguna lesión)

**Para qué.** En la primera corrida (secciones 1 a 11), la red sana llegó al 60 % de la mejor ganancia y P0 (80 %) no se
cumplió. La predicción A (la atenuada esconde a quien compensa) se cumplió igual, pero con una red
que aprende a medias. Aquí se repite A con una red que sí aprende bien.

**Lo que se probó, mirando solo redes sanas (10 individuos, `sanos`).** Todo en una copia de
trabajo; ninguna lesión.

| cambio | MC | TD |
|---|---|---|
| la de la primera corrida (tasa 0,02, 8.000 episodios, actor 0,5) | 58,8 % | 58,2 % |
| **reloj por señal** (las 10 campanas, una vez por señal: 40 entradas), actor 0,5 | 75,3 % | 62,4 % |
| reloj por señal, actor 1 | 82,4 % | 67,2 % |
| reloj por señal, actor 2 | 87,8 % | 63,1 % |
| reloj por señal, actor 2, tasa 0,015 | 89,1 % | 52,4 % |
| reloj por señal, actor 1, tasa 0,03 | 76,5 % | 74,1 % |
| reloj por señal, actor 1, tasa 0,03, 16.000 episodios | 82,0 % | 77,2 % |
| sin reloj por señal, actor 1, 16.000 episodios | 70,1 % | 61,6 % |
| reloj por señal + un bono de entropía (0,01 a 0,1) | 3 % a 59 % | 3 % a 69 % |
| reloj por señal + una probabilidad mínima de lamer (1 % a 5 %) | 73 % a 84 % | 54 % a 62 % |
| reloj por señal + historia de lamidas por señal (12 entradas) | 64 % a 76 % | 54 % a 63 % |
| reloj por señal, sin la vía del actor hacia las unidades | 71 % a 83 % | 63 % a 72 % |

(El resto de las combinaciones de tasa, actor y episodios probadas está entre estas cifras.)

**Lo que se vio.** MC llega al 80 % con el reloj por señal. **TD no llega en ninguna combinación
probada**, y la razón es siempre la misma: en algunos individuos, la red deja de lamer para una
señal (en el individuo 8, para la señal 0, la del premio más grande) y nunca vuelve a descubrir el
premio. Con TD, el crédito de una lamida tiene que pasar por el crítico (que aprenda que haber
lamido sube el valor del paso siguiente); con MC, el premio que llegó entra directo en el error.

**Lo que se decidió (con el autor, 22-12-2026):**

1. **Se repite A solo con MC**, la regla que cumple P0. TD queda informado como hallazgo: con TD(0)
   y esta red, algunos individuos se quedan sin descubrir un premio.
2. **El reloj por señal** (las entradas pasan de 17 a 47: 4 de la señal, 40 de campanas, 3 de
   lamidas). Es la representación de "estímulo compuesto en serie" de los modelos clásicos de TD y
   dopamina (Schultz, Dayan y Montague, 1997).
3. **El actor aprende al doble de la velocidad del crítico** (factor 2), tasa 0,02, 8.000 episodios.
   Entre las combinaciones de 8.000 episodios con MC sobre el 80 %, es la del mejor individuo más
   bajo (0,352). Con los 20 individuos: **MC 87,9 %** (la menor 0,278): **P0 se cumple**. (TD con la
   misma configuración: 56,5 %.)
4. **La corrida se puede retomar**: guarda cada individuo terminado (`tercero2_avance_N.txt`); si se
   corta la luz, al lanzarla de nuevo sigue desde ahí. La huella final es la misma.
5. Todo va en `tercero2.scar` (y su referencia `tercero2.py`), para que `tercero.scar` siga dando los
   resultados de la primera corrida (secciones 1 a 11).
6. **Se compila con `scar build --fast`** (sin revisar índices fuera de rango): unas 1,4 veces más
   rápido, con las mismas huellas (las 8 de `muestra` con 8.000 episodios y la de una corrida corta de
   `semillas`, comprobadas el 23-12-2026). En el PC, cada individuo tardaba unos 43 minutos sin
   `--fast`.

**Predicciones (antes de correr).** Las mismas cuentas de la sección 6, solo con MC: 20 individuos,
3 mapas, 2 momentos (61.440 experimentos).

- **P0.** La red sana gana al menos 0,35 en promedio (ya visto: 0,385).
- **A (la principal).** Antes de aprender, (Σφ_aten − Σφ_inter) / Σφ_todo sobre los módulos con
  φ_todo positivo es **negativa**: media por debajo de −0,05 y p corregido < 0,05.
- **B.** Después de aprender, esa diferencia es menos de la mitad (en valor absoluto) que antes.
- **C y D** se informan igual que en la primera corrida (secciones 1 a 11) (con MC se predijo "no" para las dos).
- **E.** Después de aprender, ningún módulo intermitente deja la ganancia firme peor que muerto.
- Holm sobre las 3 pruebas principales de MC (A, C y D).

**Qué significaría.** Si A se cumple, la atenuada esconde a quien compensa también cuando la red
aprende bien, y el resultado no dependía de una red a medias. Si no se cumple, el resultado de la
parte 9 dependía de lo mal que aprendía la red, y el artículo lo dice.

**Resultados (23-12-2026, PC del autor, `tercero2 semillas 20 12` compilado con `--fast`; la
corrida se cortó y retomó una vez).** Huella de todo: 5953024603653802290. Eficiencia 2,2e-15;
mayor peso 5,1, ninguno divergente. `corrida_tercero2/`.

| | media | rango | negativos | p corregido | |
|---|---|---|---|---|---|
| P0: red sana, ganancia | 0,385 (88 %) | 0,278 a 0,425 | | | se cumple |
| **A** (aten − inter) / todo, antes | **−0,015** | −0,183 a +0,408 | 12 de 20 | 1,0 | **no se cumple** |
| B: lo mismo, después | −0,018 | −0,189 a +0,147 | 13 de 20 | | no se cumple |
| C: intermitente − muerto, los 3 que menos aportan | −0,0005 | | 12 de 20 | 1,0 | "no peor que muerto": se cumple |
| D: Shapley intermitente − todo o nada, los mismos 3 | −0,031 | −0,037 a −0,026 | 20 de 20 | 6 × 10⁻⁶ | no los sobrestima: se cumple (los subestima, firme) |
| E: después, ningún intermitente firme peor que muerto | | | | | se cumple |

**Por qué A no se cumple.** Con la red bien entrenada, antes de aprender, las dos lesiones parciales
le dejan casi nada de su Shapley de todo o nada a los módulos que aportan: la intermitente 0,017
(−0,19 a +0,12) y la atenuada 0,001 (−0,18 a +0,50). Las dos esconden; no queda diferencia que medir.
En la primera corrida (secciones 1 a 11) con MC pasaba algo parecido (0,04 y −0,07), y la diferencia de −0,10 venía de una red
que aprendía a medias. **Conclusión:** en el tercer sistema, que la atenuada esconda *más* que la
intermitente dependía de lo mal que aprendía la red. En el circuito y en la red de módulos el
resultado sigue en pie. El artículo lo dice (resumen, 2.7, 4.5, figura 7, conclusiones y límites).

**Verificación.** El análisis rehecho en Python desde el CSV (`python3 tercero_analisis.py
corrida_tercero2 tercero2`) da los mismos números; 10 experimentos elegidos al azar (semilla
23122026), recalculados en la nube con `tercero2 uno`, dan las mismas huellas.

### 13. Más niveles de lesión (escrito el 23-12-2026, antes de correr)

**Para qué.** Hasta ahora, las lesiones parciales del tercer sistema fueron solo a 2/4 de salud.
Aquí se agregan 1/4 (daño fuerte) y 3/4 (daño leve), con la misma red mejor entrenada de la sección 12
(sección 12), para ver si lo que hace la atenuada depende de cuánto daño hay.

**Qué se corre.** `tercero2 niveles N T`: para cada individuo, los mapas intermitente y atenuado a 1/4
y a 3/4, en los 2 momentos (8.192 experimentos por individuo, 163.840 con 20). Los mapas de todo o
nada y los de 2/4 no se vuelven a correr: se leen, bit a bit, de los archivos de avance de la sección 12
(`tercero2_avance_N.txt`), que tienen que estar en la misma carpeta; si falta alguno, se corre de
nuevo y da lo mismo. Se retoma igual que la sección 12 (`tercero2_niveles_avance_N.txt`). Solo MC.

Qué es cada nivel, con 6 unidades por módulo:
- **Intermitente a 1/4:** en cada paso, el módulo está entero con probabilidad 1/4 y muerto en el
  resto (el sorteo es fijo para cada individuo, módulo y paso, como a 2/4).
  **Atenuado a 1/4:** quedan 1 de sus 6 unidades, siempre.
- **Intermitente a 3/4:** entero con probabilidad 3/4. **Atenuado a 3/4:** quedan 4 de 6 unidades.

**Predicciones (antes de correr).** Con A(nivel) = (Σφ_aten − Σφ_inter) / Σφ_todo sobre los
módulos con φ_todo positivo en la ganancia, antes de aprender, como en la sección 12:

- **N1.** A es negativa también a 1/4 y a 3/4: en cada nivel, media por debajo de −0,05 y p
  corregido < 0,05 (prueba del signo; Holm sobre esas 2 pruebas).
- **N2 (exploratoria, sin dirección predicha).** ¿Crece el efecto con el daño? Se informa A en los
  tres niveles y la diferencia A(1/4) − A(3/4) de cada individuo, con su prueba del signo bilateral,
  fuera de Holm. No predecimos la forma: en los dos extremos (salud 0 y salud 4) las dos lesiones
  son iguales y A vale 0, así que A puede no crecer de forma monótona con el daño.
- **Control.** Los mapas a 2/4 leídos de la sección 12 dan la misma A que imprimió la sección 12.

**Qué significaría.** Si N1 se cumple, que la atenuada esconda a quien compensa no depende de
haber elegido 2/4. Si no se cumple en algún nivel, el artículo dice desde qué cantidad de daño
aparece el efecto.

**Resultados (23-12-2026, PC del autor, `tercero2 niveles 20 12`, `--fast`).** Huella de los niveles
nuevos: 16379441116031965002; los mapas de la sección 12 se leyeron de sus archivos (huella
5953024603653802290, la misma de la sección 12). Eficiencia 1,7e-16; mayor peso 4,8, ninguno divergente.
`corrida_tercero2/tercero2_niveles_*`.

| nivel de salud | A antes de aprender | rango | negativos | p corregido (Holm, 2) | |
|---|---|---|---|---|---|
| **1/4 (daño fuerte)** | **−0,242** | −0,391 a +0,040 | **19 de 20** | **8 × 10⁻⁵** | **N1 se cumple** |
| 2/4 (sección 12, control) | −0,015 | −0,183 a +0,408 | 12 de 20 | | (igual que la sección 12) |
| 3/4 (daño leve) | +0,023 | −0,130 a +0,351 | 13 de 20 | 0,26 | N1 no se cumple |

- **N2 (exploratoria):** A(1/4) − A(3/4) = −0,265, negativa en **20 de 20** (p sin corregir 2 × 10⁻⁶).
  El efecto crece con el daño: la atenuada esconde a quien compensa solo cuando el daño es fuerte.
- **Después de aprender** (descriptivo): a 1/4, +0,147 (negativa en 5 de 20, p 0,04: se invierte);
  a 3/4, +0,044 (7 de 20).
- **Conclusión:** en el tercer sistema bien entrenado, la atenuada esconde a quien compensa con daño
  fuerte (1/4) y no con daño mediano o leve. Junto con la sección 12: lo que hace la atenuada depende
  de cuánto daño hay y de cuánto puede aprender el resto.

**Verificación.** El análisis rehecho en Python (`python3 tercero_analisis.py corrida_tercero2
niveles`) da los mismos números. 10 experimentos al azar (semilla 23122027), recalculados en la nube
con `tercero2 uno_niv`, dan las mismas medidas; las huellas coinciden **solo con la misma versión de
SCAR** (ver la nota que sigue).

**Nota sobre las versiones de SCAR (23-12-2026).** El commit `aefb08e` de scar-nous (23-12, 06:36)
reemplazó la `exp` de la biblioteca de C por una propia de SCAR con redondeo correcto (igual bit a bit
en el intérprete, el C y la GPU). Desde ese commit, los pesos entrenados cambian en sus últimos bits
(del orden de 1e-14) y por eso las huellas cambian, aunque las medidas son las mismas. Comprobado:
con scar-nous `7bf9f9c` (anterior), la fila (19, inter 1/4, antes, 677) da la huella 14214048616215111910;
con `7c037a4` (posterior, y con la del PC, `d2f7bfb`), 12826362418834747998, la de la corrida; las
medidas son idénticas en las dos. Sin cambiar nada más, la exponencial es lo único que difiere entre
las dos versiones (comprobado con 20.000 valores: `exp` cambia; raíz, suma, producto y división no).

Por eso, **cada huella vale para una versión de SCAR**:
- todas las corridas hasta la sección 12 (incluida): scar-nous anterior a `aefb08e` (por ejemplo
  `7bf9f9c`); las referencias en Python (`math.exp`) coinciden con esas;
- la sección 13 (niveles): scar-nous `aefb08e` o posterior (el PC usó `d2f7bfb`). La corrida mezcla los
  mapas de la sección 12 (con la `exp` anterior) con los nuevos; como las medidas no cambian, el análisis
  no se ve afectado.

Para reproducir una corrida bit a bit hay que usar su versión de scar-nous (`git checkout <commit>`
en scar-nous antes de compilar).

# Parte 10. Revisión de la literatura: qué ya se sabe y qué podría ser nuevo

*(Antes `REVISION_LITERATURA.md`.)*

Dos rondas:

- **19-12-2026, revisión dirigida** (unas quince búsquedas, sin protocolo): secciones 4 a 6 de
  este archivo, que se dejan como estaban salvo donde la ronda 2 las corrige.
- **20-12-2026, revisión estructurada** (secciones 1 a 3): preguntas, búsquedas y criterios
  escritos antes de buscar, y cada búsqueda anotada con lo que dio.

**Qué es y qué no es.** La ronda 2 no es una revisión sistemática completa (tipo PRISMA): se
buscó con un buscador web general y no con exportaciones completas de PubMed, Scopus o Web of
Science, se hizo sin un segundo revisor, y no se contaron ni filtraron todos los resultados de cada
búsqueda, solo los diez primeros. Sirve para no afirmar como nuevo algo que aparece en las
primeras páginas de búsquedas razonables; no prueba que algo no exista. Antes de enviar el
artículo a una revista, conviene repetirla en bases bibliográficas completas.

### 1. Protocolo (escrito antes de buscar)

#### Preguntas

- **P-A.** ¿Alguien comparó, con verdad de base, distintas **formas** de lesión incompleta
  (que falla a ratos, debilitada, graduada) dentro de un método de mapeo por lesiones, y vio
  cómo cambia el mapa?
- **P-B.** ¿Se sabe que una región que falla a ratos (o una inactivación transitoria) puede
  dañar más que una lesión completa y permanente?
- **P-C.** ¿Se sabe por qué el aprendizaje por diferencias temporales podría volver dañina a una
  pieza que falla a ratos?
- **P-D.** ¿Qué validaciones del mapeo por lesiones con verdad de base existen hoy, y qué
  formas de lesión usan?
- **P-E.** ¿Se usó el valor de Owen (o grupos como jugadores) en el mapeo por lesiones del
  cerebro?

#### Criterios

- **Se incluye:** trabajos (artículos, preprints, capítulos) que respondan a alguna pregunta
  con datos, simulaciones o teoría, en neurociencia, neuropsicología, aprendizaje automático o
  aprendizaje por refuerzo.
- **No se incluye:** trabajos sobre segmentación de imágenes o medición del tamaño de la lesión
  sin relación con el mapa de funciones; fallas de hardware sin relación con mapas de
  funciones; textos de opinión sin datos.
- **Qué se anota de cada búsqueda:** la consulta, la fecha y qué trabajos relevantes dio (o que
  no dio ninguno nuevo).

### 2. Registro de búsquedas (20-12-2026)

| # | pregunta | consulta | lo relevante que dio |
|---|---|---|---|
| 1 | P-A, P-D | partial lesion versus complete lesion inference ground truth simulation lesion-symptom mapping | Zavaglia y colegas (2024); Xu, Jha y Nachev (2018); Moore y colegas (simulación de 384.780 análisis); Pustina y colegas |
| 2 | P-A, P-D | multi-perturbation Shapley analysis partial lesions graded perturbation | Fakhar y Hilgetag (2022); Dixit y colegas (2025); Malherbe y colegas (2016); Toba y colegas (2025). Ninguno con formas de lesión incompleta |
| 3 | P-B | intermittent inactivation worse than permanent lesion compensation recovery optogenetic chronic | Quintana y colegas (2023); Otchy y colegas (2015); un estudio de corteza auditiva en eNeuro (2019) |
| 4 | P-A | Keinan Hilgetag Ruppin graded multi-lesion Shapley perturbation levels neurocontroller | Keinan y colegas (2004, 2006). Ninguno nuevo sobre formas de lesión |
| 5 | P-A | neural network ablation zero versus mean ablation versus stochastic dropout interpretability attribution differs | Li y Janson (2024); un trabajo de 2024 que compara ablación a cero, a la media, por remuestreo y "de pico" |
| 6 | P-C | temporal difference learning noisy intermittent input worse than removing input reward prediction error lesion model | Takahashi y colegas (2016); modelos de dopamina y tiempo. Ninguno sobre piezas que fallan a ratos |
| 7 | P-A | connectionist neuropsychology lesion types removing units versus adding noise to weights Plaut Shallice comparison | **Guest, Caso y Cooper (2020)**; Hinton y Shallice (1991); Plaut y Shallice |
| 8 | P-B | paradoxical functional facilitation dysfunctional tissue worse than absent tissue Kapur lesion | Kapur (1996); lesiones paradójicas simuladas (UCL, 2020); el efecto Sprague |
| 9 | P-E | Owen value coalition structure brain regions lesion neuroscience Shapley groups | Kötter y colegas (2007, Shapley en redes del cerebro); aplicaciones clínicas del MSA. Ninguno con Owen |
| 10 | P-A, P-D | lesion severity partial damage continuous lesion load multivariate lesion inference simulation ground truth 2025 | Zavaglia y colegas (2024), con contribuciones **binarias y graduadas**; mapeo con modelos generativos profundos (2023) |
| 11 | P-B | Otchy Wolff Olveczky 2015 Nature acute off-target effects of neural circuit manipulations | confirmación de la referencia |
| 12 | P-C | semi-gradient TD not gradient of any objective function approximation divergence Baird residual Tsitsiklis Van Roy | **Baird (1995); Tsitsiklis y Van Roy (1997)**; revisiones recientes |
| 13 | P-A | Guest Caso Cooper 2020 On Simulating Neural Damage in Connectionist Networks | confirmación de la referencia |
| 14 | P-B | intermittent neuron failure versus permanent removal trained network performance worse stochastic failures fault tolerance | tolerancia a fallas en redes (hardware); ninguno sobre mapas de funciones (no se incluye) |
| 15 | P-D, P-E | game-theoretic lesion inference Shapley 2026 brain | aplicaciones clínicas del MSA (2015-2025). Ninguna con formas de lesión incompleta ni con Owen |

Las búsquedas 11 y 13 solo confirman datos de referencias.

### 3. Lo que responde cada pregunta

#### P-A: formas de lesión incompleta dentro de un método de mapeo

**Lo que ya existe, y es más de lo que decía la ronda 1:**

- **En neuropsicología computacional se sabe hace décadas que la forma del daño importa.**
  Guest, Caso y Cooper (2020) revisan cómo se ha dañado a los modelos conexionistas: quitando
  conexiones, quitando unidades, sumando ruido a los pesos, escalando los pesos o sumando ruido
  a las activaciones. Muestran, en dos modelos influyentes, que esas formas no son equivalentes,
  y piden cuidado antes de atribuir un déficit a una forma de daño. Ya Hinton y Shallice (1991)
  probaron tres formas en un mismo modelo de lectura.
- **En interpretabilidad de IA**, la conclusión de una ablación depende de con qué se reemplaza
  lo apagado (Li y Janson, 2024, y otros).
- **En la validación del mapeo clínico**, Zavaglia y colegas (2024) ya usaron, además de
  contribuciones binarias, contribuciones **graduadas**, proporcionales a cuánto de la región
  está dañado. Eso es una lesión incompleta, pero de una sola forma, y en un modelo sin
  aprendizaje después de la lesión.

**Lo que no encontramos:** un trabajo que compare, dentro de un método de mapeo por lesiones
(MSA u otro) y con verdad de base, una forma que falla a ratos contra una forma debilitada, en
un sistema que sigue aprendiendo, y que muestre que tuercen el mapa en **direcciones
opuestas** (una sobrestima a quien estorba al fallar, la otra subestima a quien compensa).

**Cómo cambia lo que se puede afirmar:** "la forma de la lesión importa" no es nuevo (Guest y
colegas, 2020; Li y Janson, 2024). Lo que sí podría serlo es la **dirección** de cada
distorsión dentro del mapa, y su **condición**: la atenuada solo esconde a quien compensa si el
resto sigue aprendiendo después de la lesión (Q2 en la red de módulos).

#### P-B: fallar a ratos contra faltar del todo

- **Inactivación transitoria contra lesión permanente:** Otchy y colegas (2015) mostraron que
  apagar un núcleo de forma aguda puede alterar una conducta que después se recupera sola tras
  una lesión permanente, por efectos sobre circuitos río abajo. Quintana y colegas (2023):
  apagar la corteza visual de forma intermitente daña la tarea; apagarla de forma sostenida, los
  animales se recuperan en uno o dos días, y volver a la intermitente devuelve el déficit. Hay
  otros casos parecidos (corteza auditiva, eNeuro 2019).
- **Tejido que funciona mal peor que nada:** la facilitación funcional paradójica (Kapur, 1996),
  las lesiones paradójicas y el efecto Sprague, y las lesiones terapéuticas del Parkinson.

**Diferencia con lo nuestro:** en esos trabajos, lo transitorio es peor porque el resto todavía
no se adaptó (agudo contra crónico). En nuestro circuito, la región intermitente es peor que
muerta **aunque el resto tuvo 200 ensayos para adaptarse**, y la razón es la regla de
aprendizaje. No encontramos ese caso.

#### P-C: diferencias temporales y piezas que fallan a ratos

- **La base teórica es conocida:** la actualización de las diferencias temporales (TD
  "semi-gradiente") no es el gradiente de ningún objetivo fijo, porque su objetivo es su propia
  predicción del paso siguiente; con aproximación de funciones puede oscilar o divergir (Baird,
  1995; Tsitsiklis y Van Roy, 1997). El supuesto 2 de la sección 5 del artículo es eso.
- **Lo que no encontramos:** que alguien usara esa propiedad para explicar cuándo una región
  que falla a ratos deja peor que muerta, ni para advertir sobre los mapas por lesiones de
  circuitos que aprenden con dopamina.

**Cómo cambia lo que se puede afirmar:** la teoría de la sección 5 aplica resultados conocidos
del aprendizaje por refuerzo; lo nuevo es la aplicación y la prueba cambiando una condición a la
vez, no la propiedad de las diferencias temporales.

#### P-D: validaciones con verdad de base

Fakhar y Hilgetag (2022), Zavaglia y colegas (2024), Xu, Jha y Nachev (2018), Pustina y colegas,
Moore y colegas (simulaciones a gran escala con datos clínicos) y modelos generativos profundos
(2023). Todas usan lesiones de todo o nada o graduadas de una sola forma; ninguna compara formas.

#### P-E: Owen y grupos como jugadores

Shapley se usa en el mapeo por lesiones (MSA) y en redes del cerebro (Kötter y colegas, 2007).
No encontramos el valor de Owen en el mapeo por lesiones. Se mantiene lo de la ronda 1:
transferencia útil, novedad media-baja.

#### Resumen de la ronda 2

| candidato | antes (ronda 1) | ahora (ronda 2) |
|---|---|---|
| A: la forma de la lesión tuerce el mapa | la más alta | **media**: que la forma importa ya se sabe (Guest y colegas, 2020); lo nuevo sería la dirección opuesta dentro de un mapa y su condición (que el resto aprenda) |
| teoría de "peor que muerta" | no se había revisado | **media**: la propiedad de TD es conocida (Baird, 1995; Tsitsiklis y Van Roy, 1997); lo nuevo sería usarla para lesiones intermitentes y probarla condición por condición |
| B: población invisible para Shapley | baja | baja (sin cambios) |
| C: Owen en el mapeo por lesiones | media-baja | media-baja (sin cambios) |

---

### 4. Ronda 1 (19-12-2026): lo que el proyecto sigue a propósito

- **El método (MSA).** Lesionar combinaciones de regiones y repartir el efecto con Shapley
  lo propusieron Keinan, Hilgetag y colegas en 2004, y se usa con pacientes con infarto
  cerebral desde entonces (por ejemplo, Toba y colegas, 2025, en déficits motores).
- **La verdad de base artificial.** Fakhar y Hilgetag (2022) lesionaron de forma exhaustiva
  una red artificial pequeña que juega un videojuego, mostraron que lesionar de a una da
  resultados sesgados, y recomendaron usar modelos con verdad de base para verificar los
  métodos. Zavaglia y colegas (2024) validaron métodos clínicos con funciones asignadas a
  una o dos regiones. El grupo sigue activo: Fakhar y colegas (2024) miden contribuciones
  que cambian en el tiempo, y Dixit y colegas (2025) llevan el MSA a redes enormes.
- **La redundancia que engaña a la lesión de a una.** Conocida (el efecto Sprague: una
  segunda lesión devuelve la conducta que la primera había quitado).

### 5. Ronda 1: los tres candidatos a algo nuevo

(La ronda 2 corrige la novedad estimada del candidato A: ver la sección 3.)

#### Candidato A: la forma de la lesión incompleta tuerce el mapa, en direcciones opuestas

Lo nuestro: con lesiones intermitentes el mapa sobrestima a la región que estorba cuando
falla; con lesiones atenuadas subestima a la que hace falta pero compensa
(parte 4, secciones 9 y 10).

Lo que ya existe (ronda 1):

- **En la IA se sabe que el resultado depende de cómo se "apaga" una pieza** (Li y Janson,
  NeurIPS 2024, y otros trabajos de interpretabilidad).
- **En experimentos con animales, inactivar a ratos no es lo mismo que inactivar siempre**
  (Quintana y colegas, 2023).
- **En la clínica, la "carga de lesión" es una medida con problemas conocidos**, y una región
  dañada se analiza normalmente como más o menos lesionada, sin distinguir cómo falla.
- **Que una región que funciona mal puede ser peor que ninguna** tiene antecedente clínico en
  las lesiones terapéuticas del Parkinson.

#### Candidato B: cuándo una población redundante es invisible para Shapley

Lo nuestro: la dopamina es invisible región por región porque aprender sin reloj daña, y
Shapley promedia esos circuitos con los completos (interacciones negativas).

Lo que ya existe: **Chang, Lee y Choi (ICLR 2025)** mostraron en teoría que, cuando hay
interacciones negativas entre jugadores, el axioma de eficiencia hace que Shapley
**subvalore** las contribuciones. También están bien estudiadas las interacciones de Shapley
de orden alto en IA (por ejemplo, la biblioteca `shapiq`) y la separación entre sinergia y
redundancia. Y en IA se conoce que quitar una pieza de a una (leave-one-out) da 0 cuando hay
redundancia completa.

**Novedad estimada: baja en la teoría.** Nuestro caso es un ejemplo concreto y limpio de un
resultado que ya está demostrado.

#### Candidato C: el valor de Owen en el mapeo por lesiones

Lo que ya existe: **el valor de Owen se usa mucho en IA** para atribuir importancia a grupos
de variables (está en las implementaciones modernas de SHAP).

Lo que no encontramos: su uso en el mapeo por lesiones del cerebro.

**Novedad estimada: media-baja.**

### 6. Ronda 1: los otros hallazgos

- **"Perder un actor tarde es peor que no haberlo tenido".** El mecanismo es la
  **co-adaptación** (Hinton y colegas, 2012, inventaron el dropout para evitarla) y se
  relaciona con los **periodos críticos** en redes (Achille y colegas, 2019) y con la vieja
  idea de Kennard en neurología. **No es nuevo como idea**; nuestro caso es una versión mínima.
- **El promedio de la dopamina contra la suma.** Hay registros (Avvisati y colegas, 2024) y
  modelos (el "vector RPE" de Lee, Engelhard, Witten y Daw) que muestran poblaciones de
  dopamina que llevan señales distintas. Nuestro modelo tiene cuatro copias de la misma
  señal: es una simplificación, y conviene decirlo al presentar la comparación promedio/suma.

### Referencias

- Achille, A., Rovere, M. y Soatto, S. (2019). Critical learning periods in deep networks.
  *ICLR 2019*. https://arxiv.org/abs/1711.08856
- Avvisati, R. y colegas (2024). Distributional coding of associative learning in discrete
  populations of midbrain dopamine neurons. *Cell Reports*, 43(4).
  https://doi.org/10.1016/j.celrep.2024.114080
- Baird, L. (1995). Residual algorithms: reinforcement learning with function approximation.
  *ICML 1995*.
- Chang, W., Lee, M. y Choi, J. (2025). Rethinking Shapley value for negative interactions in
  non-convex games. *ICLR 2025*. https://iclr.cc/virtual/2025/poster/29127
- Dixit, S., Fakhar, K., Hadaeghi, F., Mineault, P., Kording, K. P. y Hilgetag, C. C. (2025). Who
  does what in deep learning? Multidimensional game-theoretic attribution of function of neural
  units. arXiv:2506.19732. https://arxiv.org/abs/2506.19732
- Fakhar, K. y Hilgetag, C. C. (2022). Systematic perturbation of an artificial neural network.
  *PLOS Computational Biology*, 18(6). https://doi.org/10.1371/journal.pcbi.1010250
- Fakhar, K., Dixit, S., Hadaeghi, F., Kording, K. P. y Hilgetag, C. C. (2024). Downstream
  network transformations dissociate neural activity from causal functional contributions.
  *Scientific Reports*, 14. https://pmc.ncbi.nlm.nih.gov/articles/PMC10808222
- Guest, O., Caso, A. y Cooper, R. P. (2020). On simulating neural damage in connectionist
  networks. *Computational Brain & Behavior*, 3, 289-321. https://doi.org/10.1007/s42113-020-00081-z
- Hinton, G. E. y Shallice, T. (1991). Lesioning an attractor network: investigations of acquired
  dyslexia. *Psychological Review*, 98(1), 74-95.
- Hinton, G. E., Srivastava, N., Krizhevsky, A., Sutskever, I. y Salakhutdinov, R. R. (2012).
  Improving neural networks by preventing co-adaptation of feature detectors. arXiv:1207.0580.
  https://arxiv.org/abs/1207.0580
- Kapur, N. (1996). Paradoxical functional facilitation in brain-behaviour research: a critical
  review. *Brain*, 119(5), 1775-1790. https://doi.org/10.1093/brain/119.5.1775
- Keinan, A., Sandbank, B., Hilgetag, C. C., Meilijson, I. y Ruppin, E. (2004). Fair
  attribution of functional contribution in artificial and biological networks. *Neural
  Computation*, 16(9). https://doi.org/10.1162/0899766041336387
- Kötter, R., Reid, A. T., Krumnack, A., Wanke, E. y Sporns, O. (2007). Shapley ratings in brain
  networks. *Frontiers in Neuroinformatics*, 1. https://doi.org/10.3389/neuro.11.002.2007
- Lee, R. S., Engelhard, B., Witten, I. B. y Daw, N. D. (2022). A vector reward prediction error
  model explains dopaminergic heterogeneity. bioRxiv.
  https://www.biorxiv.org/content/10.1101/2022.02.28.482379
- Li, M. y Janson, L. (2024). Optimal ablation for interpretability. *NeurIPS 2024*.
  https://arxiv.org/abs/2409.09951
- Otchy, T. M., Wolff, S. B. E., Rhee, J. Y., Pehlevan, C., Kawai, R., Kempf, A., Gobes, S. M. H. y
  Ölveczky, B. P. (2015). Acute off-target effects of neural circuit manipulations. *Nature*,
  528, 358-363. https://doi.org/10.1038/nature16442
- Quintana, D., Bounds, H. A., Brown, J., Wang, M., Bhatla, N., Wiegert, J. S. y Adesnik, H.
  (2023). Dissociating instructive from permissive roles of brain circuits with reversible
  neural activity manipulations. bioRxiv. https://doi.org/10.1101/2023.05.11.540397
- The elusive metric of lesion load (2023). *Brain Structure and Function*, 228.
  https://link.springer.com/article/10.1007/s00429-023-02630-1
- Toba, M. N., Malherbe, C., Zavaglia, M., Arnoux, A., Barbay, M., Hilgetag, C. C. y Godefroy, O.
  (2025). Analysis of clinical anatomical correlates of motor deficits in stroke by multivariate
  lesion inference based on game theory. *Frontiers in Neuroscience*, 19.
  https://doi.org/10.3389/fnins.2025.1409107
- Tsitsiklis, J. N. y Van Roy, B. (1997). An analysis of temporal-difference learning with
  function approximation. *IEEE Transactions on Automatic Control*, 42(5), 674-690.
- Xu, T., Jha, A. y Nachev, P. (2018). The dimensionalities of lesion-deficit mapping.
  *Neuropsychologia*, 115, 134-141. https://doi.org/10.1016/j.neuropsychologia.2017.09.007
- Zavaglia, M., Malherbe, C., Schlaadt, S., Nachev, P. y Hilgetag, C. C. (2024). Ground-truth
  validation of uni- and multivariate lesion inference approaches. *Brain Communications*, 6(5).
  https://doi.org/10.1093/braincomms/fcae251

# Parte 11. Más jugadores: Shapley por muestreo

*(Escrito el 23-12-2026, antes de calcular nada.)*

## 1. Para qué

Todos los mapas del estudio usan Shapley exacto, que pide un experimento por cada combinación de
regiones: 2^n. Con 10 o 12 jugadores son 1.024 o 4.096; con 20, más de un millón; con 30, más de mil
millones. La forma estándar de estimarlo con muchos jugadores es promediar las contribuciones
marginales sobre órdenes al azar (Castro, Gómez y Tejada, 2009). Antes de usarlo en un sistema más
grande, hay que saber cuánto se equivoca **en nuestros mapas**, donde el valor exacto se conoce.

## 2. Qué se calcula (solo con archivos del repositorio; ningún experimento nuevo)

- **Tablas exactas:** el circuito de todo o nada (`corrida_20/resultados_semillas.csv`: 12 regiones,
  20 individuos, 2 momentos, 8 medidas) y el tercer sistema bien entrenado, mapa de todo o nada
  (`corrida_tercero2/tercero2_resultados.csv`: 10 módulos, 20 individuos, 2 momentos, 4 medidas).
- **Estimador:** para cada individuo y momento, K órdenes al azar de los jugadores (los mismos para
  todas las medidas, porque un experimento da todas las medidas a la vez); el Shapley estimado de un
  jugador es el promedio de lo que agrega al entrar en cada orden. La semilla del azar es fija.
- **K:** 10, 30, 100, 300, 1.000, 3.000 y 10.000.
- **Error:** la raíz del error cuadrático medio contra el exacto, sobre todas las celdas (individuo,
  momento, medida, jugador), dividida por la desviación típica de los Shapley exactos de esa medida
  (para poder juntar medidas de escalas distintas).
- **Celdas firmes:** las que en el mapa exacto tienen el mismo signo en los 20 individuos.
- **Costo:** cuántas combinaciones distintas visita el muestreo (cada una es un experimento), contra 2^n.

## 3. Predicciones

- **M1.** El error baja como 1/√K: la pendiente de log(error) contra log(K) está entre −0,6 y −0,4,
  en los dos sistemas.
- **M2.** Con K = 1.000, al menos el 95 % de las celdas firmes del mapa exacto siguen firmes (20 de 20,
  mismo signo) con el estimado, y **ninguna** queda firme con el signo contrario. En los dos sistemas.
- **M3.** Con 10 o 12 jugadores, el muestreo no ahorra experimentos: con K = 1.000 visita al menos el
  90 % de las 2^n combinaciones. (El muestreo sirve cuando n es grande, no aquí.)
- **M4 (para planear, sin predicción).** Con la ley de M1 y el K que haga falta para M2, cuántos
  experimentos pediría un sistema de 20 módulos, contra 2^20 = 1.048.576.

## 4. Qué significaría

Si M1 y M2 se cumplen, el muestreo recupera los resultados firmes y se puede usar en un sistema más
grande, con el número de órdenes que diga M4. Si M2 no se cumple, los resultados firmes de este estudio
necesitan Shapley exacto y eso limita el tamaño de los sistemas en que se pueden repetir.

## 5. Resultados (23-12-2026, `python3 muestreo.py`, 2 segundos; `muestreo.csv`, `informe_muestreo.txt`)

| K | circuito (12): error relativo | firmes que siguen (de 71) | combinaciones visitadas | tercer sistema (10): error relativo | firmes que siguen (de 39) | combinaciones visitadas |
|---|---|---|---|---|---|---|
| 10 | 0,64 | 27 (38 %) | 2,5 % | 1,14 | 10 (26 %) | 7,9 % |
| 100 | 0,20 | 59 (83 %) | 18,5 % | 0,32 | 37 (95 %) | 46,9 % |
| 300 | 0,12 | 68 (96 %) | 41,3 % | 0,18 | 38 (97 %) | 80,7 % |
| 1.000 | 0,065 | 69 (97 %) | 78,1 % | 0,10 | 39 (100 %) | 99,1 % |
| 10.000 | 0,020 | 70 (99 %) | 100 % | 0,034 | 39 (100 %) | 100 % |

Ninguna celda firme queda firme con el signo contrario, con ningún K, en ninguno de los dos sistemas.

- **M1 se cumple:** pendiente −0,501 en el circuito y −0,502 en el tercer sistema (el error baja como 1/√K).
- **M2 se cumple:** con K = 1.000 siguen firmes 69 de 71 en el circuito y 39 de 39 en el tercer sistema.
  Las 2 que se pierden en el circuito están al límite: en cada una hay un individuo casi en cero
  (0,0043 y 0,0004), y el estimado queda en 19 de 20.
- **M3 no se cumple en el circuito:** con 12 jugadores y K = 1.000, el muestreo visita solo el 78 % de
  las combinaciones; ya ahorra experimentos con 12 jugadores. En el tercer sistema (10) visita el 99 %.
- **M4:** con 20 módulos y K = 300 a 1.000 (lo que basta aquí para recuperar el 96 % o más de lo firme),
  harían falta a lo sumo 6.300 a 21.000 experimentos por individuo y momento, contra 1.048.576 exactos
  (0,6 % a 2 %).

**Controles.** Con los 24 órdenes posibles de un juego de 4 regiones, el estimador da exactamente el
Shapley exacto (diferencia 0). La eficiencia del exacto: 1e-12 en el circuito y 2e-15 en el tercer
sistema. La semilla del azar es fija (23122026): `muestreo.py` da los mismos archivos cada vez.

**Conclusión.** El muestreo por órdenes recupera los resultados firmes de este estudio con unos cientos
a mil órdenes, sin cambiar ningún signo. El método no queda limitado a 10 o 12 regiones: con 20 o 30, el
costo pasa de 2^n a unas decenas de miles de experimentos por individuo.

## 6. Paso 2: demostración con 20 módulos (escrito el 23-12-2026, antes de correr)

**Qué se corre.** `tercero20.scar`: el tercer sistema bien entrenado (sección 12 de la parte 9) con 20
módulos en vez de 10; todo lo demás igual. Solo **después de aprender** (lesión sin reentrenar), porque
"antes de aprender" pediría miles de entrenamientos por individuo. 20 individuos, K = 1.000 órdenes al
azar por individuo (semilla fija), la ganancia y las otras 3 medidas. Exacto, 2^20 = 1.048.576
combinaciones por individuo; con muestreo, a lo sumo 21.000 mediciones por individuo. En la nube.

**Lo que se mira.**
- **D1.** Cuánto aprende la red sana de 20 módulos (con 4 individuos, mirando solo redes sanas: 73 %
  de la mejor ganancia con MC). Se informa; no hay umbral.
- **D2 (predicción).** Se parten los 1.000 órdenes en dos mitades independientes de 500. De las celdas
  (módulo, medida) firmes con los 1.000 (mismo signo en los 20 individuos), al menos el 90 % son
  firmes, con el mismo signo, en cada mitad; y ninguna es firme con signos contrarios en las dos
  mitades.
- **D3 (control).** En cada orden, lo que agregan los 20 módulos suma exactamente lo que va de la red
  sin módulos a la red completa (eficiencia), con error menor que 1e-9.

**Qué significaría.** Si D2 se cumple, el mapa por muestreo de un sistema de 20 módulos es estable con
1.000 órdenes, y el método del estudio se puede llevar a sistemas donde el exacto no se puede calcular.

**Resultados del paso 2 (23-12-2026, en la nube, unos 90 minutos; `corrida_tercero20/`).** Huella
4423118247855944991.
- **D1:** la red sana de 20 módulos gana 0,318 en promedio (73 % de la mejor; 0,187 a 0,411).
- **D2 se cumple:** 4 celdas (módulo, medida) son firmes con los 1.000 órdenes, y las 4 siguen firmes,
  con el mismo signo, en cada mitad de 500; ninguna es firme con signos contrarios. Son pocas porque,
  sin papeles asignados, cada individuo reparte las tareas entre módulos distintos.
- **D3 se cumple:** eficiencia con error 1,7e-16.
- **Descriptivo:** dentro de cada individuo, las dos mitades de 500 órdenes dan casi lo mismo: correlación
  0,997 en la ganancia (400 celdas), mismo signo en 396 de 400, y en las 119 celdas con |φ| > 0,02 el
  signo coincide en todas.
- **Verificación:** la referencia en Python (`tercero2.py` con 20 módulos) da, en el primer orden del
  individuo 0, los mismos 80 valores que SCAR compilado con la `exp` anterior (diferencia 0).

**Conclusión de la parte 11.** El mapa por muestreo de un sistema de 20 módulos (más de un millón de
combinaciones exactas) es estable con 1.000 órdenes por individuo (21.000 mediciones, el 2 %).

# Parte 12. Datos reales: búsqueda de datos (23-12-2026)

Lo que el análisis necesita: un mismo experimento con **inactivaciones de varias regiones a la vez**,
y el desempeño de cada combinación. Lo encontrado hasta ahora:

- **Gatos, orientación visual y auditiva, enfriamiento reversible** (Lomber, Payne, Hilgetag y colegas).
  Es el caso clásico de "dos mitades restauran el todo": enfriar la corteza parietal posterior (pMS) o
  el colículo superior de un lado causa negligencia del lado contrario, y enfriar además el del otro
  lado la revierte. Keinan y colegas (2004) le aplicaron Shapley: 4 sitios (corteza parietal y colículo,
  izquierdo y derecho), 19 experimentos hechos y 14 deducidos por simetría, 33 en total. Zavaglia y
  Hilgetag (2015, *Brain Structure and Function*) lo repitieron con más datos.
  **Problema:** los números de cada configuración no están en una fuente abierta que se pueda leer. El
  artículo de 2015 es de pago; el de Payne y colegas (1996, PNAS) está abierto pero escaneado; la
  patente de Keinan, Meilijson y Ruppin (US 7.130.763, pública) describe el experimento pero muestra
  los resultados solo en una figura.
- **Pacientes con negligencia espacial** (Kaufman y colegas, 2009, *Human Brain Mapping*, abierto en
  PMC): análisis de Shapley sobre lesiones de pacientes; falta ver si publican los datos por paciente.
- **Doble y múltiple bloqueo de genes en levadura** (Kaufman y colegas, 2005, *PLoS Computational
  Biology*, abierto): perturbaciones múltiples reales, pero no del cerebro.

Decidido con el autor (23-12-2026): pacientes. El artículo de Kaufman y colegas (2009) no publica
datos por paciente. **Datos elegidos:** el Aphasia Recovery Cohort (Gibson y colegas, 2024, *Scientific
Data*), repositorio abierto https://github.com/neurolabusc/AphasiaRecoveryCohortDemo (licencia BSD-2),
archivo `Scripts/merged_artery_participants.tsv`: 226 pacientes con infarto izquierdo, fracción dañada
de 13 territorios arteriales (ACAL, MLSL, LLSL, MCAFL, MCAPL, MCATL, MCAOL, MCAIL, PCATL, PCAOL, PCTPL,
ACTPL, LVL), edad y WAB-AQ (0 a 100, más alto es mejor; mediana 67,1). Casi todas las lesiones son
**parciales** (mediana de la fracción dañada entre los afectados: 0,10 a 0,29; solo la ínsula, 0,65).

**Plan (falta escribirlo como diseño con predicciones antes de calcular):** un predictor del WAB-AQ a
partir de las fracciones (validado con validación cruzada), Shapley exacto sobre los 13 territorios
(8.192 combinaciones del predictor), y comparar dos formas de lesión del juego: todo o nada (fracción 1)
contra parcial (la fracción típica observada). Es lo que el estudio predice que puede cambiar el mapa.

## Diseño de la parte 12 (escrito el 23-12-2026, antes de cruzar las lesiones con el WAB-AQ)

Lo que se miró antes de escribir esto: de dónde salen los datos y cómo se reparten las lesiones y el
WAB-AQ **por separado**. No se calculó ninguna relación entre los dos. Lo único que se sabía es lo que
publica el repositorio de los datos: su predictor llega a r = 0,63 a 0,65 dejando un paciente fuera.

### 1. Lo que se comprobó de los datos

- Versión: commit `1d24ad4` de AphasiaRecoveryCohortDemo; SHA-256 del archivo
  `794feaa81184ea2b9d94f2a29af4ee5c28703133aa84780543f654b95902b35a`.
- 226 pacientes, sin repetidos ni datos faltantes. Las fracciones y los volúmenes, recalculados desde las
  228 imágenes de lesión y el atlas, coinciden (mayor diferencia 1e-16 y 0).
- **`LVL` no es un territorio arterial:** el atlas dice "lateral ventricle left". Es una cavidad con
  líquido, no tejido que pueda hacer falta. No entra como jugador: quedan **12 territorios** (la parte de
  arriba decía 13). Con los 13 se repite como análisis de sensibilidad.
- **Solo la ínsula llega a la fracción 1.** Pacientes con al menos la mitad del territorio dañada: ínsula
  104, MCAPL 45, LLSL 25, MCAFL 25, MCATL 22, MCAOL 18, PCATL 4, ACAL 1, PCAOL 1, y ninguno en MLSL,
  PCTPL y ACTPL (máximos 0,33 a 0,41). El mapa de "todo o nada" (fracción 1) es una **extrapolación** en
  casi todos los territorios, y ningún paciente se parece a la combinación con los 12 en 1.
- Tiempo entre el infarto y la prueba: mediana 721 días (42 a 7.998): casi todos crónicos, con tiempo de
  readaptarse.

### 2. La trampa del plan original, y cómo se evita

El plan era comparar el mapa con fracción 1 contra el mapa con la fracción típica. Con un predictor
lineal, WAB = a − Σ βᵢ·xᵢ, los Shapley se saben sin calcular nada: φᵢ = βᵢ con fracción 1 y φᵢ = βᵢ·pᵢ con
la fracción típica pᵢ. Los dos mapas serían distintos **siempre**, por aritmética, porque pᵢ va de 0,10 a
0,65; eso no diría nada del cerebro.

Lo que sí es una pregunta es si la pérdida es **proporcional** al daño:

    WAB = a + b·edad − Σ βᵢ · xᵢ^γ,   βᵢ ≥ 0,   un solo γ para todos

- γ = 1: proporcional. Los dos mapas difieren solo por aritmética.
- γ > 1: un daño parcial cuesta **menos** que su parte. Lo parcial esconde a quien hace falta: es la firma
  de la lesión atenuada con compensación de este estudio.
- γ < 1: un daño parcial cuesta **más** que su parte (basta un poco). En el extremo γ → 0 es el
  "lesionada sí o no" con que se binarizan los pacientes en muchos análisis clínicos.

Y sin la trampa, la cantidad que compara los mapas es **C = Σ φᵢ(parcial) / Σ pᵢ·φᵢ(todo)**: 1 si todo es
aritmética, menos de 1 si lo parcial esconde, más de 1 si lo exagera.

### 3. Qué se calcula (`datos_reales.py`)

1. **Predictor principal:** el de arriba. γ en 21 valores de 1/4 a 8, el de menor error cuadrático.
   βᵢ ≥ 0 porque se supone que dañar no mejora (se repite sin esa restricción).
2. **Validación:** 10 partes, 20 repeticiones, con γ elegido solo en las partes de entrenamiento. Se
   compara con un predictor de edad y volumen de la lesión.
3. **Mapas:** Shapley exacto sobre 12 territorios (4.096 combinaciones), jugador ausente = territorio
   dañado: a 1 ("todo") o a su mediana entre los pacientes con al menos 0,05 dañado ("parcial").
4. **Prueba de proporcionalidad:** distribución de γ̂ cuando la verdad es γ = 1. Se simulan 2.000
   muestras con las lesiones reales, el modelo γ = 1 ajustado y sus residuos remuestreados,
   recortadas a 0–100. El recorte importa: el tope de la escala, por sí solo, puede imitar una curva.
5. **Ínsula sola**, el único territorio con todo el rango: pérdida con dos pendientes (0 a 0,5 y 0,5 a 1),
   los demás proporcionales. K = pérdida(0,5) − ½·pérdida(1); la misma simulación da su p.
6. **Intervalos:** 2.000 remuestreos de pacientes, percentiles 2,5 y 97,5. No se usa "20 de 20": aquí
   no hay 20 individuos simulados, sino 226 pacientes con una lesión cada uno.

**Antes de los datos reales, la potencia.** Con las lesiones reales y un WAB inventado (βᵢ iguales, R² de
0,40, recortado a 0–100), 500 muestras por cada γ verdadero (0,5; 0,71; 1; 1,41; 2): ¿cada cuánto se
detecta? Si con γ = 2 se detecta menos del 80 % de las veces, un resultado nulo no dirá nada.

### 4. Predicciones

- **R1.** El predictor sirve: R² fuera de muestra de al menos 0,30, y mayor que el de edad y volumen.
  (La primera mitad casi se sabía: r = 0,65 es R² de 0,42.) Si no llega a 0,30, los mapas no se interpretan.
- **R2 (la principal).** γ̂ > 1, y por lo tanto C < 1: el daño parcial esconde. Es lo que predice el
  estudio para lesiones que quitan unidades en pacientes con tiempo de compensar. **Lo contrario también
  es razonable:** si basta dañar una parte crítica, γ < 1. La prueba es bilateral.
- **R3.** En la ínsula, K < 0: la mitad del daño cuesta menos que la mitad de la pérdida.
- R2 y R3 se corrigen juntas con Holm (α = 0,05).
- **R4 (control de aritmética, no es un hallazgo).** La ínsula, con la fracción típica más alta, pesa más
  en el mapa parcial que en el de todo o nada, en proporción.
- **R5 (exploratoria, fuera de Holm).** Si es compensación, γ̂ debería ser mayor en los pacientes con más
  tiempo desde el infarto (sobre la mediana) que en los de menos.

### 5. Controles

- Los Shapley coinciden con la fórmula cerrada del modelo aditivo, y cumplen la eficiencia.
- El ajuste propio (numpy) coincide con el de scipy.
- **Sensibilidad:** con los 13 (con `LVL`); sin βᵢ ≥ 0; con salida logística entre 0 y 100, que tiene
  tope, piso e interacciones.

### 6. Lo que esto no podrá decir

- No hay verdad de base: se mide si la pérdida es proporcional, no si el mapa acierta.
- Una imagen dice cuánto tejido falta, no si lo que queda falla a ratos: compara todo o nada con
  **atenuada**; no dice nada de la intermitente.
- Es un solo momento por paciente y un solo γ para todos. γ > 1 sería compatible con la compensación,
  pero también con otras causas (por ejemplo, que dentro del territorio solo importe una parte).

### 7. Potencia (23-12-2026, antes de los datos reales; `python3 datos_reales.py potencia CARPETA`, 6 segundos; `informe_datos_reales_potencia.txt`)

| γ verdadero | γ̂ (mediana; 2,5 % a 97,5 %) | se rechaza γ = 1 | se rechaza K = 0 |
|---|---|---|---|
| 0,50 | 0,50 (0,25 a 1,00) | 32 % | 12 % |
| 0,71 | 0,71 (0,35 a 1,41) | 9 % | 7 % |
| 1,00 | 1,00 (0,50 a 2,00) | 5 % | 7 % |
| 1,41 | 1,41 (0,71 a 2,60) | 20 % | 12 % |
| 2,00 | 2,00 (1,00 a 4,00) | 58 % | 37 % |

El método no está sesgado (la mediana de γ̂ es la verdadera) y no da falsas alarmas de más (5 % y 7 %),
pero **no llega al 80 % ni con γ = 2**. Según el criterio escrito arriba: si con los datos reales no se
rechaza γ = 1, eso **no** querrá decir que la pérdida sea proporcional. Solo un efecto grande se vería.

Control: el ajuste propio y el de scipy dan la misma suma de cuadrados (diferencia relativa 5e-15 en 80
casos; 1e-9 en 8 casos con salida logística).

### 8. Resultados (23-12-2026, en la nube; `python3 datos_reales.py reales CARPETA`, unos 5 minutos; `informe_datos_reales.txt`, `datos_reales.csv`, `datos_reales_perfil.csv`; figura 9)

| | se esperaba | salió |
|---|---|---|
| **R1** | el predictor sirve | **sí**: R² fuera de muestra 0,50; 0,07 más que edad y volumen (IC 95 % 0,016 a 0,120) |
| **R2** | γ > 1, C < 1: lo parcial esconde | **no, al revés**: γ̂ = 0,42 (IC 95 % 0,25 a 0,59), C = 2,15 (1,67 a 2,74); p = 0,008, con Holm 0,016 |
| **R3** | en la ínsula, K < 0 | **no**: K = +8,3 (IC 95 % −0,4 a 17,3; p = 0,044, con Holm 0,044). No se interpreta (ver abajo) |
| R4 | la ínsula pesa más en el mapa parcial | **sin contenido**: la ínsula queda en casi 0 en los dos mapas (0,1 puntos) |
| R5 | γ mayor con más tiempo desde el infarto | **no**: 0,25 los tardíos y 0,59 los tempranos (p = 0,078), al revés de lo esperado y sin ser concluyente |

**La respuesta.** En estos pacientes, un daño parcial cuesta **más** que su parte: con γ = 0,42, dañar un
cuarto de un territorio cuesta el 56 % de lo que cuesta perderlo entero (0,25^0,42). Es lo contrario de lo
que hace la lesión atenuada en los tres sistemas artificiales, donde lo parcial esconde. El mapa parcial
suma 2,15 veces lo que daría la proporción.

| territorio | fracción típica | pacientes con la mitad o más | Shapley todo (IC 95 %) | Shapley parcial (IC 95 %) | parcial si fuera proporcional |
|---|---|---|---|---|---|
| MCATL (cerebral media, temporal) | 0,29 | 22 | 25,6 (0,0 a 40,8) | 15,3 (0,0 a 23,6) | 7,5 |
| MCAPL (cerebral media, parietal) | 0,28 | 45 | 24,9 (4,9 a 38,3) | 14,6 (3,4 a 22,5) | 7,0 |
| LLSL (lenticuloestriadas laterales) | 0,24 | 25 | 23,4 (0,7 a 37,7) | 12,8 (0,5 a 20,1) | 5,6 |
| MCAFL (cerebral media, frontal) | 0,27 | 25 | 22,3 (2,9 a 35,2) | 12,8 (1,8 a 21,1) | 6,0 |
| MCAOL (cerebral media, occipital) | 0,28 | 18 | 10,5 (0,0 a 23,0) | 6,1 (0,0 a 15,6) | 2,9 |
| PCTPL (coroidea posterior y tálamo) | 0,10 | 0 | 5,5 (0,0 a 40,5) | 2,1 (0,0 a 14,3) | 0,6 |
| los otros 6 | | | 0,0 a 0,1 | 0,0 a 0,1 | |

- **Qué cambia y qué no entre los dos mapas.** Cambia el tamaño, no el reparto: la parte de cada territorio
  difiere a lo sumo en 1,6 puntos porcentuales entre un mapa y el otro.
- **El reparto entre territorios es muy incierto.** Solo MCAPL, LLSL y MCAFL tienen el intervalo sobre 0, y
  los intervalos van de casi nada a 40 puntos. Los territorios se dañan juntos y los datos no los separan
  bien. Lo que se sostiene es la forma de la pérdida, no el orden de los territorios.
- **Que la ínsula quede en 0 no quiere decir que no haga falta.** Se daña casi siempre junto con sus vecinos
  (Spearman 0,51 a 0,76 con LLSL, MCAFL, MCAPL y MCATL), y el ajuste les carga a ellos el efecto; su
  intervalo llega a 20,8 puntos.
- **Por qué R3 no se interpreta.** El ajuste dice que perder la ínsula entera *mejora* el WAB en 6,3 puntos,
  lo que muestra que sus dos pendientes están mal separadas de los vecinos. Además el intervalo de K toca el 0.
- **Binarizar no sale gratis.** Fuera de muestra, "dañado sí o no" (R² 0,455) predice igual que la
  proporción (0,456), y los dos menos que el γ elegido (0,500).

**Sensibilidad.** γ sigue bajo 1 con los 13 (0,42; `LVL` pesa 0), sin βᵢ ≥ 0 (0,50; IC 0,25 a 0,84) y con
salida logística (0,25, el borde de la rejilla; IC 0,25 a 0,50; C = 2,45).

### 9. Después de ver el resultado (no confirmatorio; `datos_reales.py despues`, `informe_datos_reales_despues.txt`)

Dos explicaciones aburridas que podrían producir γ < 1:

1. **El reclutamiento.** La cohorte es de personas con afasia: una lesión chica entra solo si dio síntomas.
   Eso haría parecer caro el daño chico. Si fuera la causa, γ subiría al sacar las lesiones chicas. No sube:
   sin el cuarto de menor volumen, 0,25 (0,25 a 0,50; n = 169; p = 0,042); con la mitad de mayor volumen,
   0,25 (0,25 a 0,59; n = 113; p = 0,22, con pocos pacientes). Esto la hace menos probable; no la descarta.
2. **El piso y el tope de la escala.** Con daño proporcional y salida logística, el R² en la muestra es 0,507;
   el aditivo con γ = 0,42 llega a 0,544. El tope no basta.

### 10. Qué significa para el estudio

- **La predicción principal falló.** En datos de pacientes no se ve la firma de "lo parcial esconde a quien
  compensa". Se informa así en el artículo.
- **No la refuta en los sistemas artificiales**, donde se conoce la verdad: dice que esa condición no
  describe estos pacientes, vistos por territorio arterial. Tampoco es la forma intermitente, que aquí no
  se puede medir.
- **Una explicación posible, no probada:** un territorio no es una población de unidades iguales como un
  módulo atenuado. Si dentro de él hay partes críticas o vías que pasan por un punto, dañar un poco basta.
  Probarlo pediría trabajar con vóxeles o con otro atlas.
- **El tamaño del efecto puede estar inflado:** con la potencia de la sección 7, los resultados que pasan la
  prueba tienden a ser los más extremos. La dirección es más segura que el valor 0,42.

**Verificación.** `datos_reales_referencia.py` (pandas y scipy, sin usar nada de `datos_reales.py`) da los
mismos γ (0,4204), C y K, y los mapas del CSV (diferencia 5e-5, su redondeo). Los Shapley coinciden con la
fórmula cerrada (4e-15) y cumplen la eficiencia (1e-14). La corrida completa, repetida en la nube, da los
tres archivos idénticos. Repetida en el PC del
usuario el 23-12-2026: los dos CSV salieron idénticos y todas las cifras del informe, iguales. Cambiaron dos
líneas sin resultado: el tamaño del redondeo en el control de eficiencia (7,1e-15 contra 1,4e-14) y el orden
de dos territorios empatados en 0. El programa ya no imprime ninguna de las dos cosas de un modo que dependa
del computador.

    git clone --depth 1 https://github.com/neurolabusc/AphasiaRecoveryCohortDemo ~/AphasiaRecoveryCohortDemo
    python3 datos_reales.py reales ~/AphasiaRecoveryCohortDemo/Scripts
    git diff --stat     # si no muestra nada, dio lo mismo

Los datos de los pacientes no se copian al repositorio: se bajan de su fuente y el programa comprueba su SHA-256.

**Referencia de los datos.** Gibson, M., Newman-Norlund, R., Bonilha, L., Fridriksson, J., Hickok, G., Hillis,
A. E., den Ouden, D.-B. y Rorden, C. (2024). The Aphasia Recovery Cohort, an open-source chronic stroke
repository. *Scientific Data*, 11, 981. https://doi.org/10.1038/s41597-024-03819-7


# Parte 13. Salud continua: el reparto de Aumann-Shapley

*(Diseño escrito el 23-12-2026, antes de calcular nada de esta parte.)*

## 1. Para qué

Los mapas parciales de este estudio comparan "sano" contra "lesionado a 2/4". El nivel 2/4 es una
elección, y el mapa depende de ella: con la atenuada, `valor_3` y `fuerte` desaparecen porque a 2/4 todavía
compensan. La pregunta de fondo no es qué nivel conviene, sino **si hay un reparto que no obligue a elegir**.

Lo hay. Aumann y Shapley (1974) extendieron el valor de Shapley a cantidades continuas: si v(h₁, …, hₙ) es
la medida con cada región a salud hᵢ entre 0 y 1,

    φᵢ = ∫₀¹ ∂v/∂hᵢ (t, t, …, t) dt

es decir, lo que aporta cada región mientras todas se deterioran juntas, de sanas a muertas.

## 2. Cómo se calcula, sin derivar

Derivar una red entrenada metería ruido. Se usa la forma por tramos: la salud se parte en m tramos iguales,
y en cada uno se calcula el **Shapley exacto de siempre**, con las regiones "ausentes" al nivel de abajo del
tramo y las "presentes" al de arriba. La suma de los m tramos es el reparto.

- Con m = 1 es el Shapley de todo o nada, el de siempre.
- Con m → ∞ es Aumann-Shapley.
- Con cualquier m suma exactamente v(sano) − v(todo muerto) (eficiencia).
- Con m = 2, el tramo de arriba es el "mapa a 2/4" que ya se hizo. Lo que ese mapa no mira es el tramo de abajo.

Además dice **dónde** está el valor de cada región: qué parte suma en cada tramo de salud.

## 3. Lo que dice la teoría antes de correr

**Después de aprender, con la intermitente, Aumann-Shapley y Shapley son lo mismo.** Si ya no se aprende y
cada módulo participa por su cuenta con probabilidad hᵢ, la precisión total esperada es el promedio de las
2ⁿ combinaciones de todo o nada, pesado por la probabilidad de cada una. Eso es la extensión multilineal del
juego, y Owen (1972) mostró que integrar su gradiente por la diagonal da el valor de Shapley. Solo vale para
la precisión total: las otras medidas restan el error medio, que no es un promedio.

Consecuencia: en la precisión total, lo que separe a los dos repartos **antes** de aprender lo pone el
aprendizaje, no el método.

## 4. Qué se calcula

**A. En el circuito, sin experimentos nuevos.** Las rejillas R y Ra (`corrida_parciales/parciales.csv` y
`corrida_atenuadas/atenuadas.csv`) tienen cada grupo con todas las combinaciones de salud en cuartos y lo
demás sano: alcanza para m = 1, 2 y 4 en el juego de las 4 regiones de cada grupo (o las 2 de relojes y de
actores). No es el mapa de las 12: es el reparto **dentro de cada grupo, con el resto sano**. Los 20
individuos, los 2 momentos, las 2 formas, las 8 medidas.

**B. En la red de módulos, con experimentos nuevos.** Los 6 módulos, sin normalización, salud en octavos,
m = 1, 2, 4 y 8, las 2 formas, los 2 momentos, 20 individuos (`modulos continua N T`): 1.814 experimentos
por individuo y momento, 72.560 en total. En la nube, cerca de una hora; en el PC, minutos.

Qué es un octavo:
- **Intermitente:** cada paso tiene un turno de 0 a 7, que es el turno de siempre (0 a 3) por 2 más un bit
  de otra rama del hash. A 2/8, 4/8 y 6/8 da exactamente los mismos pasos que 1/4, 2/4 y 3/4.
- **Atenuada:** con 5/8 quedan 2 unidades enteras y una tercera cuya salida vale la mitad. A 2/8, 4/8 y 6/8
  son las 1, 2 y 3 unidades de siempre.

**C. El tercer sistema y los pacientes no entran.** En el tercero harían falta combinaciones entre niveles
intermedios que no se corrieron. En los pacientes el modelo ajustado es una suma de términos por
territorio, y en una suma Aumann-Shapley y Shapley de lesión completa son lo mismo: no hay nada que calcular.

## 5. Predicciones

Confirmatorias, con prueba del signo sobre los 20 individuos y Holm sobre las 3 (α = 0,05):

- **V1 (circuito).** Con la atenuada, antes de aprender, Aumann-Shapley (m = 4) le devuelve a `valor_3` en la
  precisión temporal **al menos la mitad** de su Shapley de todo o nada del mismo juego.
- **V2 (circuito).** Con la intermitente, antes de aprender, Aumann-Shapley le da a `valor_4` en la precisión
  temporal **menos** que el mapa a 2/4: el tramo de abajo descuenta lo que el de arriba infla.
- **V3 (módulos).** Antes de aprender, en la precisión en c, la parte del valor de `fuerte` que está bajo 1/4
  de salud es **mayor con la atenuada** que con la intermitente: la atenuada no borra el valor, lo corre
  hacia el daño fuerte.

De la teoría:

- **T1.** Después de aprender, intermitente, precisión total: Aumann-Shapley (m = 8) menos Shapley de todo o
  nada tiene media menor que 0,02 en valor absoluto en los 6 módulos, y ninguno sobrevive a Holm sobre los 6.

Exploratoria, sin dirección:

- **X1.** ¿Se ponen de acuerdo las dos formas con salud continua? Distancia entre el mapa atenuado y el
  intermitente (suma de diferencias absolutas entre módulos, dividida por v(sano) − v(muerto)), con m = 8 y
  con el mapa a 2/4. Precisión total, antes de aprender.

Lo que **no** es un hallazgo, por aritmética: que `fuerte` recupere un valor cercano a 1 en la precisión en c.
Es el único que ve c, y por eficiencia casi todo tiene que ser suyo.

## 6. Controles

1. El código cambia para admitir octavos; lo de antes tiene que salir **bit a bit igual** que con el programa
   anterior compilado con la misma versión de SCAR (`lesiones` y `semillas 1 2`).
2. El tramo de arriba con m = 2 y el mapa con m = 1 dan los Shapley ya publicados (`modulos_shapley.csv`).
3. Eficiencia menor que 1e-9 en cada reparto.
4. Convergencia: la diferencia media entre m = 4 y m = 8 es menor que 0,02.
5. El gradiente con unidades a medias, contra diferencias finitas.
6. Referencia en Python: el análisis completo por separado, y las huellas de una muestra de experimentos.

## 7. Límites que se saben de antes

- En la parte A, m = 4 es una aproximación gruesa de la integral, y no hay cómo afinarla sin correr más.
- La diagonal supone que todas las regiones se deterioran a la vez y al mismo ritmo. Es la convención que
  hace único el reparto, no una descripción de una enfermedad.
- Sirve si se puede medir la conducta a muchos niveles de salud. En pacientes no se puede.

## Referencias

- Aumann, R. J. y Shapley, L. S. (1974). *Values of Non-Atomic Games*. Princeton University Press.
- Owen, G. (1972). Multilinear extensions of games. *Management Science*, 18(5, parte 2), 64-79.
  https://doi.org/10.1287/mnsc.18.5.64

## 8. Resultados (23-12-2026, en la nube; `corrida_continua/`, `python3 continua.py`; `informe_continua.txt`, `continua_*.csv`; figura 10)

Parte B: 76.800 experimentos (72.560 distintos; el resto son copias, que dan la misma huella), 70 minutos con 2
trabajadores. Huella de todo: 4373270343309694294, con scar-nous `152f67b`.

| | se esperaba | salió |
|---|---|---|
| **V1** | la continua le devuelve a `valor_3` al menos la mitad de su valor (atenuada) | **sí**: le devuelve casi todo, 0,359 de 0,366 (a 2/4 le daba 0,006); 20 de 20, p corregido 6 × 10⁻⁶ |
| **V2** | la continua le da a `valor_4` menos que el mapa a 2/4 (intermitente) | **no**: 0,088 contra 0,121; menor en 12 de 20 (p 0,50) |
| **V3** | el valor de `fuerte` se corre hacia el daño fuerte con la atenuada | **sí**: bajo 1/4 de salud está el 100 % de su valor con la atenuada y el 25 % con la intermitente; 20 de 20, p corregido 6 × 10⁻⁶ |
| **T1** | intermitente después de aprender: igual a Shapley, con media bajo 0,02 | **no por poco**: ninguna diferencia es significativa, pero `par_1` (+0,024) y `general` (−0,026) pasan de 0,02 (ver abajo) |
| X1 | ¿se acercan las dos formas? | **sí**: la distancia entre ellas baja de 0,475 a 0,164 (en los 20; exploratoria) |

**La respuesta: las dos torceduras no son del mismo tipo.**

1. **Lo que esconde la atenuada viene de elegir un nivel.** A 2/4 la región todavía compensa, y el mapa
   concluye que no hace falta. Recorriendo toda la salud, su valor aparece. En la red de módulos es extremo:
   a `fuerte` le basta un octavo de salud (la mitad de una unidad) para hacer todo su trabajo, así que
   **cualquier** mapa parcial entre 1/8 y 1 lo daría por inútil. La salud continua lo corrige y dice dónde está.
2. **Lo que infla la intermitente no viene del nivel, y la salud continua no lo corrige.** En el circuito,
   `valor_4` recibe 0,088 cuando su valor de todo o nada es −0,017, y `valor_3`, 0,212 en vez de 0,366. Los
   huecos dañan en todo el recorrido, así que promediar niveles no los quita. (Comparación hecha después de
   ver el resultado: `valor_4` por encima en 19 de 20, `valor_3` por debajo en 20 de 20.)

Los números del circuito son del juego de las 4 regiones de valor con el resto sano, por eso no coinciden con
los del mapa de 12 (`valor_3`: 0,366 aquí, 0,161 allá).

**La continua tampoco es "la verdadera".** Después de aprender, en la red de módulos, el mapa continuo
atenuado se aleja mucho del de todo o nada en la precisión total (`par_1` 0,578 contra 0,124; `general`
−0,172 contra 0,076). La razón: una red ya entrenada a la que se le quita la mitad de las unidades de
**todos** los módulos, sin volver a aprender, queda en promedio peor que sin módulos (precisión −0,62 contra
0,00; peor en 13 de 20). El
reparto continuo cuenta también ese camino. Es otra pregunta: "qué aporta cada una mientras todo se
deteriora", no "qué pasa si falta".

**Los dos controles que no cumplieron su umbral, mirados después:**
- **T1.** Sin el azar de los turnos, integrando la extensión multilineal con las 64 combinaciones de cada
  individuo, el resultado es el Shapley exacto (diferencia 0,0000). Lo medido se aparta de él entre 0,1 y 2,2
  errores estándar. Los datos son compatibles con la teoría; el umbral de 0,02 lo puse sin calcular antes el
  ruido de 500 ejemplos de prueba con turnos al azar.
- **Convergencia.** Entre m = 4 y m = 8 la diferencia media es 0,064, no menos de 0,02. La causa es la
  precisión en d, cuya varianza es tan chica que divide por casi 0 (0,251 y 0,167). En las medidas que se usan
  arriba es 0,015 y 0,010 (total) y 0,006 (c). En a y b, antes de aprender, 0,044: esa se lee con cuidado, y
  la de d no se interpreta.
- En el circuito, entre m = 2 y m = 4 la diferencia llega a 0,064 en la precisión temporal: los valores
  continuos del circuito son una aproximación, sobre todo los de la intermitente.

**Verificación.** Lo anterior no cambió: `modulos lesiones` y `modulos semillas 1 2` dan lo mismo bit a bit que
el programa previo, compilado con la misma versión de SCAR. A 2/8, 4/8 y 6/8, las mismas huellas que a 1/4,
2/4 y 3/4 (36 de 36). El gradiente con unidades a medias coincide con diferencias finitas (2e-10). Los mapas de
todo o nada y a 2/4 son los ya publicados (diferencia 0 a 6 decimales). Los Shapley por tramo de SCAR y los de
Python, calculados de dos formas distintas, coinciden. La red reescrita en Python da las mismas huellas en 8
experimentos al azar (`python3 modulos.py continua corrida_continua/modulos_continua.csv`).
Repetida
completa en el PC del autor el 23-12-2026 (22 min 56 s con 12 trabajadores): la misma huella y los mismos archivos.

    python3 "$SCAR/cli.py" build modulos.scar -o modulos
    mkdir -p corrida_continua && cd corrida_continua && ../modulos continua 20 12 && cd ..
    python3 continua.py
    git status --short     # si no nombra archivos de esta parte, dio lo mismo


# Parte 14. Dopamina con señales distintas

*(Diseño escrito el 23-12-2026, antes de calcular nada de esta parte.)*

## 1. Para qué

En el circuito, las cuatro dopamina llevan **la misma** señal (cada una con su ruido). De ahí salen dos
hallazgos centrales: quitar una no se nota y quitar las cuatro es grave, y la población es redundante de orden 4.
Pero hay registros y modelos en que las neuronas de dopamina no dicen todas lo mismo. ¿Cuánto de "la dopamina es
redundante" es del circuito, y cuánto de haber supuesto cuatro copias?

## 2. Los tres tipos de señal

La sorpresa es δ = premio + valor ahora − valor antes, y el valor es la suma de las 4 regiones de valor (yₖ).

| señal | qué dice la dopamina k | de dónde viene |
|---|---|---|
| **igual** | δ | el modelo de siempre |
| **por canal** | premio + 4·(yₖ ahora − yₖ antes): escucha solo a `valor_k` | el error de predicción por rasgos (Lee y colegas, 2024) |
| **asimétrica** | δ·(1 + oₖ) si δ > 0, δ·(1 − oₖ) si no, con oₖ = 0,6; 0,2; −0,2; −0,6 | la dopamina distribucional, con neuronas optimistas y pesimistas (Dabney y colegas, 2020) |

**Por qué así.** En las tres, el promedio de las cuatro es δ más el ruido medio. El circuito sano aprende con la
misma señal en los tres modelos (salvo el redondeo de 32 bits), así que lo que cambie al lesionar viene de cómo
está repartida la señal y no de que un modelo aprenda mejor. Es la misma idea de la parte 3 (la suma). Con canales
privados (que `valor_k` aprenda solo de `dopamina_k`) eso no se cumpliría: el circuito sano sería otro.

Son versiones mínimas de esas dos ideas, no réplicas de los modelos publicados.

Cada señal se cruza con las dos lecturas que ya existen, **promedio** de las vivas (la principal) y **suma**
dividida por 4: seis modelos.

## 3. Qué se corre

La pregunta es sobre la población de dopamina, así que el juego tiene **7 jugadores**: las 4 dopamina una por una
y los relojes, las valor y los actores como tres grupos. Son 128 combinaciones, en los 2 momentos y los 20
individuos: 5.120 experimentos por modelo, 30.720 en total (`circuito senales 20 T`), unos 20 minutos en la
nube. El modelo "igual" ya está en `corrida_20/` y `corrida_suma/`: se repite como control.

No se repite el mapa de 12 regiones: lo que se afirme sobre Shapley vale para este juego de 7.

## 4. Predicciones

La medida es la ganancia por ensayo, con la lectura promedio. "Perder una" es el promedio de las 4 lesiones de una
sola dopamina, con todo lo demás sano. Prueba del signo en los 20 individuos, con Holm sobre las tres (α = 0,05).

- **D1.** Antes de aprender, perder una dopamina cuesta más con la señal por canal que con la igual.
- **D2.** Después de aprender, con la señal por canal, **perder una es peor que perder las cuatro**. Sin ninguna
  nadie aprende, y lo aprendido queda como estaba. Con tres, la señal ya no es un error de predicción: en el
  paso en que le toca a `valor_k`, su propio valor no entra en la cuenta, nada la frena y lo aprendido se
  estropea.
- **D3.** Antes de aprender, la interacción de orden 4 de las dopamina es menos negativa (menos redundancia) por
  canal que con la igual.

Sin prueba, con criterio fijo:

- **D4.** La señal asimétrica sigue siendo redundante: antes de aprender, perder una cambia la ganancia en menos
  de 0,05 en promedio, y la interacción de orden 4 es negativa en al menos 17 de 20.

Exploratorio, sin dirección: lo mismo con la suma; la ganancia con 0 a 4 dopamina vivas; la precisión temporal;
qué dopamina pesa más en la señal por canal; y el error del valor, para ver si los pesos crecen sin límite.

## 5. Controles

1. El programa cambia; `muestra`, `357`, `parciales muestra`, `parciales controles` y `atenuadas muestra` tienen
   que dar lo mismo bit a bit que antes.
2. El modelo igual da los mismos números que `corrida_20/` y `corrida_suma/`.
3. Sin ninguna dopamina, las tres señales dan la misma huella (no hay señal que difiera).
4. El circuito sano: la ganancia media de los tres modelos difiere en menos de 0,02.
5. El intérprete y el binario dan las mismas huellas en una muestra.

## 6. Límites que se saben de antes

- Que la señal por canal se difunda a todas las regiones es una decisión del modelo. Si en el cerebro cada canal
  tiene su propio circuito, perder una dopamina podría apagar solo ese canal.
- El reparto por canal coincide con el campo receptivo de cada región de valor, que aquí son pasos salteados de la
  línea de tiempo. Otro reparto daría otro mapa.

## Referencias

- Dabney, W., Kurth-Nelson, Z., Uchida, N., Starkweather, C. K., Hassabis, D., Munos, R. y Botvinick, M. (2020). A
  distributional code for value in dopamine-based reinforcement learning. *Nature*, 577, 671-675.
  https://doi.org/10.1038/s41586-019-1924-6
- Lee, R. S., Sagiv, Y., Engelhard, B., Witten, I. B. y Daw, N. D. (2024). A feature-specific prediction error
  model explains dopaminergic heterogeneity. *Nature Neuroscience*. Preprint:
  https://doi.org/10.1101/2022.02.28.482379

## 7. Resultados (23-12-2026, en la nube; `corrida_senales/`, `python3 senales.py`; `informe_senales.txt`, `senales_*.csv`; figura 11)

30.720 experimentos, 20 minutos con 2 trabajadores. Huella de todo: 12726337402312494915, con scar-nous `152f67b`.

| | se esperaba | salió |
|---|---|---|
| **D1** | perder una cuesta más por canal que con la igual | **sí, pero poco**: 0,023 más de ganancia (17 de 20; p corregido 0,008). Es el 4 % de lo que cuesta perder las cuatro |
| **D2** | después de aprender, por canal, perder una es peor que perder las cuatro | **no en la conducta**: −0,003 de diferencia (10 de 20; p 1). En el valor aprendido sí (abajo) |
| **D3** | menos redundancia por canal | **no**: la interacción de orden 4 es −0,111 contra −0,126 (10 de 20; p 1) |
| **D4** | la asimétrica sigue siendo redundante | **no**: perder una casi no cuesta (0,007), pero la interacción de orden 4 es positiva en 17 de 20 |

De cuatro predicciones se cumplió una, con un efecto chico.

**La respuesta: en la conducta, la población sigue siendo invisible aunque cada dopamina diga algo distinto.** Con lo
demás sano y la lectura promedio, antes de aprender (medias de 20):

| dopamina vivas | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| ganancia, igual | 0,332 | 0,841 | 0,844 | 0,844 | 0,843 |
| ganancia, por canal | 0,332 | 0,826 | 0,828 | 0,820 | 0,843 |
| ganancia, asimétrica | 0,332 | 0,617 | 0,815 | 0,837 | 0,843 |
| precisión temporal, igual | 0,000 | 0,469 | 0,532 | 0,560 | 0,575 |
| precisión temporal, por canal | 0,000 | 0,123 | 0,188 | 0,243 | 0,575 |
| precisión temporal, asimétrica | 0,000 | 0,395 | 0,488 | 0,533 | 0,575 |

En el juego de 7, los Shapley de las cuatro dopamina suman 0,013 por canal y 0,042 en la asimétrica (0,002 con la
igual), cuando quitarlas juntas cuesta 0,512. **El hallazgo central no era un efecto de las cuatro copias.**

**Lo que sigue lo miré después de ver el resultado** (sin corregir; no es confirmatorio):

1. **Por dentro, la señal por canal se desarma con una sola pérdida.** La precisión temporal cae de 0,575 a 0,243 al
   perder una, contra 0,560 con la igual (20 de 20). Parte de esto es por construcción: la precisión se mide sobre la
   señal que se lee, y a esa señal le falta un canal desde el primer ensayo.
2. **Lo aprendido se estropea.** Después de aprender, el error del valor sube de 0,188 a 0,780 al perder una, y con
   las cuatro perdidas queda en 0,186 (peor con una en 20 de 20). Es el mecanismo que se predijo en D2: aprender de una
   señal incompleta es peor que no aprender. Lo que falló fue suponer que se vería en la conducta.
3. **Por eso una medida de conducta puede dar por sano un circuito que por dentro no lo está.** Los actores siguen
   lamiendo a la hora aunque el valor esté mal. Por qué les alcanza no se probó.
4. **En la asimétrica importa cuál queda.** Con una sola viva, de la más optimista a la más pesimista: 0,053, 0,799,
   0,860 y 0,756. Con solo la más optimista queda peor que sin ninguna (0,332); peor que con la más pesimista en 19 de
   20. Las cuatro se compensan: el sesgo de una lo corrige la otra. Eso es complementarse, no ser copias, y por eso la
   interacción de orden 4 cambia de signo.

**Con la lectura suma** (exploratorio), la señal por canal tampoco se separa de la igual en D1, D2 y D3 (p 0,50, 0,26 y
0,82).

**Verificación.** `muestra`, `357`, `parciales muestra`, `atenuadas muestra` y `parciales controles` dan lo mismo bit a
bit que con el programa anterior. La señal igual da los mismos números que `corrida_20/` y `corrida_suma/` en las 128
combinaciones, los 2 momentos y los 20 individuos (diferencia 0 a 6 decimales). Sin dopamina, los seis modelos dan la
misma huella. Con las cuatro vivas, las dos lecturas dan la misma huella. El circuito sano gana 0,843 en los tres
modelos. El intérprete y el binario dan las mismas 24 huellas de la muestra (6 modelos, 4 combinaciones), y `probar_circuito.sh`
ahora la incluye. Repetida completa en el
PC del autor el 23-12-2026 (2 min 41 s con 12 trabajadores): la misma huella y el mismo `senales.csv`.

    python3 "$SCAR/cli.py" build circuito.scar -o circuito
    ./circuito senales muestra | cmp - muestra_senales_referencia.txt && echo igual
    mkdir -p corrida_senales && cd corrida_senales && ../circuito senales 20 12 && cd ..
    python3 senales.py


# Parte 15. Revisión en bases bibliográficas

*(Protocolo escrito el 23-12-2026, antes de buscar. Continúa la parte 10, que usó un buscador general.)*

## 1. Bases

- **PubMed**, completa: es la que cubre neurociencia y neurología. Se bajan **todos** los resultados de cada
  ecuación, no los diez primeros.
- **Una segunda base que cubra computación** (OpenAlex; si no se puede consultar desde la nube, se dice), porque
  PubMed no indexa casi nada de aprendizaje automático.
- **Scopus y Web of Science no se consultan:** piden suscripción. Queda escrito como límite.

## 2. Preguntas

Las cinco de la parte 10 (P-A a P-E) y dos que nacieron de las partes 12 y 14:

- **P-F.** ¿Se sabe qué forma tiene la relación entre cuánto de una región está dañado y cuánto se pierde
  (proporcional, umbral, que un poco cueste mucho)?
- **P-G.** ¿Alguien estudió qué pasa al perder una parte de una población de dopamina cuyas neuronas llevan señales
  distintas?

## 3. Ecuaciones (PubMed, título y resumen, sin límite de fecha ni de idioma)

| # | pregunta | ecuación |
|---|---|---|
| E1 | P-A, P-D | ("lesion-symptom mapping" OR "lesion symptom mapping" OR "lesion-behavior mapping" OR "lesion-behaviour mapping" OR "lesion-deficit mapping" OR "lesion inference" OR "lesion mapping" OR "multi-perturbation" OR "perturbation Shapley") AND (simulation OR simulations OR simulated OR synthetic OR "ground truth" OR "partial damage" OR "partial lesion" OR "partial lesions" OR graded) |
| E2 | P-A | ("neural network" OR "neural networks" OR connectionist OR "computational model") AND ("simulated lesion" OR "simulated lesions" OR "simulated damage" OR "lesioning the" OR "lesioned network" OR "lesioned model" OR "damaged network" OR "lesioning a") |
| E3 | P-B | (optogenetic OR inactivation OR silencing OR muscimol OR chemogenetic) AND ("permanent lesion" OR "permanent lesions" OR "chronic lesion" OR "chronic lesions" OR "permanent inactivation" OR "chronic silencing" OR "chronic inactivation") AND (transient OR intermittent OR acute OR reversible OR temporary) AND (behavior OR behaviour OR behavioral OR behavioural OR task OR performance) |
| E4 | P-B | "paradoxical functional facilitation" OR "paradoxical facilitation" OR "paradoxical lesion" OR "paradoxical lesions" OR "Sprague effect" |
| E5 | P-C, P-G | ("temporal difference" OR "reward prediction error" OR "reward prediction errors") AND dopamine AND (lesion OR lesions OR lesioned OR degeneration OR "cell loss" OR "neuron loss" OR "neuronal loss" OR ablation) |
| E6 | P-E | (Shapley OR "Owen value" OR "coalitional game" OR "game theoretical" OR "game-theoretic") AND (lesion OR lesions OR lesioned OR perturbation OR perturbations) AND (brain OR cortex OR cortical OR neural OR stroke) |
| E7 | P-F | ("lesion load" OR "lesion size" OR "lesion volume" OR "proportion of damage" OR "percent damage" OR "percentage of damage") AND (aphasia OR language OR motor OR cognitive) AND (nonlinear OR "non-linear" OR nonlinearity OR threshold OR logarithmic OR "power law" OR "dose-response") |
| E8 | P-G | dopamine AND ("prediction error" OR "prediction errors") AND (heterogeneity OR heterogeneous OR distributional OR "feature-specific" OR diversity) |

**Regla para ajustar una ecuación:** solo por la cantidad de resultados (más de 400), nunca por cuáles son, y
anotando la versión anterior.

## 4. Filtro

Los criterios de la parte 10, en dos pasos: (1) título y resumen de todos los resultados, sin repetidos; (2) lectura
de los que quedan y de los que podrían contradecir algo que el artículo llama nuevo. Se anota cuántos entran y salen
en cada paso y la razón de cada exclusión del paso 2. Lo que solo se leyó como resumen se marca.

**Control de las ecuaciones:** tienen que encontrar los trabajos que ya se conocían y están en PubMed: Fakhar y
Hilgetag (2022), Zavaglia y colegas (2024), Toba y colegas (2025), Otchy y colegas (2015), Kapur (1996), Takahashi y
colegas (2016) y Lee y colegas (2024). Los que no aparezcan muestran cuánto se le escapa a la búsqueda, y se informan.

## 5. Lo que se pone a prueba

Lo que el artículo dice que no encontró (sección 6.2):

- **N1.** Una comparación con verdad de base de dos formas de lesión incompleta dentro de un método de mapeo, en un
  sistema que sigue aprendiendo, que muestre que tuercen el mapa en direcciones opuestas.
- **N2.** El uso de la propiedad conocida de las diferencias temporales para explicar cuándo una región intermitente
  deja peor que muerta.
- **N3.** El valor de Owen en el mapeo por lesiones del cerebro.

Si aparece un trabajo que ya lo hizo, el artículo se corrige.

## 6. Ejecución (23-12-2026)

**Bases consultadas.** PubMed, completa. OpenAlex no respondió desde la nube (pide una clave de cuenta). Se probó Crossref
en su lugar y **no sirve** para esto: su búsqueda por palabras devolvió sobre todo ruido, y cortó por exceso de
consultas; no se usa ningún resultado suyo. La parte de computación queda cubierta solo por seis búsquedas en un
buscador general. **Es el hueco principal de esta revisión.**

**Ajustes a las ecuaciones**, ninguno por ver los resultados:

- E3: el conector acepta 20 operadores como máximo, así que se quitó la última condición (conducta o tarea). La
  ecuación quedó **más amplia**, no más estrecha.
- PubMed no reconoce cuatro frases tal como estaban ("lesioning the", "lesioning a", "proportion of damage",
  "percentage of damage") y las ignoró.

**Conteos:**

| ecuación | resultados |
|---|---|
| E1 | 42 |
| E2 | 26 |
| E3 | 53 |
| E4 | 82 |
| E5 | 19 |
| E6 | 96 |
| E7 | 61 |
| E8 | 57 |
| suma / sin repetidos | 436 / **432** |

**Control de las ecuaciones: 6 de 7.** Aparecieron Zavaglia (2024), Toba (2025), Otchy (2015), Kapur (1996), Takahashi
(2016) y Lee (2024). **No apareció Fakhar y Hilgetag (2022)**: su resumen no usa ninguna de las palabras exigidas.
Además, la búsqueda web trajo un trabajo muy cercano que las ocho ecuaciones no vieron, Bredenberg, Savin y Kiani
(2024). Por esas dos fallas se agregaron dos ecuaciones, **escritas después de ver resultados**:

- E9 (contribución causal, con lesión o silenciamiento, en redes o modelos simulados): 8 resultados.
- E10 (inactivación, lesión o perturbación, en redes recurrentes o modelos de red, con compensación, reaprendizaje o
  adaptación): 40 resultados.

**Filtro:** 480 trabajos distintos en total. 342 se excluyeron por el título (otro tema: radiología, predicción
clínica, bioquímica); de 138 se leyó el resumen o más; quedaron **74**. En E7, de los que hablaban de
otra cosa se leyeron solo las frases sobre umbral o no linealidad. La lista completa, uno por uno, con su decisión:
`revision/cribado_pubmed.csv`. El protocolo decía leer título y resumen de todos: en los 342 bastó el título, y se
anota como desvío. No se guardó la razón de cada exclusión por separado, otro desvío.

**Leídos en texto completo, buscando los pasajes de método y resultado que deciden:** Zavaglia (2024), Moore (2026),
Guest (2020), Quintana (preprint de 2023), Ofir-Geva (2023). Bredenberg (2024) se leyó en la página de la revista por
medio de un resumen automático, no del texto directo. **Los demás, solo el resumen.**

## 7. Respuestas

- **P-A (formas de lesión incompleta en un mapa).** Nadie, en lo encontrado, comparó dos formas de lesión incompleta
  dentro de un método de mapeo. Lo más cercano:
  - **Bredenberg, Savin y Kiani (2024)**: redes recurrentes que integran evidencia, con una parte de las neuronas
    apagada de forma continua o a ratos (la mitad de los ensayos), que **siguen aprendiendo**. La continua se compensa
    en unos cientos de ensayos; la intermitente tarda más que el entrenamiento inicial. No atribuyen función a regiones
    (no hay mapa), aprenden con supervisión y no comparan con quitar la población para siempre. Es el antecedente que
    faltaba citar: **que lo intermitente es más difícil de compensar ya estaba mostrado en una red.**
  - Zavaglia (2024): contribuciones graduadas o binarias, sin aprendizaje. Ofir-Geva (2023): el daño graduado como
    problema del Shapley por perturbaciones, resuelto con un predictor; señalan los juegos con coaliciones difusas
    (Butnariu, 1980) como su forma teórica. Zavaglia y Hilgetag (2016): el método es sensible a cambios de categoría e
    insensible a cambios graduales. Geller (2019): desconexión binaria contra carga graduada en pacientes, sin ganador claro.
- **P-B (lo transitorio peor que lo permanente).** Sí, en animales: Otchy (2015), Quintana (2023) y Wang (2015: apagar
  el hipocampo por un rato empeora el aprendizaje de evitación, y la lesión permanente completa tiende a
  facilitarlo). La explicación que dan es que el resto no alcanzó a compensar.
- **P-C (por qué las diferencias temporales).** Nada que lo aplique a una región que falla a ratos. Lo que hay son
  lesiones completas de las entradas de la dopamina y sus modelos.
- **P-D (validaciones con verdad de base).** Muchas, 25 en la lista, casi todas con conducta simulada a partir de
  cuánto se solapa la lesión con un blanco. La más grande (Moore, 2026, 384.780 análisis) varía muestra,
  correcciones y método, no la forma de la lesión. Ninguna de las leídas en completo tiene un sistema que aprende.
- **P-E (Owen).** Nada. En todo PubMed, "Owen value" da 4 trabajos en título o resumen, y ninguno es de mapeo cerebral.
- **P-F (forma de la relación entre daño y pérdida).** Hay evidencia de **umbral**, contraria a la nuestra: con
  hiperintensidades de sustancia blanca, Sasannia (2026) encuentra casi nada bajo cierto volumen y caída rápida encima;
  Wang (2013) describe un volumen crítico en el fascículo arqueado para el habla. Nuestro resultado (un poco cuesta mucho, exponente
  0,42) es en infartos crónicos por territorio. No son la misma medida ni la misma población, pero hay que decirlo.
- **P-G (perder parte de una dopamina con señales distintas).** Hay modelos de señales distintas (Lee, 2024; Dabney,
  2020; Jiang, 2021; Morita, 2026), y ninguno, por su resumen, simula la pérdida de una parte.

## 8. Lo que cambia

- **N1 se mantiene, más acotado.** Sigue sin aparecer una comparación de dos formas de lesión incompleta **dentro de
  un mapa**. Pero ya no se puede presentar como propio que lo intermitente cuesta más de compensar en una red que
  aprende: es de Bredenberg y colegas. Lo nuestro es qué le hace eso al mapa, y que con diferencias temporales puede
  quedar peor que sin la región.
- **N2 se mantiene.** **N3 se mantiene** en PubMed.
- Artículo corregido: 6.1 (umbrales), 6.2, 6.4 y referencias.

"No lo encontramos" vale para PubMed y seis búsquedas generales, sin un segundo revisor y ecuaciones que dejaron pasar 1
de 7 trabajos conocidos. **Falta** una base que cubra computación (OpenAlex) y, si hay acceso, Scopus o Web of Science.


# Parte 28. ¿Cuándo una parte que falla a ratos es peor que una que falta?

*(24-12-2026. Predicciones escritas antes de correr.)*

**De dónde sale.** El autor pidió otro tema. Se releyeron todas las mediciones de la parte 4 (`corrida_parciales/parciales.csv`), región por región y nivel por nivel, mirando la **ganancia** (la conducta) y no solo la precisión temporal. Aparece algo que el informe daba como "sin efecto", porque pedía 20 de 20 individuos:

| Lesión antes de aprender; ganancia intermitente menos muerta (peor en, de 20) | sana 1/4 del tiempo | 2/4 | 3/4 |
|---|---|---|---|
| `actor_1` | −0,053 (17) | −0,042 (18) | −0,043 (**19**) |
| `actor_2` | −0,047 (15) | −0,024 (18) | −0,066 (16) |

Es **exploratorio**: se encontró buscando entre muchas comparaciones. Las regiones de valor no muestran nada parecido en la ganancia. Y en la precisión temporal, `valor_3` intermitente es *mejor* que muerta: el resultado de la parte 5 vale para una de cuatro regiones, y así hay que decirlo.

**Lo que ya está publicado** (búsqueda del 24-12-2026, incompleta):

- En ratones, apagar la corteza visual en un tercio de los ensayos daña la conducta sin recuperación en seis días; apagarla la sesión entera permite recuperarse, y al volver a lo intermitente el daño vuelve (https://doi.org/10.1101/2023.05.11.540397; preprint, leído con un resumen automático). No trae modelo.
- Una red recurrente a la que se le apagan neuronas en la mitad de los ensayos tarda más en compensar que si se apagan siempre (https://doi.org/10.1523/JNEUROSCI.1635-23.2024; leído en parte). No se vio una teoría de cuándo pasa.
- En clínica, "señal ruidosa" en Parkinson (Brown 2008, https://doi.org/10.1002/mds.21796) y corteza "nociva" en epilepsia: quitar lo que funciona mal puede mejorar.

**Prueba: individuos nuevos** (semillas 100 a 199; la exploración usó 0 a 19). Cada actor, muerto y sano 1/4, 2/4 y 3/4 del tiempo, lesión antes de aprender. `circuito actores 100 200`.

- **N1.** En los 6 casos, la ganancia intermitente es menor que la del actor muerto: media negativa y prueba del signo con Holm, p < 0,05.
- **N2.** El tamaño medio en cada caso queda entre −0,02 y −0,08.
- **N3. ¿Pasajero o permanente?** Con 800 ensayos de aprendizaje en vez de 200, la diferencia media de los 6 casos baja a menos de la mitad. Si se cumple, el que falla *retrasa* al que compensa; si no, lo impide.

Si N1 falla en 4 casos o más, se abandona esta pista.

## Resultados

*(24-12-2026, en la nube. `corrida_actores/`. SCAR 0.6.0. Las huellas de los individuos ya corridos y `circuito muestra` no cambian. La corrida de 800 usa el mismo programa con `ensayos_aprender` en 800.)*

Ganancia del que falla a ratos menos la del muerto, 100 individuos nuevos:

| Sano el... | `actor_1`, 200 ensayos (peor en) | `actor_2`, 200 | `actor_1`, 800 ensayos | `actor_2`, 800 |
|---|---|---|---|---|
| 1/4 del tiempo | −0,051 (92) | −0,053 (91) | −0,009 (72) | −0,005 (73) |
| 2/4 | −0,072 (93) | −0,076 (91) | −0,024 (78) | −0,030 (76) |
| 3/4 | −0,068 (87) | −0,063 (94) | **−0,056** (84) | **−0,050** (81) |

- **N1 se cumple: 6 de 6** (Holm, p entre 1e-21 y 1e-15). **N2: 6 de 6. N3 se cumple:** −0,064 con 200 ensayos y −0,029 con 800.
- **Lo inesperado (visto después):** con más aprendizaje, el daño casi desaparece si la región falla casi siempre, y casi no baja si falla **poco**. A la larga, el peor compañero es el que funciona 3 de cada 4 veces.
- **El daño no es parejo:** la mediana es chica (de −0,02 a −0,05 con 200; de −0,002 a −0,005 con 800). El promedio lo hacen unos pocos individuos que se hunden (pierden más de 0,3): de 2 a 11 de 100 según el caso.

**Límites**

- El circuito con un actor muerto gana lo mismo que el sano (0,84 a 0,85 contra 0,84): los dos actores hacen lo mismo y uno basta. El resultado es sobre partes **redundantes**.
- Un solo circuito y una sola tarea. No se sabe aún por qué pasa.
- La búsqueda de antecedentes está incompleta.

**Idea para explicarlo, sin comprobar:** el sano se apoya en el que falla. Si el otro falta siempre, aprende a hacer todo; si casi siempre está, el trabajo sale y nada lo empuja a aprender. **Prueba que la puede tumbar:** entrenar juntos, quitar al que falla y medir al otro solo. Tendría que ser peor que el que se crió solo, y más cuanto **menos** fallaba el compañero.


## Parte 28 B. ¿Por qué? Una regla sin números que ajustar

*(Escrito el 24-12-2026, antes de programar.)*

**La idea.** En partes redundantes (basta con que una actúe), la que está sana casi no recibe lección cuando la otra ya resolvió. Aprende, sobre todo, en los ratos en que la otra falta. Si la otra funciona una fracción q del tiempo, en T ensayos la sana tiene solo T(1 − q) lecciones útiles. Sea g(T) lo que gana una parte que se crió sola T ensayos. Entonces:

- **La regla:** lo que sabe hacer sola la que se crió con una compañera que funciona q del tiempo es g(T(1 − q)).
- **El daño** de la compañera, comparada con una que falta, es (1 − q)·[g(T) − g(T(1 − q))]: cero si falta siempre, cero si no falla nunca, y máximo en el medio.
- **El máximo se corre hacia la que falla poco cuando T crece,** porque g se aplana: solo quedan atrás las que tuvieron muy pocas lecciones. Eso explicaría lo inesperado de la parte 28.

g se mide aparte (criando sola a la parte), así que no hay nada que ajustar.

**Prueba 1, en el circuito** (individuos nuevos, semillas 200 a 299). Se entrenan juntos con un actor sano q = 0, 1/4, 2/4, 3/4 o 4/4 del tiempo, T = 200 y 800. Después se quita ese actor, se congela el aprendizaje y se mide al otro solo. g sale de q = 0 con T = 50, 100, 150, 200, 400, 600 y 800. (Aquí la falla es por paso y no por ensayo, así que T(1 − q) es una aproximación.)

- **O1.** Solo, el que se crió con compañero intermitente gana menos que el que se crió solo: en los 6 casos (2 actores, 3 niveles) y los dos T, prueba del signo con Holm, p < 0,05.
- **O2.** Cuanto menos fallaba el compañero, peor: la media baja en cada paso de q = 0 a 4/4, en los dos actores, con T = 800. **Si O2 falla, la explicación cae.**
- **O3.** La regla: error cuadrático medio entre lo medido y g(T(1 − q)) de 0,10 o menos, en los 12 casos con q de 1/4 a 3/4.

**Prueba 2, en otro sistema, mínimo y sin nada del circuito.** Cinco señales, cuatro acciones posibles y una correcta por señal. Dos agentes redundantes eligen al azar según sus preferencias; hay premio si **alguno** acierta. Cada uno aprende con la sorpresa común (premio menos lo esperado) aplicada a **su propia** acción. Uno falla en una fracción 1 − q de los ensayos (enteros). q = 0, 0,1, ... 0,9, 0,95, 1; T de 50 a 12.800, duplicando; 2.000 individuos.

- **R1.** En todos los T hay algún q en que fallar a ratos rinde peor que faltar (media menos 3 errores estándar bajo cero).
- **R2.** El q más dañino nunca baja al crecer T, y con el T mayor es 0,9 o más.
- **R3.** La regla, con error cuadrático medio de 0,10 o menos en toda la grilla.
- **R4 (control).** Si los dos agentes comparten el crédito de la acción correcta (cada uno aprende como si hubiera hecho la acción que ganó), el daño máximo baja a menos de la cuarta parte.

### Resultados de la 28 B

*(24-12-2026, en la nube. `corrida_actores/informe_solos.txt` y `corrida_redundantes/informe_regla.txt`.)*

**Prueba 1, el circuito.** Ganancia del actor sano, a solas, según cuánto funcionaba el compañero con el que se crió (100 individuos nuevos):

| Compañero sano el... | T = 200: medido / regla (sin el actor 1) | (sin el actor 2) | T = 800 (sin el actor 1) | (sin el actor 2) |
|---|---|---|---|---|
| nunca (criado solo) | 0,820 | 0,866 | 0,925 | 0,928 |
| 1/4 | 0,734 / 0,770 | 0,821 / 0,825 | 0,924 / 0,921 | 0,925 / 0,923 |
| 2/4 | 0,702 / 0,693 | 0,763 / 0,750 | 0,904 / 0,907 | 0,902 / 0,913 |
| 3/4 | 0,610 / 0,491 | 0,681 / 0,575 | 0,736 / 0,820 | 0,780 / 0,866 |
| siempre | 0,382 | 0,580 | 0,401 | 0,607 |

- **O2 se cumple** (era la que podía tumbar la idea): cuanto menos fallaba el compañero, peor queda el otro solo, en los dos actores y sin excepción.
- **O3 se cumple:** la regla, sin ningún número ajustado, acierta con un error cuadrático medio de 0,059 y una media de +0,002. Falla más con 3/4: se queda corta con T = 200 y larga con T = 800.
- **O1 no se cumple entera:** 11 de 12 (con T = 800, `actor_2` a 1/4, p = 0,1).
- Otra vez el promedio lo hacen los que se hunden: con T = 800, la mediana de la diferencia es 0,000 en los casos intermitentes, y de 0 a 20 de 100 individuos pierden más de 0,3.

**Prueba 2, el sistema mínimo.** El compañero más dañino, según cuánto se ha aprendido:

| Ensayos | 50 | 100 | 200 | 400 | 800 | 1.600 | 3.200 | 6.400 y más |
|---|---|---|---|---|---|---|---|---|
| Funciona el... | ninguno daña | 50 % | 70 % | 80 % | 90 % | 95 % | 95 % | daño ya nulo |

- **El corrimiento se ve** entre 100 y 3.200 ensayos, pero **R1 y R2 no se cumplen** tal como se escribieron: con 50 ensayos la compañía ayuda siempre (los dos saben poco y cualquiera suma), y con 6.400 o más ya no hay daño que medir.
- **El daño es chico:** a lo más −0,015 de premio. Lo grande es lo que el sano no sabe hacer solo (0,85 contra 0,97 con 400 ensayos y un compañero al 90 %).
- **R3 se cumple** (0,063 en 69 casos), pero la regla se equivoca siempre para el mismo lado (+0,034 en promedio; el mayor, 0,206): algo se aprende también cuando el compañero está. Es un piso, no una igualdad.
- **R4 se cumple:** si los dos comparten el crédito, el daño desaparece. **La causa es cómo se reparte el crédito.**
- Repetido con otro programa y otro azar (3.000 individuos, 12 casos): diferencia máxima de 0,0004 en el premio juntos y 0,004 a solas.

**Contra los ratones: la regla no alcanza.** En el experimento publicado, seis días con la corteza apagada en un tercio de los ensayos equivalen, según la regla, a dos días de apagado continuo, que es lo que esos ratones tardaron en recuperarse. Pero no se recuperaron, y además perdieron lo recuperado al volver a lo intermitente. La regla no predice ninguna de las dos cosas. **No explica ese caso** y no hay que presentarla como si lo hiciera.

### ¿Es nuevo? (segunda búsqueda, 24-12-2026)

Seis búsquedas en inteligencia artificial, automatización, ingeniería, condicionamiento y aprendizaje con varias fuentes, y una en PubMed (sin resultados).

- **La causa ya se conoce, con otros nombres.** "Agente perezoso": un agente deja de aprender porque el otro ya resuelve (https://arxiv.org/abs/1706.05296). Competencia entre modalidades: la fuente fuerte frena a la débil (https://proceedings.mlr.press/v162/huang22e.html). Bloqueo de Kamin, en condicionamiento.
- **La idea general también, en personas:** con la automatización, "mientras más alto el árbol, más fuerte cae": mientras más ayuda, peor se responde cuando falla (Onnasch y colegas, 2014, https://doi.org/10.1177/0018720813501549).
- **No encontrado:** la regla g(T(1 − q)); que el compañero más dañino se corra hacia el que casi no falla a medida que se aprende; ni la comparación, nivel por nivel, entre una parte redundante que falla a ratos y una que falta.
- Leídos por resúmenes y fragmentos. No se usó Embase, Web of Science ni Google Scholar.

**Balance.** Lo propio es más chico que "un descubrimiento", y más firme que lo anterior: una regla simple, sin ajustes, puesta a prueba en dos sistemas con las predicciones escritas antes. Le falta lo principal: un caso real donde se cumpla (se buscó en la 28 C, y los más parecidos salen al revés).

## Parte 28 C. Buscar un caso real

*(24-12-2026. Nueve búsquedas en la web y dos en PubMed; todo leído por resúmenes o lecturas automáticas, salvo el diccionario de datos del último.)*

La regla predice que una persona aprende menos cuanto más a menudo practica con ayuda: lo mejor sería 0 % y lo peor 100 %.

| Estudio | Ayuda | Resultado al quitarla | ¿Con la regla? |
|---|---|---|---|
| **Niños con parálisis cerebral, 2021** (25 niños, 5 grupos; https://doi.org/10.3390/ijerph18137136) | una mano que guía, en 0, 25, 50, 75 o 100 % de los intentos | **el mejor fue el de 75 %** | **no** |
| **Golf con brazo robótico, 2019** (https://doi.org/10.1016/j.humov.2019.03.009) | 0 o 50 % de los golpes | solo mejoró el de 50 % | **no** |
| Ritmo con guía robótica, 2023 (https://doi.org/10.3233/NRE-220286) | 0 o 50 % | mejoraron los dos | no la apoya |
| Diagnóstico de cáncer con inteligencia artificial (https://arxiv.org/abs/2502.16411) | siempre o nunca | mejor los que tuvieron ayuda | **no** |
| Fracciones con inteligencia artificial, 2026 (https://arxiv.org/abs/2604.04721) | disponible o no | peor los que la tuvieron | sí, en la dirección |
| Matemáticas en un colegio, 2025 (https://doi.org/10.1073/pnas.2422633122) | dos tipos, o nada | peor con la que da respuestas | sí, en la dirección |
| Acertijos, 2026 (https://arxiv.org/abs/2608.23543) | a pedido | algo peor los que pidieron | débil; no fue al azar |

El primero es el diseño exacto que hacía falta, con las cinco dosis, y sale al revés. Es chico (cinco niños por grupo), pero el de golf va en la misma dirección.

**Conclusión: la regla no vale para personas que aprenden con ayuda en general.** Lo que supone es que mientras el otro resuelve no se aprende nada. En las personas, la ayuda muchas veces **enseña**. Los casos en que daña son aquellos en que entrega la respuesta.

**Un detalle visto después, sin valor de prueba:** en el control de la 28 B, donde el que mira también aprende de lo que hizo el otro, con 100 ensayos el sano queda mejor solo si el compañero estuvo cerca del 60 % del tiempo (0,831) que nunca (0,809) o siempre (0,817). Es la misma forma que la de los niños. Que haya un punto medio óptimo ya se propone en aprendizaje motor (*challenge point*).

**Datos públicos no usados:** los del colegio (https://github.com/obastani/GenAICanHarmLearning, commit `2f63dae`) no traen dosis asignadas, así que no prueban la regla. Se leyó solo el diccionario de columnas.

**Decisión.** La regla queda como resultado de simulación, para partes redundantes que aprenden solo de lo que hacen ellas mismas, y no se presenta como una ley de las personas ni del cerebro.

### El estudio de los niños, leído completo

*(24-12-2026, PDF aportado por el autor.)* Prueba de retención a los cuatro días y sin ayuda; errores, menos es mejor:

| ayuda | 0 % | 25 % | 50 % | 75 % | 100 % |
|---|---|---|---|---|---|
| errores (desviación) | 11,11 (1,38) | 11,71 (1,79) | 9,71 (1,16) | **8,45** (1,12) | 11,93 (1,05) |

- 75 % es mejor que 0, 25 y 100 %, **pero no que 50 %** (p 0,57), aunque el resumen del estudio dice "que los otros grupos". Los demás no se distinguen entre sí. Recalculado desde la tabla: F = 6,15 y las mismas diferencias.
- La regla falla en lo principal (0 % no es lo mejor) y no choca con un extremo: con ayuda siempre se aprende igual o peor que sin ayuda.
- Cinco niños por grupo y potencia del 62 %. En la prueba hecha apenas terminó la práctica ganaban 75 y 100 %, que ya no se distinguían entre sí.
- La tabla 3 imprime p "< 0,999" para 50 contra 100 %; recalculado da 0,10. No cambia nada de lo que usamos.
- **Antecedente que faltaba:** la *hipótesis de la guía* (Winstein y colegas, 1994): demasiada ayuda física perjudica la retención. Es otra versión ya conocida de la causa. Agregada en 6.2.

### Pasada al artículo

*(24-12-2026.)* Las partes 28, 28 B y 28 C están en `ARTICULO.md` y `ARTICLE.md`: métodos en 2.8, resultados en 5.6 y 5.7, figura 12. Al integrarlas también se aclaró en 4.1 que "peor que muerta", en la precisión temporal, es firme solo en `valor_4` (`valor_1` 17 de 20, `valor_2` 15 de 20, `valor_3` al revés en los 20), y se agregó en 5.1 un cuarto supuesto, que haya alcanzado el tiempo para aprender, dicho como agregado después. Las cifras se recalcularon desde los CSV con un cálculo aparte, y `repetir_actores.py` repitió 5 individuos de cada corrida: 190 de 190 líneas idénticas.

# Parte 29. Antecedentes en computación

*(24-12-2026. Ocho búsquedas en Lacuna, índice de unos 2,3 millones de trabajos de inteligencia artificial, y ocho en la web general, más las fichas de PubMed, Crossref y arXiv. El objetivo era tumbar lo que el artículo llama nuevo. Leído por resúmenes o lecturas automáticas; las búsquedas largas en Lacuna dieron mucho ruido.)*

| Lo que decíamos no haber encontrado | Lo que apareció | Cómo queda |
|---|---|---|
| Dos formas de lesión incompleta tuercen el mapa en direcciones opuestas | **Keinan, Meilijson y Ruppin 2003** (https://doi.org/10.1098/rsta.2003.1253), del grupo que creó el método: las contribuciones dependen mucho del tipo de lesión y de su magnitud; al bajarla, una neurona sube y otra baja. Sin aprendizaje después de la lesión | sigue, más acotado: a igual magnitud, con el resto aprendiendo, la dirección depende de la forma |
| La atenuada esconde a quien compensa | "autorreparación" en redes: una ablación puede subestimar a un componente (Ahmad 2026, https://arxiv.org/abs/2610.02173, con dosis intermedias). Ajuste inmediato, no aprendido | la idea general se conoce; las condiciones son nuestras |
| Las diferencias temporales explican "peor que muerta" | un paso es más frágil que varios con observación parcial (Meng 2022, https://arxiv.org/abs/2209.04999, con apoyo parcial según sus autores) | sigue la prueba de intermitente contra muerta, cambiando una sola cosa |
| Comparar, nivel por nivel, fallar a ratos con faltar | **ya se hace con personas y automatización**: bajo un 70 % de confiabilidad, la ayuda es peor que nada (Wickens y Dixon 2007, https://doi.org/10.1080/14639220500370105); otra causa, y el peor es el poco confiable | solo entre partes redundantes que aprenden juntas |
| La regla g(T(1 − q)) | **la idea ya está en modelos** de personas con inteligencia artificial (Singh 2026, https://arxiv.org/abs/2606.29111; Caosun y Aral 2026, https://arxiv.org/abs/2604.03501; y https://arxiv.org/abs/2603.24391, donde la capacidad sube con la frecuencia de las fallas) | queda la forma simple, sin ajustes, y su prueba |
| El peor compañero se corre hacia el que casi no falla | no se encontró dicho así; es cercano a la "ironía de la automatización" | sigue, con cuidado |
| (otro antecedente) | un compañero puede ser el mejor para el equipo y el peor para lo que aprende el otro (Bhati 2023, https://arxiv.org/abs/2312.11768) | citado |

**Balance.** Nada de lo encontrado hace el mismo experimento, pero lo nuevo es más chico que antes. Lo más firme es lo de los mapas (secciones 4 y 5.1 a 5.5); la regla es una versión comprobable de una idea conocida. **Falta** Scopus o Web of Science.

### Keinan, Meilijson y Ruppin (2003), leído completo

*(24-12-2026, PDF aportado por el autor.)*

- **Precisión:** no usan Shapley, sino el *análisis de contribución funcional*, un método anterior del mismo grupo. La comparación entre callar una neurona y hacerla disparar al azar es de Aharonov y colegas (2003, https://doi.org/10.1162/08997660360581949); aquí se cita.
- **Su lesión se parece a nuestra intermitente:** la neurona acierta casi siempre y se equivoca a ratos, con una frecuencia graduable. La diferencia es que transmite lo contrario, no nada.
- **Unas contribuciones suben y otras bajan** al bajar la frecuencia (las neuronas 5, y 1 y 10). Son relativas: siempre suman 1. La razón es la memoria: un error raro en la neurona 5 cambia la conducta por mucho rato, y los frecuentes se tapan entre sí.
- **No hay aprendizaje** después de la lesión, y no comparan dos formas de daño parcial. Los límites a los que "tienden" las contribuciones no los verificaron, por costo de cálculo; lo dicen ellos.
- **Dónde nos separamos:** proponen lesiones muy pequeñas para ver la red intacta. Con aprendizaje después de la lesión y daño atenuado, nuestros datos dicen que eso escondería a una pieza imprescindible (parte 13: `fuerte` hace todo su trabajo con un octavo de salud). Se probó con su método en la parte 30.
- Lo que el artículo llama nuevo se mantiene, sin "que una falla a ratos mueva el mapa", que ya se sabía.

# Parte 30. ¿Sirven las lesiones muy pequeñas si la red sigue aprendiendo?

*(Diseño y predicciones escritos el 24-12-2026, antes de programar y de calcular.)*

**La pregunta.** Keinan, Meilijson y Ruppin (2003) proponen lesionar muy poco para ver qué hace cada parte en la red intacta: su método predice mejor y sus contribuciones se acercan a un límite. Su red no aprende después de la lesión. ¿Qué pasa si aprende, y si el daño es otro?

**El sistema.** La red de módulos de la parte 6, sin normalización, donde se sabe la verdad: `fuerte` es el único que ve c y nadie lo puede reemplazar; `ruido` no aporta nada. Individuos nuevos: semillas 100 a 199. Se entrena sana (20.000 pasos), se lesiona, y hay dos casos: **ya no aprende**, o **sigue aprendiendo** otros 20.000 pasos con la lesión puesta y la misma tasa. (En las partes anteriores la red aprendía desde cero con la lesión; aquí se daña una red ya formada, que es lo que hacen ellos.)

**Tres formas de daño**, con el mismo nivel λ (lo que se pierde: 1, 1/2, 1/4, 1/8) para todos los módulos lesionados:

- **Se equivoca a ratos** (la de ellos, llevada a módulos): con probabilidad λ, el módulo entrega lo que habría dicho para otro ejemplo al azar. Conserva su actividad media, y λ = 1 es su lesión al azar completa. Ellos miden λ como información perdida; aquí es la frecuencia del error.
- **Se calla a ratos:** con probabilidad λ no entrega nada (nuestra intermitente).
- **Queda debilitada:** le queda 1 − λ de sus unidades (nuestra atenuada).

**Medida.** Precisión total con 20.000 ejemplos de prueba, los mismos para las 64 combinaciones.

**Dos métodos.** El de ellos, el análisis de contribución funcional (contribuciones que suman 1 en valor absoluto y una función creciente, ajustadas para predecir las 64 combinaciones, 10 comienzos al azar), que es el principal; y Shapley exacto, dividido por la suma de sus valores absolutos.

**Referencia.** La parte de `fuerte` en la red ya entrenada con lesiones de todo o nada (muerto) y sin aprender después, con el mismo método.

**Criterio, igual para todo.** Un mapa **delata** a `fuerte` si le da al menos la mitad de su parte de referencia **y** la precisión varía al menos 0,005 entre las 64 combinaciones. Con menos variación no hay nada que repartir: las contribuciones suman 1 aunque todo sea ruido.

**Predicciones** (100 individuos, prueba del signo, Holm sobre las 5, p < 0,05), todas con λ = 1/8 salvo K1:

- **K1 (repetir lo de ellos).** Se equivoca a ratos, sin aprender: el error de predicción normalizado del método es menor con λ = 1/8 que con λ = 1.
- **K2 (lo de ellos vale).** Se equivoca a ratos, sin aprender: el mapa delata a `fuerte` en la mayoría.
- **K3 (la principal).** Queda debilitada y sigue aprendiendo: el mapa **no** delata a `fuerte` en la mayoría.
- **K4 (a favor de ellos).** Se equivoca a ratos y sigue aprendiendo: el mapa **sí** lo delata en la mayoría. La cuenta: contra errores al azar lo más que se puede hacer es achicar el peso, y el error que queda es casi el mismo, 1 − (1 − λ)² en vez de 2λ de la varianza del módulo.
- **K5 (es el aprendizaje).** Queda debilitada: el mapa delata a `fuerte` en más individuos cuando ya no se aprende que cuando se sigue aprendiendo.

**Si K3 falla,** la frase del artículo sobre las lesiones pequeñas se borra. **Si K4 falla,** el problema es el aprendizaje y no la forma del daño, y hay que reescribirla.

Lo de "se calla a ratos" y los demás niveles se informan sin predicción.

**Controles.** (1) El programa nuevo, en C, tiene que repetir medidas guardadas de la parte 13 (red sana y debilitada desde cero). (2) El método de ellos, reescrito, tiene que recuperar contribuciones conocidas en datos inventados. (3) Una muestra de casos, rehecha en Python aparte.

## Resultados de la parte 30

*(24-12-2026, en la nube. `corrida_minusculas/`: `informe.txt`, `informe_despues.txt`, `cotejo.txt`. 153.600 mediciones y 51.200 de lo posterior.)*

Individuos, de 100, en que el mapa delata a `fuerte` (contribución funcional / Shapley):

| daño | ya no aprende: 1/8 | 1/2 | sigue aprendiendo: 1/8 | 1/2 |
|---|---|---|---|---|
| se equivoca a ratos | 60 / 26 | 71 / 34 | 100 / 100 | 100 / 100 |
| se calla a ratos | 53 / 13 | 79 / 24 | 100 / 100 | 100 / 100 |
| debilitada, pierde unidades | 21 / 8 | 39 / 22 | **0 / 0** | **0 / 0** |
| debilitada pareja (posterior) | 90 / 100 | 86 / 100 | **0 / 0** | **0 / 0** |

- **K1 se cumple** (100 de 100): se repite que las lesiones pequeñas predicen mejor.
- **K2 NO se cumple** (60 contra 40, p con Holm 0,057; con Shapley sale al revés, 26 contra 74). Sin aprendizaje, su lesión le da de más a la pareja redundante: 0,28 y 0,28 contra 0,14 y 0,12 con todo o nada (medianas de Shapley).
- **K3 se cumple** (100 de 100): debilitada y con aprendizaje, el mapa no lo delata nunca. No es que reparta mal: no queda nada que repartir (la precisión varía 0,0003).
- **K4 se cumple** (100 de 100): con su forma de daño, el aprendizaje no estorba, ayuda.
- **K5 se cumple** (21 contra 0, p 2e-06), **pero explicaba poco**: sin aprendizaje, la debilitada tampoco lo delata en 79. La causa es cómo está hecha: quita unidades en orden, y 1/8 toca solo media unidad, la última. Con todas las unidades rindiendo menos (forma 3, agregada **después** de ver el resultado), 90 contra 0.

**Qué queda.** La recomendación de lesionar poco vale según la forma del daño cuando el sistema sigue aprendiendo. Es la misma pareja de direcciones de la parte 4, ahora con el método de ellos y con el daño puesto sobre una red ya formada. Para la debilitada el resultado no sorprende una vez dicho: basta subir los pesos para borrar un daño que solo baja la salida.

**Controles.** (1) 40 de 40 medidas de la parte 13 repetidas con diferencia 0. (2) En 12 juegos de datos inventados el método reescrito ajusta sin error y ordena bien; una contribución se aparta hasta 0,23, porque con un ajuste perfecto más de un reparto explica los mismos datos. Por eso el criterio pide solo la mitad de la parte de referencia. (3) 8 de 8 casos rehechos con la red de `modulos.py`: diferencia máxima 3e-10. El ajuste se mejoró y se aceleró antes de mirar ningún resultado real.

*(24-12-2026.)* El artículo se acortó y se ordenó. Las secciones que este documento cita del artículo largo tienen el mismo número en `ANEXO.md`, con una A delante (la 5.6 es la A5.6).

### Revisión del artículo corto (24-12-2026)

Las cifras del artículo se recalcularon desde los CSV y los informes originales, y coinciden. La revisión encontró un problema de fondo: se decía que las dos formas de daño tuercen el mapa "en direcciones opuestas" sin más. Región por región (precisión temporal, antes de aprender, 2/4 contra todo o nada): `valor_1` y `valor_2`, opuestas (suben en 20 y 18 con la intermitente, bajan en 20 con la atenuada); la suma de las cuatro, opuesta (+0,074 en 20 de 20; −0,180 en 20 de 20); `valor_3` baja con las dos (17 y 20 de 20) y `valor_4` sube con las dos (20 y 20). En la red de módulos y en la entrenada no se vio la inflación, así que tampoco la oposición. El artículo ahora lo dice, con la tabla.

# Parte 31. Revisión de cifras y texto, con programas aparte

*(24-12-2026. Escrito antes de recalcular. No es un experimento nuevo: es el pendiente de `PUBLICAR.md`, sección 3.)*

**Qué se revisa.** Cada cifra propia de `ARTICULO.md` (resumen, secciones 2 y 3, y las que repite la 4), y si cada frase dice lo que dice su cifra.

**Contra qué.** Contra los archivos crudos de las corridas (una fila por experimento), no contra el anexo ni contra los informes. Los
Shapley, las medias, los conteos de individuos y las pruebas se calculan otra vez con un programa nuevo, `cotejo_articulo.py`, que no usa
código de los otros programas. Si algo no se puede rehacer desde datos guardados, se compara con el informe y se anota así.

**Qué cuenta como igual.** Que lo recalculado, redondeado a los decimales que da el artículo, sea la misma cifra. Los conteos tienen que ser exactos.

**Qué cuenta como problema.** (1) una cifra distinta; (2) una frase más fuerte que su cifra, o que calla una excepción que está en los datos;
(3) una cifra distinta entre español e inglés; (4) una cifra sin archivo que la respalde.

**Predicciones.** C1: todas las cifras recalculables coinciden. C2: español e inglés tienen los mismos números. C3: alguna frase habrá que
matizar, porque la revisión anterior ya encontró una. Lo que falle se escribe igual.

**Lo que ya se había visto al escribir esto:** el artículo, parte del anexo, varios informes y que los números de los dos idiomas son los mismos (C2 no es
entonces una predicción a ciegas). No se había recalculado nada.

## Resultados de la parte 31

*(24-12-2026, en la nube. Programas: `cotejo_articulo.py`, `cotejo_contribucion.py`, `cotejo_pacientes.py`; salidas en `corrida_revision/`. Los cambios al artículo, al final.)*

- **C1 se cumple en lo recalculado desde los datos crudos:** 67 de 67 cifras iguales. Aparte, la prueba del peso fijo (3.5) se corrió otra vez con `modulos.py`: 40 de 40 huellas iguales,
  peor en 19 de 20 (el que falta da +0,000006).
- **C2 se cumple:** los mismos números en español y en inglés, y las secciones 3.2 a 3.8 dicen lo mismo.
- **C3 se cumple:** hay cuatro frases que corregir.

### 1. La de fondo: cuando ya no se aprende, la debilitada se sigue escondiendo

El resumen dice que esconder a quien queda debilitado "casi desaparece si la lesión llega cuando ya no se aprende", y la 3.2, que "el efecto desaparece". Lo que desaparece es la **diferencia**
entre la debilitada y la que falla a ratos. El error sigue. Qué parte de su Shapley de todo o nada conserva quien hace falta, a 2/4 (media de 20):

| | falla a ratos, aprende | debilitada, aprende | falla a ratos, ya no aprende | debilitada, ya no aprende |
|---|---|---|---|---|
| red de módulos, `fuerte` | 0,50 | 0,00 | 0,49 | **0,45** |
| red entrenada a medias, TD | 1,01 | 0,47 | 0,28 | **0,29** |
| red entrenada a medias, MC | 0,04 | −0,07 | 0,30 | **0,33** |
| red bien entrenada, MC | 0,02 | 0,00 | 0,23 | **0,21** |

- En la red de módulos el 0,45 es un promedio engañoso: `fuerte` queda **borrado del todo en 11 de 20**, casi entero en 6 y por encima de su valor en 3 (1,02, 1,21 y 1,41).
- En la red entrenada, sin aprendizaje, la debilitada queda por debajo de su valor en los 20 individuos con las dos reglas. Con TD queda incluso **más** escondida que con aprendizaje (0,29 contra 0,47).
- Entonces el título "Lo que esconde es que el resto aprenda" es demasiado fuerte. El aprendizaje explica por qué las dos formas de daño dan mapas distintos, y en la red de módulos vuelve total y segura
  la desaparición de `fuerte`. No es la única causa: también esconden las unidades de sobra dentro de la región.
- Las cifras del artículo son correctas, y la 3.2 ya dice que sin aprendizaje `fuerte` se esconde "en unos individuos". Lo que falla es el resumen, el título y "el efecto desaparece". La parte 30 ya daba una pista: sin aprendizaje, perder unidades esconde a `fuerte` en 79 de 100.

### 2. Los 60 y 53 de la 3.3 dependen de cómo se ajusta el método

El análisis de contribución funcional, escrito otra vez con otra curva y otro modo de buscar, da: se equivoca a ratos, 77 (el artículo, 60); se calla a ratos, 68 (53); pierde unidades, 19 (21); todas rinden menos, 92 (90).
Con aprendizaje da lo mismo exacto: 100, 100, 0 y 0. La conclusión principal no depende del ajuste. Sí depende que K2 falle: con 77 de 100 se habría cumplido. El artículo no debería apoyarse en "en solo 60".

### 3. El intervalo de los pacientes toca el borde de la rejilla

El 0,25 de "IC 95 % 0,25 a 0,59" es el menor exponente que `datos_reales.py` prueba. Con una rejilla desde 0,05 sale 0,45, con IC 95 % de 0,15 a 0,60 (400 remuestreos), y menos que proporcional en todos los remuestreos.
La conclusión no cambia; el límite de abajo no es fiable y hay que decirlo.

### 4. El "94 a 107 %" de la 3.8 no dice de qué es el rango

Es el promedio de las cuatro dopamina, por individuo (94,2 a 106,9; con la suma, 40,8 a 72,0). Mirando cada dopamina en cada individuo, el rango es de 93 a 117 y de 32 a 76. Falta decirlo.

### Cambios propuestos

1. **Resumen:** cambiar "y casi desaparece si la lesión llega cuando ya no se aprende" por "mientras el sistema sigue aprendiendo. Si ya no aprende, las dos formas de daño dan mapas parecidos, pero la región debilitada sigue pareciendo menos importante de lo que es".
   **Título de la 3.2:** "Que el resto aprenda es lo que separa las dos formas de daño". **En la 3.2:** "la diferencia desaparece" en vez de "el efecto desaparece", con los datos de la tabla. **En la 4.1:** el primer punto vale también sin aprendizaje. Igual en `README.md` y donde corresponda del anexo.
2. **3.3:** decir que las cuentas sin aprendizaje cambian con el modo de ajustar (de 60 a 77) y que las de con aprendizaje no.
3. **3.7:** decir que 0,25 es el borde de la rejilla, y dar el intervalo con la rejilla más ancha.
4. **3.8:** agregar "según el individuo, en promedio de las cuatro".

**Aplicados el 24-12-2026**, con el visto bueno del autor, en `ARTICULO.md`, `ARTICLE.md`, `ANEXO.md`, `SUPPLEMENT.md` y `README.md`. La misma frase estaba repetida en el anexo (A0, A4.4, A4.5 y A6.1) y se corrigió ahí
también. Las cifras nuevas de la 3.2 están en `cotejo_articulo.py`. Lo que conserva cada lesión sin aprendizaje es un análisis **posterior**, y el artículo lo dice.

### Lo que esta revisión no pudo comprobar desde datos crudos

Solo contra el informe guardado, porque no hay un archivo por individuo: Monte Carlo en el circuito (mejor en 19 de 20), la misma tasa de aprendizaje (20 de 20) y el sistema mínimo de dos agentes (error 0,063). No se revisaron las cifras de otros
trabajos, como los 25 niños, ni las referencias; tampoco el anexo cifra por cifra. No la hizo un experto externo.

### Repetido en el PC del autor (24-12-2026)

`python3 cotejo_articulo.py`: 79 de 79 cifras iguales, y las 141 líneas de la salida idénticas a las de la nube.

### Onnasch y colegas (2014), sobre el texto completo

Texto completo en https://core.ac.uk/download/187203188.pdf. Se consultó con una herramienta que extrae el texto y responde preguntas, no leyendo página por página; la tabla 1 sale desordenada. Es un metaanálisis de 18 experimentos.

- **Respalda la frase del anexo:** a más automatización, peor desempeño cuando falla y hay que volver a lo manual (9 estudios, τ = −0,34, p 0,03; cinco negativos, tres sin efecto).
- **Límites que faltaba decir:** no midieron directamente la pérdida de habilidad ni el aprendizaje, y no comparan una automatización que falla con no tener ninguna. Es un antecedente de la idea general, no de la regla ni de "peor que muerta".
- El salto grande al pasar de informar a decidir (τ = −0,90) lo encontraron después de ver los datos, según ellos mismos.

Cambio: esa aclaración, en A6.2 y A6.3 del anexo, en los dos idiomas.

### Onnasch y Bastani, leídos completos

*(24-12-2026, PDF aportados por el autor; no se copian aquí.)*

**Onnasch y colegas (2014), 13 páginas.** Confirma lo anotado arriba, con dos precisiones que salen de su tabla 1:

- La p de 0,03 es de una prueba a una cola. A dos colas, con el mismo t (−2,18, 8 grados de libertad), da 0,061 (cálculo nuestro). El anexo ahora dice "a una cola".
- El τ de −0,90 se presenta como de seis estudios, pero de esos seis solo dos tienen dato de vuelta a lo manual (−0,816 y −1; media −0,908). Antes lo anoté aquí como de seis: corregido. No se usa en el artículo ni en el anexo.

**Bastani y colegas (2025), PNAS, 8 páginas, y la versión de SSRN con apéndices, 68 páginas.** Colegio de Turquía, casi mil estudiantes (839 en la muestra principal), cuatro sesiones, cursos asignados al azar.

| en el examen sin ayuda, contra no haber tenido inteligencia artificial | diferencia (nota de 0 a 1) |
|---|---|
| la que da respuestas | −0,054 (17 % menos; p < 0,05) |
| la que da pistas sin entregar la solución | −0,004 (no se distingue de 0) |

- **Respalda la frase del anexo**, que callaba la segunda fila. Es lo más importante para nosotros: la misma cantidad de ayuda daña o no según de qué clase es. La regla g(T(1 − q)) solo mira cuánta. Agregado al anexo.
- **No prueba la regla:** no hay dosis asignadas. El examen es en la misma clase, así que mide aprendizaje a corto plazo.
- El tamaño depende del análisis: con la prueba simple que registraron de antemano es −0,035 (cerca de 11 % menos; p 0,003). En sus variantes va de −0,041 a −0,069.
- La que da respuestas acertaba solo el 51 % de las veces, pero sus errores no explican el daño en el examen; los autores lo atribuyen a que se copia la respuesta.

Cambios: A5.7, A6.2 y A6.3 del anexo, en los dos idiomas. El artículo corto no cita a ninguno de los dos y no cambia.

# Parte 32. ¿Por qué peor que muerta? La teoría de la cadena

*(24-12-2026. Pedido del autor. Escrito y subido antes de correr nada. `cadena.py` calcula solo la teoría.)*

La parte 5 dejó dos sospechosos: que cada región aprenda solo en los pasos en que estuvo, y que las cuatro dopamina también fallen. El segundo se descarta leyendo el código: en estas lesiones las dopamina
están sanas. Leyendo la tarea aparece otra causa.

**La idea.** Cada momento del ensayo es de **una sola** región de valor (la posición p, de la región p % 4). Con diferencias temporales, el valor llega hacia atrás paso a paso, como una cadena: cada momento
copia al siguiente.

- **Muerta:** la cadena se corta en su último momento antes del premio. De ahí hacia atrás nadie espera nada: valor 0, sorpresa 0. Queda un solo salto. El circuito está peor informado, pero **callado**.
- **A ratos:** el valor pasa por el hueco, achicado, y sigue hacia atrás. Cada vez que la región falta, el valor cae y vuelve a subir: dos saltos por hueco, en todos sus momentos.
- **Con Monte Carlo** cada momento aprende del premio, no del vecino. Muerta no calla a nadie: hay dos saltos en cada hueco, siempre. A ratos, solo a veces. Por eso se da vuelta.
- **`valor_3`** es la dueña del último momento antes del premio: muerta, el premio no se anuncia nunca. Por eso es la excepción.
- **En los otros dos sistemas** todos ven todos los momentos. Una muerta no corta nada, y el resto cubre.

Para `valor_4` en el circuito ideal, el total de saltos esperado fuera del premio es (1 + 2q)(1 − q³), con q la fracción del tiempo que funciona: 1 si está muerta, 1,75 a 2/4.

**Lo que ya se sabía al escribir esto (no vale como prueba).** Los signos medidos en la parte 5: con TD, −0,05, −0,03, +0,21 y −0,16; con MC, los cuatro positivos. La teoría da −0,13, −0,14, +0,21 y −0,12, y con MC +0,16, +0,15, +0,17 y +0,20.
También estaba guardado que el error del valor de `valor_4` a ratos es **menor** que muerta en 19 de 20, como pide la teoría: peor en la forma de la sorpresa, no en lo que sabe.

**Antecedentes, búsqueda rápida (4 búsquedas).** TD puede terminar peor que Monte Carlo porque los errores se propagan (Penedones y colegas, 2018, https://arxiv.org/abs/1807.03064), y hay soluciones exactas de TD con información incompleta
(2026, https://arxiv.org/abs/2608.07228). No apareció la comparación entre una parte que falla a ratos y una que falta. Leídos por fragmentos.

**Lo que se corre**

- *Circuito ideal* (copia en C, cotejada contra `circuito.scar`): sin ruido, sin rasgo de presencia, premio siempre, sin actores; 4.000 ensayos, tasa 0,1; 100 individuos; cada región de valor a 0, 1/4, 2/4 y 3/4.
- *Circuito real* (`circuito.scar`, todo igual que siempre, 20 individuos): se cambia **solo** de quién es cada momento. "Compartido": las cuatro ven todos los momentos, cada una con 0,5, como ya se hace con la presencia, para que juntas aprendan igual de rápido.
- *Otro sistema:* la red de 10 módulos (`tercero2`), aprendiendo a predecir el premio (premio siempre, sin lamer), 8.000 episodios, 20 individuos, módulo a 2/4 contra muerto. El reloj pasa a casilleros de 2 pasos. "Con dueño": cada módulo ve solo su casillero. "Compartido": todos ven todos.

**Predicciones.** D es precisión temporal a ratos menos muerta.

- **C1.** Circuito ideal con TD: las 16 precisiones medias (4 regiones × 4 niveles) a 0,03 o menos de las de `cadena.py`.
- **C2.** Lo mismo con MC, y D a 2/4 positiva en las cuatro.
- **C3.** Circuito ideal con TD, momentos compartidos: D de `valor_4` a 2/4 entre −0,03 y 0,03.
- **C4.** Si la región falla por ensayos enteros y no por pasos, `valor_4` a 2/4 sigue peor que muerta: D = −0,095 ± 0,03. Es la más arriesgada: la intuición de "los huecos dentro del ensayo" diría que desaparece.
- **C5 (la principal).** Circuito real con momentos compartidos: D de `valor_4` deja de ser firme negativa y su media queda sobre −0,04 (hoy, −0,163).
- **C6 (la otra principal).** Red de 10 módulos con TD y con dueño: aparece "peor que muerto". D promedio negativa, prueba del signo p < 0,05. Se promedian los pares (módulo, señal) cuyo casillero cae después de la señal y termina antes del último paso previo al premio; los demás son el caso de `valor_3`.
- **C7.** La misma red, compartida con TD, o con dueño y MC: D no es negativa con p < 0,05.

**Qué lo tira abajo.** Si C5 falla, la causa no es el reparto de los momentos. Si C6 falla, la teoría vale solo para el circuito.

## Primeros resultados de la parte 32 (C1 a C5)

*(24-12-2026. `corrida_cadena/`. `circuito muestra` sigue en 8627242947987491016; `cadena.c` igual a `circuito cadena cotejo` en 128 de 128 casos.)*

- **C1 NO se cumple** como se escribió: la mayor diferencia con la teoría es 0,056 (se pedían 0,03). El orden y los signos salen (D a 2/4: −0,157, −0,165, +0,190 y −0,149), y el error del valor calza a 0,004. La precisión medida es siempre algo menor.
- **C2 se cumple:** MC, mayor diferencia 0,004, y D positiva en las cuatro.
- **C3 NO se cumple:** con momentos compartidos, D de `valor_4` es −0,129 y no cercana a 0.
- **C4 se cumple en el signo y falla por poco en el número:** fallando por ensayos enteros, D = −0,127 (se pedía −0,095 ± 0,03). No son los huecos dentro del ensayo.
- **C5, la principal, NO se cumple:** en el circuito real con momentos compartidos, D de `valor_4` es −0,137, negativa en 20 de 20.

**Qué queda en pie.** La teoría de la cadena describe el circuito de siempre, pero **tener dueño no es la causa**: sin dueño, el efecto sigue y pasa a las cuatro regiones, `valor_3` incluida (−0,132). Muerta deja la señal limpia de las dos maneras: porque corta la cadena, o porque las otras la cubren (0,546 contra 0,575 el sano).

## Segunda ronda, escrita después de ver C1 a C5 y antes de correr lo que sigue

**El error estaba en suponer que ya se había terminado de aprender.** Con momentos compartidos, el punto final con TD es callar a la que falla (peso 0). Pero con TD callar también viaja por la cadena: cada momento copia al siguiente, y su peso solo baja cuando
el del siguiente ya bajó. Son 20 eslabones, uno detrás de otro. Con MC cada momento se calla por su cuenta, a la vez. Es el supuesto 4 de la parte 5, el tiempo, con una causa: **TD tarda mucho más en callar a la que falla.** Explicaría también a los otros sistemas, donde se entrenó miles de episodios.

- **C8.** Circuito ideal compartido, TD: D de `valor_4` se acerca a 0 con los ensayos (200, 1.000, 4.000, 16.000, 64.000) y a los 64.000 está entre −0,03 y 0,03.
- **C9.** Con MC y la misma tasa llega a ese rango con la quinta parte de los ensayos que TD, o menos.
- **C10.** La diferencia de C1 es el vaivén de los pesos por la tasa: con tasa 0,01 y 40.000 ensayos, los 16 casos quedan a 0,03 o menos.
- **C11.** Red de 10 módulos, compartida, TD: con 1.000 episodios D promedio es negativa (p < 0,05), y con 32.000 no.

C6 y C7 se corren como estaban escritas.

**Resultados de C8 a C10** *(`corrida_cadena/tiempo.csv`, 100 individuos)*

| D de `valor_4`, compartido | 200 ensayos | 1.000 | 4.000 | 16.000 | 64.000 |
|---|---|---|---|---|---|
| TD | −0,129 | −0,354 | −0,129 | 0,000 | 0,000 |
| MC | −0,295 | −0,004 | 0,000 | 0,000 | 0,000 |

- **C8 se cumple** en su condición final (0,000 a los 64.000), aunque no baja siempre: primero empeora, porque la muerta termina de aprender antes.
- **C9 se cumple:** MC llega a los 1.000 ensayos y TD entre 4.000 y 16.000.
- **C10 se cumple:** con tasa 0,01, mayor diferencia con la teoría 0,018 en los 16 casos. La de C1 era el vaivén de los pesos.

**Lo que queda por probar en el circuito real, escrito antes de correrlo:**

- **C12.** Circuito real, 20 individuos, 16.000 ensayos en vez de 200: compartido, D de `valor_4` queda a menos de un cuarto de la de 200 ensayos (−0,137) y no es firme negativa; con dueño sigue firme negativa.

## Resultados finales de la parte 32

*(24-12-2026, en la nube. `corrida_cadena/informe.txt` y `estabilidad.txt`.)*

**Red de 10 módulos que predice el premio, módulo a 2/4 contra muerto** (precisión, 20 individuos, 8.000 episodios):

| | muerto | a ratos | D | peor en |
|---|---|---|---|---|
| con dueño, TD | 0,285 | 0,268 | −0,017 | 20 de 20 |
| con dueño, MC | 0,235 | 0,258 | +0,023 | 0 de 20 |
| compartida, TD | 0,340 | 0,332 | −0,009 | 20 de 20 |
| compartida, MC (control **posterior**) | 0,352 | 0,345 | −0,007 | 20 de 20 |

- **C6 se cumple:** con TD y con dueño aparece "peor que muerto" en otro sistema. El efecto es chico.
- **C7 se cumple a medias:** con dueño y MC se da vuelta, como en el circuito. Compartida con TD **no** se cumple: también sale peor que muerto.
- **C11 NO se cumple:** con 32.000 episodios sigue negativa en 20 de 20, aunque baja a un tercio (−0,009 a −0,003).
- **C12 NO se cumple, y no sirve para decidir:** con 16.000 ensayos y `valor_4` a ratos, los valores del circuito real se disparan en los 20 individuos (error de hasta 10¹⁴). Sano o muerta, no.

### Lo que queda (pensado después de ver los resultados)

**Fallar a ratos deja peor que muerta cuando la muerte sale limpia.** El daño de fallar a ratos está casi siempre: la señal salta cada vez que la región falta. Lo que cambia es con qué se compara. Que TD sea necesario depende de cómo está hecho el sistema:

| | muerta, con TD | muerta, con MC |
|---|---|---|
| la región es la única de su momento | limpia: corta la cadena y lo anterior queda en silencio → a ratos es **peor** | sucia: salta en cada hueco → a ratos es **mejor** |
| otras cubren su momento | limpia: la cubren → **peor**, hasta que el resto aprende a callarla | limpia: la cubren → **peor**, hasta que aprende a callarla; tarda mucho menos en el circuito ideal |

- En el circuito ideal, si es la única, lo peor es permanente (es el punto final, C10); si hay quien cubra, es pasajero (C8 y C9).
- "Peor" es en la forma de la sorpresa. En el circuito de siempre, el error del valor es **menor** a ratos que muerta (19 de 20): muerta, el circuito no está mejor informado, está callado.
- Encaja con que en la prueba 2 de la parte 5 el efecto se diera vuelta con MC. No se corrió el circuito real compartido con MC.

### Un problema que no se conocía: con TD y mucho entrenamiento, los valores se disparan

`estabilidad.py` sigue un cambio chico en los pesos con fallas al azar. Con TD, tasa 0,1 y el rasgo de presencia, crece 0,00098 por ensayo con `valor_4` a 2/4 (se multiplica por 2,7 cada 1.000 ensayos); en el circuito se midió cerca de 0,0009. No crece si la región está sana o
muerta, ni sin la presencia, ni con tasa 0,02, ni con MC a esa tasa. En promedio la regla es estable: lo que lo dispara es el azar de las fallas.

**¿Toca lo publicado en el borrador?** Los resultados de `valor_4` son con 200 ensayos, una quinta parte de ese tiempo, y ahí el error del valor es menor que con la región muerta. El efecto está también con tasa 0,02, donde no se dispara (−0,069, 20 de 20, parte 5), y en el circuito ideal, que no tiene presencia. Así que no depende de esto. Pero es un **límite** que el
artículo no dice: con una región de valor que falla a ratos, este circuito no se puede entrenar indefinidamente. El control de estabilidad de la parte 4 se hizo con pocos ensayos y no podía verlo.

**Antecedentes:** al final de la parte 33.

# Parte 33. ¿Cuándo aprender esconde una lesión y cuándo la destapa?

*(24-12-2026. Pedido del autor. Escrito y subido antes de correr nada.)*

**La pregunta.** En la parte 31 se vio que una región debilitada se esconde también sin aprendizaje, y que en la red entrenada a medias con TD se esconde **más** sin aprendizaje (conserva 0,29) que aprendiendo con la lesión desde el principio (0,47). En la de módulos es al revés (0,45 contra 0,00).

**La medida.** La suma de todos los Shapley es lo que va de "todos dañados" a "todos sanos". Entonces lo que el mapa conserva en total es (sano − todos debilitados) / (sano − todos muertos), y se calcula con tres corridas en vez de miles.

**La idea: son dos causas distintas.**

1. *Sin aprendizaje, la aritmética.* El error se mide al cuadrado. Si todas las unidades rinden una fracción q, falta (1 − q) de la respuesta y se pierde (1 − q)². Con la mitad del daño se pierde un cuarto; con 1/8, un 1,6 %. Si en vez de rendir menos se pierden unidades, el reparto es desigual y se pierde un cuarto **o más**.
2. *Con aprendizaje, el tiempo.* Con la mitad de las unidades se aprende más lento. Con poco entrenamiento todavía falta mucho, y la lesión se ve; con suficiente, las que quedan hacen todo, y se borra.

Entonces aprender **destapa** la lesión cuando hay poco tiempo y la **esconde** cuando hay mucho, y hay un cruce.

**Predicciones** (daño: la mitad de las unidades; "conserva" = la razón de arriba):

- **T1.** Datos guardados y no mirados así (`corrida_minusculas/pareja.csv`, sin aprendizaje): conserva mediana de 0,25 ± 0,02 a la mitad y de 0,016 ± 0,005 a 1/8.
- **T2.** Red de módulos, 100 individuos, con 250, 500, 1.000, 2.000, 5.000 y 20.000 pasos: lo que conserva `fuerte` en la parte c, aprendiendo con la lesión, baja con los pasos. Con 250 conserva más que sin aprendizaje; con 20.000, menos. En los dos casos en la mayoría de los individuos (prueba del signo, p < 0,05).
- **T3.** Red de 10 módulos (`tercero`, la de "a medias"), TD y MC, 20 individuos, con 1.000, 2.000, 4.000, 8.000, 16.000 y 32.000 episodios: con las dos reglas, lo que conserva aprendiendo con la lesión es menor con 32.000 que con 1.000 episodios.
- **T4.** En esa red, con las dos reglas hay cruce: con pocos episodios conserva más que sin aprendizaje, y con 32.000, menos. El cruce llega después con TD.

**Qué lo tira abajo.** Si T2 falla, la causa no es el tiempo. Si solo falla T4 con TD, el tiempo no explica el caso que originó la pregunta.

## Primeros resultados de la parte 33

*(24-12-2026. `corrida_aprender/`; programas `aprender.c`, `red10.c` y `aprender_analisis.py`. `red10.c` da las mismas ganancias que `tercero.scar` en 12 de 12 casos.)*

- **T1 se cumple, casi exacta:** medianas de 0,2499 y 0,0156 (predicho 0,25 y 0,0156), y ningún individuo se aparta más de 0,007.
- **T2 NO se cumple:** aprendiendo, `fuerte` conserva 0 con cualquier número de pasos, también con 250. Mala elección mía: con 250 pasos la red sana ya sabe la parte c (0,978). No se probó "poco tiempo".
- **T3 se cumple:** con 32.000 episodios se conserva menos que con 1.000, con MC (15 de 20, p 0,041) y con TD (17 de 20, p 0,003).
- **T4 NO se cumple:** con MC no hay cruce; ya a los 1.000 episodios conserva casi nada. Con TD empieza muy arriba (1,31 contra 0,32 sin aprendizaje; 17 de 20) y baja hasta igualarse (0,26 contra 0,24 con 32.000), pero no pasa por debajo.

**Segunda ronda, escrita antes de correrla:**

- **T5.** Red de módulos con 10, 25, 50 y 100 pasos: en el nivel más corto en que la sana llega al menos a 0,2 en la parte c, `fuerte` debilitado conserva más aprendiendo que sin aprender (p < 0,05). Es la prueba que T2 no fue.
- **T6.** Red de 10 módulos con TD y 128.000 episodios: aprendiendo conserva menos que sin aprender (p < 0,05).

## Resultados finales de la parte 33

- **T5 NO se cumple:** con 10, 25, 50 y 100 pasos, aprender ya esconde más que no aprender (a los 10 pasos conserva 0,45 contra 0,47; a los 100, 0,19 contra 0,37).
- **T6 NO se cumple:** con 128.000 episodios va en la dirección predicha (0,21 contra 0,24; menos en 13 de 20) pero no alcanza (p 0,26).

**Lo que queda.**

1. **Sin aprendizaje, la lesión se esconde por aritmética, y se puede calcular.** Si todas las unidades rinden una fracción q, se pierde (1 − q)²: con la mitad del daño se ve un cuarto, y con 1/8, un 1,6 %. Salió 0,2499 y 0,0156. Explica por qué un daño pequeño se ve tan poco aunque nadie compense. Vale cuando el error
   se mide al cuadrado y el daño es parejo. **No vale si se pierden unidades enteras:** perder la mitad de las de todos cuesta más que perderlas todas (mediana 1,45), porque estaban ajustadas entre sí.
2. **Con el error de cada ejemplo o con MC, seguir aprendiendo siempre esconde más.** No hay un momento en que destape.
3. **Con TD sí destapa al principio** (1,31 contra 0,32 con 1.000 episodios) y el entrenamiento lo borra: 0,26 contra 0,24 a los 32.000. Ese es el caso raro de la parte 31: una red a la que le faltaba entrenamiento. Por qué solo con TD, no lo sabemos: que TD sea más lento es una idea, no algo probado aquí.

## Antecedentes de las partes 32 y 33

*(24-12-2026. Trece búsquedas web y cinco páginas, de las que se pudieron abrir tres. Leído por fragmentos o con una herramienta que extrae el texto. Sin Scopus, Web of Science ni Embase. No haber encontrado algo no prueba que no exista.)*

| Idea nuestra | Lo más cercano | Qué queda |
|---|---|---|
| Fallar a ratos puede ser peor que faltar | **Ya visto en equipos de robots:** en varias versiones, quedarse sin comunicación rinde mejor que tenerla con muchas pérdidas (diciembre de 2026, https://arxiv.org/abs/2612.17761). También en personas con ayudas poco confiables (Wickens y Dixon, 2007, parte 29) | el hecho general **no es nuevo** |
| Una parte que muere "en silencio" es más fácil de cubrir | **Es un principio clásico de ingeniería:** *fail-silent*. Para tolerar k fallas silenciosas bastan k + 1 partes; si fallan dando valores malos, 2k + 1 (apuntes de Rutgers, https://people.cs.rutgers.edu/pxk/rutgers/notes/content/fault-tolerance-slides.pdf) | la mitad "otras la cubren" es ese principio |
| Con diferencias temporales, un dato malo contagia a los anteriores; Monte Carlo resiste mejor | **Conocido:** Preferential TD (Anand y Precup, 2021, https://proceedings.mlr.press/v139/anand21a.html) propone saltarse los estados mal vistos por eso; Penedones y colegas (2018) | la pieza, no la conclusión |
| Con TD, una región muerta que es la única de su momento **corta la cadena y calla lo anterior**, por eso se ve mejor que una que falla a ratos; con Monte Carlo se da vuelta | no apareció | **candidata.** Es nuestra explicación de un resultado nuestro, con fórmula que calza a 0,018 |
| (1 − q)²: el daño pequeño se ve muy poco | Con umbrales de decisión, el cuadrado del umbral es función cuadrática de la escala de cada área, y la inactivación parcial ya se modela así (bioRxiv 108019, https://www.biorxiv.org/content/10.1101/108019v2.full). Al revés, en redes de lenguaje el efecto sale **lineal** con la dosis (Ahmad, 2026), porque miden otra cosa | la cuenta es elemental. **No es un hallazgo**; sirve como advertencia, y depende de la medida |
| Los pesos se disparan aunque la regla sea estable en promedio | **Conocido en matemática:** un promedio estable no basta para que lo sea el producto de matrices al azar, y con paso constante la garantía pide que sea chico (Durmus y colegas, 2021, https://proceedings.mlr.press/v134/durmus21a.html; su contraejemplo falla por otra causa) | un caso más; se informa como límite |

**Los dos trabajos que faltaban, leídos después** *(24-12-2026, PDF aportados por el autor; no se copian aquí. Leídas las secciones de métodos y resultados que nos tocan, no cada página.)*

- **Robots (Farjadnasab y Sirouspour, 2026, arXiv 2612.17761).** Es antecedente directo del hecho: en varios modelos, sin comunicación terminan antes que con comunicación muy entrecortada; por ejemplo, 157 contra 165 pasos y 222 contra 240 (MixedNCP independiente, tabla I). No pasa en todos los modelos, y la tabla no da márgenes de error. Su explicación, que
  no ponen a prueba: la conexión a ratos mete información vieja o parpadeante que confunde, y aislado cada uno se apoya en lo suyo. Es la mitad "otros la cubren" de la nuestra. No hablan de diferencias temporales contra Monte Carlo ni de una cadena que se corta. Comparan condiciones al probar; todos los modelos se entrenaron igual.
- **Fallas de hardware (Bhatla y colegas, 2026, arXiv 2612.32094).** Toca poco: aquí fallar es dar un **valor equivocado**, también cuando la falla es permanente (100 %). No hay una parte apagada con la que comparar. Lo útil: fallas a ratos, desde el 2 % del tiempo, pueden dañar el entrenamiento sin que las alarmas lo noten, y los 59 casos detectados tarde no volvieron a menos de 10 % del original. No hace falta citarlo.

La candidata sigue en pie.

**Balance.** De las partes 32 y 33 queda una sola candidata a ser nueva, y es angosta: por qué, con diferencias temporales, la muerte sale limpia y la falla a ratos no, y por qué Monte Carlo lo da vuelta. Vale sobre todo para este artículo, porque responde la pregunta que dejaba abierta.

**Cambios en el artículo, aplicados el 24-12-2026** con el visto bueno del autor, en los dos idiomas (3.3, 3.5, 4.2, 4.3, resumen y declaración; en el anexo, la sección nueva A5.8, y A0, A4.7, A5.1, A5.5, A6.2 y A6.3; `README.md`). Las cifras nuevas están en `cotejo_articulo.py`: 104 de 104 iguales.

**Lo que se propuso:**

1. **3.5:** reemplazar "no sabemos qué más hace falta" por la explicación, con la fórmula, y decir que la predicción de que la causa era tener dueño falló.
2. **3.5 y 4.3:** corregir que "en los otros dos sistemas" no se ve: apareció, chico, en la red de 10 módulos cuando predice el premio (−0,009 a −0,017, 20 de 20).
3. **4.3:** agregar el límite de que el circuito se dispara con mucho entrenamiento.
4. **3.3:** una frase con la cuenta del cuadrado, sin presentarla como nueva.
5. **4.2:** citar *fail-silent* y el trabajo de los robots (ya leído), y decir que el hecho general no es nuestro.

# Parte 34. Revisión del anexo, cifra por cifra

*(24-12-2026. Plan escrito antes de calcular. La parte 31 revisó el artículo; esta revisa lo que quedó sin mirar.)*

**Qué se hace**

1. **Anexo.** Un programa nuevo, `cotejo_anexo.py`, recalcula las cifras de `ANEXO.md` desde los datos crudos (los `.csv` con una fila por experimento), sin usar los programas del proyecto ni sus tablas ya resumidas. Lo que solo exista en un informe se marca así.
2. **Los tres resultados que solo se habían comparado con su informe:** Monte Carlo en el circuito, diferencias temporales con la misma tasa, y el sistema mínimo. Se vuelven a correr. El sistema mínimo, además, con otro programa y otro azar.
3. **Español contra inglés:** los mismos números, sección por sección, y las mismas figuras.
4. **Word:** que correspondan a los `.md` actuales.

**Qué se espera.** Que las cifras sean iguales al redondear a los decimales escritos. Las corridas repetidas deben dar el mismo informe, letra por letra. Con otro azar, el error típico de la regla en el sistema mínimo debe quedar entre 0,055 y 0,071.

**Qué cuenta como falla.** Toda cifra que no coincida se anota aquí, con lo que decía y lo que sale, aunque sea un redondeo, y se corrige en los dos idiomas.

## Resultados de la parte 34

*(24-12-2026, en la nube. Programas: `cotejo_anexo.py`, `cotejo_minimo.py`; salidas en `corrida_revision/`.)*

**El artículo no cambia.** Sus 104 cifras siguen iguales. El anexo tenía cinco cosas que corregir; ninguna cambia una conclusión.

| dónde | decía | sale | por qué |
|---|---|---|---|
| A3.5, una sola dopamina con suma | 59 % | 58 % (58,496) | redondeado dos veces |
| A4.5, tercer sistema a medias, MC, atenuada | −0,07 | −0,06 (−0,0648) | redondeado dos veces |
| A5.3, error del valor con TD | −0,096 | −0,095 (−0,09545) | redondeado dos veces |
| A5.3, error del valor con MC | −0,016 | −0,015 (−0,01546) | redondeado dos veces |
| A3.4 | "cuatro afirmaciones firmes con cinco individuos" se cayeron | cinco papeles, antes de aprender, en la ganancia y la precisión | la lista de la parte 2 tiene cuatro puntos, pero dos eran con una semilla |

Los mismos números aparecen sin corregir en las partes anteriores de este registro, que no se reescriben.

**Las corridas repetidas.** Monte Carlo en el circuito (`circuito peor 20`), diferencias temporales con la misma tasa (`circuito peor tasa 20`), el sistema mínimo (`redundantes.c`), la cadena (`cadena_analisis.py`), la estabilidad y los pacientes (`datos_reales.py reales`) dan sus informes idénticos, letra por letra. Las del circuito se repitieron con el mismo programa: prueban que el resultado se reproduce, no que el programa esté bien.

**El sistema mínimo con otro programa y otro azar:** error típico 0,0629 en 69 casos (se pedía entre 0,055 y 0,071), media +0,034 y mayor 0,208. Con 100 ensayos el peor compañero funciona el 40 % del tiempo y no el 50 %: están casi empatados, y el anexo ahora lo dice. También se cambió "con 50 ensayos la compañía ayuda siempre" por "no se distingue ningún daño".

**Un ajuste en el programa de cotejo.** La primera vuelta marcó tres cifras. Dos eran errores del anexo (59 % y −0,07). La tercera era mía: comparé la dopamina más pesimista con la que mejor rinde sola, que es otra. El anexo estaba bien. Con lo corregido: 211 de 211.

**Lo demás.** Artículo y anexo tienen los mismos números en los dos idiomas; la única diferencia es una nota aclaratoria del inglés. Todas las citas tienen ficha y ninguna está repetida. Una ficha no se citaba en el texto ni tenía autor: es Seghier (2023), ya completa. En `README.md` se corrigieron el 58 %, los cinco papeles, "peor que muerta" en el tercer sistema y la mención al informe antiguo.

**Lo que no se recalculó desde los datos crudos** (solo contra informes): el modelo de los pacientes, salvo el exponente (parte 31); la teoría de la cadena; los p corregidos de la A4.5 y la A5.5; y Monte Carlo en el circuito. Tampoco se volvieron a leer los estudios citados.

# Parte 37. Saber cómo aprende un circuito por la forma en que se daña

*(24-12-2026. Teoría, diseño y predicciones. **No se ha simulado nada.** Programa: `lambda_teoria.py`.)*

## Lecturas antes de empezar

Leídos con una herramienta que extrae el texto, no a mano:

- **Bredenberg, Savin y Kiani (2024), las dos mitades:** dicen que el algoritmo no parece decisivo para lo suyo (cuánto tarda en recuperarse). No proponen deducir la regla, y no comparan con una red sin la región.
- **Representación sucesora en personas (2025):** separa los dos mecanismos por la conducta, sin lesiones ni inactivaciones. Estima lambda entre 0,64 y 0,79.
- **Portes y colegas (2022):** aprendizaje supervisado contra refuerzo, con interfaces cerebro-máquina. Sin lesiones, sin diferencias temporales contra Monte Carlo.

Ninguno propone esta prueba. Dos búsquedas más tampoco la encontraron. Falta leer completos a Allen y colegas (2024), Maes y colegas (2020), Jeong y colegas (2022) y Krausz y colegas (2023).

**Por qué hace falta dañar.** Se sabe que, si no falta información, todas las mezclas llegan a los mismos valores (Allen y colegas, 2024). El circuito sano, ya entrenado, no delata su regla por sus valores. Dañado, sí podría.

## La teoría

La regla es una mezcla: lambda = 0 es diferencias temporales y lambda = 1 es Monte Carlo. Cada región aprende, cuando está, hacia G_p = premio + (1 − lambda)·V_{p+1} + lambda·G_{p+1}. Si la región dañada funciona una fracción q del tiempo, el valor que viaja hacia atrás se multiplica, en cada momento suyo, por

**m = lambda + (1 − lambda)·q**, y si está muerta, por **m = lambda**.

En los extremos da exactamente lo mismo que `cadena.py`. D es la precisión a ratos menos la precisión muerta:

| `valor_4`, q = 2/4 | 0 | 0,2 | 0,4 | 0,6 | 0,8 | 1 |
|---|---|---|---|---|---|---|
| D | −0,119 | −0,041 | +0,031 | +0,093 | +0,146 | +0,200 |

- **D siempre sube con lambda** en `valor_1`, `valor_2` y `valor_4`. Entonces, de D se puede despejar lambda.
- **Cambia de signo una sola vez:** a 2/4, en 0,348 (`valor_1`), 0,393 (`valor_2`) y 0,309 (`valor_4`). A 1/4, entre 0,43 y 0,51; a 3/4, entre 0,07 y 0,17.
- **`valor_3` no cambia de signo.** No sirve para el signo.
- **Lo que se puede concluir es de un solo lado.** Si a ratos es peor que muerta, lambda está por debajo de 0,51 en todos los casos calculados. Si es mejor, puede ser casi cualquiera, sobre todo si falla poco.

**La sorpresa incómoda.** Con la región muerta basta: su precisión baja de 0,500 a 0,143 al subir lambda, mientras que a ratos casi no se mueve (0,381 a 0,343). Casi toda la información está en la lesión de siempre. **Hay que comparar contra esa prueba más simple. Si gana, la comparación entre a ratos y muerta sobra**, y el hallazgo sería otro: que la lesión permanente ya delata la regla.

## Diseño

1. **Circuito ideal,** con la mezcla: tasa 0,01, 40.000 ensayos, 20 individuos; lambda 0, 0,25, 0,5, 0,75 y 1; las cuatro regiones a 0, 1/4, 2/4 y 3/4. El objetivo se calcula al final del ensayo. Con lambda = 1 tiene que dar lo mismo que Monte Carlo en `cadena.c`.
2. **Circuito real,** todo igual que siempre salvo la regla: tasa 0,02, 200 ensayos, 20 individuos, los mismos lambda.
3. **Prueba a ciegas.** Un programa elige 60 lambda al azar entre 0 y 1 y los guarda sin mostrarlos. Se sube a GitHub la huella SHA-256 de ese archivo. Se corren los 60 circuitos ideales, un individuo cada uno, se adivina lambda con la teoría y se suben las respuestas. Recién entonces se abre el archivo y se comprueba su huella.
4. **Tres formas de adivinar,** con los mismos datos: solo la muerta; solo a ratos; la diferencia D. Con señal limpia y con la sorpresa ensuciada con ruido de 0,1 por paso.
5. **Un sistema nuevo y más grande.** Su diseño se escribe después de esto, antes de correrlo.

## Predicciones

- **L1.** Circuito ideal: las 80 precisiones medias, a 0,03 o menos de la teoría.
- **L2 (principal).** `valor_4` a 2/4, circuito ideal: D negativa en 20 de 20 con lambda 0, y positiva en 20 de 20 con 0,5, 0,75 y 1.
- **L3.** `valor_3` a 2/4: D positiva en los 20 con los cinco lambda.
- **L4.** Circuito real, `valor_4` a 2/4: la media de D sube en cada paso de lambda, y cambia de signo entre 0,1 y 0,6. Es la más arriesgada: 200 ensayos no bastan para llegar al punto final.
- **L5 (principal).** A ciegas, sin ruido, con D: error mediano de lambda de 0,10 o menos.
- **L6.** A ciegas, sin ruido: solo la muerta acierta igual o mejor que D. Es lo que dice la teoría, aunque no nos convenga.
- **L7.** Con ruido no sé cuál gana, y no lo predigo.

**Qué lo tira abajo.** Si L2 falla, la teoría de la mezcla está mal. Si L5 falla, no sirve para adivinar la regla. Si L6 se cumple y con ruido también gana la muerta, se abandona la pregunta como estaba escrita.

**Aunque todo salga bien,** es una simulación en que la región dañada es la única de su momento. No dice qué regla usa el cerebro.

## Preparación de la parte 37, antes de correr

*(24-12-2026.)*

- **Programas:** `lambda.c` (circuito ideal), `circuito mezcla` (circuito real) y `ciega.py`. `circuito muestra` sigue igual a su referencia. El circuito ideal en C y en SCAR coinciden en 159 de 160 casos a 6 decimales; el otro difiere en 0,000001. Con lambda = 1 da lo mismo que Monte Carlo en `cadena.c`.
- **Sello:** la huella del archivo con los 60 lambda está en `corrida_ciega/sello.txt`. Nadie miró el archivo.
- **Regla para adivinar,** fijada ahora: el lambda que la teoría pone más cerca de lo medido (`valor_4`, muerta y a 2/4), en una rejilla de 0,005.
- **Precisión que faltaba en el diseño:** el ruido es uniforme en ±0,1 por paso, como el de cada dopamina del circuito, y para adivinar se supone conocido. Es una ventaja que un experimento real no tendría.

## Resultados de la parte 37

*(24-12-2026, en la nube. `corrida_ciega/`, `corrida_lambda/`, `lambda_analisis.py`. El orden quedó en GitHub: sello, respuestas y recién después el secreto abierto, cuya huella es la sellada.)*

| predicción | resultado |
|---|---|
| L1, teoría a 0,03 o menos | **se cumple:** 0,021 en el peor de 80 casos |
| L2, el signo de `valor_4` se da vuelta (principal) | **se cumple:** negativa en 20 de 20 con lambda 0; positiva en 20 de 20 con 0,5, 0,75 y 1 |
| L3, `valor_3` siempre positiva | **se cumple** |
| L4, circuito real: D sube y cambia de signo entre 0,1 y 0,6 | **se cumple:** −0,056, −0,017, +0,055, +0,126, +0,161; cambia entre 0,25 y 0,5. Entre individuos varía mucho: con 0,5 es negativa en 5 de 20 |
| L5, a ciegas con D, error mediano de 0,10 o menos (principal) | **se cumple:** 0,025 (decir siempre 0,5 daría 0,231) |
| L6, la muerta sola acierta igual o mejor que D | **se cumple:** 0,001 contra 0,025; mejor en 55 de 60, empate en 5 |
| L7, con ruido, sin predicción | también gana la muerta: 0,003 contra 0,022; mejor en 53 de 60 |

**Decisión, según la regla escrita antes: se abandona la pregunta como estaba escrita.** Comparar a ratos contra para siempre funciona, pero sobra: basta la lesión permanente, y acierta mejor.

**Qué queda.**

- La teoría de la cadena se puso a prueba con predicciones escritas antes, en reglas que no se habían mirado (0,25, 0,5 y 0,75), y acertó. Es un apoyo real para la explicación de la 3.5 del artículo, que se había completado después de ver los resultados. Es el mismo circuito, no uno nuevo.
- Lo que no se probó: la adivinanza a ciegas se hizo en el circuito ideal, con la teoría de ese mismo circuito y 40.000 ensayos. No en el circuito real.
- *(Visto después.)* En el circuito real, con 200 ensayos, la región sana ya delata la regla: su precisión va de 0,388 a 0,679. Ahí ni siquiera haría falta lesionar.

**¿Es nueva la versión que ganó?** *(Tres búsquedas, por fragmentos.)* No se puede decir. Que lambda deja pasar el valor por encima de un hueco es de libro. Pan y colegas (2005, 10.1523/JNEUROSCI.1478-05.2005) ya ajustaron lambda a registros de células de dopamina, y Ludvig y colegas (2008) ya simularon dañar los elementos del tiempo en un modelo TD con rastro. No apareció la lesión permanente propuesta como forma de medir lambda, pero está a un paso de lo conocido. **No se propone como hallazgo.**

**Pasada al artículo el 24-12-2026,** con el visto bueno del autor y en los dos idiomas: 3.5 (un párrafo) y la declaración; en el anexo, A5.8 (con la tabla y la prueba a ciegas) y A6.3. Cotejo: 128 cifras comparadas, 0 distintas.

# Parte 38. La misma explicación en un sistema distinto y más grande

*(24-12-2026. Diseño y predicciones, escritos antes de entrenar ninguna red dañada. Programa: `laberinto.c`; lo que dice la teoría, en `corrida_laberinto/teoria.csv`.)*

**La pregunta.** ¿La explicación de la muerte limpia sirve fuera del circuito? Hasta ahora se probó donde siempre se recorre el mismo camino.

**El sistema.** Un laberinto de 1.000 lugares: 25 momentos con 40 lugares cada uno. De cada lugar se pasa, al azar, a uno de 3 lugares del momento siguiente. Al final hay un premio incierto: cada lugar de salida paga con una probabilidad propia, entre 0,5 y 1. Los enlaces son distintos en cada individuo. Una red de **500 módulos de 4 unidades tanh** (2.000 unidades) aprende a predecir el premio; aprenden los pesos de entrada y los de salida. Cada módulo ve 2 lugares.

**El daño.** Una región que ocupa los momentos 4, 9, 14 y 19 (contando desde 0). Cambia **cuánto cubre** de esos momentos: 4, 8, 12, 16 o 20 de cada 20 módulos. Con 20, todos los caminos pasan por ella; con 4, casi siempre se la puede esquivar.

**Lo nuevo que predice la teoría.** La muerte corta la cadena solo si no hay por dónde pasar. Si hay otros caminos, el valor llega igual a los lugares anteriores, y la región muerta deja saltos. Entonces, con diferencias temporales, **fallar a ratos debería ser peor que estar muerta solo si la región es un cuello de botella.** Con Monte Carlo, nunca. D a 2/4, media de 20 individuos, sin nada que ajustar:

| cubre, de 20 | 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|
| lambda 0 (diferencias temporales) | +0,096 | +0,048 | +0,002 | −0,049 | −0,113 |
| lambda 0,5 | +0,123 | +0,104 | +0,076 | +0,050 | +0,026 |
| lambda 1 (Monte Carlo) | +0,134 | +0,183 | +0,182 | +0,157 | +0,129 |

**Lo que se corre.** Las 3 reglas, las 5 coberturas, la región muerta y a 2/4, más la red sana: 660 redes, 20 individuos, 4 millones de paseos cada una. Tasa 0,02, que baja hasta 0 en la segunda mitad. La tasa y los paseos se eligieron mirando solo la red sana en 2 individuos. La medida es la misma: qué parte de la sorpresa cae en el premio cuando se omite.

**Predicciones**

- **G1 (principal).** Diferencias temporales, cubre 20: D negativa en los 20 individuos, con media −0,113 ± 0,03.
- **G2 (principal).** Diferencias temporales, cubre 4: D positiva en los 20. Es decir, el efecto se da vuelta sin cambiar la regla.
- **G3.** Diferencias temporales: la media de D baja en cada paso de cobertura; con 12, queda entre −0,03 y 0,03, y con 16 es negativa con p < 0,05.
- **G4.** Monte Carlo: D positiva en los 20 con las cinco coberturas.
- **G5.** Lambda 0,5: media de D positiva en las cinco. Con 20 es la más arriesgada: la teoría da solo +0,026.
- **G6.** Con lambda 0 y 0,5, las 22 precisiones medias a 0,03 o menos de la teoría. Con Monte Carlo no: ya se vio en la red sana que el ruido del premio le deja vaivén y su precisión sale más baja (cerca de 0,70 contra 0,78).

**Qué lo tira abajo.** Si G1 falla, la explicación vale solo para el circuito. Si G2 falla, está mal la parte de que la muerte sale limpia cuando no hay por dónde pasar.

**Límites que ya se saben.** Qué ve cada módulo lo pusimos a mano, y con entradas separadas la red se parece mucho a una tabla de valores. Es más grande y es otro problema, pero no es un cerebro ni una red sin diseño. Mide la sorpresa, no la conducta.

## Resultados de la parte 38

*(25-12-2026, en la nube: 660 redes, unos 43 minutos. `corrida_laberinto/`, `laberinto_analisis.py`.)*

**Las seis predicciones se cumplen.**

| | resultado |
|---|---|
| G1 (principal) | diferencias temporales, cubre 20: D −0,114, negativa en 20 de 20 |
| G2 (principal) | diferencias temporales, cubre 4: D +0,096, positiva en 20 de 20 |
| G3 | D baja en cada paso: +0,096, +0,048, +0,002, −0,050, −0,114; con 16, negativa en 20 de 20 |
| G4 | Monte Carlo: positiva en 20 de 20 con las cinco coberturas (+0,116 a +0,161) |
| G5 | lambda 0,5: positiva en 20 de 20 con las cinco; con 20, +0,025 |
| G6 | con lambda 0 y 0,5, la mayor diferencia de las 22 precisiones con la teoría es 0,002 |

**Qué agrega.** La explicación sale del circuito y se vuelve más precisa: con diferencias temporales, fallar a ratos es peor que estar muerta **solo si la región es un cuello de botella**, es decir, si cubre bastante más de la mitad de su momento (aquí, el cambio está cerca de 12 de 20). Si hay por dónde esquivarla, estar muerta es peor. Lo que decía la parte 32 ("es la única de su momento") era un caso extremo de esto.

**Qué no prueba.**

- El acierto tan exacto tiene una razón: con entradas separadas, la red puede aprender cualquier valor en cada lugar y llega al punto final que calcula la teoría. Prueba que la explicación vale en otro problema y con caminos al azar, no que valga en una red cuyos módulos compartan lo que ven.
- El valor 12 de 20 depende de este laberinto, de la salud 2/4 y de esta medida. No es una constante.
- Con Monte Carlo la red no llegó del todo al punto final (sana, 0,701 contra 0,784), como se había avisado.
- Mide la sorpresa, no la conducta. Las lesiones se ponen antes de aprender.

**Antecedentes del cuello de botella** *(una sola búsqueda).* Anand y Precup (2021) dicen que dar más peso a esos estados puede repartir el crédito más rápido. No apareció la comparación entre fallar a ratos y faltar. Falta buscar mejor antes de llamarlo nuevo.

**Búsqueda ampliada y paso al artículo** *(25-12-2026, con el visto bueno del autor).* Cuatro búsquedas más, por fragmentos: redes de transporte con fallas parciales, valores con estados mal vistos, lesiones con vías paralelas y pérdida de sensores. Se sabe que las diferencias temporales propagan los errores más lejos que Monte Carlo. No apareció nadie que muestre que fallar a ratos es peor que faltar solo en un cuello de botella. Sin Scopus ni Web of Science. Pasó al artículo (resumen, 3.5, 4.2, 4.3 y declaración) y al anexo (A5.9, A6.3), en los dos idiomas.

## ¿Es nuestro lo del cuello de botella? Búsqueda a fondo

*(25-12-2026. Once búsquedas más, dieciséis en total, y un trabajo leído con una herramienta que extrae el texto; el resto, por fragmentos. Sin Scopus, Web of Science, Embase ni Google Scholar.)*

Se buscó con las palabras de cada campo: estados no observables, observaciones que faltan, dopamina y estados ocultos, neuronas muertas o ruidosas, lesiones paradójicas, redes de nodos que fallan, imágenes que parpadean, tesis de ganglios basales, tolerancia a fallas, y una búsqueda en chino.

| lo más cercano | qué tiene | qué le falta |
|---|---|---|
| Anand y Precup (2021) | cuellos de botella y estados mal vistos, con diferencias temporales | no compara a ratos contra ausente, ni con Monte Carlo |
| Meng y colegas (2022) | usar varios pasos resiste mejor cuando faltan datos a ratos | no compara contra ausente ni mira el cuello de botella |
| Aprendizaje con observaciones que faltan (arXiv 2306.01243 y 2504.13823) | datos que llegan solo parte del tiempo | buscan aprender bien igual; no comparan daños |
| Quintana y colegas (2023); Bredenberg y colegas (2024) | apagar a ratos contra apagar siempre | sin regla de aprendizaje ni cuello de botella como causa |
| Lesiones simuladas en lenguaje (10.1038/s41598-021-87005-4) | un daño incompleto en dos vías es peor que uno completo en una | otra comparación: cambia cuántas vías se dañan. No se pudo leer completo |
| Lesión paradójica (Sajid y colegas, 2020; Fakhar y Hilgetag, 2022) | una segunda lesión puede mejorar | no es una falla a ratos |

**Balance.** No apareció nadie que muestre ni que prediga que, con diferencias temporales, fallar a ratos es peor que faltar solo si la región es un cuello de botella. Es la candidata más firme que tenemos: tiene teoría, se predijo antes y no se le encontró antecedente. **Eso no la vuelve segura:** una búsqueda no puede probar que algo no exista, y la cuenta sale en pocas líneas de lo que ya se sabe sobre diferencias temporales, así que alguien pudo dejarla escrita sin darle importancia.

### Google Académico

*(25-12-2026. Cuatro búsquedas hechas a mano por el autor, revisadas por capturas de pantalla. Agregado después de la búsqueda anterior.)*

| búsqueda | resultados | mirados |
|---|---|---|
| "temporal difference" intermittent lesion bottleneck | cerca de 151 | los 10 primeros |
| "intermittent inactivation" "permanent lesion" "reinforcement learning" model | 0 | demasiado estricta: no prueba nada |
| "reinforcement learning" model "transient inactivation" "permanent lesions" dopamine "prediction error" simulation | 7 | los 7 |
| "temporal difference learning" "intermittent" "state" dropout OR "missing observations" bias "worse than" removing | 3 | los 3 |

No apareció la comparación entre fallar a ratos y faltar, ni el cuello de botella como causa. Casi todos se descartaron por el título y el fragmento. Dos se miraron más, con una herramienta que resume la página, no leídos completos:

- **Boven y colegas (2023, https://doi.org/10.1038/s41467-022-35658-8).** Quitan de una vez, durante el aprendizaje, un módulo que ayudaba a aprender, y al comienzo eso deja el aprendizaje peor que en su modelo de base. Lo explican por el tiempo que toma adaptarse. No quedó claro si ese modelo de base es el intacto o el que nunca tuvo el módulo. En los dos casos es otra pregunta: el módulo se quita una vez, no falla a ratos, y no se compara con Monte Carlo.
- **Tian y Uchida (2015, Neuron 87, 1304-1316).** Lesión permanente de la habénula en ratones: se debilita la baja de la dopamina cuando falta el premio. Sin apagado transitorio ni simulación que compare los dos daños.

**El balance no cambia.** Siguen sin revisarse Scopus, Web of Science y Embase.
