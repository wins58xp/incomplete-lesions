# Anexo de «Lesiones incompletas que tuercen el mapa»

> El detalle completo de lo que resume [ARTICULO.md](ARTICULO.md). Las secciones y figuras llevan una A. Es la versión larga del texto del 24-12-2026. Las referencias que no están aquí están en el artículo.

## A0. Resumen

Para saber qué hace una región del cerebro se la lesiona y se mira qué se pierde. El análisis de Shapley por perturbaciones múltiples (MSA) mejora la lesión de a una, pero nadie sabe si sus mapas aciertan con pacientes reales, donde no se conoce la respuesta. Construimos un circuito artificial de 12 regiones, inspirado en el aprendizaje por dopamina, en el que cada región es un proceso independiente que solo se comunica por canales, y que aprende una tarea de anticipar un premio. Como el circuito se conoce entero, sirve de verdad de base. Corrimos cerca de 800.000 experimentos de lesión en 20 individuos, reproducibles bit a bit.

Con lesiones de todo o nada, la lesión de a una y el Shapley por región no ven a una población redundante de cuatro regiones de dopamina, aunque quitarlas juntas destruye la mitad de la conducta. Tratarla como grupo, o repartir el valor del grupo con el valor de Owen, la recupera. Esa redundancia depende de una decisión del modelo que suele pasar inadvertida: si la señal de la población se promedia, las cuatro son redundantes; si se suma, se complementan. No depende, en cambio, de que las cuatro digan lo mismo: si cada una lleva una parte distinta de la señal, perder una sigue casi sin verse en la conducta, aunque el valor aprendido se estropea.

Lo principal es lo que pasa con lesiones incompletas, que son las comunes en la clínica. Una región que falla a ratos (intermitente) puede dejar el circuito peor que si no existiera, y el mapa la sobrestima. Una región que queda debilitada (atenuada) es subestimada por el mapa, y puede quedar borrada del todo si las demás compensan aprendiendo. Repetimos lo segundo en un sistema distinto, una red de módulos con aprendizaje supervisado, donde un módulo imprescindible pasa de un valor de Shapley de 1,000 a 0,000 cuando se lo atenúa, en los 20 individuos. Si la lesión llega cuando ya no se aprende, lo que casi desaparece es la diferencia con la intermitente, no el error: el módulo conserva en promedio el 45 % de su valor, y queda borrado en 11 de 20. Y lo repetimos en un tercer sistema, una red actor-crítico entrenada sin papeles puestos a mano, con las dos reglas de aprendizaje; pero allí la atenuada esconde más que la intermitente solo mientras la red aprende a medias (60 % de la mejor ganancia): cuando la entrenamos bien (88 %), la diferencia desaparece con daño mediano o leve, porque las dos lesiones parciales esconden casi del todo a quien compensa, y reaparece con daño fuerte (1/4 de salud: 19 de 20 individuos). Para lo primero escribimos una teoría antes de correr: callar al que falla siempre está disponible, así que "peor que muerta" exige que el sistema no pueda callarlo o que aprenda persiguiendo su propia predicción. Las dos condiciones se confirmaron cambiando una sola cosa a la vez: con diferencias temporales, la región intermitente es peor que muerta en 20 de 20 individuos; si el valor aprende del premio que de verdad llegó (Monte Carlo), es mejor en 19 de 20, y no es efecto de la tasa de aprendizaje. Pero las diferencias temporales no bastan en general: en la red de módulos, con un módulo que se puede callar, aprender con diferencias temporales no lo deja peor que muerto, ni tampoco, en la ganancia, en el tercer sistema, donde ese error entrena a todos. Lo que decide es cuán limpia sale la muerte: con diferencias temporales, la muerta deja callado todo lo anterior, y con Monte Carlo, no (sección A5.8).

Las dos distorsiones son de distinto tipo. Si en vez de elegir un nivel de daño se recorre toda la salud, con el reparto de Aumann-Shapley, lo que esconde la atenuada reaparece; lo que infla la intermitente sigue inflado. Usar lesiones muy pequeñas, como se ha propuesto, no lo resuelve: en una red que sigue aprendiendo, un daño de 1/8 muestra a un módulo imprescindible en 100 de 100 individuos si lo hace fallar a ratos, y en ninguno si lo debilita.

En la conducta hay otra razón para que fallar a ratos sea peor que faltar. En 100 individuos nuevos, un actor que falla a ratos deja al circuito ganando menos que un actor muerto en los seis casos probados (de −0,051 a −0,076 después de 200 ensayos, sobre una ganancia de 0,84 a 0,85), en buena parte por unos pocos individuos que se hunden. El otro actor podría hacer todo el trabajo, pero aprende poco mientras su compañero resuelve. Eso ya se conoce en personas que trabajan con automatización; aquí lo resume una regla sin nada que ajustar: criarse T ensayos con un compañero que funciona una fracción q del tiempo equivale, más o menos, a criarse solo T(1 − q) ensayos. Vale de forma aproximada en el circuito y en un sistema mínimo, donde el daño desaparece si los dos comparten el crédito. Es una regla de la simulación, no de las personas: en los dos ensayos con ayuda dosificada más parecidos que encontramos, practicar con ayuda parte del tiempo fue mejor que practicar sin ella.

Por último, probamos la idea en datos de 226 pacientes con infarto cerebral. La predicción, escrita antes, era que un daño parcial costaría menos que su parte, como cuando lo dañado compensa. Salió lo contrario: cuesta más (exponente 0,42, IC 95 % 0,25 a 0,59, donde 0,25 es el menor valor probado; 1 sería proporcional).

El mapa por lesiones dice tanto de cómo falla la región y de cómo aprende el sistema como de lo que la región hace.

## A1. Introducción

### A1.1 Romper para entender

La forma más antigua de averiguar para qué sirve una parte del cerebro es ver qué se pierde cuando falta. Así se estudian desde hace más de un siglo los pacientes con infarto cerebral, y así se hace hoy en animales, con fármacos u optogenética. A diferencia de las imágenes de actividad, una lesión no dice qué región se activa durante una tarea sino cuál hace falta para hacerla. Casi siempre se lesiona de a una: si al quitar A se pierde la conducta X, A participa en X. El problema es que el cerebro es redundante: si dos regiones pueden hacer lo mismo, quitar cualquiera no cambia nada y el método concluye que ninguna sirve.

Keinan, Sandbank, Hilgetag, Meilijson y Ruppin (2004) propusieron el análisis de Shapley por perturbaciones múltiples (MSA): lesionar muchas combinaciones de regiones y repartir el efecto con el valor de Shapley de la teoría de juegos, que reparte de forma justa lo que gana un equipo entre sus jugadores. Se ha usado con pacientes con infarto (Toba y colegas, 2025) y en redes artificiales (Fakhar y Hilgetag, 2022; Dixit y colegas, 2025).

### A1.2 ¿Aciertan los mapas?

Con pacientes no se puede saber, porque nadie conoce la respuesta. Fakhar y Hilgetag (2022) lesionaron de forma exhaustiva una red artificial y mostraron que lesionar de a una da resultados sesgados. Zavaglia y colegas (2024) validaron métodos clínicos con una función asignada de antemano a una o dos regiones; las interacciones que probaron llegaban a dos regiones.

Este trabajo sigue esa línea con tres cosas que la hacen más dura y más cercana al cerebro: regiones que son procesos de verdad (una lesión es que el proceso no exista, y nadie le avisa al resto: lo descubre porque su canal llega cerrado), conducta que se aprende, y una población redundante de cuatro regiones. Y agrega lo que más falta en la literatura: lesiones incompletas. En la clínica, lo común es que una región quede dañada, no que desaparezca; y en los experimentos con animales, las inactivaciones son parciales o intermitentes. Una región dañada puede fallar a ratos, o seguir funcionando con menos unidades. Preguntamos si el mapa depende de cuál de las dos.

### A1.3 El circuito copia un hallazgo clásico

Schultz, Dayan y Montague (1997) mostraron que las neuronas de dopamina codifican el error de predicción de un algoritmo de aprendizaje por refuerzo, las diferencias temporales: al principio responden al premio, después a la señal que lo anuncia, y si el premio no llega su actividad cae justo a la hora en que debía llegar. Para eso el cerebro necesita saber la hora desde la señal; Takahashi y colegas (2016) mostraron que una lesión del estriado ventral borra la parte temporal de esa señal y deja la de cantidad. Nuestro circuito reproduce esa arquitectura en pequeño, así que lo que encontramos sobre sus mapas habla de un circuito que la neurociencia estudia de verdad.

## A2. Métodos

### A2.1 La tarea

Ensayos de 25 pasos. Una luz se prende en el paso 5 y queda prendida. Si el circuito "lame" en algún paso del 16 al 19, en el paso 20 llega un premio de 1,0; cada lamida cuesta 0,05. Como la luz sigue prendida después del premio, para lamer a tiempo hay que saber la hora.

### A2.2 Las regiones

| regiones | qué hacen |
|---|---|
| `reloj_luz`, `reloj_sonido` | convierten "la señal empezó hace k pasos" en una línea de tiempo (un vector de 25 con un 1 en la posición k) |
| `valor_1` a `valor_4` | cada una estima el premio que viene a partir de su parte de las dos líneas de tiempo, la de la luz y la del sonido (las posiciones j con j mod 4 igual a su número) y de la presencia de la luz; el valor total es la suma de las vivas; aprenden con diferencias temporales (tasa 0,1) |
| `dopamina_1` a `dopamina_4` | cada una calcula la sorpresa (premio + valor ahora − valor antes) más su propio ruido (±0,1); valor y actores aprenden del promedio de las vivas |
| `actor_1`, `actor_2` | deciden si lamer (sigmoide de pesos por percepción más sesgo) y aprenden como actor-crítico (tasa 0,5); el circuito lame si lame alguno |

Cada región es una tarea concurrente que solo se comunica por canales. Una región lesionada no se lanza; el proceso que arma los ensayos descubre cuáles faltan porque su canal de pulso llega cerrado. Todo está escrito en SCAR Nous, un lenguaje propio con tareas y canales, y compilado a C sin operaciones fusionadas, de modo que los resultados son idénticos bit a bit entre máquinas y, en las muestras, entre el intérprete y el binario. Cada experimento deja una huella de 64 bits.

### A2.3 Lesiones, momentos e individuos

- **Antes de aprender:** el circuito aprende 200 ensayos con la lesión puesta. **Después:** se entrena sano y la lesión se pone sobre lo aprendido, con 50 ensayos más.
- **Medidas (8):** ensayos hasta aprender, premios, lamidas fuera de hora, la caída de la sorpresa sin premio, la precisión temporal (esa caída dividida por todo lo que se mueve la sorpresa en el ensayo), la sorpresa con la luz, con un sonido nuevo, y la ganancia por ensayo (premios menos el costo de las lamidas).
- **Individuos:** 20 semillas. Un resultado es firme si tiene el mismo signo en los 20 y su media está a más de dos errores estándar de 0.
- **Comparaciones múltiples:** cada resultado tiene además una prueba del signo exacta y bilateral sobre los 20 individuos (con 20 de 20, p = 1,9 × 10⁻⁶), corregida con Holm-Bonferroni (α = 0,05) de dos formas: dentro de cada familia de resultados (cada mapa) y con las 6.649 celdas de todo el estudio juntas. Todos los resultados firmes sobreviven a las dos; los de 19 de 20 sobreviven solo dentro de su familia (`INVESTIGACION.md`, parte 7).

### A2.4 Lesiones incompletas

Con salud s de 4 niveles:

- **Intermitente:** la región participa en cada paso con probabilidad s/4, decidida por una función pura de (individuo, región, paso), sin tocar el azar de nadie. Cuando no participa, su salida falla.
- **Atenuada:** la región es una población a la que le quedan s de 4 unidades: funciona siempre, pero aporta s/4 y aprende con el gradiente de ese aporte.
- **Muerte en el ensayo k:** la región cierra sus canales en el ensayo k del aprendizaje.

Una regla de fondo, que encontramos al construirlo: una región aprende de una sorpresa solo si esa sorpresa se calculó con lo que ella hizo. La primera versión no la cumplía, y una región de valor intermitente terminaba con valores de 1,8 millones; quedó un control de estabilidad.

### A2.5 Análisis

Shapley exacto con las 4.096 combinaciones de las 12 regiones; la lesión de a una; Shapley con cuatro grupos como jugadores (relojes, valor, dopamina, actores); interacciones de Shapley entre grupos, entre parejas y de orden 4; y el valor de Owen, que reparte el valor de cada grupo entre sus regiones con los grupos como bloques. Para lesiones incompletas, el mapa parcial usa como jugador ausente a la región con salud 2/4 en vez de muerta.

### A2.6 El segundo sistema: una red de módulos

Para saber si lo que se ve en el circuito es propio del circuito, construimos otro sistema, distinto a propósito: seis módulos de 4 unidades tanh aprenden, con el error de cada ejemplo (sin premio ni sorpresa), la función y = sin(πa)·b + 0,8·tanh(2c) + 0,15·d. Cada módulo ve algunas entradas y tiene un papel puesto a mano: una pareja redundante (`par_1`, `par_2`, ven a y b), un especialista imprescindible (`fuerte`, el único que ve c), uno que aporta poco (`debil`, ve d), un comodín (`general`, ve a, b y d) y un vecino con actividad propia y fija que no aporta nada (`ruido`). Se corre sin y con normalización divisiva (Carandini y Heeger, 2012; cada unidad se divide por la actividad total de las presentes), con las tres formas de lesión y los dos momentos: 18.240 experimentos. Las predicciones (Q1–Q6) se escribieron antes de correr, y cada cambio al diseño hecho después de mirar la red sana o la muestra de un individuo quedó anotado con su razón (`INVESTIGACION.md`, parte 6, sección 10).

### A2.7 El tercer sistema: una red actor-crítico entrenada

Para saber si lo visto depende de que los sistemas estén hechos a mano, construimos un tercero sin papeles puestos a mano: 10 módulos de 6 unidades tanh, **todos con todas las entradas**, que aprenden como actor-crítico una tarea con 4 señales que anuncian premios de 1,0, 0,6, 0,3 o nada a 8, 11 y 14 pasos (hay que lamer en los 3 pasos anteriores; cada lamida cuesta 0,05). Las entradas son la señal, el tiempo desde la señal en 10 campanas gaussianas y si la red lamió en cada uno de los 3 pasos anteriores. El error de cada paso entrena al crítico, al actor y a todas las unidades; con TD el error es r + V(t+1) − V(t), y con MC, G(t) − V(t). Con 8.000 episodios, tasa 0,02 y el actor a la mitad de la velocidad del crítico (elegidos mirando solo redes sanas, antes de ninguna lesión), la red sana llega al 60 % de la mejor ganancia con las dos reglas. Los mapas de Shapley son exactos (1.024 combinaciones de los 10 módulos), con las tres formas de lesión, los dos momentos y las dos reglas: 245.760 experimentos. Las predicciones se escribieron antes de correr y los cambios hechos al ver la red sana quedaron anotados (`INVESTIGACION.md`, parte 9).

Como la red sana no llegaba al 80 % que pedía el control, repetimos la prueba principal con una versión mejor entrenada (`tercero2.scar`): el tiempo entra con un reloj por señal (las 10 campanas, una vez por cada señal, la representación clásica de los modelos de TD y dopamina; Schultz y colegas, 1997) y el actor aprende al doble de la velocidad del crítico, también elegido mirando solo redes sanas. Con MC llega al 88 % de la mejor ganancia; con TD no pasa del 77 % en lo que probamos, porque en algunos individuos la red deja de lamer para una señal y no vuelve a descubrir el premio, así que esta repetición es solo con MC: 122.880 experimentos (`INVESTIGACION.md`, parte 9, sección 12). Después agregamos dos niveles de daño, 1/4 y 3/4 de salud, a la misma red: 163.840 experimentos más (sección 13).

### A2.8 Actores que fallan a ratos

Las corridas anteriores sugerían que un actor intermitente también empeora la conducta (la ganancia), algo que no llegaba a ser firme en los 20 individuos. Como lo encontramos buscando entre muchas comparaciones, lo probamos con **100 individuos nuevos** (semillas 100 a 199): cada actor muerto o sano 1/4, 2/4 o 3/4 del tiempo, desde antes de aprender, con 200 y con 800 ensayos (1.800 corridas, contando las del circuito sano). Para saber por qué ocurre, otros 100 individuos (semillas 200 a 299) se criaron con un compañero que funcionaba 0, 1/4, 2/4, 3/4 o todo el tiempo; después se quitó al compañero, se detuvo el aprendizaje y se midió al otro actor solo. Aquí la significación es la prueba del signo sobre los 100 individuos con Holm dentro de esta familia, no la regla de 20 de 20, y estas pruebas no están entre las 6.649 celdas de la sección A2.3.

El **sistema mínimo** no tiene nada del circuito: cinco señales, cuatro acciones y una correcta por señal. Dos agentes eligen al azar según sus preferencias y hay premio si alguno acierta; cada uno aprende con la misma sorpresa aplicada a su propia acción. Uno de los dos funciona solo en una fracción q de los ensayos (2.000 individuos, de 50 a 12.800 ensayos). En el control, los dos comparten el crédito: aprenden como si ambos hubieran hecho la acción que ganó. Las predicciones se escribieron antes de correr (`INVESTIGACION.md`, partes 28 y 28 B).

### A2.9 Verificación

Todo cálculo largo tiene una referencia independiente: Owen, el análisis de lesiones parciales, el entrenamiento de la red de módulos y su análisis están reescritos en Python y coinciden (bit a bit en las huellas, o hasta el redondeo del CSV). Las corridas largas se hicieron en un PC (Ryzen 5 5600X) y se repitieron por partes en la nube con la misma huella. Los Shapley de cada mapa suman lo que va del sistema vacío al completo (eficiencia), con errores menores que 1e-13. Cada huella vale para una versión de SCAR: desde el commit `aefb08e` de scar-nous, la exponencial es propia de SCAR, con redondeo correcto, y los pesos cambian en sus últimos bits (las medidas no); las corridas hasta el tercer sistema bien entrenado se hicieron con la versión anterior, y la de los niveles de daño, con la nueva (`INVESTIGACION.md`, parte 9, sección 13). Las corridas de la sección A2.8 se hicieron solo en la nube, con SCAR 0.6.0, y guardan una huella por experimento; `repetir_actores.py` repite una muestra en pocos minutos y la compara línea por línea. El sistema mínimo está en C, y se repitió con otro programa y otro azar: 12 casos primero, con diferencias de hasta 0,004, y después los 69 de la regla, con el mismo error típico (0,063).

| corrida | experimentos | huella |
|---|---|---|
| todo o nada, 20 individuos | 163.840 | 15417289575478367850 |
| intermitentes, 20 individuos | 217.440 | 18390863751038845668 |
| atenuadas, 20 individuos | 215.840 | 11096472657912325524 |
| dopamina sumada, 20 individuos | 163.840 | 14007126937385208604 |
| red de módulos, 20 individuos | 18.240 | 1546395933863943128 |
| diferencias temporales contra Monte Carlo | 360 | 6330227093369277879 |
| red de módulos con TD y MC, 20 individuos | 10.720 | 15386673448290862625 |
| tercer sistema, 20 individuos | 245.760 | 14281241665172015275 |
| tercer sistema mejor entrenado (MC), 20 individuos | 122.880 | 5953024603653802290 |
| tercer sistema mejor entrenado, niveles 1/4 y 3/4 | 163.840 | 16379441116031965002 |
| red de módulos, salud en octavos, 20 individuos | 76.800 | 4373270343309694294 |
| dopamina con señales distintas, 20 individuos | 30.720 | 12726337402312494915 |

## A3. Resultados con lesiones de todo o nada

### A3.1 La población invisible

Quitar las cuatro dopamina juntas, antes de aprender, baja la ganancia entre 0,403 y 0,642 en los 20 individuos (media 0,512). Quitar una sola casi no la cambia, y la suma de los Shapley de las cuatro queda entre −0,088 y 0,010 (figura A1). Ni la lesión de a una ni Shapley por región ven a la población.

La razón se puede medir: de las 256 combinaciones de las otras ocho regiones, agregar las cuatro dopamina ayuda en 96, perjudica en 96 y no cambia nada en 64. Aprender sin reloj, o sin actores que sepan la hora, es peor que lamer al azar; Shapley promedia esos circuitos con los completos y la ayuda se cancela con el daño.

Tratada como un jugador, la población aparece: el Shapley del grupo dopamina es positivo en los 20 (0,083 a 0,193; media 0,131). El valor de Owen lo reparte entre las cuatro en partes casi iguales (0,032 a 0,033 de media, todas firmes), y las regiones firmes en la ganancia pasan de 3 a 7.

![Figura A1](figuras/figura_1.png)

**Figura A1.** Las cuatro dopamina, antes de aprender, en los 20 individuos (un punto por individuo; la raya es la media). La lesión del grupo destruye la mitad de la ganancia; la suma de los Shapley por región ve menos que nada; el Shapley del grupo, que es también la suma de los Owen de las cuatro, la recupera en parte. Fuente: `corrida_20/informe_20.txt` e `informe_grupos_20.txt`.

### A3.2 Una redundancia de orden 4

La interacción de las cuatro dopamina juntas es negativa en los 20 individuos (−0,037 a −0,185), pero la media de sus seis parejas queda entre −0,008 y 0,024. Un análisis de parejas, que es hasta donde llegan muchas validaciones, no la encuentra. Los dos actores, en cambio, se reemplazan de a pares (interacción −0,133 a −0,568), y la dopamina necesita a los relojes (0,292 a 0,448): aprender solo sirve si se sabe la hora.

### A3.3 El mapa acierta donde la verdad es clara

En la precisión temporal pesa más `valor_3` (Shapley 0,161 ± 0,011), la única región que ve el paso 19, del que depende la caída de la sorpresa; `valor_1` y `valor_2` le siguen (0,052), y `valor_4`, que ve el paso 20 donde el valor ya es casi 0, es la que menos pesa (0,016). Sin `reloj_luz`, la precisión cae a 0,003–0,133 (sana: 0,461–0,688).

### A3.4 Cuántos individuos hacen falta

Shapley es mucho más estable entre individuos que la lesión de a una (en la ganancia, la desviación de `actor_1` es 0,059 con Shapley y 0,181 con la lesión sola). Y con pocos individuos se ven cosas que no existen: antes de aprender, cinco papeles que eran firmes con cinco individuos (los de `valor_1` y `valor_4` en la ganancia, y los de tres dopamina en la precisión) se cayeron con veinte.

### A3.5 La redundancia depende de cómo se lee la población

En todo lo anterior, la sorpresa que llega a los que aprenden es el promedio de las dopamina vivas, así que una sola da la misma señal que cuatro. En el cerebro, lo que llega a los blancos de la dopamina se parece más a una suma. Probamos la suma dividida por 4, que con las cuatro vivas da exactamente lo mismo, de modo que el circuito sano es idéntico bit a bit (figura A2).

Con el promedio, una sola dopamina viva sostiene el 94–107 % de la ganancia de cuatro (según el individuo, en promedio de las cuatro; por separado, 93–117 %): la caída es de golpe. Con la suma, el 41–72 % (media 58 %; por separado, 32–76 %), por debajo del 93 % en los 20 individuos: la caída es gradual. La interacción de orden 4 tiende a cambiar de signo: positiva en 18 de 20 (media +0,098), contra −0,132 con el promedio; pero esa tendencia no sobrevive a la corrección por comparaciones múltiples (p = 4,0 × 10⁻⁴ sin corregir; 0,31 con Holm dentro de su familia). Lo firme es la caída gradual: las cuatro pasan de redundantes a complementarias en la ganancia. No cambian la lesión del grupo, su Shapley, ni que la dopamina necesite a los relojes. Las predicciones escritas antes (`INVESTIGACION.md`, parte 3) se cumplieron en parte: S3 y S5 sí, S1 en parte, S2 no, y S4 más allá de lo esperado.

![Figura A2](figuras/figura_2.png)

**Figura A2.** Ganancia media antes de aprender, con todo lo demás sano, según cuántas dopamina quedan vivas, con las dos lecturas (20 individuos y todas las combinaciones de cada número). Fuente: `corrida_20/resultados_semillas.csv` y `corrida_suma/resultados_semillas_suma.csv`.

### A3.6 Con señales distintas, la conducta sigue sin ver la pérdida

Las cuatro dopamina del circuito llevan la misma señal, y los registros muestran poblaciones que no. Probamos dos versiones mínimas de ideas publicadas. En la señal **por canal**, cada dopamina calcula la sorpresa con una sola región de valor, como en el error de predicción por rasgos (Lee y colegas, 2024). En la **asimétrica**, unas agrandan lo bueno y otras lo malo, como en la dopamina distribucional (Dabney y colegas, 2020). En las dos, el promedio de las cuatro es la sorpresa de siempre, así que el circuito sano aprende igual (ganancia 0,843 en los tres). Usamos 7 jugadores (las 4 dopamina y los otros tres grupos) y 30.720 experimentos; las predicciones se escribieron antes (`INVESTIGACION.md`, parte 14).

Esperábamos que la redundancia se debilitara, y casi no pasó. Por canal, perder una dopamina cuesta más que con señales iguales (17 de 20 individuos, p corregido 0,008), pero muy poco: la ganancia baja de 0,843 a 0,820, el 4 % de lo que cuesta perder las cuatro (figura A11a). La interacción de orden 4 no cambia (−0,111 contra −0,126; 10 de 20). Tampoco se cumplió que, después de aprender, perder una fuera peor que perder las cuatro en la conducta (10 de 20).

Por dentro es otra cosa (análisis posterior al resultado, sin corregir). Al perder una, la precisión temporal cae de 0,575 a 0,243, contra 0,560 con señales iguales (figura A11b); parte de esa caída es por construcción, porque a la señal que se mide le falta un canal. Y si la pérdida llega después de aprender, el error del valor pasa de 0,188 a 0,780, mientras que sin ninguna dopamina queda en 0,186 (figura A11c; 20 de 20): aprender de una señal incompleta estropea lo aprendido más que no aprender. La conducta no lo delata.

Con la señal asimétrica, perder una tampoco se nota (0,007), pero las cuatro dejan de ser copias: la interacción de orden 4 es positiva en 17 de 20, contra lo que predijimos. Importa cuál queda: con solo la más optimista la ganancia es 0,053, peor que sin ninguna (0,332), y con solo la más pesimista, 0,756.

![Figura A11](figuras/figura_11.png)

**Figura A11.** Lo que queda con 0 a 4 dopamina vivas y lo demás sano, con tres tipos de señal y la lectura promedio (punto: media de 20 individuos; barra: del menor al mayor). **a**, ganancia por ensayo, lesión antes de aprender. **b**, precisión temporal, lesión antes de aprender. **c**, error del valor (escala logarítmica), lesión después de aprender. Fuente: `senales_individuos.csv`.

## A4. Resultados con lesiones incompletas

### A4.1 Una región que falla a ratos puede dañar más que una que falta

`valor_4` intermitente a 2/4 deja la precisión temporal en 0,233; muerta, en 0,396. Es peor a medias en los 20 individuos (diferencia −0,163, firme). Es justamente la región cuyo trabajo de verdad es menor: cuando funciona casi no aporta, y cuando funciona a ratos mete saltos en la sorpresa de todos. Con lesiones intermitentes, el mapa la sobrestima: su Shapley en la precisión sube de 0,016 a 0,084. La región que sí hace falta, `valor_3`, es al revés: muerta es peor que a medias, en los 20. En las otras dos, `valor_1` y `valor_2`, la tendencia es la de `valor_4`, pero no es firme (17 y 15 de 20). O sea que en esta medida el resultado vale para una de las cuatro regiones de valor, no para cualquiera que falle. En la conducta aparece en los actores, por otra razón (sección A5.6).

### A4.2 La forma de la lesión decide la dirección

Con la misma región a 2/4 atenuada (funciona siempre, con la mitad de sus unidades), la precisión queda en 0,499: mejor que muerta en los 20 individuos (+0,103) y mejor que intermitente en los 20 (+0,266) (figura A3). No es la debilidad lo que daña, son los huecos.

Pero la atenuada tuerce el mapa en la dirección contraria (en el conjunto de las regiones de valor, no en cada una: la tabla completa está en la sección 3.1 del artículo): el Shapley de `valor_3` en la precisión baja de 0,161 a 0,014 y deja de ser firme, porque a 2/4 la región aprende pesos más grandes y compensa (la precisión casi no cambia: 0,556 contra 0,575); recién a 0/4 cae a 0,023. La intermitente sobrestima a la región que estorba cuando falla; la atenuada subestima a la que hace falta pero puede compensar.

![Figura A3](figuras/figura_3.png)

**Figura A3.** Precisión temporal con `valor_4` sana, muerta, intermitente a 2/4 y atenuada a 2/4, lesión antes de aprender (media de 20 individuos). Fuente: `INVESTIGACION.md`, parte 4, secciones 9 y 10.6.

### A4.3 Cuándo ocurre la lesión

Si `actor_1` falta desde el principio, `actor_2` aprende la tarea y la ganancia queda en 0,831. Si `actor_1` muere en el ensayo 150, queda en 0,466: peor en 19 de 20 individuos y mejor en ninguno, con un empate (−0,365; sobrevive a la corrección aun con todas las celdas juntas). El otro actor nunca aprendió porque no le hacía falta; la sección A5.6 muestra que eso mismo pasa, a medias, cuando el compañero falla a ratos. Es la forma más simple de una idea conocida en neurología: la misma lesión no tiene las mismas consecuencias según cuándo ocurre. La dopamina, en cambio, deja de hacer falta antes de terminar de aprender: si muere en el ensayo 150 se recupera el 94 % de la ganancia.

### A4.4 En un sistema distinto, la atenuada vuelve a esconder a quien compensa

En la red de módulos, `fuerte` es el único que ve c: muerto, su Shapley en la precisión en c es 1,000. Atenuado a 2/4, es 0,000, en los 20 individuos y en las dos variantes; intermitente, 0,504 (figura A4). La predicción Q1 (la razón entre el mapa atenuado y el de todo o nada, menos la del intermitente, negativa y firme antes de aprender) se cumplió: −0,504 y −0,503, negativa en los 20 de cada variante.

La teoría decía que esa diferencia necesita que el resto siga aprendiendo después de la lesión. Q2 lo confirma: si la lesión llega cuando ya no se aprende, la diferencia baja a −0,032 y −0,093 y deja de ser firme. Pero lo que desaparece es la diferencia con la intermitente, no el error (visto al revisar el texto; `INVESTIGACION.md`, parte 31): sin normalización y sin aprendizaje, `fuerte` atenuado conserva en promedio el 45 % de su Shapley de todo o nada, y el intermitente, el 49 %. El 45 % es un promedio de casos muy distintos: 0 en 11 de 20 individuos, donde dos de las cuatro unidades bastan, y de 0,71 a 1,41 en los otros 9.

![Figura A4](figuras/figura_4.png)

**Figura A4.** Red de módulos, sin normalización: Shapley de `fuerte` en la precisión en c, con los tres mapas, cuando la lesión se pone antes de aprender y después de aprender (media de 20 individuos). Fuente: `corrida_modulos/modulos_shapley.csv`.

En la misma red, la otra mitad no se reprodujo: con normalización divisiva, `ruido` intermitente no deja la red peor que muerto (peor en 15 de 20, con una mediana de 3 diezmilésimas, no firme; la media es +0,004 por un solo individuo; Q4b), ni el mapa intermitente lo sobrestima (Q5). La pareja redundante se comporta como se esperaba (interacción −0,320, negativa en los 20; Q6).

### A4.5 En una red entrenada sin papeles, la atenuada vuelve a esconder a quien compensa

En el tercer sistema, nadie decidió qué hace cada módulo. Aun así, antes de aprender, el mapa atenuado queda por debajo del intermitente en proporción al de todo o nada ((Σφ_aten − Σφ_inter) / Σφ_todo, sobre los módulos que aportan): −0,53 con TD (negativa en 20 de 20; p corregido 1 × 10⁻⁵) y −0,10 con MC (19 de 20; p corregido 2 × 10⁻⁴). Si la lesión llega cuando ya no se aprende, la diferencia desaparece con las dos reglas (+0,01 y +0,03). Es la misma firma que en la red de módulos: para que la atenuada esconda más que la intermitente, hace falta que el resto siga aprendiendo. El error, en cambio, no desaparece: sin aprendizaje, la atenuada les deja 0,29 con TD y 0,33 con MC, y la intermitente 0,28 y 0,30, y con la atenuada quedan por debajo de su valor en los 20 individuos con las dos reglas. Con TD, la atenuada los esconde incluso más sin aprendizaje que con él (0,29 contra 0,47). (La corrida se hizo en el PC; el análisis rehecho en Python desde sus archivos da los mismos números, y 20 de sus experimentos, recalculados en la nube, dan las mismas huellas.)

Con la red mejor entrenada, en cambio, la predicción no se cumple: antes de aprender, la misma cantidad vale −0,015, negativa solo en 12 de 20 individuos (p 0,50). La razón se ve en la figura A7: con una red que aprende bien, **las dos** lesiones parciales esconden casi del todo a quien compensa (la intermitente le deja 0,02 de su Shapley de todo o nada y la atenuada 0,00), así que no queda diferencia que medir. Lo que en la fase anterior separaba a la atenuada de la intermitente dependía de que la red aprendiera a medias. Con esta red, el mapa intermitente subestima también, levemente, a los 3 módulos que menos aportan (−0,031, en 20 de 20; p corregido 6 × 10⁻⁶), y ningún módulo intermitente es peor que muerto. (Corrida en el PC; el análisis en Python da los mismos números y 10 experimentos al azar, recalculados en la nube, las mismas huellas.)

¿Depende de cuánto daño hay? Con la misma red bien entrenada, repetimos los mapas parciales a 1/4 de salud (daño fuerte: el módulo atenuado conserva 1 de sus 6 unidades; el intermitente está entero en un cuarto de los pasos) y a 3/4 (daño leve). Con daño fuerte, la atenuada vuelve a esconder a quien compensa: −0,24, negativa en 19 de 20 individuos (p corregido 8 × 10⁻⁵). Con daño leve, no (+0,02; 13 de 20). La diferencia entre los dos niveles es negativa en los 20 individuos (figura A8): el efecto crece con el daño. Así, en el tercer sistema, lo que hace la atenuada depende de dos cosas: cuánto daño hay y cuánto puede aprender el resto. (El análisis en Python da los mismos números, y 10 experimentos al azar, recalculados en la nube con la misma versión de SCAR, las mismas huellas.)

![Figura A8](figuras/figura_8.png)

**Figura A8.** El tercer sistema bien entrenado con tres niveles de daño. Para cada individuo (líneas grises) y en promedio (azul), (Σφ_aten − Σφ_inter) / Σφ_todo sobre los módulos que aportan, antes de aprender. Con daño fuerte (1/4) es negativa en 19 de 20; con daño mediano y leve, ronda el cero. Fuentes: `corrida_tercero2/tercero2_resultados.csv` y `tercero2_niveles_resultados.csv`.

La figura A7 pone los tres sistemas lado a lado con la misma escala: qué parte de su Shapley de todo o nada le queda en el mapa a quien compensa (`valor_3` en la precisión del circuito, `fuerte` en la red de módulos, los módulos que aportan en el tercer sistema). Antes de aprender, la atenuada le deja menos que la intermitente en los tres: 0,09 contra 0,66 en el circuito, 0,00 contra 0,50 en la red de módulos, 0,47 contra 1,01 con TD y −0,06 contra 0,04 con MC; con el tercer sistema bien entrenado, las dos le dejan casi nada (0,00 y 0,02). Después de aprender, la diferencia desaparece en los dos sistemas que ya no aprenden con la lesión puesta, y se mantiene en el circuito (0,34 contra 0,88), que sí sigue aprendiendo 50 ensayos con ella. La teoría predecía esa diferencia, no todo el error: que el resto aprenda alrededor de la lesión explica por qué la atenuada esconde más que la intermitente, pero sin aprendizaje las dos siguen dejando a quien compensa muy por debajo de su valor (0,45 y 0,49 en la red de módulos; 0,29 y 0,28 con TD; 0,33 y 0,30 con MC; 0,21 y 0,23 con el tercer sistema bien entrenado).

![Figura A7](figuras/figura_7.png)

**Figura A7.** La atenuada y la intermitente en los tres sistemas. Para cada uno, el Shapley de quien compensa con la lesión intermitente y con la atenuada (ambas a 2/4), dividido por su Shapley de todo o nada de cada individuo (la línea punteada, 1); en el tercer sistema, la suma de los módulos que aportan. Punto: media de 20 individuos; barra: del menor al mayor. Fuentes: `corrida_20/shapley_semillas.csv`, `corrida_parciales/` y `corrida_atenuadas/analisis_parciales.csv`, `corrida_modulos/modulos_shapley.csv` (sin normalización), `corrida_tercero/tercero_shapley.csv` y `corrida_tercero2/tercero2_shapley.csv` (el bien entrenado).

### A4.6 Con salud continua, una distorsión se corrige y la otra no

Los mapas parciales anteriores dependen de haber elegido 2/4. El reparto de Aumann y Shapley (1974) evita la elección: integra lo que aporta cada región mientras todas se deterioran juntas, de sanas a muertas. Lo calculamos por tramos: en cada uno, el Shapley exacto entre su nivel de abajo y el de arriba. Con un tramo es el Shapley de siempre; con cualquier número suma lo mismo. En el circuito usamos las rejillas ya corridas (cuartos de salud, las 4 regiones de valor con el resto sano) y en la red de módulos, 76.800 experimentos nuevos en octavos. Las predicciones se escribieron antes (`INVESTIGACION.md`, parte 13).

Con la atenuada, `valor_3` recupera su valor en la precisión temporal: 0,359, contra 0,366 con todo o nada y 0,006 a 2/4 (figura A10a; 20 de 20 individuos, p corregido 6 × 10⁻⁶). En la red de módulos, a `fuerte` le basta un octavo de salud para hacer todo su trabajo: el 100 % de su valor está bajo ese nivel, mientras que con la intermitente se reparte parejo (figura A10c). Cualquier mapa hecho a un nivel intermedio lo daría por inútil.

Con la intermitente esperábamos algo parecido y no pasó: a `valor_4`, que casi no hace falta, el reparto continuo le da 0,088 y el mapa a 2/4, 0,121 (menor en 12 de 20; p 0,50), contra −0,017 con todo o nada (figura A10b). Los huecos dañan en todo el recorrido, y promediar niveles no los quita. Hay un caso en que sí se sabe que desaparecen: si ya no se aprende, el reparto continuo de la intermitente es el valor de Shapley en la precisión total, porque la precisión esperada es la extensión multilineal del juego (Owen, 1972). En ese caso el método no agrega ninguna distorsión.

![Figura A10](figuras/figura_10.png)

**Figura A10.** Lesión antes de aprender, 20 individuos. **a** y **b**, circuito: Shapley de `valor_3` y `valor_4` en la precisión temporal, en el juego de las 4 regiones de valor, con todo o nada (línea punteada: su media), a 2/4 y con salud continua (4 tramos). **c**, red de módulos: cuánto del valor de `fuerte` en la precisión en c está en cada octavo de salud (punto: media; barra: del menor al mayor). Fuente: `continua_individuos.csv`.

El reparto continuo no es por eso "el verdadero". Responde qué aporta cada región mientras todo se deteriora, no qué pasa si falta una. En la red de módulos ya entrenada, donde quitar la mitad de las unidades de todos es, en promedio, peor que no tener ninguna (precisión −0,62 contra 0,00; peor en 13 de 20), los dos mapas difieren mucho.

### A4.7 Lesionar muy poco no siempre muestra la red intacta

Para ver qué hace cada parte en la red intacta se ha propuesto lesionar muy poco (Keinan, Meilijson y Ruppin, 2003), en redes que no aprenden después. Lo probamos en la red de módulos con 100 individuos nuevos: se entrena sana, se daña, y o ya no aprende o sigue aprendiendo otros 20.000 pasos. Usamos su método, el análisis de contribución funcional, y Shapley. Su lesión, llevada a módulos, es que el módulo se equivoque a ratos: con probabilidad λ entrega lo que diría para otro ejemplo. Un mapa delata a `fuerte`, que nadie puede reemplazar, si le da al menos la mitad de la parte que recibe con lesiones de todo o nada y si la precisión varía al menos 0,005 entre las 64 combinaciones. El criterio y las predicciones se escribieron antes (`INVESTIGACION.md`, parte 30). Esta es la cuenta de individuos en que su método delata a `fuerte` con el daño más chico, λ = 1/8:

| daño de 1/8, 100 individuos | ya no aprende | sigue aprendiendo |
|---|---|---|
| se equivoca a ratos | 60 | 100 |
| se calla a ratos | 53 | 100 |
| debilitado, pierde unidades | 21 | 0 |
| debilitado, todas rinden menos | 90 | 0 |

Con aprendizaje, la forma del daño lo decide todo. Si el módulo se equivoca o se calla a ratos, la lesión pequeña funciona mejor que sin aprendizaje: lo delata en los 100. Si queda debilitado, no lo delata en ninguno, porque el resto se ajusta y la precisión casi no varía (0,0003 entre la mejor y la peor combinación). Shapley da lo mismo: 100 y 0. Eran las predicciones principales. También se repite lo que ellos vieron: mientras menor la lesión, mejor predice el método (100 de 100).

Dos cosas no salieron como esperábamos. Sin aprendizaje, la lesión de ellos delata a `fuerte` en solo 60 de 100, y no en una mayoría clara (p corregido 0,057); con Shapley, en 26. Esa cuenta depende de cómo se ajuste el método: reescrito con otra curva y otra búsqueda (`cotejo_contribucion.py`), las cuatro filas sin aprendizaje dan 77, 68, 19 y 92, y con 77 la predicción se habría cumplido; las cuatro con aprendizaje dan lo mismo, 100, 100, 0 y 0. La razón, vista después: la pareja redundante recibe con esa lesión el doble que con todo o nada (0,28 contra 0,14 y 0,12, medianas). Además, quitar unidades en orden esconde a `fuerte` en la mayoría aun sin aprendizaje, porque un daño pequeño toca solo su última unidad. Por eso agregamos después la última fila, donde todas las unidades rinden menos: ahí el contraste, 90 contra 0, es del aprendizaje.

Una parte es aritmética. Si todas las unidades rinden una fracción q, falta 1 − q de la respuesta y el error al cuadrado crece en (1 − q)². Sin aprendizaje, con todos los módulos dañados así, la pérdida es 0,2499 de la total con la mitad del daño y 0,0156 con 1/8 (medianas de 100 individuos; la cuenta da 0,25 y 0,0156). No vale si se quitan unidades enteras: perder la mitad de las de todos cuesta 1,45 veces lo que cuesta perderlas todas (mediana), porque estaban ajustadas entre sí (`INVESTIGACION.md`, parte 33).

### A4.8 En pacientes, el daño parcial cuesta más que su parte

¿Se ve en pacientes la firma de la atenuada? Usamos el Aphasia Recovery Cohort (Gibson y colegas, 2024): 226 personas con infarto izquierdo, casi todas crónicas (mediana de 721 días), con la fracción dañada de 12 territorios arteriales y su WAB-AQ, un puntaje de lenguaje de 0 a 100. Comparar un mapa con lesión completa contra uno con la fracción típica no sirve por sí solo: con una pérdida proporcional al daño ya serían distintos, por aritmética. La pregunta es si la pérdida es proporcional: WAB = a + b·edad − Σ βᵢxᵢ^γ, con βᵢ ≥ 0. Si lo dañado compensa, γ > 1. El diseño y las predicciones se escribieron antes de cruzar las lesiones con el puntaje (`INVESTIGACION.md`, parte 12).

La predicción no se cumplió. El exponente es 0,42 (IC 95 % 0,25 a 0,59, donde 0,25 es el menor valor de la rejilla; con una que baja hasta 0,05, el exponente es 0,45 y el IC, 0,15 a 0,60, con 400 remuestreos, `cotejo_pacientes.py`; p 0,008 contra simulaciones con γ = 1 y las mismas lesiones; 0,016 corregido): con él, dañar un cuarto de un territorio cuesta el 56 % de lo que cuesta perderlo entero, y el mapa parcial suma 2,15 veces lo que daría la proporción (figura A9). El modelo predice fuera de muestra (R² 0,50, contra 0,43 con edad y volumen de la lesión). La dirección se mantiene sin la restricción de signo, con una salida logística y, en un análisis posterior al resultado, sin el cuarto de lesiones más chicas. La segunda predicción, sobre la ínsula sola, tampoco se cumplió, pero sus pendientes no se separan bien de las de sus vecinos y no la interpretamos.

![Figura A9](figuras/figura_9.png)

**Figura A9.** Datos de 226 pacientes. **a**, ajuste según el exponente γ; el punto es el mejor, con su IC 95 % (2.000 remuestreos de pacientes), y la banda, donde caería el 95 % de los estimados si la pérdida fuera proporcional (2.000 simulaciones). **b**, Shapley de cada territorio con su daño parcial típico, contra lo que valdría si la pérdida fuera proporcional; no se dibujan los 5 territorios con valor 0. Fuentes: `datos_reales_perfil.csv` y `datos_reales.csv`.

Lo que se sostiene es la forma de la pérdida, no el orden de los territorios: se dañan juntos, y solo 3 de los 12 tienen un intervalo que no llega a 0. El mapa de lesión completa es además una extrapolación, porque solo la ínsula aparece dañada por entero.

## A5. Cuándo una región que falla a ratos deja peor que muerta

### A5.1 La teoría

Si un módulo falla a ratos, un sistema que aprende siempre tiene una salida: callarlo, que su aporte sea 0 cuando está. Callado, un módulo intermitente es igual a uno muerto. Entonces, si el aprendizaje encuentra lo mejor que puede hacer, lo intermitente no puede terminar peor que lo muerto. El argumento descansa en cuatro supuestos, y "peor que muerto" solo puede aparecer si se rompe alguno:

1. que el módulo se pueda callar;
2. que el aprendizaje baje un error fijo (las diferencias temporales no lo hacen: su objetivo es su propia predicción del paso siguiente, que se mueve con el módulo que falla; que su actualización no es el gradiente de ningún objetivo fijo es conocido: Baird, 1995; Tsitsiklis y Van Roy, 1997);
3. que se mida lo mismo que se aprende;
4. que haya alcanzado el tiempo para aprender. Este no estaba en la teoría que escribimos antes de las pruebas 1 a 4: lo agregamos después, y lo tratan las secciones A5.6 y A5.7.

Una consecuencia inmediata: después de aprender, si ya no se aprende, un módulo intermitente nunca puede dejar el error cuadrático peor que muerto, porque cada ejemplo ve o el sistema sano o el sistema sin él, y el error medio es una mezcla de los dos. Así fue en la red de módulos: en la precisión total, ningún módulo intermitente quedó peor que muerto, en ningún momento; en las medidas de una parte, que no son el error que se aprende, sí hubo casos (supuesto 3).

### A5.2 Prueba 1: que no se pueda callar

En la red de módulos fijamos el peso de salida de `ruido`, cuya actividad ya era fija, de modo que no se puede callar. Si c es lo que suma a la salida cuando está, la teoría predice, sin ajustar nada, que intermitente a 2/4 baje la precisión en q(1−q)c²/var(y), con q = 1/2.

Con el peso fijo, intermitente fue peor que muerto en 19 de 20 individuos (con el peso libre, en 12 de 20, mediana 0); eso sobrevive a la corrección dentro de su familia, pero no con todas las celdas juntas. El que falta es el individuo donde `ruido` casi no suma nada (c = −0,001), donde la teoría predice 0 y se midió 0,000 (a tres decimales). Lo medido sigue a lo predicho con pendiente 1,05 y un error absoluto máximo de 0,0022 (figura A5). Las dos predicciones, tal como se escribieron (firme en los 20, y error relativo bajo 20 % en cada individuo), no se cumplen: los criterios no contemplaban un individuo con c ≈ 0. Lo dejamos así y cambiamos la regla para lo que siguió: cuando un efecto depende de un tamaño que puede ser 0, el criterio se escribe sobre el tamaño.

![Figura A5](figuras/figura_5.png)

**Figura A5.** Prueba 1: diferencia en la precisión total entre `ruido` intermitente a 2/4 y muerto, con su peso de salida fijo, contra lo que predice la fórmula, en los 20 individuos. Fuente: `corrida_peor/callar_20.txt` (3 decimales).

### A5.3 Prueba 2: diferencias temporales contra Monte Carlo

En el circuito cambiamos una sola cosa: cómo aprenden las regiones de valor. Con Monte Carlo, el objetivo del valor de cada paso es el premio que de verdad llegó desde ese paso hasta el final del ensayo; eso sí baja un error fijo. La dopamina, la sorpresa y los actores no cambian, y lo que se mide sigue siendo la forma de la sorpresa en el tiempo, que no es lo que Monte Carlo aprende. Así, el resultado separa el supuesto 2 del 3. Con la tasa de las diferencias temporales (0,1), el circuito sano con Monte Carlo se disparaba; la tasa (0,02) se eligió mirando solo el circuito sano, por su menor error del valor.

| `valor_4` a 2/4 intermitente menos muerta | diferencias temporales | Monte Carlo |
|---|---|---|
| precisión temporal | −0,163, peor en 20 de 20 (firme) | +0,161, mejor en 19 de 20 (sobrevive solo dentro de su familia) |
| error del valor | −0,095 | −0,015 |

Con Monte Carlo el efecto no solo desaparece: se da vuelta (figura A6). Las otras tres regiones de valor también son mejores intermitentes que muertas con Monte Carlo. Como Monte Carlo usa una tasa más chica, agregamos un control después de ver el resultado: con diferencias temporales y la misma tasa de 0,02, `valor_4` intermitente sigue peor que muerta en los 20 (−0,069). Es la regla, no la tasa. El supuesto 3 solo no alcanza: con Monte Carlo se sigue midiendo algo que no se aprende, y no hay efecto.

![Figura A6](figuras/figura_6.png)

**Figura A6.** Prueba 2: diferencia en la precisión temporal entre `valor_4` intermitente a 2/4 y muerta, con el valor aprendiendo por diferencias temporales (con su tasa y con la de Monte Carlo) y por Monte Carlo (media y rango de 20 individuos). Fuente: `corrida_peor/peor_20.txt` y `peor_tasa_20.txt`.

### A5.4 Prueba 3: diferencias temporales en la red de módulos

Para ver si las diferencias temporales bastan en otro sistema, la red de módulos (variante sin normalización) aprendió una tarea con tiempo, cambiando solo de dónde sale el objetivo: episodios de 5 pasos con la misma entrada y el premio y(a, b, c, d) al final; con TD, el objetivo de cada paso es la predicción del paso siguiente, y con MC, el premio. Los dos usan la misma tasa (0,1), elegida mirando solo la red sana; con ninguna tasa la red sana con TD llega a 0,9 en los 20 individuos (la menor queda en 0,855), y se informa así. Las predicciones se escribieron antes de correr (`INVESTIGACION.md`, parte 8); son 10.720 experimentos, con una referencia en Python que da las mismas huellas.

Con TD, `ruido` intermitente a 2/4 **no** deja la red peor que muerto: la diferencia es −0,0001 (negativa en 15 de 20; p corregido 0,083). La predicción principal no se cumple. Lo que sí se repite, en pequeño, es que la regla cambia la dirección en que se equivoca el mapa intermitente con la pieza que no aporta: con TD, su Shapley intermitente queda por encima del de todo o nada (+0,007, en 16 de 20), y con MC, por debajo (−0,020, en 16 de 20); las dos pasan la corrección por muy poco (p corregido 0,047). Después de aprender, ningún módulo intermitente es peor que muerto, con ninguna regla, como dice la teoría.

Así, en el circuito las diferencias temporales son necesarias (con MC el efecto se da vuelta), pero no son suficientes en general. Una diferencia entre los dos sistemas, que no probamos, es que en el circuito el error de TD es la señal de aprendizaje de todos (la sorpresa de la dopamina, que también usan los actores), mientras que en la red de módulos solo mueve la predicción de la salida y el módulo se puede callar.

### A5.5 Prueba 4: TD que entrena a todos, en el tercer sistema

En el tercer sistema, el error de TD es la señal de aprendizaje de todos, como la sorpresa de la dopamina en el circuito. Si eso fuera lo que faltaba en la red de módulos, aquí debería aparecer "peor que muerto" con TD. No aparece: en los 3 módulos que menos aportan, la diferencia entre intermitente y muerto es +0,0005 con TD (p corregido 0,82) y −0,002 con MC (0,53). El mapa intermitente vuelve a equivocarse en direcciones distintas según la regla con esos módulos: con MC los subestima, de forma firme (−0,018, en 20 de 20; p corregido 1 × 10⁻⁵), y con TD queda apenas por encima (+0,004, en 15 de 20; no sobrevive a la corrección). Después de aprender, ningún módulo intermitente es peor que muerto.

Así, "peor que muerta" es un fenómeno real del circuito, para el que las diferencias temporales son necesarias (prueba 2), pero ni TD solo (prueba 3) ni TD entrenando a todos (prueba 4) lo producen en los otros dos sistemas, medidos en el error o en la ganancia. Qué más hace falta lo trata la sección A5.8.

### A5.6 En la conducta: un compañero que falla a ratos es peor que uno que falta

Todo lo anterior mide la precisión temporal, que es la forma de una señal. En la ganancia, que es la conducta, las regiones de valor no muestran nada parecido, pero los actores sí. En 100 individuos nuevos, el circuito gana menos con un actor intermitente que con ese actor muerto en los seis casos (figura A12a):

| el actor funciona | `actor_1`, 200 ensayos | `actor_2`, 200 | `actor_1`, 800 ensayos | `actor_2`, 800 |
|---|---|---|---|---|
| 1/4 del tiempo | −0,051 (92) | −0,053 (91) | −0,009 (72) | −0,005 (73) |
| 2/4 | −0,072 (93) | −0,076 (91) | −0,024 (78) | −0,030 (76) |
| 3/4 | −0,068 (87) | −0,063 (94) | −0,056 (84) | −0,050 (81) |

Entre paréntesis, en cuántos de los 100 es peor; todos los p corregidos están por debajo de 1 × 10⁻¹². Como referencia, el circuito gana 0,840 sano y 0,854 u 0,842 con un actor muerto: los dos hacen lo mismo y uno basta. Con cuatro veces más ensayos, el daño medio baja de −0,064 a −0,029, y no de forma pareja (esto lo vimos después): casi desaparece si el actor falla casi siempre y casi no baja si falla poco.

El efecto es común pero chico en la mayoría, y grande en unos pocos. Con 200 ensayos, la mediana va de −0,017 a −0,050, y entre 2 y 11 de los 100 pierden más de 0,3; con 800, la mediana no pasa de −0,005.

La causa se ve al medir solo al actor sano (figura A12b). Cuanto menos fallaba el compañero con que se crió, peor lo hace sin él, sin excepción en los dos actores: con 800 ensayos y sin `actor_1`, su ganancia es 0,925 si se crió solo, 0,924, 0,904 y 0,736 si el compañero funcionaba 1/4, 2/4 y 3/4 del tiempo, y 0,401 si funcionaba siempre. Era la predicción que podía tumbar la explicación. La otra, que en cada uno de los 12 casos intermitentes quedara peor que el criado solo, se cumplió en 11. No es que el que falla estorbe: es que, cuando está, resuelve, y el otro aprende poco. Si falta siempre, el otro aprende a hacerlo todo; si no falla nunca, nadie nota lo que el otro no sabe. Lo peor está en el medio.

### A5.7 Una regla sin nada que ajustar, y hasta dónde llega

Si el actor sano solo recibe lecciones útiles cuando el otro falta, en T ensayos tiene T(1 − q). Sea g(T) lo que gana, a solas, un actor criado solo T ensayos. La regla dice que el criado con un compañero que funciona una fracción q del tiempo gana, a solas, g(T(1 − q)), y que el daño frente a un compañero ausente es (1 − q)·[g(T) − g(T(1 − q))]. Como g se mide aparte, no hay nada que ajustar.

- **En el circuito**, la raíz del error cuadrático medio es 0,059 en los 12 casos (el criterio escrito antes era 0,10 o menos). Acierta con 1/4 y 2/4; con 3/4 se equivoca más, hacia abajo con 200 ensayos (0,491 contra 0,610 en el peor caso) y hacia arriba con 800 (0,866 contra 0,780).
- **En el sistema mínimo**, es 0,063 en 69 casos, pero casi siempre se queda corta (en promedio 0,034 y como máximo 0,206): algo se aprende también cuando el otro está. La regla es más un piso que una igualdad.
- **El peor compañero cambia con lo aprendido** (figura A12c). En el sistema mínimo funciona cerca de la mitad del tiempo con 100 ensayos (50 % en esta corrida y 40 % al repetirla con otro azar), el 70 % con 200, el 80 % con 400, el 90 % con 800 y el 95 % con 1.600 y 3.200. A la larga, el más dañino es el que casi no falla. Las dos predicciones sobre esto no se cumplieron como estaban escritas, porque pedían verlo en todos los plazos: con 50 ensayos no se distingue ningún daño, y desde 6.400 ya no hay daño que medir. Además el daño en este sistema es chico: 0,015 de premio como máximo.
- **La causa es el crédito.** Si los dos agentes comparten el crédito de la acción que ganó, el daño desaparece (menos de 0,001).

![Figura A12](figuras/figura_12.png)

**Figura A12.** Compañeros que fallan a ratos. **a**, circuito: ganancia con un actor intermitente menos la ganancia con ese actor muerto, lesión antes de aprender (promedio de los dos actores en 100 individuos; barra: IC 95 % de la media). **b**, circuito: ganancia del actor sano a solas; en gris, criado solo durante T ensayos; en color, criado con un compañero intermitente y puesto en T(1 − q) (100 individuos; barra: IC 95 %). Si la regla fuera exacta, los puntos caerían sobre la línea. **c**, sistema mínimo: premio de los dos juntos menos el de uno solo, según cuánto funciona el otro; el símbolo marca al compañero más dañino (media de 2.000 individuos; la línea de 100 ensayos sigue fuera del cuadro). Fuentes: `corrida_actores/` y `corrida_redundantes/informe_regla.txt`.

**No vale para las personas en general.** La regla supone que nada se aprende mientras el otro resuelve. Buscamos casos reales que pudieran contradecirla, y los más parecidos lo hacen. En 25 niños con parálisis cerebral que practicaron con una mano que los guiaba en el 0, 25, 50, 75 o 100 % de los intentos, la regla habría dicho que lo mejor era 0 % y que cada dosis más alta sería peor (Nobari y colegas, 2021). Cuatro días después, y sin ayuda, el grupo de 75 % cometió menos errores (8,45) que los de 0 % (11,11), 25 % (11,71) y 100 % (11,93). No se distinguió del de 50 % (9,71; p 0,57), y los otros grupos no se distinguieron entre sí. Que la ayuda permanente no enseñe más que ninguna sí cabe en la idea general; que la de tres de cada cuatro veces enseñe más, no. Son cinco niños por grupo, con una potencia estadística del 62 % según sus autores. En golf con un brazo robótico, mejoró el grupo guiado en la mitad de los golpes y no el que practicó sin guía (Bested y colegas, 2019). A las personas la ayuda muchas veces les enseña. En un colegio, en cambio, una inteligencia artificial que daba respuestas sí empeoró el rendimiento al quitarla (17 % menos en un examen hecho en la misma clase; Bastani y colegas, 2025), lo que va en la dirección de la regla. Pero otra versión, que daba pistas en vez de la solución, no lo empeoró de forma detectable: importa qué clase de ayuda es, y no solo cuánta, algo que la regla no considera. Tampoco explica a los ratones de Quintana y colegas (2023): según ella, seis días de apagado en un tercio de los ensayos deberían bastar para recuperarse, y no bastaron. La dejamos como lo que es: una descripción de partes redundantes que aprenden solo de su propia acción.

### A5.8 Por qué: la muerte que sale limpia

*(Partes 32, 33 y 37 de `INVESTIGACION.md`. Las predicciones se escribieron antes de cada corrida, en rondas; la explicación se completó después de ver los resultados de la parte 32, y la parte 37 la puso a prueba con predicciones escritas antes.)*

**La cadena.** La posición p del ensayo (pasos desde la luz) es solo de la región de valor número (p % 4) + 1. Con diferencias temporales, el peso de cada momento copia al del siguiente. En un circuito ideal, sin ruido ni rasgo de presencia y con premio siempre, el punto final se calcula a mano. Si `valor_4` está muerta, la cadena se corta en su último momento antes del premio: todo lo anterior vale 0 y queda un salto. Si funciona una fracción q del tiempo, el valor pasa por cada hueco multiplicado por q, y los saltos fuera del premio suman (1 + 2q)(1 − q³). Con Monte Carlo todos los momentos valen lo mismo, esté o no la región: muerta, hay dos saltos en cada hueco; a ratos, solo cuando falta. `valor_3` es la excepción porque es la dueña del último momento antes del premio: muerta, el premio no se anuncia.

| `valor_k` a 2/4 menos muerta, precisión | teoría | circuito ideal, tasa 0,1 | circuito real |
|---|---|---|---|
| TD: `valor_1`, `valor_2`, `valor_3`, `valor_4` | −0,128, −0,137, +0,214, −0,119 | −0,157, −0,165, +0,190, −0,149 | −0,053, −0,029, +0,211, −0,163 |
| MC: `valor_1`, `valor_2`, `valor_3`, `valor_4` | +0,164, +0,152, +0,171, +0,200 | +0,166, +0,152, +0,169, +0,197 | +0,110, +0,098, +0,154, +0,161 |

Los signos del circuito real se conocían antes de escribir la teoría, así que no valen como prueba. Con TD, la precisión medida en el circuito ideal se aparta hasta 0,056 de la teoría (se pedían 0,03: no se cumplió); es el vaivén de los pesos, porque con tasa 0,01 y 40.000 ensayos se aparta 0,018. Con MC, 0,004.

**La predicción principal falló.** Creíamos que la causa era que cada momento tuviera una sola dueña. Con los momentos compartidos por las cuatro regiones, en el circuito real `valor_4` a ratos sigue peor que muerta (−0,137, en 20 de 20). Muerta, las otras la cubren y la precisión queda en 0,546, casi la del circuito sano (0,575). En el circuito ideal compartido el efecto desaparece con el tiempo: D pasa de −0,129 (200 ensayos) a −0,354 (1.000), −0,129 (4.000) y 0,000 (16.000) con TD, y de −0,295 a −0,004 entre 200 y 1.000 con MC. Con TD, callar a la que falla también tiene que viajar por la cadena.

**En otro sistema.** La red de 10 módulos, con premio siempre, sin lamer y un reloj en casilleros de 2 pasos, aprende a predecir el premio durante 8.000 episodios. Módulo a 2/4 menos muerto, promedio de 11 pares de módulo y señal, 20 individuos: con dueño, −0,017 con TD y +0,023 con MC; compartida, −0,009 con TD y −0,007 con MC (este último control se agregó después). Los cuatro tienen el mismo signo en los 20. Con 32.000 episodios, la compartida con TD baja a −0,003 y sigue negativa en los 20; se predijo que desaparecería, y no se cumplió.

| la región, en su momento | muerta, con TD | muerta, con MC |
|---|---|---|
| es la única | limpia: calla lo anterior; a ratos es peor, para siempre | sucia: salta en cada hueco; a ratos es mejor |
| otras la cubren | limpia; a ratos es peor, hasta que la callan | limpia; a ratos es peor, hasta que la callan |

**La prueba en reglas intermedias.** El objetivo de cada momento pasa a ser una mezcla, TD(λ): el premio, más (1 − λ) veces el valor del momento siguiente, más λ veces el objetivo del momento siguiente. En el punto final, el valor que viaja hacia atrás se multiplica en cada momento de la región dañada por m = λ + (1 − λ)q, y por m = λ si está muerta. Con λ = 0 y λ = 1 da lo mismo que la teoría anterior. Las predicciones se subieron antes de simular.

| `valor_4` a 2/4 menos muerta, precisión | λ = 0 | 0,25 | 0,5 | 0,75 | 1 |
|---|---|---|---|---|---|
| teoría | −0,119 | −0,022 | +0,063 | +0,133 | +0,200 |
| circuito ideal (negativa en, de 20) | −0,127 (20) | −0,027 (20) | +0,061 (0) | +0,133 (0) | +0,201 (0) |
| circuito real (negativa en, de 20) | −0,056 (20) | −0,017 (15) | +0,055 (5) | +0,126 (4) | +0,161 (1) |

La teoría pone el cambio de signo en λ = 0,35, 0,39 y 0,31 para `valor_1`, `valor_2` y `valor_4`, y dice que `valor_3` no cambia; así fue en el circuito ideal. En las 80 precisiones (4 regiones, 4 niveles de salud y 5 reglas; tasa 0,01 y 40.000 ensayos) la mayor diferencia es 0,021. El circuito real usa 200 ensayos y tasa 0,02: no llega al punto final, y en `valor_1` y `valor_2` la media ya no es claramente negativa con λ = 0 (+0,007 y −0,003). Es el mismo circuito, no un sistema nuevo.

De ahí salió otra pregunta: si, al revés, el daño permite saber qué regla usa un circuito. En una prueba a ciegas con 60 valores secretos de λ, en el circuito ideal, la diferencia entre a ratos y muerta los adivina con un error mediano de 0,025. Pero la región muerta sola lo hace mejor (0,001), así que esa comparación sobra y no la proponemos.

**Un límite del circuito.** Con 16.000 ensayos en vez de 200, y `valor_4` a 2/4, los valores del circuito real se disparan en los 20 individuos, con dueño o compartido; con la región sana o muerta, no. Un cambio chico en los pesos crece 0,00098 por ensayo con TD, tasa 0,1 y el rasgo de presencia, y no crece sin la presencia, con tasa 0,02 ni con MC a esa tasa (`estabilidad.py`). Lo que lo dispara es el azar de las fallas, no la regla en promedio. Que un promedio estable no baste es conocido en matemática (Durmus y colegas, 2021). Los resultados de este trabajo usan 200 ensayos, y `valor_4` a ratos es peor que muerta también con tasa 0,02 (sección A5.3).

### A5.9 En un laberinto de 1.000 lugares: el cuello de botella

*(Parte 38 de `INVESTIGACION.md`. La teoría, el diseño y las predicciones se subieron antes de entrenar ninguna red dañada.)*

**El sistema.** Hay 25 momentos con 40 lugares cada uno. De cada lugar se pasa, al azar, a uno de 3 lugares del momento siguiente; los enlaces son distintos en cada individuo. Cada lugar del último momento paga 1 con una probabilidad propia, entre 0,5 y 1. Una red de 500 módulos de 4 unidades tanh aprende a predecir el premio; aprenden los pesos de entrada y los de salida, y cada módulo ve 2 lugares de un momento. La región dañada ocupa cuatro momentos (el 5.º, el 10.º, el 15.º y el 20.º) y cubre 4, 8, 12, 16 o 20 de los 20 módulos de cada uno. Se lesiona antes de aprender y falla entera, momento por momento. Son 660 redes, 20 individuos por caso, con 4 millones de recorridos cada una; la tasa (0,02, que baja hasta 0 en la segunda mitad) se eligió mirando solo la red sana en 2 individuos.

**La teoría.** El objetivo de cada lugar es el promedio de los lugares que le siguen, y los de la región cuentan solo por m = λ + (1 − λ)q. Si la región cubre todo el momento, muerta corta la cadena, como en el circuito. Si cubre una parte, el valor sigue llegando por los otros caminos: los lugares anteriores esperan algo, y pasar por la región muerta deja un salto grande. Es distinto de que otras regiones cubran a la muerta en el mismo lugar (sección A5.8): ahí la señal queda entera, aquí queda un hueco.

A ratos a 2/4 menos muerta, en la parte de la sorpresa que cae en el premio cuando se omite; entre paréntesis, en cuántos de 20 es peor a ratos:

| regla | cubre 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|
| TD, teoría | +0,096 | +0,048 | +0,002 | −0,049 | −0,113 |
| TD, redes | +0,096 (0) | +0,048 (0) | +0,002 (7) | −0,050 (20) | −0,114 (20) |
| λ = 0,5, teoría | +0,123 | +0,104 | +0,076 | +0,050 | +0,026 |
| λ = 0,5, redes | +0,124 (0) | +0,103 (0) | +0,076 (0) | +0,050 (0) | +0,025 (0) |
| MC, teoría | +0,134 | +0,183 | +0,182 | +0,157 | +0,129 |
| MC, redes | +0,116 (0) | +0,158 (0) | +0,161 (0) | +0,142 (0) | +0,119 (0) |

Con TD y con λ = 0,5, las precisiones medias se apartan de la teoría 0,002 como máximo. Con MC, el ruido del premio le deja vaivén a la red (sana, 0,701 contra 0,784 en la teoría) y se apartan más, pero los signos son los mismos. Las seis predicciones se cumplieron.

**Lo que no prueba.** Con entradas separadas, la red puede aprender cualquier valor en cada lugar, así que llega al punto final que calcula la teoría: esto prueba que la explicación vale en otro problema y con caminos al azar, no que valga en una red cuyos módulos compartan lo que ven. El cambio cerca de 12 de 20 depende de este laberinto, de la salud y de la medida. Se mide la sorpresa, no la conducta.

## A6. Discusión

### A6.1 Lo que significa para un mapa por lesiones

Un mapa por lesiones no es una propiedad de las regiones solas. Depende de cómo falla la región y de cómo aprende el resto:

- **Una lesión atenuada esconde a quien hace falta**, y más si el resto puede compensar aprendiendo. En dos sistemas hechos a mano, una región que hace falta pasa a parecer prescindible, y en el tercero, mientras aprende a medias, pierde más de la mitad de su valor. Sin aprendizaje el error no se va: en promedio queda con menos de la mitad (secciones A4.4 y A4.5). Con el tercero bien entrenado, la atenuada esconde más que la intermitente solo con daño fuerte (1/4 de salud); con daño mediano o leve, las dos esconden casi por igual a quien compensa: lo que distingue a la atenuada depende de cuánto daño hay y de cuánto puede aprender el resto. En la clínica, una región dañada que sigue funcionando a medias en un paciente que ya tuvo tiempo de readaptarse puede aparecer en el mapa con un papel menor del que tiene.
- **Si se puede medir a varios niveles de daño, conviene recorrerlos en vez de elegir uno.** Eso corrige lo que esconde la atenuada, pero no lo que infla la intermitente. Y si hay que elegir uno, el más pequeño no es por eso el más fiel: si el sistema sigue aprendiendo, un daño pequeño que debilita esconde del todo a una pieza imprescindible, y uno que hace fallar a ratos la muestra (sección A4.7).
- **Una lesión intermitente infla a quien estorba cuando falla**, y la región puede dejar el sistema peor que si no existiera, si el sistema no puede callarla (prueba 1) o, en el circuito, porque aprende con diferencias temporales (prueba 2). Las diferencias temporales no bastan: no lo producen en la red de módulos (prueba 3) ni en el tercer sistema, donde su error entrena a todos (prueba 4). Como se cree que el circuito de la dopamina aprende con diferencias temporales y su error es la señal de aprendizaje de muchos (Schultz y colegas, 1997), las inactivaciones intermitentes o ruidosas en ese circuito pueden hacer que una región parezca más importante de lo que es; eso habría que comprobarlo en cada circuito.
- **Entre partes redundantes, una que falla a ratos puede tapar que la otra no aprendió.** En nuestros sistemas eso empeora la conducta más que la ausencia (secciones A5.6 y A5.7), y a la larga el peor compañero es el que falla poco. La pregunta útil, entonces, no es solo cuánto aporta la región dañada, sino qué sabe hacer la sana cuando se queda sola; en un sistema artificial eso se puede medir directamente.
- **Una población redundante necesita tratarse como grupo**, y su redundancia misma depende de cómo el resto lee la población (promedio o suma), algo que un modelo suele decidir sin decirlo. Que sus partes digan cosas distintas no basta para que la lesión de a una las vea en la conducta: conviene medir también la señal, no solo lo que el animal o el paciente logra hacer.
- **En pacientes no vimos la firma de la atenuada, sino la contraria.** Por territorio arterial, un poco de daño cuesta mucho. Una explicación posible, que no probamos, es que un territorio no es una población de unidades iguales, como nuestros módulos atenuados, sino que tiene partes críticas. Otros encontraron lo contrario en otra enfermedad: con hiperintensidades de sustancia blanca, la cognición cae recién pasado un umbral de volumen (Sasannia y colegas, 2026), así que esta forma no debe tomarse como general. Los sistemas artificiales dicen qué puede pasarle a un mapa y por qué; no garantizan que eso domine en una cohorte dada.

### A6.2 Relación con lo que ya se sabe

El antecedente más directo viene del grupo que creó el análisis de Shapley por perturbaciones, en un método anterior suyo, el análisis de contribución funcional. Con agentes artificiales, las contribuciones cambian mucho según si a la neurona lesionada se la calla o se la hace disparar al azar (Aharonov y colegas, 2003). Después graduaron la lesión: la neurona transmite bien la mayor parte del tiempo y se equivoca a ratos, con una frecuencia que se puede bajar (Keinan, Meilijson y Ruppin, 2003). Al bajarla, la contribución relativa de unas neuronas sube y la de otras baja: sube la de una neurona con memoria, porque un error raro tiene efectos largos que los errores frecuentes tapan. Es decir, que una falla a ratos cambia el mapa, y no a todas las regiones para el mismo lado, ya se sabía. Hay dos diferencias. Ellos gradúan una sola forma de fallar; nosotros comparamos dos, fallar a ratos y quedar debilitada, con la misma salud. Y su red no aprende después de la lesión. Eso importa para su conclusión, que las lesiones muy pequeñas son las que mejor muestran lo que hace cada parte en la red intacta. Con su método y una red que sigue aprendiendo, vale para su forma de daño y falla del todo para la otra (sección A4.7).

Que la forma del daño cambia el resultado se sabe hace décadas en la neuropsicología computacional: los modelos conexionistas se han dañado quitando conexiones o unidades, sumando ruido a los pesos o a las activaciones, o escalando los pesos, y esas formas no son equivalentes (Hinton y Shallice, 1991; Guest, Caso y Cooper, 2020). En interpretabilidad de redes artificiales, la conclusión de una ablación depende de con qué se reemplaza lo apagado (cero, el promedio, muestras de otros ejemplos, un valor optimizado; Li y Janson, 2024), y se discute que una ablación pueda subestimar a un componente porque los que siguen se ajustan, incluso midiendo dosis intermedias (Ahmad y colegas, 2026); ese ajuste es inmediato, no aprendido. En la validación del mapeo clínico, Zavaglia y colegas (2024) ya usaron contribuciones graduadas, proporcionales a cuánto de la región está dañado, pero de una sola forma y sin aprendizaje después de la lesión; y Ofir-Geva y colegas (2023) ya trataron el daño graduado como un problema propio del Shapley por perturbaciones, que resuelven con un predictor. Con aprendizaje después de la lesión, el antecedente más cercano es el de Bredenberg, Savin y Kiani (2024): en redes recurrentes que siguen aprendiendo, una inactivación a ratos (la mitad de los ensayos) tarda mucho más en compensarse que una continua. Que lo intermitente es más difícil de compensar, entonces, ya se sabía; ellos no construyen un mapa ni comparan con una red sin esa población. En experimentos con animales, una inactivación transitoria puede tener efectos que una lesión permanente no tiene (Otchy y colegas, 2015; Wang y colegas, 2015), y apagar la corteza visual de forma intermitente daña la tarea mientras que apagarla de forma sostenida permite recuperarse (Quintana y colegas, 2023); en esos casos, lo transitorio es peor porque el resto todavía no se adaptó, mientras que en nuestro circuito la región intermitente es peor que muerta después de 200 ensayos de adaptación, por la regla de aprendizaje. En la clínica, la "carga de lesión" se trata como una cantidad (Seghier, 2023), sin distinguir cómo falla la región. Que una actividad defectuosa puede ser peor que ninguna tiene antecedentes clínicos en la facilitación paradójica (Kapur, 1996) y en las lesiones terapéuticas del Parkinson. Y que la redundancia hace que Shapley subvalore está demostrado en teoría para interacciones negativas (Chang, Lee y Choi, 2025). La co-adaptación (Hinton y colegas, 2012) y los periodos críticos en redes (Achille y colegas, 2019) son antecedentes del efecto del momento de la lesión. Owen se usa mucho en interpretabilidad para grupos de variables; no lo encontramos en el mapeo por lesiones del cerebro.

La causa de la sección A5.6 tampoco es nueva. En aprendizaje por refuerzo con varios agentes se llama "agente perezoso" al que deja de aprender mientras otro resuelve (Sunehag y colegas, 2017); en redes con varias fuentes de información, las fuentes compiten y solo algunas se aprenden (Huang y colegas, 2022); en aprendizaje motor, la hipótesis de la guía dice que practicar con demasiada ayuda física perjudica lo que queda después (Winstein y colegas, 1994); y con la automatización, mientras más hace la máquina, peor responde la persona cuando falla (Onnasch y colegas, 2014; en 9 estudios la relación es moderada, τ = −0,34, p 0,03 a una cola, y no midieron directamente si se pierde la habilidad). Con agentes artificiales ya se vio que el compañero que da más premio al equipo puede ser el peor para lo que aprende el otro (Bhati y colegas, 2023).

La idea detrás de la regla de la sección A5.7 también se conoce, y en el estudio de la automatización está escrita en modelos: mientras más confiable es la ayuda, menos practica la persona (Singh y colegas, 2026), y usarla puede dejarla peor que no tenerla (Caosun y Aral, 2026). Tampoco es nuevo comparar una ayuda que falla con no tener ayuda: una síntesis de experimentos pone el límite cerca del 70 % de confiabilidad, bajo el cual la ayuda es peor que nada (Wickens y Dixon, 2007). Ahí el daño viene de las veces en que la ayuda se equivoca, y lo peor es la ayuda poco confiable; en nuestros sistemas viene de lo que el otro no aprende, y a la larga lo peor es la que casi no falla. Lo que agregamos es entonces acotado: medir ese efecto, nivel por nivel, entre partes redundantes que aprenden juntas; una forma simple, g(T(1 − q)), que se puede comprobar sin ajustar nada; y ver que el peor compañero se corre con lo aprendido. No encontramos esas tres cosas, pero la búsqueda fue corta y leída sobre todo en resúmenes (`INVESTIGACION.md`, partes 28 B y 29).

Lo que no encontramos hecho, en una revisión de PubMed (480 trabajos cribados, 74 incluidos), búsquedas generales y un índice de inteligencia artificial (`INVESTIGACION.md`, partes 10, 15 y 29; la lista está en `revision/cribado_pubmed.csv`): una comparación con verdad de base de dos formas de lesión incompleta dentro de un método de mapeo, en un sistema que sigue aprendiendo, que muestre que tuercen el mapa en direcciones opuestas; y el uso de la propiedad conocida de las diferencias temporales para explicar cuándo una región intermitente deja peor que muerta, probado cambiando una condición a la vez. El hecho general de que fallar a ratos pueda ser peor que faltar no es nuestro: en equipos de robots, varios modelos terminan antes sin comunicación que con una muy entrecortada (157 contra 165 pasos y 222 contra 240 en uno de ellos, sin márgenes de error; Farjadnasab y Sirouspour, 2026), y en ingeniería es clásico que una parte que falla callándose es más fácil de cubrir que una que sigue dando señales malas (Schlichting y Schneider, 1983). Que un error se propaga a los momentos anteriores con diferencias temporales también se sabía (Penedones y colegas, 2018). No encontramos que se usara para explicar por qué la muerte sale limpia con una regla y no con la otra (`INVESTIGACION.md`, partes 32 y 33). Que predecir el paso siguiente sea más frágil que usar el premio cuando faltan datos a ratos ya se ha propuesto en control de robots, con apoyo parcial (Meng y colegas, 2022). Que la forma del daño importa no es nuevo, ni tampoco que una falla a ratos mueva el mapa; lo que proponemos como nuevo es la dirección de cada distorsión, sus condiciones y la prueba.

### A6.3 Límites

- Son tres sistemas pequeños. Dos están hechos a mano; el tercero está entrenado, pero tiene 10 módulos (para tener Shapley exacto); su versión mejor entrenada solo llega bien con MC (88 %), no con TD (77 % como máximo). En los dos primeros, la verdad de base la pone el diseño: sirve para saber si un método acierta, no para decir cómo es el cerebro.
- La mitad "la intermitente infla a quien estorba" se mostró en el circuito y se explicó por su mecanismo, pero no se reprodujo en la red de módulos, ni con una normalización débil ni aprendiendo con diferencias temporales (prueba 3), ni en el tercer sistema (prueba 4); la sección A5.8 propone qué la produce, con una explicación completada después de ver los resultados y puesta a prueba luego en reglas intermedias y en un laberinto (sección A5.9), donde no se calcularon mapas. En la red de 10 módulos sí apareció "peor que muerto", pero chico y con otra tarea y otra medida.
- Con diferencias temporales y una región de valor que falla a ratos, el circuito no se puede entrenar indefinidamente: con 16.000 ensayos los valores se disparan (sección A5.8).
- Varias decisiones se tomaron mirando el sistema sano o un individuo antes de las corridas de veinte, y algunos controles se agregaron después de ver un resultado. Todo está anotado en los documentos de diseño, con fecha y razón.
- Lo de los actores (secciones A5.6 y A5.7) es de un solo circuito, una sola tarea y dos actores que hacen exactamente lo mismo, más un sistema mínimo donde el efecto es muy chico. La media la mueven en buena parte unos pocos individuos. La regla es aproximada, y los casos reales más parecidos no la siguen. De los estudios con personas leímos completos los de Nobari, Bastani y Onnasch, con sus colegas; de los demás, los resúmenes. Los dos que la contradicen son chicos.
- La prueba de las lesiones pequeñas (sección A4.7) es de una sola red de seis módulos. La lesión de Keinan y colegas es para neuronas de sí o no; la llevamos a módulos y medimos su nivel por la frecuencia del error, no por la información perdida, y su método lo reescribimos. Las cuentas sin aprendizaje cambian con la forma de ajustarlo; las de con aprendizaje, no.
- Algunas predicciones no se cumplieron, y otras se cumplieron en parte; se informan como estaban escritas.
- Las tendencias de 19 de 20 (la prueba 1 y que con Monte Carlo la región intermitente sea mejor que muerta) solo sobreviven a la corrección dentro de su familia, y el cambio de signo de la interacción de orden 4 con la suma no sobrevive. Todos los resultados firmes sobreviven aun con las 6.649 celdas juntas.
- Los datos de pacientes no tienen verdad de base, y son de un solo momento por persona. Con las lesiones de esta cohorte, un exponente verdadero de 2 se detectaría solo el 58 % de las veces, así que el valor 0,42 puede estar inflado; la dirección es más segura. La cohorte reúne a personas con afasia, y eso puede hacer parecer más caras las lesiones chicas; quitar el cuarto más chico no cambió la dirección, pero no lo descarta. Una imagen tampoco dice si una región falla a ratos, así que esa mitad queda sin probar en pacientes.
- Las señales distintas de la dopamina son versiones mínimas, y la señal por canal se difunde a todas las regiones. Si en el cerebro cada canal tiene su propio circuito, perder una podría apagar solo ese canal. Lo que decimos sobre el error del valor se miró después de ver el resultado.

### A6.4 Lo que sigue

Hacer el mapa con la lesión atenuada en redes grandes que otros ya hayan entrenado para tareas reales (en el laberinto no hicimos mapas), y probarla en datos de inactivaciones en animales; repetir lo de los pacientes con otra cohorte y por vóxeles, para saber por qué un poco de daño cuesta tanto; buscar, en circuitos que aprenden con dopamina, si las inactivaciones intermitentes inflan regiones; y completar la revisión de la literatura con Scopus o Web of Science: la de este trabajo recorre PubMed completo, pero en computación fue una sola pasada, con un buscador general y un índice de inteligencia artificial; se hizo sin un segundo revisor, la mayoría de los trabajos se leyó solo en resumen y sus ecuaciones en PubMed dejaron pasar uno de siete trabajos conocidos (`INVESTIGACION.md`, partes 15 y 29).

## Referencias

- Achille, A., Rovere, M. y Soatto, S. (2019). Critical learning periods in deep networks. ICLR 2019. https://arxiv.org/abs/1711.08856
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö. y Mariman, R. (2025). Generative AI without guardrails can harm learning: evidence from high school mathematics. PNAS, 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122 (corrección de la afiliación de un autor, sin cambios en los resultados: https://doi.org/10.1073/pnas.2518204122)
- Bested, S. R., de Grosbois, J., Crainic, V. A. y Tremblay, L. (2019). The influence of robotic guidance on error detection and correction mechanisms. Human Movement Science, 66, 124-132. https://doi.org/10.1016/j.humov.2019.03.009
- Bhati, R., Gottipati, S., Mars, C. y Taylor, M. E. (2023). Curriculum learning for cooperation in multi-agent reinforcement learning. arXiv:2312.11768. https://arxiv.org/abs/2312.11768
- Caosun, M. y Aral, S. (2026). The augmentation trap: AI productivity and the cost of cognitive offloading. arXiv:2604.03501. https://arxiv.org/abs/2604.03501
- Carandini, M. y Heeger, D. J. (2012). Normalization as a canonical neural computation. Nature Reviews Neuroscience, 13, 51-62. https://doi.org/10.1038/nrn3136
- Chang, W., Lee, M. y Choi, J. (2025). Rethinking Shapley value for negative interactions in non-convex games. ICLR 2025. https://iclr.cc/virtual/2025/poster/29127
- Dabney, W., Kurth-Nelson, Z., Uchida, N., Starkweather, C. K., Hassabis, D., Munos, R. y Botvinick, M. (2020). A distributional code for value in dopamine-based reinforcement learning. Nature, 577, 671-675. https://doi.org/10.1038/s41586-019-1924-6
- Durmus, A., Moulines, E., Naumov, A., Samsonov, S. y Wai, H.-T. (2021). On the stability of random matrix product with Markovian noise: application to linear stochastic approximation and TD learning. COLT 2021, PMLR 134, 1711-1752. https://proceedings.mlr.press/v134/durmus21a.html
- Hinton, G. E., Srivastava, N., Krizhevsky, A., Sutskever, I. y Salakhutdinov, R. R. (2012). Improving neural networks by preventing co-adaptation of feature detectors. arXiv:1207.0580. https://arxiv.org/abs/1207.0580
- Kapur, N. (1996). Paradoxical functional facilitation in brain-behaviour research: a critical review. Brain, 119(5), 1775-1790. https://doi.org/10.1093/brain/119.5.1775
- Lee, R. S., Sagiv, Y., Engelhard, B., Witten, I. B. y Daw, N. D. (2024). A feature-specific prediction error model explains dopaminergic heterogeneity. Nature Neuroscience. Preprint: https://doi.org/10.1101/2022.02.28.482379
- Onnasch, L., Wickens, C. D., Li, H. y Manzey, D. (2014). Human performance consequences of stages and levels of automation: an integrated meta-analysis. Human Factors, 56(3), 476-488. https://doi.org/10.1177/0018720813501549
- Owen, G. (1972). Multilinear extensions of games. Management Science, 18(5, parte 2), 64-79. https://doi.org/10.1287/mnsc.18.5.64
- Seghier, M. L. (2023). The elusive metric of lesion load. Brain Structure and Function, 228, 703-716. https://doi.org/10.1007/s00429-023-02630-1
- Wang, J., Bast, T., Wang, Y. C. y Zhang, W. N. (2015). Hippocampus and two-way active avoidance conditioning: contrasting effects of cytotoxic lesion and temporary inactivation. Hippocampus, 25(12), 1517-1531. https://doi.org/10.1002/hipo.22471
