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
| HU-10 | Validar el lenguaje con la docente | No: el cuestionario y el guion quedaron listos, pero la sesión con la docente no se hizo | `ejemplos/validos/05-validacion-docente.cst`, [validacion-docente.md](validacion-docente.md) |

Puntos terminados: 16 de 19.

## Qué no se terminó y por qué

La HU-10. El sprint fue de tres días y no encontramos un espacio con la docente antes del 06/12. Lo que sí quedó listo es el cuestionario de 12 preguntas y el guion de la sesión, así que la sesión se puede hacer en cuanto haya fecha.

Lo que se dejó fuera a propósito: las preguntas salen en el orden del archivo aunque diga `aleatorio`, y la `explicacion` no se muestra. Las dos cosas son de la HU-07 (Sprint 4).

## Comentarios de la "cliente" (docente)

Como la sesión no se hizo, en este sprint no hay comentarios nuevos de la docente.

## Cambios al Product Backlog

- HU-03, HU-04 y HU-06 pasan a **Terminado**.
- La HU-10 se queda **pendiente** y se intenta agendar durante el Sprint 4.
- No hay historias nuevas, porque no hubo comentarios de la docente (HU-10 CA4).
- La gramática no cambió, así que la especificación se queda en la versión 0.2. Los cambios de este sprint se anotaron en [semantica.md](../../especificacion/semantica.md) (secciones 3.3, 6 y 7) y en [contratos.md](../../especificacion/contratos.md) (sección 7).
- El Sprint 4 empieza con la HU-09, la HU-08 y la HU-07.
