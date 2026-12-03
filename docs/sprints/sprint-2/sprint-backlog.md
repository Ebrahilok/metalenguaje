# Sprint Backlog: Sprint 2

**Fechas:** 27/11/2026 al 03/12/2026
**Objetivo del sprint:** Tener un prototipo que lea un archivo `.cst` mínimo, revise que esté bien escrito y muestre todos los errores con su línea y columna.

| ID | Historia | Puntos | Tareas | Responsable | Estado |
|---|---|---|---|---|---|
| HU-01 | Crear un cuestionario con título y comentarios | 5 | - Analizador léxico: tokens, comentarios y `#` dentro de comillas<br>- Encabezado `cuestionario "Título" [aleatorio]`<br>- Errores de archivo vacío, sin título y título vacío<br>- Contar las preguntas al final<br>- Pruebas del léxico y del encabezado | Jesus Armando y Juan Anyelo | Terminado |
| HU-02 | Preguntas de opción múltiple y de verdadero/falso | 5 | - Analizar `pregunta`, `seccion`, `puntos` y las líneas de detalle<br>- Validador: mínimo 2 opciones y una sola correcta<br>- Validador: `respuesta verdadero` o `falso` obligatoria<br>- Documento de semántica<br>- Pruebas del sintáctico y del validador | Ebrahim y Xavier | Terminado |
| HU-05 | Mensajes de error con número de línea | 5 | - Formato `archivo:línea:columna: mensaje` y conteo final<br>- Recuperación en modo pánico para seguir después de un error<br>- Sugerir la palabra correcta cuando está mal escrita<br>- Comando `cuestiona revisar`<br>- Ejemplos inválidos con su salida esperada y pruebas de integración | Rey David | Terminado |

**Puntos comprometidos:** 15. **Puntos terminados:** 15.

## Entregables

- Código: [`src/cuestiona/`](../../../src/cuestiona/)
- Pruebas: [`tests/`](../../../tests/) (65 pruebas, todas pasan)
- Ejemplos: [`ejemplos/validos/`](../../../ejemplos/validos/) y [`ejemplos/invalidos/`](../../../ejemplos/invalidos/)
- [Semántica del lenguaje](../../especificacion/semantica.md)
- [Especificación v0.2](../../especificacion/especificacion-v0.2.md)
