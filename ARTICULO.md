# Lesiones incompletas que tuercen el mapa: un banco de pruebas con verdad de base para el mapeo causal por lesiones

wins58xp · Investigador independiente, Chile · Versión del 25-12-2026, sin revisión de pares · Código, datos y huellas: este repositorio (wins58xp/incomplete-lesions)

> El detalle de cada método, resultado y control está en [ANEXO.md](ANEXO.md) (secciones A2 a A6), que dice de qué archivo sale cada cifra. Versión en inglés: ARTICLE.md.

## Resumen

Para saber qué hace una región del cerebro se la lesiona y se mira qué se pierde. Los métodos que combinan muchas lesiones y reparten el efecto con el valor de Shapley mejoran la lesión de a una, pero con pacientes no se sabe si aciertan, y suelen suponer que una región está o no está. En la clínica, lo común es que quede dañada a medias. Usamos tres sistemas artificiales que aprenden: un circuito de 12 regiones inspirado en la dopamina y una red de módulos, donde se conoce el papel de cada parte, y una red entrenada sin papeles puestos a mano.

Cada forma de daño tuerce el mapa a su manera. En el circuito, una región que casi no hace falta parece importante si falla a ratos, y una que sí hace falta deja de verse si queda debilitada, porque el sistema aprende a compensarla. En conjunto, el mapa les da de más a las cuatro regiones de valor en el primer caso y de menos en el segundo, en los 20 individuos. Lo segundo se repite en los otros dos sistemas. Allí, que el sistema siga aprendiendo es lo que separa las dos formas de daño: si ya no aprende, dan mapas parecidos, pero la región debilitada sigue pareciendo, en promedio, menos importante de lo que es. En la red entrenada, esa separación depende además de cuánto daño hay. Lesionar muy poco, como se ha propuesto, no lo resuelve: en una red que sigue aprendiendo, un daño de 1/8 muestra a un módulo imprescindible en 100 de 100 individuos si lo hace fallar a ratos, y en ninguno si lo debilita. Recorrer toda la salud corrige lo que esconde el daño que debilita, pero no lo que infla el que falla a ratos.

Una región que falla a ratos puede además dejar el sistema peor que si no existiera. Proponemos por qué: depende de cuán limpia sale la muerte. En el circuito, donde cada momento lo cubre una sola región, con diferencias temporales la región muerta deja callado todo lo anterior, y la que falla a ratos lo llena de saltos; al cambiar solo esa regla, el efecto se da vuelta. En un laberinto de 1.000 lugares, con predicciones escritas antes, pasa solo si la región es un cuello de botella; si hay por dónde esquivarla, es peor que falte. En la conducta hay otra causa: entre dos partes que hacen lo mismo, la sana aprende poco mientras la que falla resuelve.

En 226 pacientes con infarto cerebral no vimos la firma del daño que se compensa, sino la contraria: un poco de daño cuesta más que su parte. Un mapa por lesiones dice tanto de cómo falla la región y de cómo aprende el resto como de lo que la región hace.

## 1. Introducción

La forma más antigua de averiguar para qué sirve una parte del cerebro es ver qué se pierde cuando falta. Casi siempre se lesiona de a una, y eso falla cuando hay redundancia: si dos regiones pueden hacer lo mismo, quitar cualquiera no cambia nada y ninguna parece servir. El análisis de Shapley por perturbaciones múltiples (MSA; Keinan, Sandbank y colegas, 2004) lesiona muchas combinaciones y reparte el efecto como la teoría de juegos reparte lo que gana un equipo. Se ha usado con pacientes con infarto (Toba y colegas, 2025) y en redes artificiales (Fakhar y Hilgetag, 2022; Dixit y colegas, 2025).

Con pacientes no se puede saber si el mapa acierta, porque nadie conoce la respuesta. Por eso los métodos se prueban en sistemas donde sí se conoce (Fakhar y Hilgetag, 2022; Zavaglia y colegas, 2024). Este trabajo sigue esa línea y agrega dos cosas que se parecen más a la clínica: lesiones **incompletas**, y un sistema que **sigue aprendiendo** con la lesión puesta. Una región dañada puede fallar a ratos o quedar debilitada. Preguntamos si el mapa depende de cuál de las dos.

Que la forma de la lesión cambia las contribuciones ya se sabía (Aharonov y colegas, 2003; Keinan, Meilijson y Ruppin, 2003). Lo que proponemos como nuevo es qué error produce cada forma, las condiciones en que aparece y la prueba de esas condiciones, cambiando una a la vez.

## 2. Métodos

### 2.1 Tres sistemas

| sistema | qué es | qué se sabe de antemano |
|---|---|---|
| **circuito** | 12 regiones (2 relojes, 4 de valor, 4 de dopamina, 2 actores), cada una un proceso que solo se comunica por canales; aprende a lamer a la hora justa para recibir un premio | el papel de cada región |
| **red de módulos** | 6 módulos que aprenden una función con el error de cada ejemplo | `fuerte` es el único que ve una de las entradas y nadie lo puede reemplazar; `par_1` y `par_2` son redundantes; `ruido` no aporta nada |
| **red entrenada** | 10 módulos iguales que ven todas las entradas; aprende como actor-crítico una tarea con cuatro señales y tres premios | nada puesto a mano; sirve para saber si lo anterior depende del diseño |

El circuito reproduce en pequeño un hallazgo clásico: las neuronas de dopamina señalan la diferencia entre lo que se esperaba y lo que llegó (Schultz, Dayan y Montague, 1997), y para eso hay que saber la hora (Takahashi y colegas, 2016). La red entrenada tiene dos versiones: una que aprende a medias (60 % de la mejor ganancia) y otra bien entrenada (88 %).

### 2.2 Las lesiones

- **Muerta:** la región no existe.
- **Intermitente:** funciona entera, pero solo una parte del tiempo, decidida al azar en cada paso.
- **Atenuada:** funciona siempre, con una parte de sus unidades.

Con la misma salud (por ejemplo, 2/4) las dos lesiones parciales conservan lo mismo en promedio. La lesión se pone **antes** de aprender, y el sistema aprende con ella, o **después**.

### 2.3 Los mapas

Calculamos Shapley exacto, con todas las combinaciones de regiones: 4.096 en el circuito, 64 en la red de módulos y 1.024 en la entrenada. En el mapa de todo o nada, el jugador ausente es la región muerta; en el mapa parcial, la región dañada. En el circuito medimos la ganancia por ensayo y la **precisión temporal**, que dice si la sorpresa cae a la hora en que debía llegar el premio. Cerca de 800.000 experimentos son del circuito.

### 2.4 Estadística y verificación

Salvo donde se diga, son 20 individuos (semillas). Un resultado es **firme** si tiene el mismo signo en los 20 y su media está a más de dos errores estándar de 0. Los p son de la prueba del signo, corregidos con Holm; los resultados firmes sobreviven aun corrigiendo por las 6.649 comparaciones de las primeras corridas juntas (A2.3). Las secciones 3.3 y 3.6 usan 100 individuos nuevos y su propia corrección. Las predicciones de cada prueba se escribieron antes de correrla, y se informan también las que no se cumplieron. Los cálculos principales tienen una segunda versión en otro lenguaje, y las corridas en SCAR dejan una huella de 64 bits que permite repetirlas exactamente (A2.9).

## 3. Resultados

### 3.1 Cada forma de daño produce su propio error

En la precisión temporal, `valor_3` es la región de valor que más hace falta y `valor_4` la que menos, porque estima un paso donde ya casi no queda premio por venir.

**La que falla a ratos se infla.** `valor_4` intermitente a 2/4 deja la precisión en 0,233, contra 0,396 si está muerta y 0,575 con el circuito sano: es peor a medias que ausente, en los 20 individuos (figura 1). El mapa la sobrestima: su Shapley sube de 0,016 a 0,084. No le pasa a cualquier región: en `valor_1` y `valor_2` la tendencia es la misma pero no es firme, y `valor_3` muerta es peor que a medias.

**La que queda debilitada se esconde.** `valor_4` atenuada a 2/4 deja la precisión en 0,499, mejor que muerta y mejor que intermitente en los 20. Pero el Shapley de `valor_3`, que sí hace falta, baja de 0,161 a 0,014: con la mitad de sus unidades aprende pesos más grandes y compensa, y el mapa la da por prescindible.

El mapa completo de las regiones de valor, con las dos lesiones a 2/4 (media de 20 individuos; entre paréntesis, en cuántos sube respecto de todo o nada):

| Shapley en la precisión | todo o nada | falla a ratos | queda debilitada |
|---|---|---|---|
| `valor_1` | 0,052 | 0,088 (20) | 0,029 (0) |
| `valor_2` | 0,052 | 0,077 (18) | 0,026 (0) |
| `valor_3` | 0,161 | 0,106 (3) | 0,014 (0) |
| `valor_4` | 0,016 | 0,084 (20) | 0,031 (20) |
| las cuatro | 0,281 | 0,355 (20) | 0,101 (0) |

En conjunto, los dos errores van en direcciones opuestas, y también en `valor_1` y `valor_2`. No en todas: `valor_3` pierde con las dos lesiones, casi todo si queda debilitada, y `valor_4` gana con las dos, mucho más si falla a ratos. (Esta comparación región por región la hicimos al revisar el texto; no estaba entre las predicciones.)

![Figura 1](figuras/figura_3.png)

**Figura 1.** Precisión temporal del circuito con `valor_4` sana, muerta, intermitente a 2/4 y atenuada a 2/4, lesión antes de aprender (media de 20 individuos).

### 3.2 Que el resto aprenda es lo que separa las dos formas de daño

En la red de módulos, `fuerte` muerto tiene un Shapley de 1,000 en lo que solo él sabe. Atenuado a 2/4 tiene 0,000, en los 20 individuos; intermitente, 0,504. Si la lesión llega cuando ya no se aprende, esa diferencia baja de −0,504 a −0,032 de media y pierde la dirección (negativa en 11 de 20). Lo que desaparece es la diferencia, no el error. Sin aprendizaje, `fuerte` atenuado conserva en promedio el 45 % de su valor de todo o nada, pero ese promedio esconde dos situaciones: queda borrado del todo en 11 de los 20 individuos, porque al módulo le sobran unidades y con la mitad le basta, y conserva casi todo su valor, o más, en la mayoría de los otros. Que el sistema aprenda alrededor del daño lo borra en los 20 (figura 2).

En la red entrenada se repite, con un límite. Mientras aprende a medias, la atenuada deja a los módulos que aportan por debajo de la intermitente (en 20 de 20 individuos con diferencias temporales y en 19 de 20 con Monte Carlo), y esa diferencia desaparece si la lesión llega después. El error, otra vez, no: sin aprendizaje, la atenuada les deja el 29 % de su valor con diferencias temporales y el 33 % con Monte Carlo, casi lo mismo que la intermitente (28 y 30 %), y menos de lo que valen en los 20 individuos. Bien entrenada, las dos lesiones a 2/4 esconden casi del todo a quien compensa y no queda diferencia (12 de 20). Con daño fuerte (1/4 de salud) la diferencia reaparece en 19 de 20, y con daño leve, no. Depende entonces de cuánto daño hay y de cuánto puede aprender el resto. (Lo que cada lesión conserva sin aprendizaje lo miramos al revisar el texto; no estaba entre las predicciones.)

![Figura 2](figuras/figura_7.png)

**Figura 2.** Qué parte de su Shapley de todo o nada (línea punteada, 1) conserva quien compensa, con la lesión intermitente y con la atenuada, ambas a 2/4, en los tres sistemas. El "tercer sistema" de la figura es la red entrenada; TD, diferencias temporales; MC, Monte Carlo. Punto: media de 20 individuos; barra: del menor al mayor.

### 3.3 Lesionar muy poco no siempre muestra la red intacta

Para ver qué hace cada parte en la red intacta se ha propuesto lesionar muy poco (Keinan, Meilijson y Ruppin, 2003), en redes que no aprenden después. Lo probamos en la red de módulos, con su método, el análisis de contribución funcional, y con Shapley. Entrenamos la red sana, la dañamos en 1/8, y la dejamos o no seguir aprendiendo. El mapa **delata** a `fuerte` si le da al menos la mitad de la parte que recibe con lesiones de todo o nada, y si la precisión varía al menos 0,005 entre las 64 combinaciones. La lesión de ellos, llevada a módulos, es que el módulo se equivoque a ratos.

Individuos, de 100, en que su método delata a `fuerte`:

| daño de 1/8 | ya no aprende | sigue aprendiendo |
|---|---|---|
| se equivoca a ratos | 60 | 100 |
| se calla a ratos | 53 | 100 |
| debilitado, pierde unidades | 21 | 0 |
| debilitado, todas rinden menos | 90 | 0 |

Si el sistema sigue aprendiendo, la forma del daño lo decide todo. El que falla a ratos se delata siempre, y el debilitado nunca, porque el resto se ajusta y casi no queda efecto que repartir. Shapley da lo mismo, 100 y 0. También se repite lo que ellos vieron: mientras menor la lesión, mejor predice el método.

Dos cosas salieron distinto de lo esperado. Sin aprendizaje, su lesión no delata a `fuerte` en todos, porque le da de más a la pareja redundante. En cuántos, depende de cómo se ajuste el método: con otra curva y otra búsqueda, las cuatro cuentas de esa columna son 77, 68, 19 y 92; las de la otra columna no cambian. Y quitar unidades lo esconde en la mayoría aun sin aprendizaje, porque 1/8 toca solo la última; por eso agregamos, después de ver el resultado, la fila donde todas rinden menos (A4.7).

Que un daño pequeño se vea poco sin aprendizaje es, en parte, aritmética. Si todas las unidades rinden una fracción q, falta 1 − q de la respuesta, y el error al cuadrado crece en (1 − q)²: con la mitad del daño se ve un cuarto de la pérdida, y con 1/8, el 1,6 %. En los 100 individuos salió 0,250 y 0,016 (medianas). Depende de que el error se mida al cuadrado.

### 3.4 Recorrer toda la salud corrige una distorsión y la otra no

En vez de elegir un nivel de daño, el reparto de Aumann y Shapley (1974) suma lo que aporta cada región mientras todas se deterioran juntas, de sanas a muertas. Con la atenuada, `valor_3` recupera su valor: 0,359, contra 0,366 con todo o nada y 0,006 a 2/4 en el mismo juego (figura 3a). Con la intermitente esperábamos lo mismo y no pasó: a `valor_4` le da 0,088, contra −0,017 con todo o nada (figura 3b). Los huecos dañan en todo el recorrido, y promediar niveles no los quita.

Ese reparto no es por eso "el verdadero": dice qué aporta cada región mientras todo se deteriora, no qué pasa si falta una.

![Figura 3](figuras/figura_10.png)

**Figura 3.** Lesión antes de aprender, 20 individuos. **a** y **b**, circuito: Shapley de `valor_3` y `valor_4` en el juego de las 4 regiones de valor, con todo o nada (línea punteada: su media), a 2/4 y con salud continua. **c**, red de módulos: cuánto del valor de `fuerte` está en cada octavo de salud (punto: media; barra: del menor al mayor).

### 3.5 Cuándo una región que falla a ratos deja peor que muerta

Un sistema que aprende siempre puede callar al que falla, y callado es igual a muerto. Entonces, si el aprendizaje encuentra lo mejor que puede hacer, lo intermitente no debería terminar peor que lo muerto. Eso supone que la región se pueda callar, que el aprendizaje persiga un objetivo fijo, que se mida lo mismo que se aprende y que haya tiempo para aprender (este último supuesto lo agregamos después). Lo probamos cambiando una sola cosa a la vez:

- **Que no se pueda callar.** En la red de módulos, con el peso de salida de `ruido` fijo, intermitente es peor que muerto en 19 de 20 individuos, y lo medido sigue a una fórmula sin ajustes (pendiente 1,05). Con el peso libre, en 12 de 20.
- **Que persiga su propia predicción.** Con diferencias temporales, el objetivo del valor es su propia estimación del paso siguiente. Al cambiar esa regla por Monte Carlo, que usa el premio que de verdad llegó, el efecto en `valor_4` se da vuelta: de peor que muerta en 20 de 20 a mejor en 19 de 20 (figura 4). No es la tasa de aprendizaje: con la misma tasa, el efecto sigue en los 20.
- **No basta en general.** En la red de módulos, las diferencias temporales no dejan a `ruido` intermitente peor que muerto, y tampoco, en la ganancia, a los módulos que menos aportan de la red entrenada, donde ese error es la señal de aprendizaje de todos.

**Qué más hace falta: que la muerte salga limpia.** Fallar a ratos mete saltos en la sorpresa con las dos reglas; lo que cambia es con qué se compara. En el circuito, cada momento lo cubre una sola región de valor. Con diferencias temporales cada momento aprende del siguiente, como en una cadena: si la región muere, la cadena se corta, lo anterior no espera nada y queda un solo salto; si falla a ratos, el valor pasa por el hueco y hay saltos en cada uno. Con Monte Carlo cada momento aprende del premio, así que la muerte no calla a nadie y salta siempre. En un circuito ideal (sin ruido, sin rasgo de presencia, premio siempre) la cuenta se hace sin ajustar nada: para `valor_4`, los saltos fuera del premio suman (1 + 2q)(1 − q³), con q la fracción del tiempo que funciona, o sea 1 si está muerta y 1,75 a 2/4. Con aprendizaje lento, la simulación se aparta de la teoría 0,018 como máximo en 16 casos. Ese "peor" es de la forma de la sorpresa: el error del valor es menor a ratos que muerta en 19 de 20. Muerta, el circuito no sabe más; está callado.

Nuestra primera idea, que la causa fuera que cada momento tenga una sola dueña, falló. Si las cuatro regiones cubren todos los momentos, `valor_4` a ratos sigue peor que muerta en 20 de 20 (−0,137), porque entonces las otras cubren a la muerta y la señal también queda limpia. En el circuito ideal eso es pasajero: desaparece cuando el resto aprende a callar a la que falla, a los 1.000 ensayos con Monte Carlo y entre los 4.000 y los 16.000 con diferencias temporales. Con una sola dueña es permanente.

El efecto aparece también en la red de 10 módulos cuando aprende a predecir el premio, aunque chico: −0,017 con diferencias temporales y un módulo por momento, +0,023 con Monte Carlo, y −0,009 y −0,007 si todos ven todo, con el mismo signo en los 20 individuos en los cuatro casos. (La explicación la completamos después de ver estos resultados; las predicciones, y las que fallaron, están en `INVESTIGACION.md`, parte 32.)

**Una prueba escrita antes.** Por eso la pusimos a prueba en reglas que no habíamos mirado: mezclas de las dos, donde λ va de 0 (diferencias temporales) a 1 (Monte Carlo). La teoría, sin nada que ajustar, dice que fallar a ratos deja de ser peor que estar muerta cerca de λ = 0,31 (`valor_4` a 2/4). En el circuito ideal es peor en 20 de 20 individuos con λ = 0,25 y mejor en 20 de 20 con λ = 0,5, y la precisión se aparta de la teoría 0,021 como máximo en 80 casos. En el circuito de siempre, con 200 ensayos, la media también cambia de signo entre esos dos valores (−0,017 y +0,055), pero los individuos varían mucho: peor en 15 y en 5 de 20. Es el mismo circuito, no un sistema nuevo (A5.8).

**En un sistema más grande, un cuello de botella.** En el circuito el camino es siempre el mismo. Lo repetimos en un laberinto de 1.000 lugares, con 25 momentos, pasos al azar y un premio incierto, donde una red de 500 módulos aprende a predecir el premio; cada módulo ve dos lugares. La teoría dice ahí algo que no habíamos visto: la muerte sale limpia solo si no hay por dónde pasar. Si la región cubre una parte de su momento, el valor llega a los lugares anteriores por los otros caminos, y muerta también deja saltos. Con diferencias temporales y la región a 2/4, la diferencia entre fallar a ratos y estar muerta fue:

| módulos del momento que cubre la región, de 20 | 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|
| teoría, escrita antes | +0,096 | +0,048 | +0,002 | −0,049 | −0,113 |
| redes entrenadas | +0,096 | +0,048 | +0,002 | −0,050 | −0,114 |
| individuos en que fallar a ratos es peor, de 20 | 0 | 0 | 7 | 20 | 20 |

Fallar a ratos es peor que estar muerta solo cuando casi todo pasa por la región. Con Monte Carlo es mejor en los 20 con las cinco coberturas. Se cumplieron las seis predicciones. Que calce tan bien tiene una razón: como cada módulo ve lugares distintos, la red puede aprender cualquier valor y llega a donde dice la teoría. No sabemos si vale cuando los módulos comparten lo que ven, y el cambio cerca de 12 de 20 es de este laberinto (A5.9).

![Figura 4](figuras/figura_6.png)

**Figura 4.** Precisión temporal con `valor_4` intermitente a 2/4 menos la precisión con `valor_4` muerta, según la regla con que aprende el valor (media y rango de 20 individuos).

### 3.6 En la conducta: un compañero que falla a ratos

Los dos actores del circuito hacen lo mismo, y uno basta. Aun así, en 100 individuos nuevos el circuito gana menos con un actor intermitente que con ese actor muerto, en los seis casos probados: de −0,051 a −0,076 después de 200 ensayos, sobre una ganancia de 0,84 a 0,85 (figura 5a). La mediana es menor, de −0,017 a −0,050; el promedio lo bajan en buena parte unos pocos individuos que se hunden. Con 800 ensayos el daño casi desaparece si el actor falla casi siempre, y casi no baja si falla poco.

La causa se ve al medir solo al actor sano: cuanto menos fallaba su compañero, peor lo hace sin él. Mientras el otro resuelve, el sano aprende poco. Si solo aprende cuando el otro falta, criarse T ensayos con un compañero que funciona una fracción q del tiempo equivale a criarse solo T(1 − q) ensayos. Esa regla no tiene nada que ajustar, y acierta de forma aproximada en el circuito (error típico 0,059) y en un sistema mínimo de dos agentes (0,063), donde el daño es chico, desaparece si los dos comparten el crédito, y el peor compañero pasa a ser, con más ensayos, el que casi no falla (figura 5c).

**No es una regla sobre las personas.** Supone que nada se aprende mientras el otro resuelve. En 25 niños con parálisis cerebral que practicaron con distintas dosis de guía física, lo mejor no fue practicar sin guía, como diría la regla, sino con guía en el 75 % de los intentos (sin diferencia clara con el 50 %; Nobari y colegas, 2021). A las personas, la ayuda muchas veces les enseña (A5.7).

![Figura 5](figuras/figura_12.png)

**Figura 5.** Compañeros que fallan a ratos. **a**, circuito: ganancia con un actor intermitente menos la ganancia con ese actor muerto (promedio de los dos actores en 100 individuos; barra: IC 95 % de la media). **b**, circuito: ganancia del actor sano a solas; en gris, criado solo T ensayos; en color, criado con un compañero intermitente y puesto en T(1 − q). Si la regla fuera exacta, los puntos caerían sobre la línea. **c**, sistema mínimo: premio de los dos juntos menos el de uno solo, según cuánto funciona el otro; el símbolo marca al compañero más dañino (media de 2.000 individuos).

### 3.7 En pacientes, el daño parcial cuesta más que su parte

Si lo dañado se compensa, un daño parcial debería costar menos que su parte. Lo buscamos en 226 personas con infarto izquierdo (Gibson y colegas, 2024), con la fracción dañada de 12 territorios arteriales y un puntaje de lenguaje. La predicción, escrita antes, no se cumplió: el exponente que une daño y pérdida es 0,42 (IC 95 % 0,25 a 0,59; 1 sería proporcional). El 0,25 es el menor valor que probamos; con un rango más amplio, el exponente es 0,45 y el intervalo, 0,15 a 0,60. Dañar un cuarto de un territorio cuesta el 56 % de lo que cuesta perderlo entero. Lo que se sostiene es la forma de la pérdida, no el orden de los territorios, que se dañan juntos (A4.8).

### 3.8 Lo que las lesiones de todo o nada tampoco ven

Aun con lesiones completas, las cuatro dopamina del circuito son invisibles para la lesión de a una y para el Shapley por región: quitarlas juntas baja la ganancia en 0,512 de media, y la suma de sus Shapley queda entre −0,088 y 0,010. Tratarlas como grupo, o repartir el valor del grupo con el valor de Owen, las recupera. Esa redundancia depende de una decisión del modelo que suele pasar inadvertida: si el resto lee el promedio de la población, una sola sostiene toda o casi toda la conducta (94 a 107 % de la ganancia, según el individuo, en promedio de las cuatro); si lee la suma, el 41 a 72 %. Y si cada dopamina lleva una parte distinta de la señal, perder una sigue casi sin verse en la conducta, aunque el valor aprendido se estropea (A3).

## 4. Discusión

### 4.1 Qué significa para un mapa por lesiones

- **Que una región parezca prescindible no prueba que lo sea** si quedó debilitada. Pasa aunque el resto ya no aprenda, y si aprende puede borrarla del todo. Un daño pequeño no protege de ese error.
- **Que una región parezca importante no prueba que haga algo** si falla a ratos: puede ser que estorbe. Importa sobre todo en experimentos con inactivaciones intermitentes en circuitos que aprenden con dopamina, aunque habría que comprobarlo en cada uno.
- **Si se puede, conviene recorrer varios niveles de daño**, y saber que eso corrige solo la primera distorsión.
- **Entre partes redundantes, la que falla a ratos puede tapar que la otra no aprendió.** La pregunta útil incluye qué sabe hacer la sana cuando se queda sola.
- **Una población redundante necesita tratarse como grupo**, y conviene medir también la señal, no solo la conducta.
- **En pacientes, la forma del daño no fue la que predecían nuestros sistemas.** Una explicación posible, que no probamos, es que un territorio arterial no es una población de unidades iguales, sino que tiene partes críticas. En otra enfermedad se encontró lo contrario (Sasannia y colegas, 2026). Los sistemas artificiales dicen qué puede pasarle a un mapa y por qué, no qué domina en una cohorte dada.

### 4.2 Relación con lo que ya se sabe

**La forma de la lesión.** El grupo que creó el MSA ya mostró, con agentes artificiales, que las contribuciones dependen de cómo se lesiona (Aharonov y colegas, 2003) y que, al graduar cuán seguido se equivoca una neurona, unas suben y otras bajan (Keinan, Meilijson y Ruppin, 2003). Ellos gradúan una sola forma de fallar, en redes que no aprenden después. En modelos conexionistas (Hinton y Shallice, 1991; Guest, Caso y Cooper, 2020) y en interpretabilidad de redes (Li y Janson, 2024) también se sabe que el modo de dañar cambia la conclusión, y que un componente puede quedar subestimado porque los que siguen se ajustan (Ahmad y colegas, 2026). En el mapeo clínico ya se usaron contribuciones graduadas (Zavaglia y colegas, 2024; Ofir-Geva y colegas, 2023), de una sola forma y sin aprendizaje.

**El aprendizaje después de la lesión.** Lo más cercano es Bredenberg, Savin y Kiani (2024): en redes que siguen aprendiendo, una inactivación a ratos tarda más en compensarse que una continua. No construyen un mapa ni comparan con una red sin esa población. En animales, lo transitorio puede dañar más que lo permanente (Otchy y colegas, 2015; Quintana y colegas, 2023).

**Las diferencias temporales.** Que no siguen el gradiente de ningún objetivo fijo es conocido (Baird, 1995; Tsitsiklis y Van Roy, 1997), que un error se propaga a los momentos anteriores, también (Penedones y colegas, 2018), y ya se ha propuesto que son más frágiles cuando faltan datos (Meng y colegas, 2022).

**Peor que muerto.** El hecho general no es nuestro. En equipos de robots, varios modelos rinden mejor sin comunicación que con una muy entrecortada (Farjadnasab y Sirouspour, 2026), y en ingeniería es un principio clásico que una parte que falla callándose es más fácil de cubrir que una que sigue dando señales malas (Schlichting y Schneider, 1983). Lo que agregamos es por qué la regla de aprendizaje, y que la región sea o no un cuello de botella, deciden si la muerte sale limpia.

**El compañero que falla.** La causa es conocida con otros nombres: agente perezoso (Sunehag y colegas, 2017), competencia entre fuentes (Huang y colegas, 2022), hipótesis de la guía (Winstein y colegas, 1994) y automatización, donde una ayuda más confiable deja practicar menos (Singh y colegas, 2026). También se conoce que una ayuda poco confiable puede ser peor que ninguna, por otra causa (Wickens y Dixon, 2007). Lo que agregamos ahí es acotado: medirlo nivel por nivel entre partes que aprenden juntas, y una forma simple que se comprueba sin ajustes.

**Lo que no encontramos hecho**, en PubMed (480 trabajos cribados, 74 incluidos), búsquedas generales y un índice de inteligencia artificial: una comparación con verdad de base de dos formas de lesión incompleta dentro de un método de mapeo, en un sistema que sigue aprendiendo, que muestre que una infla y la otra esconde; ni una explicación de "peor que muerta" por la cadena que se corta con diferencias temporales y no con Monte Carlo, probada cambiando una condición a la vez, ni que eso dependa de que la región sea un cuello de botella (esto último, con dieciséis búsquedas en la web y cuatro en Google Académico, leídas sobre todo por fragmentos). La búsqueda se hizo sin un segundo revisor, sobre todo en resúmenes, y en computación fue una sola pasada. La discusión completa está en A6.2.

### 4.3 Límites

- Los tres sistemas de los mapas son pequeños, y dos están hechos a mano. El laberinto es más grande, pero ahí no calculamos mapas, y qué ve cada módulo también se puso a mano. Sirven para saber si un método acierta, no para decir cómo es el cerebro.
- "La que falla a ratos se infla" se mostró solo en el circuito, y allí en tres de las cuatro regiones de valor. En los mapas de los otros dos sistemas no se reprodujo, y por eso tampoco se vieron en ellos los dos errores en direcciones opuestas. En la red de 10 módulos sí apareció "peor que muerto", pero chico y con otra tarea y otra medida.
- El circuito no se puede entrenar indefinidamente con una región de valor que falla a ratos. Con diferencias temporales y 16.000 ensayos, en vez de 200, los valores se disparan en los 20 individuos; sano o con la región muerta, no. Nuestros resultados no dependen de eso: el efecto está también con una tasa cinco veces menor, donde no se disparan, y en el circuito ideal (A5.8).
- Que la debilitada se esconda **más que la que falla a ratos** depende, en la red entrenada, del nivel de daño y de cuánto aprendió.
- La prueba de las lesiones muy pequeñas es de una sola red, y adaptamos a módulos una lesión y un método pensados para neuronas de sí o no. Las cuentas sin aprendizaje cambian con la forma de ajustar el método.
- Lo de los compañeros es de un circuito con dos actores idénticos y de un sistema mínimo donde el efecto es muy chico.
- Los pacientes no tienen verdad de base, se midieron una vez, y son personas con afasia, lo que puede hacer parecer más caras las lesiones chicas. El valor exacto del exponente puede estar exagerado; la dirección es más segura (A6.3). Una imagen tampoco dice si una región falla a ratos.
- Algunas decisiones se tomaron mirando el sistema sano, y algunos controles se agregaron después de ver un resultado. Está anotado con fecha y razón (A6.3 e `INVESTIGACION.md`).

### 4.4 Lo que sigue

Hacer los mapas con las dos formas de daño en redes grandes que otros ya hayan entrenado para tareas reales, porque en el laberinto solo medimos la sorpresa y qué ve cada módulo lo pusimos a mano; probarlas también en datos de inactivaciones en animales; repetir lo de los pacientes con otra cohorte; y completar la revisión de la literatura con Scopus o Web of Science.

## 5. Disponibilidad

Los programas están escritos en SCAR Nous y se compilan con su versión 0.6.0 (alfa), publicada en https://github.com/wins58xp/Scar/releases/tag/v0.6.0. Todo el código, los informes, los CSV y las referencias en Python están en este repositorio. Los datos de los pacientes (Gibson y colegas, 2024) se bajan de https://github.com/neurolabusc/AphasiaRecoveryCohortDemo; `datos_reales.py` comprueba que sea la misma versión. El conjunto original está en OpenNeuro con licencia CC0 (https://doi.org/10.18112/openneuro.ds004884.v1.0.2). Cada corrida se repite con un comando y deja una huella de 64 bits que permite comprobar que el resultado es el mismo. Las figuras se regeneran con `python3 figuras.py` (necesita matplotlib), que lee solo los archivos del repositorio y deja las imágenes en `figuras/`, en español (`figura_N.png`) y en inglés (`figure_N.png`).

Licencia: MIT (archivo `LICENSE` del repositorio), para el código, el texto, las figuras y los datos.

## Declaraciones

**Financiamiento.** Este trabajo es un proyecto personal de investigación, hecho por afición. No recibió financiamiento externo.

**Conflictos de interés.** El autor declara que no tiene.

**Ética y datos de pacientes.** No se reclutó ni se midió a nadie para este trabajo. La sección 3.7 usa datos públicos y anónimos de la Aphasia Recovery Cohort. Según sus autores, los participantes dieron su consentimiento informado y el comité de ética de la Universidad de Carolina del Sur determinó que los datos anónimos compartidos estaban exentos de más revisión (Gibson y colegas, 2024). Los datos de cada paciente no se copian en este repositorio; solo hay resultados del grupo.

## Reproducibilidad

Todas las cifras salen de corridas reproducibles del repositorio, que el autor repitió en su propio PC con las mismas huellas, salvo las de las secciones 3.3 y 3.6 y las de la explicación de la 3.5 (el circuito ideal, el compartido, las mezclas de reglas, los 16.000 ensayos, la red que predice el premio y el laberinto), que se corrieron en la nube. De los actores del circuito (3.6) y de las lesiones pequeñas (3.3) repitió en su PC una muestra de 5 individuos de cada corrida, con resultados idénticos en las 190 líneas y las 8.960 mediciones; el sistema mínimo (3.6) sigue solo en la nube.

## Referencias

- Aharonov, R., Segev, L., Meilijson, I. y Ruppin, E. (2003). Localization of function via lesion analysis. Neural Computation, 15(4), 885-913. https://doi.org/10.1162/08997660360581949
- Ahmad, A., Seth, P. y Sankarapu, V. K. (2026). Every ablation is a dose: counterweights and the semblance of self-repair. arXiv:2610.02173. https://arxiv.org/abs/2610.02173
- Aumann, R. J. y Shapley, L. S. (1974). Values of Non-Atomic Games. Princeton University Press.
- Baird, L. (1995). Residual algorithms: reinforcement learning with function approximation. ICML 1995.
- Bredenberg, C., Savin, C. y Kiani, R. (2024). Recurrent neural circuits overcome partial inactivation by compensation and re-learning. Journal of Neuroscience, 44(16), e1635232024. https://doi.org/10.1523/JNEUROSCI.1635-23.2024
- Dixit, S., Fakhar, K., Hadaeghi, F., Mineault, P., Kording, K. P. y Hilgetag, C. C. (2025). Who does what in deep learning? Multidimensional game-theoretic attribution of function of neural units. arXiv:2506.19732. https://arxiv.org/abs/2506.19732
- Fakhar, K. y Hilgetag, C. C. (2022). Systematic perturbation of an artificial neural network: a step towards quantifying causal contributions in the brain. PLOS Computational Biology, 18(6). https://doi.org/10.1371/journal.pcbi.1010250
- Farjadnasab, M. y Sirouspour, S. (2026). Mapless asynchronous coordination of heterogeneous robot teams via multi-agent reinforcement learning. arXiv:2612.17761. https://arxiv.org/abs/2612.17761
- Gibson, M., Newman-Norlund, R., Bonilha, L., Fridriksson, J., Hickok, G., Hillis, A. E., den Ouden, D.-B. y Rorden, C. (2024). The Aphasia Recovery Cohort, an open-source chronic stroke repository. Scientific Data, 11, 981. https://doi.org/10.1038/s41597-024-03819-7
- Guest, O., Caso, A. y Cooper, R. P. (2020). On simulating neural damage in connectionist networks. Computational Brain & Behavior, 3, 289-321. https://doi.org/10.1007/s42113-020-00081-z
- Hinton, G. E. y Shallice, T. (1991). Lesioning an attractor network: investigations of acquired dyslexia. Psychological Review, 98(1), 74-95.
- Huang, Y., Lin, J., Zhou, C., Yang, H. y Huang, L. (2022). Modality competition: what makes joint training of multi-modal network fail in deep learning? (Provably). ICML 2022, PMLR 162, 9226-9259. https://proceedings.mlr.press/v162/huang22e.html
- Keinan, A., Meilijson, I. y Ruppin, E. (2003). Controlled analysis of neurocontrollers with informational lesioning. Philosophical Transactions of the Royal Society A, 361(1811), 2123-2144. https://doi.org/10.1098/rsta.2003.1253
- Keinan, A., Sandbank, B., Hilgetag, C. C., Meilijson, I. y Ruppin, E. (2004). Fair attribution of functional contribution in artificial and biological networks. Neural Computation, 16(9). https://doi.org/10.1162/0899766041336387
- Li, M. y Janson, L. (2024). Optimal ablation for interpretability. NeurIPS 2024. https://arxiv.org/abs/2409.09951
- Meng, L., Gorbet, R. y Kulić, D. (2022). Partial observability during DRL for robot control. arXiv:2209.04999. https://arxiv.org/abs/2209.04999
- Nobari, H., Azimzadeh, E., Hassanlouei, H., Badicu, G., Pérez-Gómez, J. y Ardigò, L. P. (2021). Effect of physical guidance on learning a tracking task in children with cerebral palsy. International Journal of Environmental Research and Public Health, 18(13), 7136. https://doi.org/10.3390/ijerph18137136
- Ofir-Geva, S., Meilijson, I., Frenkel-Toledo, S. y Soroker, N. (2023). Use of multi-perturbation Shapley analysis in lesion studies of functional networks: the case of upper limb paresis. Human Brain Mapping, 44(4), 1320-1343. https://doi.org/10.1002/hbm.26105
- Otchy, T. M., Wolff, S. B. E., Rhee, J. Y., Pehlevan, C., Kawai, R., Kempf, A., Gobes, S. M. H. y Ölveczky, B. P. (2015). Acute off-target effects of neural circuit manipulations. Nature, 528, 358-363. https://doi.org/10.1038/nature16442
- Penedones, H., Vincent, D., Maennel, H., Gelly, S., Mann, T. y Barreto, A. (2018). Temporal difference learning with neural networks: study of the leakage propagation problem. arXiv:1807.03064. https://arxiv.org/abs/1807.03064
- Quintana, D., Bounds, H. A., Brown, J., Wang, M., Bhatla, N., Wiegert, J. S. y Adesnik, H. (2023). Dissociating instructive from permissive roles of brain circuits with reversible neural activity manipulations. bioRxiv. https://doi.org/10.1101/2023.05.11.540397
- Sasannia, S., Matsyuk, M., Wang, S. y colegas (2026). Threshold effects, cognitive decline, and longitudinal changes in white matter hyperintensity volume. Stroke, 57(9), 2695-2708. https://doi.org/10.1161/STROKEAHA.125.054810
- Schlichting, R. D. y Schneider, F. B. (1983). Fail-stop processors: an approach to designing fault-tolerant computing systems. ACM Transactions on Computer Systems, 1(3), 222-238. https://doi.org/10.1145/357369.357371
- Schultz, W., Dayan, P. y Montague, P. R. (1997). A neural substrate of prediction and reward. Science, 275(5306), 1593-1599. https://doi.org/10.1126/science.275.5306.1593
- Singh, S., Ghosh, N. y Dai, T. (2026). Managing the human fallback: skill investment under improving AI and worker mobility. arXiv:2606.29111. https://arxiv.org/abs/2606.29111
- Sunehag, P., Lever, G., Gruslys, A. y colegas (2017). Value-decomposition networks for cooperative multi-agent learning. arXiv:1706.05296. https://arxiv.org/abs/1706.05296
- Takahashi, Y. K., Langdon, A. J., Niv, Y. y Schoenbaum, G. (2016). Temporal specificity of reward prediction errors signaled by putative dopamine neurons in rat VTA depends on ventral striatum. Neuron, 91(1), 182-193. https://doi.org/10.1016/j.neuron.2016.05.015
- Toba, M. N., Malherbe, C., Zavaglia, M. y colegas (2025). Analysis of clinical anatomical correlates of motor deficits in stroke by multivariate lesion inference based on game theory. Frontiers in Neuroscience, 19. https://doi.org/10.3389/fnins.2025.1409107
- Tsitsiklis, J. N. y Van Roy, B. (1997). An analysis of temporal-difference learning with function approximation. IEEE Transactions on Automatic Control, 42(5), 674-690.
- Wickens, C. D. y Dixon, S. R. (2007). The benefits of imperfect diagnostic automation: a synthesis of the literature. Theoretical Issues in Ergonomics Science, 8(3), 201-212. https://doi.org/10.1080/14639220500370105
- Winstein, C. J., Pohl, P. S. y Lewthwaite, R. (1994). Effects of physical guidance and knowledge of results on motor learning: support for the guidance hypothesis. Research Quarterly for Exercise and Sport, 65(4), 316-323. https://doi.org/10.1080/02701367.1994.10607635
- Zavaglia, M., Malherbe, C., Schlaadt, S., Nachev, P. y Hilgetag, C. C. (2024). Ground-truth validation of uni- and multivariate lesion inference approaches. Brain Communications, 6(5). https://doi.org/10.1093/braincomms/fcae251

