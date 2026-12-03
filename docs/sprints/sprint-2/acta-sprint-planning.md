# Acta de Sprint Planning: Sprint 2

- **Fecha:** 27/11/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin
- **Facilitador:** Rey David Ayala Noriega (Scrum Master)
- **Modalidad:** en línea

## Objetivo del sprint

Programar el núcleo de Cuestiona: un prototipo que lea un archivo `.cst` mínimo, revise que esté bien escrito y muestre todos los errores con su línea y columna.

## Historias seleccionadas

Se tomaron las tres historias de usuario que siguen en el Product Backlog. Juntas forman el núcleo: sin el analizador y los mensajes de error no se puede aplicar ni exportar un cuestionario.

| ID | Historia | Puntos | Responsable |
|---|---|---|---|
| HU-01 | Crear un cuestionario con título y comentarios | 5 | Jesus Armando Molina Garcia y Juan Anyelo Valberde Lopez |
| HU-02 | Preguntas de opción múltiple y de verdadero/falso | 5 | Ebrahim Ali y Xavier Estavillo Servin |
| HU-05 | Mensajes de error con número de línea | 5 | Rey David Ayala Noriega |

**Puntos comprometidos:** 15 de los 50 que faltan del Product Backlog.

## Acuerdos

- El sprint va del 27/11/2026 al 03/12/2026. La Review y la Retrospective se hacen el 03/12.
- Se programa en Python 3.11 o superior, siguiendo los [contratos](../../especificacion/contratos.md) del Sprint 1, para que cada pareja trabaje su parte sin esperar a las demás.
- El analizador lee todo lo que dice la gramática (también `abierta`, `acepta`, `seccion` y `explicacion`), pero en este sprint el validador solo revisa las reglas de HU-01 y HU-02. Las reglas de HU-03 y HU-04 quedan para el Sprint 3.
- Cada historia lleva sus pruebas con pytest y al menos un ejemplo válido y uno inválido en `ejemplos/` (Definition of Done).
- Cualquier cambio a la especificación se avisa en el grupo y se anota en una versión 0.2 (acción de la retrospectiva del Sprint 1).

## Riesgos o dudas

- Las tres partes dependen de la estructura del cuestionario. Si alguien la cambia sin avisar, se rompe el trabajo de los demás.
- No todos en el equipo han usado pytest; se acordó que Rey David haga la primera prueba como ejemplo.
