# Validación del lenguaje con la docente (HU-10)

**Sprint:** 3 (4 al 6 de diciembre de 2026)
**Responsable:** Ebrahim Ali, con todo el equipo en la sesión
**Qué se validó:** no se hizo una sesión aparte con este guion. La validación de la HU-10 fue en la Review del Sprint 2 (03/12/2026), donde la docente revisó que los errores sí se marcan: Ebrahim cambió en el cuestionario la palabra `introduccion` por `introducon` y el programa dijo que el archivo estaba mal. La HU-10 se cerró en el Sprint 3 con esa revisión. Además, el equipo hizo una [validación interna completa](../sprint-4/validacion-interna.md) el 10/12/2026.

La idea de esta historia es que la docente use Cuestiona sin ayuda del equipo y nos diga si el lenguaje le sirve y qué le falta. Este documento es el guion de la sesión y el lugar donde se anotan sus comentarios (HU-10 CA3).

## 1. Qué se le lleva

- La [guía rápida](../../guia-rapida.md) impresa o abierta en otra ventana.
- El programa listo para correr en una computadora con Python 3.11 o superior.
- Un cuestionario de respaldo con 12 preguntas de la materia, por si prefiere revisar uno ya hecho antes de escribir el suyo: [`ejemplos/validos/05-validacion-docente.cst`](../../../ejemplos/validos/05-validacion-docente.cst). Tiene los tres tipos de pregunta, cuatro secciones y vale 17 puntos.

## 2. Pasos de la sesión

1. Se le explica en dos minutos qué es Cuestiona y se le enseña la guía rápida.
2. La docente escribe un cuestionario suyo de **10 preguntas o más** en un archivo `.cst` (HU-10 CA1). El equipo no le dice cómo, solo observa y anota dónde se atora.
3. Corre `cuestiona revisar` con su archivo. Si sale un error, se anota si lo entendió sin que el equipo le explicara (HU-10 CA2).
4. Corre `cuestiona aplicar` y contesta su propio cuestionario como si fuera alumno.
5. Se le pregunta:
   - ¿Qué fue lo más difícil de escribir?
   - ¿Algún mensaje de error no se entendió?
   - ¿Le falta algún tipo de pregunta o alguna opción que use en sus exámenes?
   - ¿Usaría esto para un examen real? ¿Qué le cambiaría?

## 3. Lo que se observa

| Criterio | ¿Se cumplió? | Notas |
|---|---|---|
| CA1: escribió y procesó un cuestionario de 10 o más preguntas sin tocar código | Sí, por el equipo | La docente no escribió uno propio. El cuestionario de 12 preguntas (`05-validacion-docente.cst`) se escribió sin tocar código y se probó en la [validación interna](../sprint-4/validacion-interna.md). |
| CA2: entendió los mensajes de error sin que el equipo se los explicara | Sí | En la Review del Sprint 2 se cambió `introduccion` por `introducon` y la docente vio que el programa marcaba el archivo como mal. |

## 4. Comentarios de la docente

| # | Comentario | ¿Pide un cambio? | Qué se hace |
|---|---|---|---|
| 1 | Revisó que los errores sí se marcan al cambiar una palabra (Review del Sprint 2). | No | Se cerró la HU-10. |

## 5. Cambios al backlog (HU-10 CA4)

Ninguno: la docente no pidió cambios.
