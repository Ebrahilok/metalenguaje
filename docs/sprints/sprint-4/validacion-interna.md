# Validación interna del producto (respaldo de la HU-10)

**Sprint:** 4 (7 al 13 de diciembre de 2026)
**Fecha de la prueba:** 10/12/2026
**Responsable:** Ebrahim Ali (Product Owner), con el equipo
**Versión probada:** 1.0.0 (commit `34c5077`), en Windows 11 con Python 3.13

## Por qué se hizo así

La HU-10 se cerró en el Sprint 3 con la revisión que hizo la docente en la Review del Sprint 2: Ebrahim cambió la palabra `introduccion` por `introducon` y ella vio que el programa marcaba el archivo como mal (ver [validacion-docente.md](../sprint-3/validacion-docente.md)). La sesión larga del guion, donde ella escribiría un cuestionario propio, no se hizo.

Por eso, antes de la entrega final el equipo hizo esta **validación interna**: tomar el papel de la docente y probar de principio a fin todo lo que el guion iba a revisar. Es un respaldo de la HU-10, no reemplaza la opinión de la docente: lo que aquí se dice de los mensajes es lo que opina el equipo.

## 1. Qué se probó y qué salió

Todos los comandos se corrieron desde una copia limpia del repositorio. Las respuestas que se usaron están guardadas en `ejemplos/aplicar/`, así que la prueba se puede repetir.

| # | Prueba | Comando | Resultado |
|---|---|---|---|
| 1 | Pruebas automáticas | `py -m pytest` | 122 de 122 pasan |
| 2 | Revisar los 5 cuestionarios válidos | `cuestiona revisar ejemplos/validos/0N-....cst` | Los 5 sin errores (código de salida 0). El `05-validacion-docente.cst` da 12 preguntas en 4 secciones, 17 puntos. |
| 3 | Revisar los 10 cuestionarios con errores | `cuestiona revisar ejemplos/invalidos/0N-....cst` | Los 10 marcan error (código de salida 1) y la salida es **idéntica** a su archivo `.esperado` en los 10. En total salen 22 mensajes. |
| 4 | Contestar el cuestionario de 12 preguntas con todo bien | `cuestiona aplicar ejemplos/validos/05-validacion-docente.cst < ejemplos/aplicar/05-validacion-bien.respuestas` | 17 de 17 puntos (100 %), "Contestaste todas bien." Se aceptaron `Lenguaje de Dominio Específico` (con mayúsculas y acento), `REGEX`, `ebnf` y `AST`. |
| 5 | Contestar el mismo cuestionario con errores | `... < ejemplos/aplicar/05-validacion-mal.respuestas` | 7 de 17 puntos (41 %). Muestra las 7 preguntas que estuvieron mal con la respuesta del alumno, la correcta, las otras respuestas aceptadas y la explicación cuando la hay. Se aceptó `falso` escrito completo y `arbol de sintaxis abstracta` sin acento. |
| 6 | Sesión grabada del repaso con orden aleatorio | `cuestiona aplicar ejemplos/validos/03-repaso-completo.cst --semilla 7 < ejemplos/aplicar/03-repaso.respuestas` | Salida idéntica a `03-repaso.esperado` (4 de 5 puntos). |
| 7 | Exportar el cuestionario de 12 preguntas | `cuestiona exportar ejemplos/validos/05-validacion-docente.cst` | Se crearon el `.json` (con `titulo`, `aleatorio`, `total_puntos` y `secciones`) y el `.html` (unos 19 KB, un solo archivo). |
| 8 | Un archivo con errores no se aplica ni se exporta | `cuestiona aplicar` y `cuestiona exportar` con `09-abierta-sin-acepta.cst` | "El cuestionario no se puede aplicar hasta que se corrijan los errores." y "No se creó ningún archivo porque el cuestionario tiene errores." No apareció ningún `.json` ni `.html`. |
| 9 | Instalación desde cero | `py -m venv .venv` y `pip install -e ".[pruebas]"` | Se instaló sin problemas y el comando `cuestiona` funcionó. |

## 2. Criterios de la HU-10

| Criterio | ¿Se cumplió? | Notas |
|---|---|---|
| CA1: un cuestionario de 10 o más preguntas se escribe y se procesa sin tocar código | Sí, por el equipo | `05-validacion-docente.cst` tiene 12 preguntas de la materia con los tres tipos, secciones y puntos. Se revisó, se aplicó y se exportó sin cambiar nada del programa (pruebas 2, 4, 5 y 7). |
| CA2: los mensajes de error se entienden sin explicación | Sí | Los 22 mensajes están en español y dicen archivo, línea y columna. 17 dicen además cómo corregirlo (por ejemplo, "Marca la correcta con * en vez de -"). Los demás explican el problema y la corrección se deduce. La docente ya había revisado en la Review del Sprint 2 que los errores se marcan. |
| CA3: los comentarios quedan anotados en el acta | Sí | El de la docente está en el [acta de la Review del Sprint 2](../sprint-2/acta-sprint-review.md); las observaciones del equipo están abajo. |
| CA4: lo que pida cambios pasa al backlog | Sí | La única observación que pide un cambio se anotó como trabajo futuro en la [retrospectiva](acta-retrospectiva.md). |

## 3. Observaciones del equipo

| # | Observación | ¿Pide un cambio? | Qué se hace |
|---|---|---|---|
| 1 | El mensaje `esta pregunta ya tiene una respuesta.` (ejemplo `06-verdadero-falso`) dice qué pasa pero no qué hacer. Sería más claro algo como "borra una de las dos líneas `respuesta`". | Sí, pequeño | Se anota como trabajo futuro. |
| 2 | Al pasar respuestas con la tubería `\|` de PowerShell 5.1, la primera respuesta llega con una marca invisible (BOM) y el programa no la reconoce. Contestando con el teclado no pasa. | No | Se documentó en la guía [`COMO-CORRERLO.md`](../../../COMO-CORRERLO.md): usar `cmd /c "... < archivo"`. |
| 3 | Los `.esperado` de `ejemplos/invalidos/` traen solo el nombre del archivo, así que la salida solo sale idéntica si se corre el comando desde esa carpeta. | No | Se explicó en la guía. Las pruebas automáticas ya lo toman en cuenta. |

## 4. Si la docente quiere probar más

El [guion del Sprint 3](../sprint-3/validacion-docente.md) queda listo por si la docente quiere escribir un cuestionario propio. Lo que comente se agrega a este documento y al backlog.
