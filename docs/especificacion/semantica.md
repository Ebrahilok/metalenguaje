# Semántica de Cuestiona

**Sprint:** 2 (27 de noviembre al 3 de diciembre de 2026), actualizado en el Sprint 3 (4 al 6 de diciembre) y en el Sprint 4 (7 al 13 de diciembre de 2026)
**Responsables:** Ebrahim Ali y Xavier Estavillo Servin
**Revisó:** Rey David Ayala Noriega

La [especificación](especificacion-v0.2.md) dice cómo se escribe un archivo `.cst`. Este documento dice **qué significa** cada cosa que se escribe, o sea qué pieza del cuestionario se crea y qué reglas tiene que cumplir. Lo que aquí se describe es lo que hace la versión 1.0 (`cuestiona revisar`, `cuestiona aplicar` y `cuestiona exportar`). Lo que se agregó en el Sprint 3 está en las secciones 3.3, 6 y 7, y lo del Sprint 4 en las secciones 7 y 8.

## 1. Cómo se procesa un archivo

Un archivo pasa por tres partes, una después de otra:

1. **Analizador léxico** (`src/cuestiona/lexico.py`): separa el texto en tokens (palabras, textos entre comillas, números, `*`, `-`, comas y fin de línea). Aquí se quitan los comentarios y las líneas vacías.
2. **Analizador sintáctico** (`src/cuestiona/sintactico.py`): revisa que los tokens vayan en el orden de la gramática y arma el `Cuestionario` con sus secciones, preguntas y opciones.
3. **Validador** (`src/cuestiona/validador.py`): revisa las reglas que la gramática no puede revisar sola, como que haya una sola opción correcta.

Los errores de las tres partes se juntan, se ordenan por línea y se muestran todos al final. Si hay al menos un error, el cuestionario **no se puede usar** (ni aplicar ni exportar) y el programa termina con código 1.

## 2. Qué significa cada construcción

| Construcción | Qué crea o qué hace | Valores por defecto y reglas | Historia |
|---|---|---|---|
| `cuestionario "T"` | Crea el cuestionario con el título T. Tiene que ser la primera línea útil del archivo. | El título no puede estar vacío ni ser solo espacios. Solo puede haber una línea `cuestionario`. | HU-01 |
| `aleatorio` | Marca el cuestionario para que al aplicarlo las preguntas y opciones salgan en desorden. | Si no se escribe, el orden es el del archivo. Al aplicar, las preguntas se revuelven dentro de su sección y las opciones dentro de su pregunta; las secciones no cambian de lugar. | HU-07 |
| `seccion "S"` | Empieza una sección llamada S. Todas las preguntas que siguen pertenecen a ella hasta la siguiente `seccion`. | Las preguntas que van antes de la primera sección quedan en una sección llamada "General". Si no hay preguntas sueltas, "General" no se crea. Al aplicar, cada sección da su propio puntaje. | HU-04 |
| `pregunta TIPO "E"` | Crea una pregunta del tipo indicado con el enunciado E y la agrega a la sección actual. | El tipo solo puede ser `opcion`, `vf` o `abierta`. | HU-02, HU-03 |
| `puntos N` | La pregunta vale N puntos. | Si no se escribe, vale 1. N tiene que ser mayor a 0. El total del cuestionario es la suma de los puntos de todas las preguntas. | HU-04 |
| `* "X"` | Agrega la opción X a la pregunta y la marca como **correcta**. | Solo en preguntas `opcion`. Tiene que haber exactamente una. | HU-02 |
| `- "X"` | Agrega la opción X como **incorrecta**. | Solo en preguntas `opcion`. Junto con las `*` tiene que haber al menos 2 opciones. | HU-02 |
| `respuesta verdadero` / `respuesta falso` | Guarda cuál es la respuesta correcta de una pregunta de verdadero o falso. | Solo en preguntas `vf`, una sola vez y es obligatoria. | HU-02 |
| `acepta "a", "b"` | Guarda las respuestas que se dan por buenas en una pregunta abierta. | Solo en preguntas `abierta`. Es obligatoria y ninguna respuesta puede estar vacía. Al comparar se ignoran mayúsculas, acentos y espacios de más (sección 6). | HU-03 |
| `explicacion "X"` | Guarda un texto que se le muestra al alumno si contesta mal. | Cualquier tipo de pregunta, una sola vez. Solo se muestra si el alumno contesta mal. | HU-07 |
| `# ...` | Comentario: todo lo que sigue se ignora. | Un `#` dentro de comillas sí es parte del texto. | HU-01 |

Las líneas que van debajo de una pregunta (opciones, `respuesta`, `acepta` y `explicacion`) pueden ir en cualquier orden. Una pregunta termina cuando empieza otra `pregunta`, una `seccion` o se acaba el archivo.

## 3. Reglas que se revisan y sus mensajes

Estos son todos los mensajes que puede dar `cuestiona revisar`. Todos se muestran como `archivo:línea:columna: mensaje` y al final se dice cuántos errores hubo (HU-05).

### 3.1 Errores al leer el texto (analizador léxico)

| Situación | Mensaje |
|---|---|
| Unas comillas que no se cierran | `falta cerrar las comillas del texto.` |
| Un carácter que no es del lenguaje fuera de comillas (`¿`, `@`, `;`) | `no se reconoce el carácter '¿'. Si es parte de un texto, ponlo dentro de las comillas.` |

### 3.2 Errores de escritura (analizador sintáctico)

| Situación | Mensaje |
|---|---|
| Archivo vacío o con puros comentarios | `el archivo está vacío o solo tiene comentarios, así que no tiene título. La primera línea debe ser cuestionario "Título".` |
| La primera línea no es `cuestionario` | `el archivo tiene que empezar con cuestionario "Título".` |
| Falta el texto entre comillas | `falta el título del cuestionario entre comillas, se encontró ...` (igual para el nombre de la sección, el enunciado, la opción, etc.) |
| No hay ninguna pregunta | `el cuestionario no tiene preguntas. Agrega al menos una con pregunta.` |
| Palabra clave con acento o mayúscula | `'sección' se escribe 'seccion', en minúsculas y sin acento.` |
| Palabra mal escrita | `no se reconoce 'pregnta'. ¿Quisiste decir 'pregunta'?` |
| Tipo de pregunta desconocido | `no se reconoce 'multiple'. Los tipos son opcion, vf o abierta.` |
| `puntos` sin número | `después de puntos va un número entero, se encontró ...` |
| `respuesta` con otro valor | `la respuesta solo puede ser verdadero o falso, se encontró 'si'.` |
| Línea de detalle en el tipo equivocado | `las opciones con * o - solo van en preguntas de tipo opcion.` (y parecidos para `respuesta` y `acepta`) |
| `respuesta` o `explicacion` repetida | `esta pregunta ya tiene una respuesta.` / `esta pregunta ya tiene una explicación.` |
| `puntos` con número negativo (`puntos -2`) | `los puntos no pueden ser negativos. Escribe un número mayor a 0.` |
| Línea de detalle sin pregunta arriba | `esta línea tiene que ir debajo de una pregunta.` |
| Algo de más al final de una línea | `sobra ... en esta línea.` |
| Otra línea `cuestionario` | `el archivo ya tiene título; cuestionario solo va en la primera línea.` |

### 3.3 Errores de significado (validador)

| Regla | Mensaje |
|---|---|
| Título vacío (regla 1) | `el cuestionario no tiene título. Escribe el nombre entre las comillas.` |
| Pregunta `opcion` sin opciones (regla 3) | `la pregunta no tiene opciones. Agrega al menos 2, marcando la correcta con *.` |
| Pregunta `opcion` con 1 opción (regla 3) | `la pregunta solo tiene 1 opción y necesita al menos 2.` |
| Ninguna opción con `*` (regla 3) | `la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.` |
| Más de una opción con `*` (regla 3) | `la pregunta tiene 2 opciones marcadas con * y solo una puede ser la correcta.` |
| Pregunta `vf` sin respuesta (regla 4) | `la pregunta de verdadero o falso no tiene respuesta. Agrega una línea respuesta verdadero o respuesta falso.` |
| Pregunta `abierta` sin `acepta` (regla 5, Sprint 3) | `la pregunta abierta no tiene respuestas aceptadas. Agrega una línea acepta "respuesta" con al menos una.` |
| Una respuesta de `acepta` vacía (regla 5, Sprint 3) | `una de las respuestas aceptadas está vacía. Escribe la respuesta entre las comillas.` |
| `puntos 0` (regla 6, Sprint 3) | `la pregunta vale 0 puntos y tiene que valer al menos 1.` |

Los puntos negativos se marcan en el analizador sintáctico y no aquí, porque la gramática solo acepta un número sin signo después de `puntos`. Para el docente no hay diferencia: el mensaje dice lo mismo con palabras sencillas.

## 4. Qué pasa cuando hay un error

El analizador no se detiene en el primer error (HU-05 CA3). Cuando una línea tiene un error:

- Se anota el error con su línea y columna.
- La pregunta donde estaba el error **se descarta** y el analizador se salta las líneas hasta la siguiente `pregunta` o `seccion`. A esto se le llama recuperación en **modo pánico** (Aho et al., 2006). Lo hacemos así para no mostrar errores que en realidad son consecuencia del primero; por ejemplo, si el tipo de pregunta está mal escrito, las opciones de abajo no deberían marcarse como "fuera de lugar".
- El resto del archivo se sigue revisando normal, así que un archivo con un error en cada pregunta muestra todos.

## 5. Resultado cuando no hay errores

`cuestiona revisar` muestra el título, cuántas preguntas y secciones encontró (HU-01 CA3) y cuánto vale en total (HU-04 CA4):

```text
$ cuestiona revisar ejemplos/validos/03-repaso-completo.cst
ejemplos/validos/03-repaso-completo.cst: el cuestionario "Repaso de Procesadores de Lenguajes" no tiene errores.
Se encontraron 4 preguntas en 3 secciones.
En total vale 5 puntos.
```

## 6. Cómo se compara una respuesta abierta (Sprint 3)

Antes de comparar, la respuesta del alumno y cada respuesta de `acepta` se pasan por la misma "limpieza" (`normalizar` en `src/cuestiona/interprete.py`):

1. Todo se pasa a minúsculas.
2. Se quitan los acentos (`á` queda como `a`). La `ñ` se respeta, porque no es un acento: `año` y `ano` son palabras diferentes.
3. Se quitan los espacios del inicio y del final, y varios espacios seguidos quedan como uno solo.

La respuesta es correcta si queda igual a cualquiera de las de `acepta` (HU-03 CA1 y CA3). Por ejemplo, con `acepta "expresiones regulares", "regex"` se aceptan `Expresiones Regulares`, `expresiónes  regulares` y `REGEX`, pero no `expresion regular`: las formas distintas de decirlo las tiene que escribir el docente.

## 7. Qué hace `cuestiona aplicar` (Sprint 3)

El intérprete (`src/cuestiona/interprete.py`) solo trabaja con un cuestionario que pasó las tres revisiones sin errores. Si hay errores, los muestra igual que `revisar` y agrega `El cuestionario no se puede aplicar hasta que se corrijan los errores.` (HU-06 CA5).

| Momento | Qué pasa | Historia |
|---|---|---|
| Inicio | Muestra el título, cuántas preguntas tiene y cuánto vale en total. | HU-06 |
| Cada pregunta | Muestra `Pregunta N de M (sección S, P puntos)`, el enunciado y, si es de opción, las opciones con letra (`a)`, `b)`...). Si es `vf`, muestra `v) verdadero` y `f) falso`. | HU-06 CA1 |
| Respuesta de opción | Se escribe la letra, en mayúscula o minúscula. Si no es una letra de las opciones, se vuelve a preguntar. | HU-06 CA2 |
| Respuesta de `vf` | Se escribe `v`, `f`, `verdadero` o `falso`. Otra cosa se vuelve a preguntar. | HU-06 CA2 |
| Respuesta abierta | Cualquier texto que no esté vacío; se compara como dice la sección 6. Si está vacía se vuelve a preguntar. | HU-03 CA3 |
| Calificación | Una pregunta bien suma todos sus puntos y una mal suma 0. No hay puntos parciales. | HU-04 CA1 |
| Final | Muestra los puntos de cada sección, la calificación total con porcentaje y las preguntas que estuvieron mal con lo que contestó el alumno y la respuesta correcta. | HU-06 CA3 y CA4, HU-04 CA7 |

En el Sprint 4 se agregó la HU-07:

| Situación | Qué pasa | Historia |
|---|---|---|
| El alumno contesta mal una pregunta con `explicacion` | Se muestra `Explicación: ...` justo después de su respuesta y otra vez en la lista del final. | HU-07 CA1 |
| La contesta bien, o la pregunta no tiene `explicacion` | No se muestra nada extra. | HU-07 CA2 y CA3 |
| El cuestionario dice `aleatorio` | Las preguntas de cada sección y las opciones de cada pregunta salen en desorden cada vez. Las letras (`a)`, `b)`...) se ponen según el orden en que se ven, y se califica con la opción elegida, no con su lugar en el archivo. | HU-07 CA4 y CA5 |
| No dice `aleatorio` | Todo sale en el orden del archivo. | HU-07 CA6 |
| Se usa `--semilla N` | El desorden sale siempre igual para el mismo N (sirve para demostraciones y pruebas). | HU-07 |

Si la entrada se termina antes de contestar todo (por ejemplo, con Ctrl+Z en Windows), el programa dice `Se terminó la entrada antes de contestar todas las preguntas.` y termina con código 1. Con Ctrl+C dice `Se canceló el cuestionario.`

## Referencias

Aho, A. V., Lam, M. S., Sethi, R. y Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2.ª ed.). Addison-Wesley.

## 8. Qué hace `cuestiona exportar` (Sprint 4)

Igual que `aplicar`, solo trabaja con un cuestionario sin errores. Si hay errores los muestra y dice `No se creó ningún archivo porque el cuestionario tiene errores.` (HU-08 CA6). Si no, crea los archivos junto al `.cst`, con el mismo nombre:

| Formato | Qué contiene | Historia |
|---|---|---|
| `ARCHIVO.json` | Todo el cuestionario, con las respuestas: título, `aleatorio`, total de puntos y cada sección con sus preguntas (tipo, enunciado, puntos, opciones con `correcta`, `respuesta` como `true` o `false`, `aceptadas`, explicación y línea). | HU-08 CA1 y CA2 |
| `ARCHIVO.html` | Una página que se abre sin internet. El alumno contesta, presiona Calificar y ve su resultado por sección, qué tuvo mal y las explicaciones. Si el cuestionario dice `aleatorio`, la página también revuelve preguntas y opciones. | HU-08 CA3 y CA4, HU-07 |

En la página no se escriben las respuestas correctas (HU-08 CA5). Por cada pregunta se guarda la huella SHA-256 de `sal|valor`, donde `valor` es el número de la opción correcta (empezando en 0), `v` o `f`, o cada respuesta de `acepta` ya normalizada como en la sección 6, y `sal` es un texto al azar distinto en cada exportación y en cada pregunta. Al calificar, la página saca la huella de lo que contestó el alumno con la misma limpieza y la compara. La explicación va codificada en base64 para que tampoco se lea a simple vista, porque a veces da pistas de la respuesta.
