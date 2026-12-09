# Documentación técnica de Cuestiona

**Versión:** 1.0 (cierre del Sprint 4, diciembre de 2026)
**Para quién es:** quien quiera entender cómo está hecho el programa, corregirlo o agregarle algo. Para usarlo está el [manual de usuario](manual-de-usuario.md).

## 1. Resumen

Cuestiona es un procesador de lenguaje hecho a mano en Python 3.11, sin librerías externas (pytest solo se usa para las pruebas). Recibe un archivo `.cst`, lo pasa por un analizador léxico, uno sintáctico y un validador, y si no hay errores lo entrega a un intérprete (consola) o a dos exportadores (JSON y HTML).

```text
archivo .cst
    │
    ▼
lexico.py        texto → tokens                       (HU-01, Sprint 2)
    │
    ▼
sintactico.py    tokens → Cuestionario                (HU-01, HU-02, HU-05; Sprint 2)
    │
    ▼
validador.py     Cuestionario → errores               (HU-02, HU-03, HU-04; Sprints 2 y 3)
    │
    ├── con errores ──► cli.py muestra los errores y termina con código 1
    │
    └── sin errores
          ├──► interprete.py    aplicar en la consola  (HU-06, HU-07; Sprints 3 y 4)
          └──► exportadores.py  JSON y HTML            (HU-08; Sprint 4)
```

## 2. Archivos

| Archivo | Qué tiene | Funciones principales |
|---|---|---|
| `src/cuestiona/__init__.py` | Junta las tres revisiones en una sola función. | `procesar(texto, archivo) -> (Cuestionario, list[Error])` |
| `modelo.py` | La sintaxis abstracta (metamodelo de la especificación) como clases. | `Cuestionario`, `Seccion`, `Pregunta`, `Opcion`, `total_puntos()` |
| `errores.py` | El formato único de error y el conteo final. | `Error`, `ordenar()`, `resumen()` |
| `lexico.py` | Analizador léxico con una expresión regular por tipo de token. | `tokenizar(texto, archivo)` |
| `sintactico.py` | Analizador descendente, una función por regla de la gramática, con recuperación en modo pánico. | `analizar(tokens, archivo)` |
| `validador.py` | Reglas de significado que la gramática no puede revisar (sección 2.4 de la especificación). | `validar(cuestionario)` |
| `interprete.py` | Aplica el cuestionario en la consola y califica. | `aplicar(cuestionario, entrada, salida, azar)`, `normalizar()`, `es_aceptada()` |
| `exportadores.py` | JSON y página HTML independiente. | `a_json()`, `a_html()`, `huella()` |
| `cli.py` | Los comandos `revisar`, `aplicar` y `exportar`. | `main(argv, salida, entrada)` |

Los contratos (qué recibe y qué devuelve cada parte) están en [contratos.md](especificacion/contratos.md); la gramática en [especificacion-v0.2.md](especificacion/especificacion-v0.2.md) y el significado de cada construcción en [semantica.md](especificacion/semantica.md).

## 3. Decisiones de diseño

| Decisión | Por qué | Dónde |
|---|---|---|
| Analizador escrito a mano y no generado con ANTLR u otra herramienta. | El objetivo de la materia es entender cómo funciona un analizador; así cada regla de la gramática se ve en el código. | `sintactico.py` |
| El léxico acepta cualquier palabra y el sintáctico decide si es palabra clave. | Para poder sugerir la correcta (`explicasion` → `explicacion`) con `difflib`. | `sintactico.py`, `_palabra_desconocida` |
| Recuperación en modo pánico: al encontrar un error se descarta la pregunta y se salta hasta la siguiente `pregunta` o `seccion`. | Para mostrar todos los errores reales y no los que son consecuencia del primero (Aho et al., 2006). | `sintactico.py`, `_linea_segura` |
| La regla de "al menos una pregunta" la revisa el sintáctico y no el validador. | Solo el sintáctico sabe si hubo preguntas descartadas por errores. | `sintactico.py` |
| Los puntos negativos se marcan en el sintáctico. | El léxico separa `-2` en la marca `-` y el número `2`, y la gramática solo acepta un número sin signo. | `sintactico.py`, `_encabezado_pregunta` |
| El intérprete recibe `entrada`, `salida` y `azar` como parámetros. | Para probarlo con textos y con una semilla fija, sin teclado. | `interprete.py` |
| Con `aleatorio` se revuelven copias de las listas, nunca el cuestionario. | El mismo `Cuestionario` se puede aplicar o exportar varias veces sin cambiar. | `interprete.py`, `_en_orden` |
| La página HTML guarda huellas SHA-256 con sal y no las respuestas. | HU-08 CA5: que la respuesta no se vea en el código de la página. El JavaScript tiene su propio `sha256` porque `crypto.subtle` no siempre funciona al abrir un archivo local. | `exportadores.py` |
| `normalizar` existe en Python y en JavaScript. | La consola y la página tienen que aceptar exactamente las mismas respuestas abiertas. Una prueba con Node.js revisa que den lo mismo. | `interprete.py`, `exportadores.py`, `test_exportadores.py` |

## 4. Cómo correr las pruebas

```powershell
py -m pip install -e .[pruebas]
py -m pytest
```

| Archivo | Qué revisa |
|---|---|
| `tests/test_lexico.py` | Tokens, comentarios, `#` dentro de comillas, errores léxicos. |
| `tests/test_sintactico.py` | Gramática, palabras mal escritas, modo pánico. |
| `tests/test_validador.py` | Reglas 1 a 6 y totales de puntos. |
| `tests/test_interprete.py` | Comparación flexible, aplicar, calificación, explicaciones y orden aleatorio. |
| `tests/test_exportadores.py` | JSON, HTML, que no se vean las respuestas y que JavaScript y Python den lo mismo (se salta si no hay Node.js). |
| `tests/test_cli.py` | Los tres comandos con todos los archivos de `ejemplos/`. |

Las pruebas de integración usan los ejemplos como datos: cada `ejemplos/invalidos/*.cst` tiene su `.esperado` con la salida exacta, y `ejemplos/aplicar/` tiene una sesión grabada (respuestas y salida). Si cambias un mensaje, actualiza también esos archivos. Para regenerar un `.esperado` en Windows usa `$env:PYTHONIOENCODING="utf-8"` antes de redirigir la salida, o quedará en otra codificación.

## 5. Cómo agregar algo

**Una regla nueva del validador.** Agrega una función `_validar_...` en `validador.py`, llámala desde `validar()`, agrega el mensaje a la sección 3.3 de `semantica.md`, un ejemplo inválido con su `.esperado` y su prueba en `test_validador.py`.

**Un tipo de pregunta nuevo** (por ejemplo, de relacionar columnas):

1. Agregar la regla a la gramática de la especificación (nueva versión) y el tipo a `TIPOS` en `sintactico.py`.
2. Agregar las líneas de detalle en `_detalle_pregunta` y el campo en `Pregunta` (`modelo.py`).
3. Agregar sus reglas en `validador.py`.
4. Agregar cómo se pregunta en `_preguntar` y cómo se muestra la correcta en `respuesta_correcta` (`interprete.py`).
5. Agregar cómo se exporta en `_pregunta_a_dict`, `_valores_correctos` y la plantilla HTML (`exportadores.py`).
6. Ejemplos válidos e inválidos, pruebas y manual.

**Un exportador nuevo.** Una función `a_formato(cuestionario) -> str` en `exportadores.py` y su opción `--formato` en `cli.py` (diccionario `generadores` y opciones permitidas de `exportar`).

## 6. Limitaciones conocidas

- La página HTML evita que la respuesta se vea a simple vista, pero alguien que sepa programar puede probar cada opción contra la huella. Para exámenes importantes es mejor aplicar en la consola.
- No hay puntos parciales ni penalización por respuesta incorrecta.
- No se guardan las respuestas de los alumnos (estaba fuera del alcance desde la Semana 0).
- La comparación de respuestas abiertas no acepta errores de dedo; el docente tiene que escribir en `acepta` cada forma que quiera dar por buena.
- Los puntos solo pueden ser enteros.

## Referencias

Aho, A. V., Lam, M. S., Sethi, R. y Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2.ª ed.). Addison-Wesley.

National Institute of Standards and Technology. (2015). *Secure Hash Standard (SHS)* (FIPS PUB 180-4). https://doi.org/10.6028/NIST.FIPS.180-4
