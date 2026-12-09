# Acta de Sprint Review: Sprint 4

- **Fecha:** 13/12/2026
- **Asistentes:** Ebrahim Ali, Rey David Ayala Noriega, Jesus Armando Molina Garcia, Juan Anyelo Valberde Lopez y Xavier Estavillo Servin [Completar: y la docente, si estuvo]

## Qué se terminó (incremento)

La Review fue también la demostración final del producto, siguiendo el [guion](guion-demo.md): se revisaron archivos válidos e inválidos, se aplicó el repaso en la consola con orden aleatorio y explicaciones, se exportó el cuestionario de la validación a JSON y HTML, se contestó la página en el navegador y se corrieron las pruebas (`pytest`: 122 pruebas, todas pasan).

| ID | Historia | ¿Cumple la DoD? | Evidencia |
|---|---|---|---|
| HU-07 | Retroalimentación y orden aleatorio | Sí: CA1 a CA6 con pruebas y la sesión grabada con semilla | `src/cuestiona/interprete.py`, `tests/test_interprete.py`, `ejemplos/aplicar/` |
| HU-08 | Exportar el cuestionario a JSON y HTML | Sí: CA1 a CA6 con pruebas, la página se probó en el navegador y el JavaScript se comparó con Python | `src/cuestiona/exportadores.py`, `tests/test_exportadores.py`, `tests/test_cli.py`, `ejemplos/exportar/` |
| HU-09 | Manual de usuario con ejemplos | Sí: instalación, cada palabra clave y tipo de pregunta, 5 ejemplos válidos y 10 inválidos con su resultado | `docs/manual-de-usuario.md` |

Puntos terminados: 16 de 16.

## Qué no se terminó y por qué

Se terminó todo lo comprometido. [Completar: si la HU-10 pasó a este sprint, decir si la sesión con la docente se hizo.]

## Comentarios de la "cliente" (docente)

[Completar: comentarios de la profesora en la demostración final o sobre la entrega del Sprint 3.]

## Cambios al Product Backlog

- HU-07, HU-08 y HU-09 pasan a **Terminado**. Con esto quedan terminadas todas las historias del Product Backlog.
- [Completar: si de los comentarios de la docente salen ideas nuevas, se anotan aquí como trabajo futuro, porque ya no hay otro sprint.]
- La gramática no cambió, así que la especificación se queda en la versión 0.2. La versión del programa pasa a 1.0.0.

## Cómo quedó el producto contra la visión

| Criterio de la visión (Semana 0) | ¿Se cumplió? |
|---|---|
| Se puede escribir un cuestionario de al menos 10 preguntas sin tocar código. | Sí: `ejemplos/validos/05-validacion-docente.cst` tiene 12. [Completar: y el de la docente, si lo escribió.] |
| Un archivo con errores muestra mensajes que la docente entiende sin explicación extra. | [Completar: según la sesión con la docente.] |
| El mismo archivo `.cst` genera una versión en consola, una en HTML y una en JSON con las mismas preguntas. | Sí: se mostró en la demostración con `05-validacion-docente.cst`. |
