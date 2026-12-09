# Manual de usuario de Cuestiona

**Versión:** 1.0 (Sprint 4, diciembre de 2026)
**Para quién es:** docentes que quieren escribir sus cuestionarios en un archivo de texto y aplicarlos en la consola o en una página web.

Cuestiona es un lenguaje pequeño para escribir cuestionarios. Escribes el examen en un archivo `.cst`, con palabras en español, y la herramienta revisa que esté bien escrito, lo aplica en la consola o lo convierte en una página web y en un archivo JSON. Este manual explica cómo instalarla, cómo escribir cada tipo de pregunta y qué hacer cuando aparece un error. Si ya sabes usarla y solo quieres consultar algo rápido, está la [guía rápida](guia-rapida.md).

## Contenido

1. [Instalación](#1-instalación)
2. [Tu primer cuestionario](#2-tu-primer-cuestionario)
3. [Reglas generales del archivo](#3-reglas-generales-del-archivo)
4. [Palabras clave](#4-palabras-clave)
5. [Tipos de pregunta](#5-tipos-de-pregunta)
6. [Puntos, secciones, explicaciones y orden aleatorio](#6-puntos-secciones-explicaciones-y-orden-aleatorio)
7. [Comandos](#7-comandos)
8. [Ejemplos válidos](#8-ejemplos-válidos)
9. [Ejemplos inválidos y cómo arreglarlos](#9-ejemplos-inválidos-y-cómo-arreglarlos)
10. [Preguntas frecuentes](#10-preguntas-frecuentes)

## 1. Instalación

Se necesita **Python 3.11 o superior**. Para saber si ya lo tienes, abre PowerShell y escribe `py --version` (en Mac o Linux, `python3 --version`). Si no lo tienes, se descarga de [python.org](https://www.python.org/downloads/); al instalarlo en Windows marca la casilla "Add Python to PATH".

**Opción A: instalar la herramienta (recomendada).** Desde la carpeta del repositorio:

```powershell
py -m pip install -e .
cuestiona ayuda
```

Si `cuestiona ayuda` muestra la lista de comandos, ya quedó. A partir de aquí todos los ejemplos usan `cuestiona`.

**Opción B: sin instalar nada.** También funciona desde la carpeta del repositorio así:

```powershell
$env:PYTHONPATH="src"
py -m cuestiona ayuda
```

En ese caso, donde el manual diga `cuestiona`, escribe `py -m cuestiona`. La variable `PYTHONPATH` se pierde al cerrar PowerShell y hay que volver a ponerla.

## 2. Tu primer cuestionario

1. Abre el Bloc de notas (o cualquier editor de texto) y escribe:

   ```text
   cuestionario "Mi primer examen"

   pregunta vf "Un token es la pieza más pequeña con significado."
     respuesta verdadero
   ```

2. Guárdalo como `examen.cst`. En el Bloc de notas elige **Tipo: Todos los archivos** y **Codificación: UTF-8**; si no, puede quedar como `examen.cst.txt`.
3. Revisa que esté bien escrito:

   ```text
   > cuestiona revisar examen.cst
   examen.cst: el cuestionario "Mi primer examen" no tiene errores.
   Se encontró 1 pregunta en 1 sección.
   En total vale 1 punto.
   ```

4. Contéstalo en la consola con `cuestiona aplicar examen.cst`, o crea la página web con `cuestiona exportar examen.cst` y ábrela con doble clic.

## 3. Reglas generales del archivo

- El archivo tiene extensión **`.cst`** y se guarda en **UTF-8**.
- **Una instrucción por línea.** La primera línea útil siempre es `cuestionario "Título"`.
- Los textos van **entre comillas dobles**: `"¿Qué es un token?"`. Los signos `¿ ? ¡ !` y las letras con acento solo pueden ir dentro de las comillas.
- Las palabras clave van **en minúsculas y sin acento**: `seccion`, `explicacion`, `opcion`.
- La sangría (espacios al inicio) es opcional; solo sirve para que se lea mejor.
- Puedes dejar líneas vacías donde quieras.
- Todo lo que va después de `#` es un **comentario** y se ignora, menos si el `#` está dentro de comillas (`"C#"` es texto).

## 4. Palabras clave

| Palabra | Cómo se escribe | Para qué sirve | ¿Obligatoria? |
|---|---|---|---|
| `cuestionario` | `cuestionario "Título"` | El título. Va en la primera línea y solo una vez. | Sí |
| `aleatorio` | `cuestionario "Título" aleatorio` | Revuelve las preguntas y las opciones al aplicar (sección 6). | No |
| `seccion` | `seccion "Nombre"` | Agrupa las preguntas que siguen. | No |
| `pregunta` | `pregunta TIPO "Enunciado"` | Empieza una pregunta. TIPO es `opcion`, `vf` o `abierta`. | Sí, al menos una |
| `puntos` | `pregunta ... "Enunciado" puntos 2` | Cuánto vale la pregunta. Si no se pone, vale 1. | No |
| `*` | `* "Texto"` | Opción **correcta** de una pregunta `opcion`. | Sí, una en cada `opcion` |
| `-` | `- "Texto"` | Opción **incorrecta** de una pregunta `opcion`. | No |
| `respuesta` | `respuesta verdadero` o `respuesta falso` | La respuesta de una pregunta `vf`. | Sí, en cada `vf` |
| `acepta` | `acepta "resp 1", "resp 2"` | Respuestas que se dan por buenas en una pregunta `abierta`. | Sí, en cada `abierta` |
| `explicacion` | `explicacion "Texto"` | Lo que ve el alumno si contesta mal. | No |
| `#` | `# nota` | Comentario. | No |

Las líneas de abajo de una pregunta (opciones, `respuesta`, `acepta` y `explicacion`) pueden ir en cualquier orden. Una pregunta termina cuando empieza otra `pregunta`, una `seccion` o se acaba el archivo.

## 5. Tipos de pregunta

### Opción múltiple (`opcion`)

Lleva **al menos 2 opciones** y **exactamente una** marcada con `*`.

```text
pregunta opcion "¿Qué hace el analizador léxico?" puntos 2
  * "Separa el texto en tokens"
  - "Ejecuta el programa"
  - "Dibuja la interfaz"
```

Al aplicarla, el alumno contesta con la letra de la opción (`a`, `b`, `c`...).

### Verdadero o falso (`vf`)

Lleva **una sola** línea `respuesta` con `verdadero` o `falso` (no `si`, `no`, `V` ni `F`).

```text
pregunta vf "Un comentario se vuelve un token."
  respuesta falso
```

Al aplicarla, el alumno contesta con `v` o `f` (también acepta `verdadero` o `falso`).

### Respuesta abierta (`abierta`)

Lleva una línea `acepta` con una o más respuestas, separadas por coma.

```text
pregunta abierta "¿Con qué se reconocen los tokens?"
  acepta "expresiones regulares", "regex"
```

La respuesta del alumno se compara **sin importar mayúsculas, acentos ni espacios de más**: con el ejemplo de arriba se acepta `Expresiones Regulares`, `expresiónes  regulares` o `REGEX`. Lo que no se acepta son palabras distintas (`expresion regular`, en singular), así que escribe en `acepta` todas las formas que quieras dar por buenas. La `ñ` sí cuenta: `año` y `ano` son diferentes.

## 6. Puntos, secciones, explicaciones y orden aleatorio

**Puntos.** `puntos N` va al final de la línea de la pregunta. N es un número entero mayor a 0; sin `puntos`, la pregunta vale 1. Una pregunta bien vale todos sus puntos y una mal vale 0 (no hay puntos parciales). `cuestiona revisar` te dice cuánto vale el cuestionario en total.

**Secciones.** `seccion "Nombre"` agrupa todas las preguntas que siguen hasta la siguiente sección. Las preguntas que escribas antes de la primera sección quedan en una sección llamada "General". Al final de `aplicar` se muestra el puntaje de cada sección.

**Explicaciones.** Si una pregunta tiene `explicacion "..."` y el alumno la contesta mal, se le muestra la explicación en ese momento y otra vez en el resumen del final. Si la contesta bien, no se muestra.

**Orden aleatorio.** Si escribes `aleatorio` después del título, cada vez que se aplica el cuestionario las preguntas de cada sección y las opciones de cada pregunta salen en otro orden. Las secciones se quedan en su lugar para que el puntaje por sección se siga entendiendo. La calificación no cambia: lo que cuenta es la opción que el alumno eligió, no su letra. Para repetir siempre el mismo orden (por ejemplo, para una demostración) usa `--semilla` con cualquier número:

```text
cuestiona aplicar repaso.cst --semilla 7
```

## 7. Comandos

| Comando | Qué hace |
|---|---|
| `cuestiona revisar ARCHIVO.cst` | Revisa que esté bien escrito. Si está bien, dice cuántas preguntas, secciones y puntos tiene. Si no, muestra todos los errores. |
| `cuestiona aplicar ARCHIVO.cst` | Hace las preguntas una por una en la consola y al final da la calificación. |
| `cuestiona exportar ARCHIVO.cst` | Crea `ARCHIVO.json` y `ARCHIVO.html` en la misma carpeta. |
| `cuestiona exportar ARCHIVO.cst --json` | Crea solo el JSON. |
| `cuestiona exportar ARCHIVO.cst --html` | Crea solo la página. |
| `cuestiona ayuda` | Muestra la lista de comandos. |

Si el archivo tiene errores, **ni `aplicar` ni `exportar` hacen nada**: muestran los errores para que los corrijas primero. El programa termina con código 0 si todo salió bien y con 1 si hubo errores.

### Aplicar en la consola

```text
> cuestiona aplicar repaso.cst
Repaso de Procesadores de Lenguajes
4 preguntas, 5 puntos en total. Escribe tu respuesta y presiona Enter.

Pregunta 1 de 4 (sección General, 1 punto)
EBNF sirve para escribir reglas de un lenguaje.
  v) verdadero
  f) falso
Tu respuesta: si
Escribe v si es verdadero o f si es falso.
Tu respuesta: v
...
Resultado
  General: 1 de 1 punto
  Análisis léxico: 2 de 3 puntos
  Análisis sintáctico: 1 de 1 punto
Calificación: 4 de 5 puntos (80%).

Preguntas que tuviste mal:
  3. ¿Con qué se reconocen los tokens?
     Contestaste: automatas
     Respuesta correcta: expresiones regulares (también se acepta: regex)
     Explicación: Cada token se puede describir con un patrón.
```

Si escribes algo que no es válido (una letra que no existe, `si` en una de verdadero o falso, o una respuesta vacía), la pregunta se vuelve a hacer. Para salir antes de terminar presiona Ctrl+C. La sesión completa está en [`ejemplos/aplicar/`](../ejemplos/aplicar/).

### Exportar a JSON y HTML

```text
> cuestiona exportar repaso.cst
Se creó repaso.json.
Se creó repaso.html.
```

- **El JSON** tiene todo el cuestionario, con las respuestas correctas, para usarlo en otra aplicación. Cada pregunta guarda su tipo, enunciado, puntos, opciones (con `correcta`), `respuesta` (`true` o `false`) o `aceptadas`, la explicación y la línea del archivo. Ejemplo: [`ejemplos/exportar/03-repaso-completo.json`](../ejemplos/exportar/03-repaso-completo.json).
- **La página HTML** se abre con doble clic en cualquier navegador y no necesita internet ni instalar nada. El alumno contesta, presiona **Calificar** y ve qué tuvo bien, la respuesta correcta de las de opción y de verdadero o falso, la explicación de las que tuvo mal y su calificación por sección. Con **Volver a intentar** empieza de nuevo. Ejemplo: [`ejemplos/exportar/03-repaso-completo.html`](../ejemplos/exportar/03-repaso-completo.html).

Las respuestas correctas **no aparecen escritas en la página**, ni siquiera si el alumno abre el código con "Ver código fuente". La página solo guarda una "huella" de cada respuesta, un texto de letras y números que sale de ella pero del que no se puede sacar la respuesta, y compara la huella de lo que contestó el alumno. Esto evita que la respuesta se vea a simple vista, pero no es seguridad fuerte: alguien que sepa programar podría probar cada opción. Para un examen con calificación importante, mejor aplícalo en la consola. **El JSON sí tiene las respuestas: no se lo compartas a los alumnos.**

## 8. Ejemplos válidos

Están en [`ejemplos/validos/`](../ejemplos/validos/). Este es el resultado de `cuestiona revisar` con cada uno:

| Archivo | Qué muestra | Resultado esperado |
|---|---|---|
| `01-minimo.cst` | El cuestionario más corto posible: título y una pregunta. | `Se encontró 1 pregunta en 1 sección.` `En total vale 1 punto.` |
| `02-opcion-y-vf.cst` | Opción múltiple con puntos, verdadero o falso y comentarios. | `Se encontraron 3 preguntas en 1 sección.` `En total vale 4 puntos.` |
| `03-repaso-completo.cst` | Los tres tipos, secciones, `aleatorio` y explicaciones. | `Se encontraron 4 preguntas en 3 secciones.` `En total vale 5 puntos.` |
| `04-gato-en-comillas.cst` | Un `#` dentro de comillas no es comentario. | `Se encontró 1 pregunta en 1 sección.` `En total vale 1 punto.` |
| `05-validacion-docente.cst` | Un examen real de 12 preguntas en 4 secciones. | `Se encontraron 12 preguntas en 4 secciones.` `En total vale 17 puntos.` |

Así se ve `03-repaso-completo.cst`:

```text
# Repaso del primer parcial
cuestionario "Repaso de Procesadores de Lenguajes" aleatorio

pregunta vf "EBNF sirve para escribir reglas de un lenguaje."   # queda en "General"
  respuesta verdadero

seccion "Análisis léxico"

pregunta opcion "¿Qué hace el analizador léxico?" puntos 2
  * "Separa el texto en tokens"
  - "Ejecuta el programa"
  - "Dibuja la interfaz"

pregunta abierta "¿Con qué se reconocen los tokens?"
  acepta "expresiones regulares", "regex"
  explicacion "Cada token se puede describir con un patrón."

seccion "Análisis sintáctico"

pregunta opcion "¿Qué recibe el analizador sintáctico?"
  - "El archivo sin leer"
  * "La lista de tokens"
  explicacion "Primero pasa el léxico y luego el sintáctico."
```

## 9. Ejemplos inválidos y cómo arreglarlos

Están en [`ejemplos/invalidos/`](../ejemplos/invalidos/); al lado de cada uno hay un archivo `.esperado` con la salida exacta. Cada error dice `archivo:línea:columna: mensaje`, o sea en qué línea y en qué columna (letra) está el problema, y al final cuántos errores hubo. La herramienta no se detiene en el primer error: muestra todos.

**01-sin-titulo.cst**

```text
cuestionario ""
pregunta opcion "¿Cuál es la correcta?"
  - "Esta no"
  - "Esta tampoco"
```

```text
01-sin-titulo.cst:1:14: el cuestionario no tiene título. Escribe el nombre entre las comillas.
01-sin-titulo.cst:2:1: la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.
Se encontraron 2 errores.
```

Arreglo: escribe un título entre las comillas y cambia el `-` de la opción correcta por `*`.

**05-opciones-incorrectas.cst** (una pregunta con 1 opción, una con 2 correctas, una sin correcta y una sin opciones)

```text
05-opciones-incorrectas.cst:3:1: la pregunta solo tiene 1 opción y necesita al menos 2.
05-opciones-incorrectas.cst:6:1: la pregunta tiene 2 opciones marcadas con * y solo una puede ser la correcta.
05-opciones-incorrectas.cst:11:1: la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.
05-opciones-incorrectas.cst:15:1: la pregunta no tiene opciones. Agrega al menos 2, marcando la correcta con *.
Se encontraron 4 errores.
```

**06-verdadero-falso.cst**

```text
06-verdadero-falso.cst:3:1: la pregunta de verdadero o falso no tiene respuesta. Agrega una línea respuesta verdadero o respuesta falso.
06-verdadero-falso.cst:6:13: la respuesta solo puede ser verdadero o falso, se encontró 'si'.
06-verdadero-falso.cst:10:3: esta pregunta ya tiene una respuesta.
Se encontraron 3 errores.
```

**07-palabras-mal-escritas.cst** (la herramienta sugiere la palabra correcta)

```text
cuestionario "Palabras mal escritas"

sección "Tema 1"

pregunta opcion "¿Cuál es correcta?"
  * "Esta"
  - "Esta no"
  explicasion "Así no se escribe explicacion."

pregunta multiple "¿Cuál tipo es?"
  * "Ninguno"
```

```text
07-palabras-mal-escritas.cst:3:1: 'sección' se escribe 'seccion', en minúsculas y sin acento.
07-palabras-mal-escritas.cst:8:3: no se reconoce 'explicasion'. ¿Quisiste decir 'explicacion'?
07-palabras-mal-escritas.cst:10:10: no se reconoce 'multiple'. Los tipos son opcion, vf o abierta.
Se encontraron 3 errores.
```

**08-errores-lexicos.cst** (comillas sin cerrar y signos fuera de comillas)

```text
08-errores-lexicos.cst:3:13: falta cerrar las comillas del texto.
08-errores-lexicos.cst:6:17: no se reconoce el carácter '¿'. Si es parte de un texto, ponlo dentro de las comillas.
Se encontraron 2 errores.
```

**09-abierta-sin-acepta.cst**

```text
09-abierta-sin-acepta.cst:3:1: la pregunta abierta no tiene respuestas aceptadas. Agrega una línea acepta "respuesta" con al menos una.
09-abierta-sin-acepta.cst:6:1: una de las respuestas aceptadas está vacía. Escribe la respuesta entre las comillas.
Se encontraron 2 errores.
```

**10-puntos-invalidos.cst** (`puntos 0`, `puntos -2` y `puntos dos`)

```text
10-puntos-invalidos.cst:3:1: la pregunta vale 0 puntos y tiene que valer al menos 1.
10-puntos-invalidos.cst:6:45: los puntos no pueden ser negativos. Escribe un número mayor a 0.
10-puntos-invalidos.cst:9:47: después de puntos va un número entero, se encontró 'dos'.
Se encontraron 3 errores.
```

Los otros tres ejemplos inválidos son un archivo vacío (`02`), uno que solo tiene comentarios (`03`) y uno sin la línea `cuestionario` (`04`).

### Tabla de errores comunes

| Si el programa dice... | Arreglo |
|---|---|
| `el cuestionario no tiene título` | Escribe algo entre las comillas de `cuestionario ""`. |
| `el archivo tiene que empezar con cuestionario "Título"` | Agrega la línea `cuestionario` hasta arriba. |
| `el archivo está vacío o solo tiene comentarios` | Agrega el título y al menos una pregunta. |
| `el cuestionario no tiene preguntas` | Agrega al menos una línea `pregunta`. |
| `la pregunta no tiene ninguna opción correcta` | Cambia el `-` de la correcta por `*`. |
| `... opciones marcadas con * y solo una puede ser la correcta` | Deja un solo `*`. |
| `la pregunta solo tiene 1 opción` / `no tiene opciones` | Agrega opciones hasta tener al menos 2. |
| `la pregunta de verdadero o falso no tiene respuesta` | Agrega `respuesta verdadero` o `respuesta falso`. |
| `la respuesta solo puede ser verdadero o falso` | Escribe `verdadero` o `falso`. |
| `esta pregunta ya tiene una respuesta` / `una explicación` | Borra la línea repetida. |
| `la pregunta abierta no tiene respuestas aceptadas` | Agrega `acepta "respuesta"`. |
| `una de las respuestas aceptadas está vacía` | Escribe algo entre las comillas o quita esa respuesta. |
| `la pregunta vale 0 puntos` / `los puntos no pueden ser negativos` | Usa un número de 1 en adelante, o quita `puntos`. |
| `después de puntos va un número entero` | Escribe el número con cifras: `puntos 3`, no `puntos tres`. |
| `'sección' se escribe 'seccion'` | Quita el acento o la mayúscula. |
| `no se reconoce 'xxx'. ¿Quisiste decir...?` | Corrige la palabra como sugiere. |
| `falta cerrar las comillas del texto` | Pon la comilla de cierre `"`. |
| `no se reconoce el carácter '¿'` | Ese texto tiene que ir dentro de comillas. |
| `esta línea tiene que ir debajo de una pregunta` | La opción o respuesta quedó sin pregunta arriba. |
| `las opciones con * o - solo van en preguntas de tipo opcion` | Cambia el tipo de la pregunta o quita las opciones (igual con `respuesta` y `acepta`). |
| `sobra ... en esta línea` | Quita lo que está de más, o pásalo a su propia línea. |

## 10. Preguntas frecuentes

**El programa dice que no se encontró el archivo.** Revisa que estés en la carpeta donde está el `.cst` (con `cd`) o escribe la ruta completa. En Windows revisa también que no se haya guardado como `.cst.txt`.

**Los acentos se ven raros en el mensaje de error o en el archivo.** El `.cst` tiene que estar guardado en UTF-8. En el Bloc de notas, al guardar, elige "Codificación: UTF-8".

**Quiero guardar la salida en un archivo y los acentos salen mal.** En PowerShell, antes de correr el comando, escribe `$env:PYTHONIOENCODING="utf-8"`. Después ya puedes usar `cuestiona revisar repaso.cst > salida.txt`.

**¿Puedo contestar `aplicar` con un archivo de respuestas?** Sí, una respuesta por línea: `Get-Content respuestas.txt | cuestiona aplicar repaso.cst` en PowerShell, o `cuestiona aplicar repaso.cst < respuestas.txt` en otras consolas. Así se hicieron las pruebas de `ejemplos/aplicar/`.

**¿Por qué me salen las preguntas en otro orden?** El cuestionario tiene `aleatorio`. Quítalo para que salgan en el orden del archivo, o usa `--semilla` para que salga siempre en el mismo orden revuelto.

**¿Puedo poner puntos con decimales (1.5)?** No, solo números enteros. Si necesitas medio punto, multiplica todos los puntos por 2.

**¿Se guardan las respuestas de los alumnos?** No. La herramienta muestra la calificación pero no la guarda; eso quedó fuera del alcance del proyecto.
