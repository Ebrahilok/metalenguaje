# Acta de Sprint Planning: Sprint 4

- **Fecha:** 07/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin
- **Facilitador:** Rey David Ayala Noriega (Scrum Master)
- **Modalidad:** en línea

## Objetivo del sprint

Cerrar el producto: que el mismo archivo `.cst` se pueda aplicar con explicaciones y en desorden, exportar a JSON y a una página web, y que un docente aprenda a usarlo solo con el manual.

## Historias seleccionadas

Se tomaron las tres historias que quedan en el Product Backlog. Con esto se cumple el alcance del producto mínimo de la visión (Semana 0).

| ID | Historia | Puntos | Responsable |
|---|---|---|---|
| HU-09 | Manual de usuario con ejemplos | 3 | Juan Anyelo Valberde Lopez |
| HU-08 | Exportar el cuestionario a JSON y HTML | 8 | Rey David Ayala Noriega (JSON) y Ebrahim Ali (HTML) |
| HU-07 | Retroalimentación y orden aleatorio | 5 | Jesus Armando Molina Garcia y Xavier Estavillo Servin |

**Puntos comprometidos:** 16.

La HU-10 (3 puntos) no se cerró en el Sprint 3. No la metimos como compromiso de este sprint porque depende de que la docente tenga una fecha libre y eso no lo controla el equipo. Ebrahim se encarga de buscar el espacio con ella, y si la sesión se hace se anota en la Review.

## Acuerdos

- El sprint va del 07/12/2026 al 13/12/2026. La Review, que también es la demostración final, y la Retrospective se hacen el 13/12.
- La HU-08 se parte en dos tareas independientes, JSON y HTML, para que no se junte todo el último día (acción de la retrospectiva del Sprint 3).
- La página HTML tiene que funcionar con doble clic y sin internet: todo el estilo y el código van dentro del mismo archivo.
- Para que las respuestas no se vean en la página (HU-08 CA5) se guarda la huella SHA-256 de cada respuesta y no la respuesta. Ebrahim revisa que el JavaScript dé lo mismo que Python.
- `aleatorio` revuelve las preguntas dentro de su sección y las opciones dentro de su pregunta, pero no las secciones, para que el puntaje por sección se siga entendiendo.
- Para probar el orden aleatorio se agrega `--semilla` a `aplicar`, así el desorden sale siempre igual en las pruebas y en la demostración.
- El manual incluye cómo guardar la salida en UTF-8 en Windows (acción de la retrospectiva del Sprint 3).
- Se cierra el proyecto con la versión 1.0, la documentación técnica y la entrega final.

## Riesgos o dudas

- `crypto.subtle`, la función del navegador para sacar huellas SHA-256, no siempre funciona cuando la página se abre como archivo local. Si falla, hay que escribir el cálculo en JavaScript.
- Si el orden aleatorio se programa mal, una opción correcta que cambió de lugar se podría calificar como incorrecta (HU-07 CA5).
- Es el último sprint: lo que no se termine ya no tiene otro sprint.
