# Sprint Backlog: Sprint 4

**Fechas:** 07/12/2026 al 13/12/2026
**Objetivo del sprint:** Cerrar el producto: aplicar con explicaciones y en desorden, exportar a JSON y a una página web, y un manual para que el docente lo use solo.

| ID | Historia | Puntos | Tareas | Responsable | Estado |
|---|---|---|---|---|---|
| HU-07 | Retroalimentación y orden aleatorio | 5 | - Mostrar la explicación cuando el alumno contesta mal<br>- Revolver preguntas por sección y opciones con `random.Random`<br>- Calificar con la opción elegida, no con su lugar<br>- Opción `--semilla` en `aplicar`<br>- Volver a grabar la sesión de `ejemplos/aplicar/` con semilla<br>- Pruebas de CA1 a CA6 | Jesus Armando y Xavier | Terminado |
| HU-08 | Exportar el cuestionario a JSON y HTML | 8 | - Exportador JSON (`a_json`)<br>- Página HTML con estilo y JavaScript dentro del mismo archivo<br>- Huellas SHA-256 con sal en lugar de las respuestas<br>- `sha256` y `normalizar` en JavaScript iguales a Python (prueba con Node.js)<br>- Calificar, mostrar explicaciones y orden aleatorio en la página<br>- Comando `cuestiona exportar` (no crea nada si hay errores)<br>- Ejemplos en `ejemplos/exportar/` y pruebas | Rey David (JSON) y Ebrahim (HTML) | Terminado |
| HU-09 | Manual de usuario con ejemplos | 3 | - Instalación y primer cuestionario<br>- Palabras clave y tipos de pregunta<br>- Comandos `revisar`, `aplicar` y `exportar`<br>- 5 ejemplos válidos y 10 inválidos con su resultado<br>- Preguntas frecuentes (UTF-8, rutas, semilla)<br>- Actualizar la guía rápida y el README | Juan Anyelo | Terminado |

**Puntos comprometidos:** 16. **Puntos terminados:** 16.

## Entregables

- Código: [`src/cuestiona/exportadores.py`](../../../src/cuestiona/exportadores.py) (nuevo), [`interprete.py`](../../../src/cuestiona/interprete.py) y [`cli.py`](../../../src/cuestiona/cli.py). Versión 1.0.0.
- Pruebas: [`tests/`](../../../tests/) (122 pruebas, todas pasan; 20 nuevas en este sprint)
- Ejemplos: [`ejemplos/exportar/`](../../../ejemplos/exportar/) (JSON y HTML generados) y la sesión de [`ejemplos/aplicar/`](../../../ejemplos/aplicar/) con orden aleatorio
- [Manual de usuario](../../manual-de-usuario.md) y [documentación técnica](../../documentacion-tecnica.md)
- [Semántica](../../especificacion/semantica.md) (secciones 7 y 8) y [contratos](../../especificacion/contratos.md) (sección 8)
- [Guion de la demostración final](guion-demo.md)
- [Validación interna del producto](validacion-interna.md) (respaldo de la HU-10)
