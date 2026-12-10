# Acta de Retrospectiva: Sprint 3

- **Fecha:** 06/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin

## Revisión de las acciones del Sprint 2

| Acción | ¿Se cumplió? |
|---|---|
| Dividir cada historia en tareas pequeñas para que el burndown baje desde el primer día | Sí: el primer día se terminaron la HU-03 y la HU-04 y el burndown bajó de 19 a 11 |
| Escribir primero el mensaje de error en español y después el código que lo genera | Sí: los mensajes de las reglas 5 y 6 se acordaron en el grupo antes de programarlos |
| Preparar un cuestionario de 10 preguntas para la validación con la docente (HU-10) | Sí: `ejemplos/validos/05-validacion-docente.cst`, con 12 preguntas |
| Crear el tablero en GitHub Projects (pendiente desde el Sprint 1) | No: el avance se siguió llevando en el sprint backlog y en las actas |

## ¿Qué salió bien?

- Haber pasado a `aplicar` la entrada y la salida como parámetros permitió probar el intérprete con respuestas escritas en el código, sin que alguien tuviera que contestar cada vez.
- La sesión grabada de `ejemplos/aplicar/` sirve como prueba y como demostración para la Review.
- Como el analizador ya leía `acepta` y `puntos` desde el Sprint 2, la HU-03 y la HU-04 solo necesitaron las reglas del validador y salieron el primer día.

## ¿Qué se puede mejorar?

- La HU-06 era la más grande (8 puntos) y se terminó hasta el último día, así que la revisión del Pull Request fue con prisa.
- La HU-10 dependía del tiempo de la docente y no se agendó una sesión aparte; se cerró con la revisión que ella hizo en la Review del Sprint 2, pero debimos anotarla desde ese día.
- Al guardar la salida del programa en un archivo desde PowerShell, los acentos salían mal porque no se guardaba en UTF-8. Se arregló poniendo `PYTHONIOENCODING=utf-8`, pero nos costó un rato entender qué pasaba.

## Acciones para el siguiente sprint

| Acción | Responsable |
|---|---|
| Anotar en el acta, el mismo día, todo lo que revise la docente | Ebrahim Ali |
| Partir la HU-08 (8 puntos) en JSON y HTML para que no se junte todo el último día | Rey David Ayala Noriega |
| Explicar en el manual (HU-09) cómo guardar la salida en UTF-8 en Windows | Juan Anyelo Valberde Lopez |
