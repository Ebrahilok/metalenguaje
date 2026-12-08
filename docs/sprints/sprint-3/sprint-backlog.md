# Sprint Backlog: Sprint 3

**Fechas:** 04/12/2026 al 06/12/2026
**Objetivo del sprint:** Que un estudiante pueda contestar un cuestionario en la consola con los tres tipos de pregunta, puntos y secciones, y probar el lenguaje con la docente.

| ID | Historia | Puntos | Tareas | Responsable | Estado |
|---|---|---|---|---|---|
| HU-03 | Preguntas de respuesta abierta | 3 | - Regla 5 en el validador: `acepta` obligatoria y sin respuestas vacías<br>- Función `normalizar` (minúsculas, sin acentos, sin espacios de más, respetando la ñ)<br>- Función `es_aceptada`<br>- Ejemplo inválido `09-abierta-sin-acepta` con su salida esperada<br>- Pruebas de la comparación | Jesus Armando y Juan Anyelo | Terminado |
| HU-06 | Aplicar el cuestionario en consola | 8 | - Clases `Resultado`, `ResultadoSeccion` y `Fallada`<br>- Mostrar las preguntas una por una con sección y puntos<br>- Volver a preguntar si la respuesta no es válida<br>- Calificación total, por sección y preguntas falladas<br>- Comando `cuestiona aplicar` (no aplica si hay errores)<br>- Sesión grabada en `ejemplos/aplicar/` y pruebas de integración | Ebrahim y Xavier | Terminado |
| HU-04 | Puntos por pregunta y secciones | 5 | - Regla 6 en el validador: puntos mayores a 0<br>- Mensaje para puntos negativos en el sintáctico<br>- `total_puntos()` en `Seccion` y `Cuestionario`<br>- Mostrar el total en `cuestiona revisar`<br>- Ejemplo inválido `10-puntos-invalidos` y pruebas | Rey David | Terminado |
| HU-10 | Validar el lenguaje con la docente | 3 | - Cuestionario de 12 preguntas para la sesión (`ejemplos/validos/05-validacion-docente.cst`)<br>- Guion de la sesión ([validacion-docente.md](validacion-docente.md))<br>- Sesión con la docente<br>- Anotar sus comentarios y pasarlos al backlog | Ebrahim | [Completar: Terminado si ya se hizo la sesión con la docente; si no, En progreso] |

**Puntos comprometidos:** 19. **Puntos terminados:** 16 [Completar: 19 si la HU-10 quedó terminada].

## Entregables

- Código: [`src/cuestiona/interprete.py`](../../../src/cuestiona/interprete.py) (nuevo), [`validador.py`](../../../src/cuestiona/validador.py), [`cli.py`](../../../src/cuestiona/cli.py)
- Pruebas: [`tests/`](../../../tests/) (102 pruebas, todas pasan; 37 nuevas en este sprint)
- Ejemplos: `ejemplos/invalidos/09` y `10`, [`ejemplos/validos/05-validacion-docente.cst`](../../../ejemplos/validos/05-validacion-docente.cst) y la sesión grabada en [`ejemplos/aplicar/`](../../../ejemplos/aplicar/)
- [Semántica del lenguaje](../../especificacion/semantica.md) (secciones 6 y 7 nuevas) y [contratos](../../especificacion/contratos.md) (sección 7)
- [Guía rápida](../../guia-rapida.md) con el comando `aplicar`
- [Guion de la validación con la docente](validacion-docente.md)
