# Acta de Sprint Review: Sprint 2

- **Fecha:** 03/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin

## Qué se terminó (incremento)

Se mostró el prototipo corriendo `cuestiona revisar` con los ejemplos válidos e inválidos y se corrieron las pruebas (`pytest`: 65 pruebas, todas pasan).

| ID | Historia | ¿Cumple la DoD? | Evidencia |
|---|---|---|---|
| HU-01 | Crear un cuestionario con título y comentarios | Sí: CA1 a CA6 con pruebas, ejemplos válidos e inválidos | `src/cuestiona/lexico.py`, `tests/test_lexico.py`, `ejemplos/invalidos/01` a `04` |
| HU-02 | Preguntas de opción múltiple y de verdadero/falso | Sí: CA1 a CA7 con pruebas, semántica documentada | `src/cuestiona/sintactico.py`, `src/cuestiona/validador.py`, `docs/especificacion/semantica.md`, `ejemplos/invalidos/05` y `06` |
| HU-05 | Mensajes de error con número de línea | Sí: CA1 a CA4 con pruebas de integración | `src/cuestiona/cli.py`, `tests/test_cli.py`, `ejemplos/invalidos/07` y `08` |

Puntos terminados: 15 de 15.

## Qué no se terminó y por qué

Se terminó todo lo comprometido. Las reglas de puntos mayores a 0 y de `acepta` obligatorio no se programaron porque son de la HU-03 y la HU-04 (Sprint 3); el analizador ya lee esas construcciones.

## Comentarios de la "cliente" (docente)

La docente pidió ver qué pasa cuando un cuestionario tiene un error. En la demostración la docente revisó que los errores sí se marcan: Ebrahim cambió en el cuestionario la palabra `introduccion` por `introducon` y el programa dijo que el archivo estaba mal. Con eso la docente revisó que el prototipo marca los errores. No pidió cambios.

Esta revisión es la que se usó para cerrar la HU-10 en el Sprint 3 (ver [validacion-docente.md](../sprint-3/validacion-docente.md)).

## Cambios al Product Backlog

- HU-01, HU-02 y HU-05 pasan a **Terminado**.
- La especificación pasa a la versión 0.2 (ver sección 5 de `especificacion-v0.2.md`).
- No se agregaron historias nuevas. El Sprint 3 empieza con la HU-03, la HU-06, la HU-04 y la HU-10.
