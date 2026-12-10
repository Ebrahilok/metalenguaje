# Acta de Retrospectiva: Sprint 4 y cierre del proyecto

- **Fecha:** 13/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin

## Revisión de las acciones del Sprint 3

| Acción | ¿Se cumplió? |
|---|---|
| Anotar en el acta, el mismo día, todo lo que revise la docente | Sí: en este sprint no hubo revisiones nuevas de la docente, y la validación interna del 10/12 se anotó el mismo día |
| Partir la HU-08 en JSON y HTML para que no se junte todo el último día | Sí: el JSON quedó el 09/12 y la página el 11/12 |
| Explicar en el manual cómo guardar la salida en UTF-8 en Windows | Sí: está en las preguntas frecuentes del manual |

## Sprint 4

**¿Qué salió bien?**

- Partir la HU-08 permitió que Rey David terminara el JSON y el comando `exportar` mientras Ebrahim seguía con la página, sin estorbarse.
- La prueba que compara el JavaScript con Python nos da la seguridad de que la consola y la página aceptan exactamente las mismas respuestas abiertas, sin tener que probarlo a mano en el navegador cada vez.
- Tener `--semilla` hizo que la demostración con orden aleatorio saliera igual que en los ensayos.

**¿Qué se puede mejorar?**

- La sesión grabada de `ejemplos/aplicar/` dejó de pasar en cuanto se programó `aleatorio`, porque el repaso lo usa. Debimos revisar qué pruebas dependían del orden antes de empezar.
- Una prueba que revisaba que la página no mostrara la respuesta buscaba la palabra "correcta" y fallaba por el mensaje "Correcta." que la página muestra al calificar. Hubo que hacerla más precisa.
- Para no depender de `crypto.subtle` escribimos el cálculo SHA-256 en JavaScript, y fue más código del que esperábamos.

## Todo el proyecto

**Lo que más nos sirvió**

- Escribir los contratos en el Sprint 1: cada pareja pudo programar su parte en paralelo en los tres sprints siguientes.
- Las pruebas junto con el código y los ejemplos con su salida esperada. Al final son 122 pruebas, y los ejemplos también sirvieron para el manual.
- Escribir primero los mensajes de error en español, pensando en la docente y no en el programa.

**Lo que haríamos diferente**

- Crear el tablero de GitHub Projects desde la Semana 0. Al final nunca lo creamos y todo el seguimiento quedó en las actas, que funcionó pero era más lento de actualizar.
- Anotar desde el mismo día lo que revisa la docente. Su revisión de la HU-10 fue en el Sprint 2 y la registramos tarde.
- Hacer sprints de la misma duración; los de tres días se sintieron muy apretados.

## Trabajo futuro

Ya no hay otro sprint, pero estas ideas quedan anotadas por si el proyecto sigue:

| Idea | De dónde sale |
|---|---|
| Guardar las respuestas de los alumnos para que el docente las revise | Estaba fuera del alcance desde la Semana 0 |
| Puntos parciales o penalización por respuesta incorrecta | Lo notamos al programar la calificación (HU-04 y HU-06) |
| Aceptar pequeños errores de dedo en las respuestas abiertas | Lo notamos en la HU-03 |
| Un editor con colores para los archivos `.cst` | Idea del equipo |
| Que el mensaje "esta pregunta ya tiene una respuesta" diga cómo corregirlo | [Validación interna](validacion-interna.md) del 10/12 |
