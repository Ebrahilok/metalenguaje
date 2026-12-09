# Guía rápida de Cuestiona

Una hoja de consulta para escribir un cuestionario `.cst` sin errores. Todo con más detalle, ejemplos y preguntas frecuentes está en el [manual de usuario](manual-de-usuario.md).

## 1. Cómo correrlo

Desde la carpeta `metalenguaje`, en PowerShell:

```powershell
$env:PYTHONPATH="src"
py -m cuestiona revisar mi-examen.cst
py -m cuestiona aplicar mi-examen.cst
py -m cuestiona exportar mi-examen.cst
```

- `revisar` dice si el archivo está bien escrito. Si está bien, muestra el título, cuántas preguntas y secciones encontró y cuántos puntos vale en total.
- Si tiene errores, los muestra todos con `archivo:línea:columna: mensaje` y al final cuántos fueron.
- `aplicar` hace las preguntas una por una en la consola. En las de opción se contesta con la letra (`a`, `b`, `c`...), en las de verdadero o falso con `v` o `f`, y en las abiertas se escribe la respuesta. Al final muestra la calificación, los puntos de cada sección y las preguntas que estuvieron mal con su respuesta correcta.
- Si el archivo tiene errores, `aplicar` no lo aplica y muestra los errores.
- `exportar` crea `mi-examen.json` y `mi-examen.html` en la misma carpeta. La página se abre con doble clic, el alumno la contesta y presiona Calificar; las respuestas correctas no se ven en el código de la página. El JSON sí las tiene, no se lo compartas a los alumnos.
- Con errores, ni `aplicar` ni `exportar` hacen nada.

## 2. Reglas generales

- El archivo se guarda con extensión **`.cst`** y en **UTF-8**. En el Bloc de notas, elige "Todos los archivos" para que no quede como `.cst.txt`.
- **Una instrucción por línea.**
- Los textos siempre van **entre comillas dobles**: `"¿Qué es un token?"`.
- Las palabras clave van **en minúsculas y sin acento**: `seccion`, `explicacion`, `opcion`.
- La sangría (los espacios al inicio) es opcional y solo sirve para que se lea mejor.
- Las líneas vacías se pueden poner donde quieras.
- Todo lo que va después de `#` es un **comentario** y se ignora, menos si el `#` está dentro de comillas.
- Los signos `¿`, `?`, `¡` y los acentos solo pueden ir **dentro de las comillas**.

## 3. Diccionario de palabras clave

| Palabra | Cómo se escribe | Para qué sirve |
|---|---|---|
| `cuestionario` | `cuestionario "Título"` | Título del cuestionario. Va en la **primera línea** y solo una vez. |
| `aleatorio` | `cuestionario "Título" aleatorio` | Las preguntas y opciones salen en desorden al aplicar. Es opcional. Con `aplicar ... --semilla 7` el desorden sale siempre igual. |
| `seccion` | `seccion "Nombre"` | Agrupa las preguntas que siguen. Es opcional. |
| `pregunta` | `pregunta TIPO "Enunciado"` | Empieza una pregunta. El tipo es `opcion`, `vf` o `abierta`. |
| `puntos` | `... "Enunciado" puntos 2` | Cuánto vale la pregunta. Va al final de la línea de la pregunta. Si no se pone, vale 1. |
| `*` | `* "Texto"` | Opción **correcta** de una pregunta `opcion`. |
| `-` | `- "Texto"` | Opción **incorrecta** de una pregunta `opcion`. |
| `respuesta` | `respuesta verdadero` o `respuesta falso` | Respuesta de una pregunta `vf`. |
| `acepta` | `acepta "resp 1", "resp 2"` | Respuestas válidas de una pregunta `abierta`, separadas por coma. |
| `explicacion` | `explicacion "Texto"` | Lo que ve el alumno si se equivoca (en la consola y en la página). Es opcional y puede ir en cualquier tipo. |
| `#` | `# nota` | Comentario. |

## 4. Cómo escribir cada tipo de pregunta

**Opción múltiple** (`opcion`)

- Mínimo **2 opciones**.
- **Exactamente una** con `*`. Las demás llevan `-`.

```text
pregunta opcion "¿Qué hace el analizador léxico?" puntos 2
  * "Separa el texto en tokens"
  - "Ejecuta el programa"
  - "Dibuja la interfaz"
```

**Verdadero o falso** (`vf`)

- Lleva **una sola** línea `respuesta`, con `verdadero` o `falso` (no `si`, `no`, `V` ni `F`).

```text
pregunta vf "Un comentario se vuelve un token."
  respuesta falso
```

**Respuesta abierta** (`abierta`)

- Lleva una línea `acepta` con una o más respuestas entre comillas, separadas por coma. Es obligatoria.
- Al aplicar, la respuesta del alumno se compara sin importar mayúsculas, acentos ni espacios de más: si pusiste `"expresiones regulares"`, también se acepta `Expresiones Regulares` o `expresiónes  regulares`. Lo que sí hay que poner son las formas distintas de decirlo (por ejemplo `"regex"`).

```text
pregunta abierta "¿Qué significan las siglas DSL?"
  acepta "lenguaje de dominio especifico", "domain specific language"
```

## 5. Lista para revisar antes de correrlo

- [ ] La primera línea es `cuestionario "..."` y el título no está vacío.
- [ ] Hay al menos una `pregunta`.
- [ ] Cada `pregunta` dice su tipo: `opcion`, `vf` o `abierta`.
- [ ] Todos los textos tienen sus **dos** comillas.
- [ ] Cada pregunta `opcion` tiene 2 o más opciones y solo una `*`.
- [ ] Cada pregunta `vf` tiene `respuesta verdadero` o `respuesta falso`, una sola vez.
- [ ] Cada pregunta `abierta` tiene una línea `acepta` y ninguna respuesta está vacía (`""`).
- [ ] Después de `puntos` va un número entero mayor a 0, como `puntos 3` (no `puntos dos`, `puntos 0` ni `puntos -1`).
- [ ] Ninguna palabra clave tiene acento ni mayúscula (`seccion`, no `Sección`).
- [ ] Las opciones, `respuesta`, `acepta` y `explicacion` van debajo de su pregunta.
- [ ] No hay `¿` ni `?` fuera de las comillas.

## 6. Ejemplo completo correcto

```text
# Examen de práctica
cuestionario "Repaso de Procesadores de Lenguajes"

pregunta vf "EBNF sirve para escribir reglas de un lenguaje."
  respuesta verdadero

seccion "Análisis léxico"

pregunta opcion "¿Qué hace el analizador léxico?" puntos 2
  * "Separa el texto en tokens"
  - "Ejecuta el programa"
  - "Dibuja la interfaz"
  explicacion "El léxico solo corta el texto en piezas."

pregunta abierta "¿Con qué se reconocen los tokens?"
  acepta "expresiones regulares", "regex"
```

Resultado de `revisar`:

```text
Se encontraron 3 preguntas en 2 secciones.
En total vale 4 puntos.
```

Así se ve el final de `aplicar` con ese mismo archivo, si el alumno se equivocó en la pregunta 2:

```text
Resultado
  General: 1 de 1 punto
  Análisis léxico: 1 de 3 puntos
Calificación: 2 de 4 puntos (50%).

Preguntas que tuviste mal:
  2. ¿Qué hace el analizador léxico?
     Contestaste: b) Ejecuta el programa
     Respuesta correcta: a) Separa el texto en tokens
```

## 7. Errores comunes y cómo arreglarlos

| Si el programa dice... | Arreglo |
|---|---|
| `el cuestionario no tiene título` | Escribe algo entre las comillas de `cuestionario ""`. |
| `el archivo tiene que empezar con cuestionario "Título"` | Agrega la línea `cuestionario` hasta arriba. |
| `la pregunta no tiene ninguna opción correcta` | Cambia el `-` de la correcta por `*`. |
| `... opciones marcadas con * y solo una puede ser la correcta` | Deja solo un `*` y cambia los demás por `-`. |
| `la pregunta solo tiene 1 opción` | Agrega al menos otra opción. |
| `la pregunta de verdadero o falso no tiene respuesta` | Agrega `respuesta verdadero` o `respuesta falso` debajo. |
| `la respuesta solo puede ser verdadero o falso` | Escribe `verdadero` o `falso`, no `si`, `no`, `V` ni `F`. |
| `'sección' se escribe 'seccion'` | Quita el acento o la mayúscula. |
| `no se reconoce 'xxx'. ¿Quisiste decir...?` | Corrige la palabra como sugiere. |
| `falta cerrar las comillas del texto` | Pon la comilla de cierre `"`. |
| `no se reconoce el carácter '¿'` | Ese texto tiene que ir dentro de comillas. |
| `esta línea tiene que ir debajo de una pregunta` | La opción o respuesta quedó sin pregunta arriba. |
| `las opciones con * o - solo van en preguntas de tipo opcion` | Cambia el tipo de la pregunta o quita las opciones. |
| `la pregunta abierta no tiene respuestas aceptadas` | Agrega debajo `acepta "respuesta"`. |
| `una de las respuestas aceptadas está vacía` | Escribe algo entre las comillas o quita esa respuesta. |
| `la pregunta vale 0 puntos y tiene que valer al menos 1` | Cambia a `puntos 1` o más, o quita `puntos` para que valga 1. |
| `los puntos no pueden ser negativos` | Quita el signo `-`. |
| `El cuestionario no se puede aplicar hasta que se corrijan los errores.` | Arregla los errores que aparecen arriba de ese mensaje y vuelve a correr `aplicar`. |

Más ejemplos, bien y mal escritos, en `ejemplos/validos/` y `ejemplos/invalidos/`.
