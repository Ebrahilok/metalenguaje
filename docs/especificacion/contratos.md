# Contratos entre las partes del programa (HT-03)

**Sprint:** 1 (24 al 26 de noviembre de 2026)
**Responsable:** Rey David Ayala Noriega
**Revisó:** todo el equipo, en la Sprint Review del 26/11/2026

Un contrato es el acuerdo de qué datos recibe cada parte del programa y qué datos devuelve. Con esto cada integrante puede programar su parte en el Sprint 2 sin esperar a que la otra esté lista, porque ya sabe qué le va a llegar. Los nombres están pensados para Python.

## 1. Cómo se conectan las partes

```text
archivo .cst ──► Analizador léxico ──► tokens ──► Analizador sintáctico ──► Cuestionario
                                                                              │
                                                       Validador ◄────────────┘
                                                          │
                              (sin errores) ──► Intérprete (consola) / Exportadores (JSON, HTML)
```

Si alguna parte encuentra errores, se juntan todos y se muestran al final. El intérprete y los exportadores solo se ejecutan si no hubo ningún error (HU-06 CA5 y HU-08 CA6).

## 2. Estructura del cuestionario ya leído

Es la sintaxis abstracta de la [especificación v0.1](especificacion-v0.1.md) escrita como clases.

| Clase | Campo | Tipo | Notas |
|---|---|---|---|
| `Cuestionario` | `titulo` | `str` | |
| | `aleatorio` | `bool` | `False` si no se escribe |
| | `secciones` | `list[Seccion]` | Al menos una ("General") |
| | `archivo` | `str` | Nombre del archivo de donde se leyó |
| `Seccion` | `nombre` | `str` | |
| | `preguntas` | `list[Pregunta]` | |
| | `linea` | `int` | 0 para la sección "General" |
| `Pregunta` | `tipo` | `str` | `"opcion"`, `"vf"` o `"abierta"` |
| | `enunciado` | `str` | |
| | `puntos` | `int` | 1 si no se escribe |
| | `opciones` | `list[Opcion]` | Solo tipo `opcion`; vacía en los demás |
| | `respuesta_vf` | `bool \| None` | Solo tipo `vf` |
| | `aceptadas` | `list[str]` | Solo tipo `abierta` |
| | `explicacion` | `str \| None` | |
| | `linea` | `int` | Línea donde empieza la pregunta |
| `Opcion` | `texto` | `str` | |
| | `correcta` | `bool` | `True` si se marcó con `*` |
| | `linea` | `int` | |

Ejemplo en JSON de cómo queda una pregunta (también es la base del exportador a JSON de la HU-08):

```json
{
  "tipo": "opcion",
  "enunciado": "¿Qué es un metalenguaje?",
  "puntos": 2,
  "opciones": [
    { "texto": "Un formato de imagen", "correcta": false },
    { "texto": "Un lenguaje que sirve para describir otros lenguajes", "correcta": true }
  ],
  "explicacion": null,
  "linea": 4
}
```

## 3. Formato de un error

| Campo | Tipo | Ejemplo |
|---|---|---|
| `archivo` | `str` | `"repaso.cst"` |
| `linea` | `int` | `2` (empieza en 1) |
| `columna` | `int` | `1` (empieza en 1) |
| `mensaje` | `str` | `"la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -."` |
| `etapa` | `str` | `"lexico"`, `"sintactico"` o `"semantico"` (solo para el equipo, no se le muestra al docente) |

Así se muestra en la consola:

```text
repaso.cst:2:1: la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.
Se encontró 1 error.
```

El mensaje va en español, sin palabras internas como "token" o "EOF" (HU-05 CA2).

## 4. Qué recibe y qué devuelve cada parte

| Parte | Función | Recibe | Devuelve |
|---|---|---|---|
| Analizador léxico | `tokenizar(texto, archivo)` | El texto del `.cst` y el nombre del archivo | `(list[Token], list[Error])`. Cada `Token` tiene `tipo`, `valor`, `linea` y `columna`. |
| Analizador sintáctico | `analizar(tokens, archivo)` | La lista de tokens | `(Cuestionario \| None, list[Error])`. Si hay errores sigue leyendo para encontrar los demás. |
| Validador | `validar(cuestionario)` | El `Cuestionario` | `list[Error]` con las reglas de la sección 2.4 de la especificación. Vacía si todo está bien. |
| Intérprete | `aplicar(cuestionario, entrada, salida)` | El `Cuestionario` sin errores y por dónde leer y escribir (la consola) | `Resultado` con `obtenido`, `total`, `por_seccion` y `falladas`. |
| Exportador JSON | `a_json(cuestionario)` | El `Cuestionario` sin errores | Texto JSON (`str`). |
| Exportador HTML | `a_html(cuestionario)` | El `Cuestionario` sin errores | Texto HTML (`str`) sin las respuestas correctas visibles. |

## 5. Comandos de la consola

```text
cuestiona revisar repaso.cst
cuestiona aplicar repaso.cst
cuestiona exportar repaso.cst --json
cuestiona exportar repaso.cst --html
```

El programa termina con código 0 si no hubo errores y con código 1 si hubo alguno, para que se pueda usar en pruebas automáticas.

## 6. Cambios en el Sprint 2

Al programar el núcleo se ajustaron algunos detalles. Se avisaron en el grupo y se revisaron en la Sprint Review del 03/12/2026.

| Cambio | Por qué |
|---|---|
| `Cuestionario.titulo` puede ser `None` cuando falta la línea `cuestionario`, y `""` cuando las comillas están vacías. | Así el validador no repite el error de "no tiene título" que ya dio el analizador sintáctico. |
| `Cuestionario` guarda `linea` y `columna` del título, y `Pregunta` guarda `columna`. | Para que los errores señalen la columna exacta (HU-05 CA1). |
| `Cuestionario.preguntas()` devuelve todas las preguntas en orden. | Lo usan el validador, la consola y lo va a usar el intérprete. |
| `analizar` devuelve `None` solo si el archivo está vacío; si hay errores devuelve el cuestionario incompleto. | Para que el validador revise las preguntas que sí se leyeron bien y se muestren todos los errores juntos. |
| Nueva función `procesar(texto, archivo)` en `cuestiona/__init__.py`. | Junta las tres partes (léxico, sintáctico y validador) y devuelve `(Cuestionario, list[Error])` ordenados por línea. Es lo que van a usar el intérprete y los exportadores. |
| Token `ERROR` en el analizador léxico. | Marca que una línea no se pudo leer completa para que el sintáctico la salte sin dar más errores. |

## 7. Cambios en el Sprint 3

Al programar el intérprete se completó lo que quedaba del contrato de la sección 4. Se revisaron en la Sprint Review del 06/12/2026.

| Cambio | Por qué |
|---|---|
| `aplicar(cuestionario, entrada, salida)` está en `src/cuestiona/interprete.py`. `entrada` es cualquier objeto con `readline()` y `salida` cualquiera donde se pueda escribir con `print`. | En la consola son el teclado y la pantalla; en las pruebas son textos (`io.StringIO`), así se prueba sin que alguien escriba. |
| `Resultado` tiene `obtenido`, `total`, `por_seccion` y `falladas`, como decía la sección 4. `por_seccion` es una lista de `ResultadoSeccion` (`nombre`, `obtenido`, `total`) en el orden del archivo, y `falladas` una lista de `Fallada` (`numero`, `pregunta`, `respuesta_dada`, `respuesta_correcta`). | Una lista conserva el orden de las secciones para mostrarlas igual que en el archivo. |
| Si la entrada se acaba antes de terminar, `aplicar` lanza `EntradaTerminada`. | La consola la atrapa y muestra un mensaje en vez de un error de Python. |
| Nuevas funciones `normalizar(texto)` y `es_aceptada(respuesta, aceptadas)` en `interprete.py`. | Es la comparación flexible de la HU-03 CA3. El exportador HTML de la HU-08 usa la misma limpieza (sección 8). |
| `Seccion.total_puntos()` y `Cuestionario.total_puntos()` en `modelo.py`. | Los usan `revisar` (total, HU-04 CA4) y el intérprete (puntaje por sección, HU-04 CA7). |
| `main(argv, salida, entrada)` en `cli.py` recibe también la entrada. | Para las pruebas de integración de `cuestiona aplicar` con respuestas grabadas (`ejemplos/aplicar/`). |

## 8. Cambios en el Sprint 4

Se revisaron en la Sprint Review del 13/12/2026.

| Cambio | Por qué |
|---|---|
| `aplicar(cuestionario, entrada, salida, azar=None)` recibe un `random.Random` opcional. | Con `aleatorio` revuelve con ese `azar`; las pruebas y `--semilla` le pasan uno con semilla fija para que el orden siempre salga igual (HU-07). |
| `respuesta_correcta(pregunta, opciones)` recibe las opciones en el orden en que se mostraron. | Para que la letra de la respuesta correcta sea la que vio el alumno (HU-07 CA5). |
| Los exportadores están en `src/cuestiona/exportadores.py`: `a_json(cuestionario) -> str` y `a_html(cuestionario, sal=None) -> str`, como decía la sección 4. | `sal` se fija solo en las pruebas para que la página salga siempre igual. |
| En el JSON, la respuesta de una pregunta `vf` se llama `respuesta` (`true` o `false`) y cada sección trae `total_puntos`; el cuestionario trae `aleatorio` y `total_puntos`. | Para que otra aplicación no tenga que sumar los puntos. El resto de los campos son los de la sección 2. |
| `huella(sal, valor)` en `exportadores.py` y las funciones `sha256` y `normalizar` en el JavaScript de la página. | Tienen que dar lo mismo en Python y en JavaScript; lo revisa `test_js_igual_que_python`. |
| Comandos: `cuestiona exportar ARCHIVO.cst [--json] [--html]` (sin opción crea los dos) y `cuestiona aplicar ARCHIVO.cst [--semilla N]`. | Los archivos se guardan junto al `.cst` con el mismo nombre. |
