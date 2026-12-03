# Semántica de Cuestiona

**Sprint:** 2 (27 de noviembre al 3 de diciembre de 2026)
**Responsables:** Ebrahim Ali y Xavier Estavillo Servin
**Revisó:** Rey David Ayala Noriega

La [especificación](especificacion-v0.2.md) dice cómo se escribe un archivo `.cst`. Este documento dice **qué significa** cada cosa que se escribe, o sea qué pieza del cuestionario se crea y qué reglas tiene que cumplir. Lo que aquí se describe es lo que hace el prototipo del Sprint 2 (`cuestiona revisar`); cuando una parte todavía no está programada se dice en qué sprint entra.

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
| `aleatorio` | Marca el cuestionario para que al aplicarlo las preguntas y opciones salgan en desorden. | Si no se escribe, el orden es el del archivo. En el Sprint 2 solo se guarda; se usa en el Sprint 4. | HU-07 |
| `seccion "S"` | Empieza una sección llamada S. Todas las preguntas que siguen pertenecen a ella hasta la siguiente `seccion`. | Las preguntas que van antes de la primera sección quedan en una sección llamada "General". Si no hay preguntas sueltas, "General" no se crea. | HU-04 |
| `pregunta TIPO "E"` | Crea una pregunta del tipo indicado con el enunciado E y la agrega a la sección actual. | El tipo solo puede ser `opcion`, `vf` o `abierta`. | HU-02, HU-03 |
| `puntos N` | La pregunta vale N puntos. | Si no se escribe, vale 1. En el Sprint 3 se agrega la regla de que N sea mayor a 0. | HU-04 |
| `* "X"` | Agrega la opción X a la pregunta y la marca como **correcta**. | Solo en preguntas `opcion`. Tiene que haber exactamente una. | HU-02 |
| `- "X"` | Agrega la opción X como **incorrecta**. | Solo en preguntas `opcion`. Junto con las `*` tiene que haber al menos 2 opciones. | HU-02 |
| `respuesta verdadero` / `respuesta falso` | Guarda cuál es la respuesta correcta de una pregunta de verdadero o falso. | Solo en preguntas `vf`, una sola vez y es obligatoria. | HU-02 |
| `acepta "a", "b"` | Guarda las respuestas que se dan por buenas en una pregunta abierta. | Solo en preguntas `abierta`. En el Sprint 3 se agrega que sea obligatoria y la comparación flexible. | HU-03 |
| `explicacion "X"` | Guarda un texto que se le muestra al alumno si contesta mal. | Cualquier tipo de pregunta, una sola vez. Se usa en el Sprint 4. | HU-07 |
| `# ...` | Comentario: todo lo que sigue se ignora. | Un `#` dentro de comillas sí es parte del texto. | HU-01 |

Las líneas que van debajo de una pregunta (opciones, `respuesta`, `acepta` y `explicacion`) pueden ir en cualquier orden. Una pregunta termina cuando empieza otra `pregunta`, una `seccion` o se acaba el archivo.

## 3. Reglas que se revisan y sus mensajes

Estos son todos los mensajes que puede dar el prototipo. Todos se muestran como `archivo:línea:columna: mensaje` y al final se dice cuántos errores hubo (HU-05).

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

## 4. Qué pasa cuando hay un error

El analizador no se detiene en el primer error (HU-05 CA3). Cuando una línea tiene un error:

- Se anota el error con su línea y columna.
- La pregunta donde estaba el error **se descarta** y el analizador se salta las líneas hasta la siguiente `pregunta` o `seccion`. A esto se le llama recuperación en **modo pánico** (Aho et al., 2006). Lo hacemos así para no mostrar errores que en realidad son consecuencia del primero; por ejemplo, si el tipo de pregunta está mal escrito, las opciones de abajo no deberían marcarse como "fuera de lugar".
- El resto del archivo se sigue revisando normal, así que un archivo con un error en cada pregunta muestra todos.

## 5. Resultado cuando no hay errores

`cuestiona revisar` muestra el título y cuántas preguntas y secciones encontró (HU-01 CA3):

```text
$ cuestiona revisar ejemplos/validos/03-repaso-completo.cst
ejemplos/validos/03-repaso-completo.cst: el cuestionario "Repaso de Procesadores de Lenguajes" no tiene errores.
Se encontraron 4 preguntas en 3 secciones.
```

## Referencias

Aho, A. V., Lam, M. S., Sethi, R. y Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2.ª ed.). Addison-Wesley.
