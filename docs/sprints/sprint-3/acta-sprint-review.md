# Acta de Sprint Review: Sprint 3

- **Fecha:** 06/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin

## Qué se terminó (incremento)

Se mostró `cuestiona aplicar` con el ejemplo `03-repaso-completo.cst`: se contestaron las preguntas, se escribieron a propósito respuestas inválidas para ver que se volvían a hacer, y al final salió la calificación por sección y las preguntas falladas. También se corrió `cuestiona aplicar` con un archivo con errores para ver que no se aplica, y se corrieron las pruebas (`pytest`: 102 pruebas, todas pasan).

| ID | Historia | ¿Cumple la DoD? | Evidencia |
|---|---|---|---|
| HU-03 | Preguntas de respuesta abierta | Sí: CA1 a CA3 con pruebas, ejemplo inválido con su salida esperada | `src/cuestiona/validador.py`, `normalizar` y `es_aceptada` en `src/cuestiona/interprete.py`, `tests/test_interprete.py`, `ejemplos/invalidos/09` |
| HU-06 | Aplicar el cuestionario en consola | Sí: CA1 a CA5 con pruebas y una sesión grabada | `src/cuestiona/interprete.py`, `src/cuestiona/cli.py`, `tests/test_interprete.py`, `tests/test_cli.py`, `ejemplos/aplicar/` |
| HU-04 | Puntos por pregunta y secciones | Sí: CA1 a CA7 con pruebas, ejemplo inválido con su salida esperada | `src/cuestiona/validador.py`, `src/cuestiona/sintactico.py`, `src/cuestiona/modelo.py`, `ejemplos/invalidos/10` |
| HU-10 | Validar el lenguaje con la docente | Sí: la docente revisó en la Review del Sprint 2 que los errores se marcan al cambiar una palabra; además quedaron el cuestionario de 12 preguntas y el guion | [validacion-docente.md](validacion-docente.md), [acta de la Review del Sprint 2](../sprint-2/acta-sprint-review.md), `ejemplos/validos/05-validacion-docente.cst` |

Puntos terminados: 19 de 19.

## Qué no se terminó y por qué

Se terminó todo lo comprometido. Para la HU-10 no se hizo una sesión aparte con la docente: se tomó como validación la revisión que ella hizo en la Review del Sprint 2, donde la docente revisó que los errores sí se marcan: Ebrahim cambió en el cuestionario la palabra `introduccion` por `introducon` y el programa dijo que el archivo estaba mal.

Lo que se dejó fuera a propósito: las preguntas salen en el orden del archivo aunque diga `aleatorio`, y la `explicacion` no se muestra. Las dos cosas son de la HU-07 (Sprint 4).

## Comentarios de la "cliente" (docente)

No hay comentarios nuevos. El comentario de la docente sobre la HU-10 es de la Review del Sprint 2: revisó que los errores sí se marcan y no pidió cambios.

## Cambios al Product Backlog

- HU-03, HU-04, HU-06 y HU-10 pasan a **Terminado**.
- No hay historias nuevas, porque la docente no pidió cambios (HU-10 CA4).
- La gramática no cambió, así que la especificación se queda en la versión 0.2. Los cambios de este sprint se anotaron en [semantica.md](../../especificacion/semantica.md) (secciones 3.3, 6 y 7) y en [contratos.md](../../especificacion/contratos.md) (sección 7).
- El Sprint 4 empieza con la HU-09, la HU-08 y la HU-07.
