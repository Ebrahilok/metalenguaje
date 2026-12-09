# Guion de la demostración final

**Fecha:** 13/12/2026 (Sprint Review del Sprint 4)
**Duración:** unos 15 minutos
**Quién la presenta:** cada integrante muestra la parte que programó.

La idea es mostrar que **el mismo archivo `.cst` sirve para todo**: revisarlo, contestarlo en la consola y convertirlo en una página web y en JSON, que es lo que dice la visión del producto. Antes de empezar, en PowerShell desde la carpeta del repositorio:

```powershell
$env:PYTHONPATH="src"
$env:PYTHONIOENCODING="utf-8"
```

## 1. El lenguaje (Ebrahim Ali, 2 minutos)

Abrir `ejemplos/validos/03-repaso-completo.cst` y explicar las palabras clave: `cuestionario`, `aleatorio`, `seccion`, los tres tipos de `pregunta`, `puntos`, `acepta` y `explicacion`.

## 2. Revisar y los mensajes de error (Rey David Ayala Noriega, 3 minutos)

```powershell
py -m cuestiona revisar ejemplos/validos/03-repaso-completo.cst
py -m cuestiona revisar ejemplos/invalidos/07-palabras-mal-escritas.cst
py -m cuestiona revisar ejemplos/invalidos/10-puntos-invalidos.cst
```

Qué señalar: la línea y columna de cada error, la sugerencia `¿Quisiste decir 'explicacion'?` y que se muestran todos los errores, no solo el primero (modo pánico).

## 3. Aplicar en la consola (Jesus Armando Molina Garcia y Xavier Estavillo Servin, 4 minutos)

```powershell
py -m cuestiona aplicar ejemplos/validos/03-repaso-completo.cst --semilla 7
```

Contestar en este orden: `si` (inválida, se vuelve a preguntar), `v`, `d` (inválida), `c`, `automatas` (mal, sale la explicación) y `a`. Qué señalar:

- Con la semilla 7 la respuesta correcta de la pregunta 2 quedó en la letra c y se calificó bien (HU-07 CA5).
- La explicación sale solo en la pregunta que estuvo mal (HU-07 CA1).
- El resultado por sección y la respuesta correcta de la fallada.

Después correrlo sin `--semilla` para que vean que el orden cambia cada vez.

## 4. Exportar (Rey David Ayala Noriega y Ebrahim Ali, 4 minutos)

```powershell
Copy-Item ejemplos/validos/05-validacion-docente.cst demo.cst
py -m cuestiona exportar demo.cst
start demo.html
```

- Abrir `demo.json` y mostrar que tiene todas las preguntas, puntos y respuestas.
- En la página, contestar algunas bien y otras mal, presionar Calificar y mostrar los colores, la respuesta correcta y la explicación.
- Abrir "Ver código fuente" (Ctrl+U) y buscar con Ctrl+F una respuesta abierta, por ejemplo `EBNF` en la pregunta de la notación: no aparece en los datos de la página (HU-08 CA5).
- Exportar un archivo con errores para ver que no crea nada: `py -m cuestiona exportar ejemplos/invalidos/05-opciones-incorrectas.cst`.

## 5. Manual y pruebas (Juan Anyelo Valberde Lopez, 2 minutos)

- Mostrar el [manual de usuario](../../manual-de-usuario.md): instalación, ejemplos y preguntas frecuentes.
- Correr `py -m pytest` y mostrar que las 122 pruebas pasan.

## Después de la demostración

Borrar `demo.cst`, `demo.json` y `demo.html`.
