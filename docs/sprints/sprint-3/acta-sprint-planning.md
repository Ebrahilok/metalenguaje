# Acta de Sprint Planning: Sprint 3

- **Fecha:** 04/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin
- **Facilitador:** Rey David Ayala Noriega (Scrum Master)
- **Modalidad:** en línea

## Objetivo del sprint

Que un estudiante pueda contestar un cuestionario en la consola con los tres tipos de pregunta, puntos y secciones, y probar el lenguaje con la docente.

## Historias seleccionadas

Se tomaron las cuatro historias que siguen en el Product Backlog. Con el núcleo del Sprint 2 ya listo, ahora toca usar el cuestionario: completar las reglas que faltaban (HU-03 y HU-04) y aplicarlo (HU-06).

| ID | Historia | Puntos | Responsable |
|---|---|---|---|
| HU-03 | Preguntas de respuesta abierta | 3 | Jesus Armando Molina Garcia y Juan Anyelo Valberde Lopez |
| HU-06 | Aplicar el cuestionario en consola | 8 | Ebrahim Ali y Xavier Estavillo Servin |
| HU-04 | Puntos por pregunta y secciones | 5 | Rey David Ayala Noriega |
| HU-10 | Validar el lenguaje con la docente | 3 | Ebrahim Ali (con todo el equipo en la sesión) |

**Puntos comprometidos:** 19 de los 35 que faltan del Product Backlog.

## Acuerdos

- El sprint va del 04/12/2026 al 06/12/2026. La Review y la Retrospective se hacen el 06/12.
- El intérprete sigue el contrato de la sección 4 de [contratos.md](../../especificacion/contratos.md): `aplicar(cuestionario, entrada, salida)` devuelve un `Resultado`. Lee y escribe en lo que se le pasa para poder probarlo sin teclado.
- La comparación flexible de la HU-03 (sin mayúsculas, acentos ni espacios de más) va en una función aparte para que la use el intérprete y después el exportador HTML.
- `aleatorio` y `explicacion` se siguen guardando pero no se usan al aplicar; son de la HU-07 (Sprint 4).
- La gramática no cambia. Si algo cambia se avisa en el grupo, como en el Sprint 2.
- Cada historia se divide en tareas de medio día o menos para que el burndown baje desde el primer día (acción de la retrospectiva del Sprint 2).
- Primero se escribe el mensaje de error en español y después el código que lo genera (acción de la retrospectiva del Sprint 2).

## Riesgos o dudas

- El sprint dura solo tres días y la HU-06 vale 8 puntos. Si se atrasa, la HU-10 se queda sin tiempo porque necesita el intérprete terminado.
- La HU-10 depende de que la docente tenga un espacio para probar la herramienta antes de la Review.
- Los puntos negativos (`puntos -2`) el analizador léxico los separa en `-` y `2`. Hay que decidir si se revisan en el sintáctico o en el validador.
