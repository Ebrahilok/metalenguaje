# Acta de Sprint Review: Sprint 3

- **Fecha:** 06/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin [Completar: y la docente, si estuvo]

## Qué se terminó (incremento)

Se mostró `cuestiona aplicar` con el ejemplo `03-repaso-completo.cst`: se contestaron las preguntas, se escribieron a propósito respuestas inválidas para ver que se volvían a hacer, y al final salió la calificación por sección y las preguntas falladas. También se corrió `cuestiona aplicar` con un archivo con errores para ver que no se aplica, y se corrieron las pruebas (`pytest`: 102 pruebas, todas pasan).

| ID | Historia | ¿Cumple la DoD? | Evidencia |
|---|---|---|---|
| HU-03 | Preguntas de respuesta abierta | Sí: CA1 a CA3 con pruebas, ejemplo inválido con su salida esperada | `src/cuestiona/validador.py`, `normalizar` y `es_aceptada` en `src/cuestiona/interprete.py`, `tests/test_interprete.py`, `ejemplos/invalidos/09` |
| HU-06 | Aplicar el cuestionario en consola | Sí: CA1 a CA5 con pruebas y una sesión grabada | `src/cuestiona/interprete.py`, `src/cuestiona/cli.py`, `tests/test_interprete.py`, `tests/test_cli.py`, `ejemplos/aplicar/` |
| HU-04 | Puntos por pregunta y secciones | Sí: CA1 a CA7 con pruebas, ejemplo inválido con su salida esperada | `src/cuestiona/validador.py`, `src/cuestiona/sintactico.py`, `src/cuestiona/modelo.py`, `ejemplos/invalidos/10` |
| HU-10 | Validar el lenguaje con la docente | [Completar: Sí o No. Si la sesión se hizo, qué CA se cumplieron] | `ejemplos/validos/05-validacion-docente.cst`, [validacion-docente.md](validacion-docente.md) |

Puntos terminados: 16 de 19 [Completar: 19 de 19 si la HU-10 se terminó].

## Qué no se terminó y por qué

[Completar: si la sesión con la docente no se hizo, decir por qué, por ejemplo que no hubo un espacio con ella antes del 06/12. En ese caso la HU-10 pasa al Sprint 4 con lo que ya está preparado: el cuestionario de 12 preguntas y el guion.]

Lo que se dejó fuera a propósito: las preguntas salen en el orden del archivo aunque diga `aleatorio`, y la `explicacion` no se muestra. Las dos cosas son de la HU-07 (Sprint 4).

## Comentarios de la "cliente" (docente)

[Completar: comentarios de la profesora al probar la herramienta (ver la tabla de validacion-docente.md) o sobre la entrega del Sprint 2.]

## Cambios al Product Backlog

- HU-03, HU-04 y HU-06 pasan a **Terminado**.
- [Completar: HU-10 pasa a Terminado, o se mueve al Sprint 4.]
- [Completar: historias nuevas que salgan de los comentarios de la docente, con su prioridad (HU-10 CA4).]
- La gramática no cambió, así que la especificación se queda en la versión 0.2. Los cambios de este sprint se anotaron en [semantica.md](../../especificacion/semantica.md) (secciones 3.3, 6 y 7) y en [contratos.md](../../especificacion/contratos.md) (sección 7).
- El Sprint 4 empieza con la HU-09, la HU-08 y la HU-07.
