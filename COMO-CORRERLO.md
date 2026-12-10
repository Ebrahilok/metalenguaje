# Cómo correr Cuestiona (sprints 1 a 4)

Esta guía explica paso a paso cómo correr el proyecto y cómo probar lo que se hizo en cada sprint. Todos los comandos se probaron el 10/12/2026 en Windows 11 con Python 3.13, sobre la versión de `main` en GitHub (commit `34c5077`), que es igual a la copia local.

## 1. Qué se necesita

- **Python 3.11 o superior.** En Windows el comando suele ser `py`; en Mac o Linux es `python3`. Para revisarlo:

  ```powershell
  py --version
  ```

- **Git**, solo si vas a descargar el repositorio.
- No se necesita internet para correr el programa. La única dependencia es `pytest`, y solo sirve para las pruebas.

## 2. Conseguir el proyecto

Si ya tienes la carpeta `Downloads\datos entrenamiento\metalenguaje`, sáltate este paso. Si no:

```powershell
git clone https://github.com/Ebrahilok/metalenguaje.git
cd metalenguaje
```

Todos los comandos de abajo se escriben **dentro de la carpeta `metalenguaje`**.

## 3. Instalarlo (elige una opción)

### Opción A: instalar el comando `cuestiona` (recomendada)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[pruebas]"
```

Así queda el comando `cuestiona` y también se instala `pytest`. Cada vez que abras una terminal nueva, activa el entorno otra vez con `.\.venv\Scripts\Activate.ps1`.

> Si PowerShell no te deja activar el entorno por la política de ejecución, corre una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, o usa directamente `.\.venv\Scripts\cuestiona` en lugar de `cuestiona`.

En Mac o Linux, la activación es `source .venv/bin/activate`.

### Opción B: sin instalar nada

Se le dice a Python dónde está el código y se usa `py -m cuestiona` en lugar de `cuestiona`:

```powershell
$env:PYTHONPATH = "src"
py -m cuestiona revisar ejemplos/validos/01-minimo.cst
```

En Mac o Linux: `PYTHONPATH=src python3 -m cuestiona ...`

En el resto de la guía se escribe `cuestiona`. Con la opción B, cámbialo por `py -m cuestiona`.

### Comprobar que funciona

```powershell
cuestiona revisar ejemplos/validos/01-minimo.cst
```

Debe decir:

```text
ejemplos/validos/01-minimo.cst: el cuestionario "Prueba corta" no tiene errores.
Se encontró 1 pregunta en 1 sección.
En total vale 1 punto.
```

Si escribes `cuestiona` solo, muestra la ayuda con todos los comandos.

## 4. Correr las pruebas

```powershell
py -m pytest
```

Resultado esperado: **122 passed**. Si usaste la opción B y no tienes pytest, instálalo con `py -m pip install pytest`.

Para ver solo las pruebas de una parte:

```powershell
py -m pytest tests/test_lexico.py      # Sprint 2: analizador léxico
py -m pytest tests/test_sintactico.py  # Sprint 2: analizador sintáctico
py -m pytest tests/test_validador.py   # Sprints 2 y 3: reglas del validador
py -m pytest tests/test_interprete.py  # Sprints 3 y 4: aplicar el cuestionario
py -m pytest tests/test_exportadores.py  # Sprint 4: JSON y HTML
py -m pytest tests/test_cli.py         # Los tres comandos completos
```

## 5. Qué probar de cada sprint

### Sprint 1 (24 al 26/11): especificación

Este sprint fue de documentos y no tiene código que correr. Lo que hay que revisar:

- `docs/especificacion/investigacion-metalenguajes.md`: la investigación.
- `docs/especificacion/especificacion-v0.1.md`: la primera gramática (EBNF) y el metamodelo.
- `docs/especificacion/contratos.md`: qué recibe y qué entrega cada parte del programa.
- Actas en `docs/sprints/sprint-1/` y la entrega en `docs/semana-1/entrega-semana-1.pdf`.

### Sprint 2 (27/11 al 03/12): revisar un archivo `.cst`

Aquí nacen el analizador léxico, el sintáctico y el validador. El comando es `revisar`.

Un archivo bien escrito:

```powershell
cuestiona revisar ejemplos/validos/03-repaso-completo.cst
```

```text
ejemplos/validos/03-repaso-completo.cst: el cuestionario "Repaso de Procesadores de Lenguajes" no tiene errores.
Se encontraron 4 preguntas en 3 secciones.
En total vale 5 puntos.
```

Un archivo con errores (muestra todos, con línea y columna):

```powershell
cuestiona revisar ejemplos/invalidos/05-opciones-incorrectas.cst
```

```text
ejemplos/invalidos/05-opciones-incorrectas.cst:3:1: la pregunta solo tiene 1 opción y necesita al menos 2.
ejemplos/invalidos/05-opciones-incorrectas.cst:6:1: la pregunta tiene 2 opciones marcadas con * y solo una puede ser la correcta.
ejemplos/invalidos/05-opciones-incorrectas.cst:11:1: la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.
ejemplos/invalidos/05-opciones-incorrectas.cst:15:1: la pregunta no tiene opciones. Agrega al menos 2, marcando la correcta con *.
Se encontraron 4 errores.
```

En `ejemplos/invalidos/` hay 10 archivos con errores. Junto a cada uno está su `.esperado`, con lo que el programa debe responder. Los `.esperado` traen solo el nombre del archivo (sin `ejemplos/invalidos/`), así que para que salga idéntico hay que correr el comando desde esa carpeta.

### Sprint 3 (04 al 06/12): preguntas abiertas, puntos, secciones y `aplicar`

Se agregan las preguntas `abierta` (con `acepta`), los `puntos` por pregunta, las `seccion` y el comando `aplicar`, que hace el examen en la consola.

```powershell
cuestiona aplicar ejemplos/validos/03-repaso-completo.cst
```

Hace las preguntas una por una. En las de opción contestas con la letra (`a`, `b`, `c`), en las de verdadero o falso con `v` o `f`, y en las abiertas escribes la respuesta. Al final muestra la calificación, los puntos de cada sección y las preguntas que estuvieron mal con la respuesta correcta.

Para verlo sin contestar a mano, se le pueden pasar las respuestas grabadas del ejemplo. Se usa `cmd /c` con `<` porque la tubería `|` de PowerShell 5.1 le agrega una marca invisible (BOM) a la primera respuesta:

```powershell
cmd /c "cuestiona aplicar ejemplos\validos\03-repaso-completo.cst --semilla 7 < ejemplos\aplicar\03-repaso.respuestas"
```

(Con la opción B: `cmd /c "py -m cuestiona aplicar ..."` con lo demás igual.) La salida completa debe ser igual a `ejemplos/aplicar/03-repaso.esperado` y termina así:

```text
Calificación: 4 de 5 puntos (80%).

Preguntas que tuviste mal:
  3. ¿Con qué se reconocen los tokens?
     Contestaste: automatas
     Respuesta correcta: expresiones regulares (también se acepta: regex)
     Explicación: Cada token se puede describir con un patrón.
```

Si el archivo tiene errores, `aplicar` no lo hace y dice que primero hay que corregirlos. Prueba con `cuestiona aplicar ejemplos/invalidos/09-abierta-sin-acepta.cst`.

También se puede probar `ejemplos/validos/05-validacion-docente.cst`, el cuestionario de 12 preguntas de la HU-10. La HU-10 se cerró con la revisión de la docente en la Review del Sprint 2 (cambiar una palabra y ver que el programa marca el error), y como respaldo está la validación interna del equipo en `docs/sprints/sprint-4/validacion-interna.md`, con las respuestas que se usaron en `ejemplos/aplicar/05-validacion-*.respuestas`.

### Sprint 4 (07 al 13/12): orden aleatorio, explicaciones y exportar

**Orden aleatorio.** Si la línea `cuestionario` lleva la palabra `aleatorio` (como en `03-repaso-completo.cst`), las preguntas salen en otro orden cada vez. Para repetir siempre el mismo orden se usa una semilla:

```powershell
cuestiona aplicar ejemplos/validos/03-repaso-completo.cst --semilla 7
```

**Explicaciones.** Las preguntas con `explicacion` la muestran al final cuando se contestaron mal (se ve en la salida del Sprint 3 de arriba).

**Exportar a JSON y HTML:**

```powershell
cuestiona exportar ejemplos/validos/03-repaso-completo.cst
```

```text
Se creó ejemplos\validos\03-repaso-completo.json.
Se creó ejemplos\validos\03-repaso-completo.html.
```

Los archivos se crean junto al `.cst`. Para crear solo uno: `--json` o `--html`.

```powershell
cuestiona exportar ejemplos/validos/01-minimo.cst --html
```

Abre el `.html` con doble clic: es una página que funciona sin internet, se contesta y se califica sola, y las respuestas no aparecen en su código (se guardan como huellas SHA-256). En `ejemplos/exportar/` hay un JSON y un HTML ya generados para comparar.

> Ojo: `exportar` deja archivos nuevos dentro de `ejemplos/validos/`. Si no quieres subirlos al repositorio, bórralos después o no los agregues al commit.

El guion para la demo final está en `docs/sprints/sprint-4/guion-demo.md`.

## 6. Escribir un cuestionario propio

Crea un archivo, por ejemplo `mi-examen.cst`, guardado en **UTF-8**:

```text
cuestionario "Mi primer examen"

seccion "Básico"

pregunta opcion "¿Cuánto es 2 + 2?" puntos 1
  - "3"
  * "4"
  - "5"
  explicacion "Dos más dos son cuatro."

pregunta vf "Python es un lenguaje de programación."
  respuesta verdadero

pregunta abierta "¿Qué significan las siglas DSL?" puntos 2
  acepta "lenguaje de dominio especifico", "domain specific language"
```

Y luego:

```powershell
cuestiona revisar mi-examen.cst
cuestiona aplicar mi-examen.cst
cuestiona exportar mi-examen.cst
```

En las opciones, `*` marca la correcta y `-` las incorrectas. Todas las palabras clave y los errores comunes están en `docs/guia-rapida.md`, y todo con más detalle en `docs/manual-de-usuario.md`.

## 7. Problemas comunes

| Problema | Solución |
|---|---|
| `py` no se reconoce | Instala Python desde python.org marcando "Add to PATH", o usa `python`. |
| `No module named cuestiona` | Usaste la opción B sin `$env:PYTHONPATH = "src"`, o no estás en la carpeta `metalenguaje`. |
| `cuestiona` no se reconoce | Activa el entorno (`.\.venv\Scripts\Activate.ps1`) o usa la opción B. |
| `No module named pytest` | `py -m pip install pytest` |
| Acentos raros en la consola | Corre `$env:PYTHONIOENCODING = "utf-8"` antes del comando. |
| "no está guardado en UTF-8" | Abre el `.cst` en el Bloc de notas o VS Code y guárdalo con codificación UTF-8. |
| `aplicar` dice "Se terminó la entrada" | Las respuestas que le pasaste no alcanzaron para todas las preguntas. |

## 8. Dónde está cada cosa

| Qué | Dónde |
|---|---|
| Código | `src/cuestiona/` (`lexico.py`, `sintactico.py`, `validador.py`, `interprete.py`, `exportadores.py`, `cli.py`) |
| Pruebas | `tests/` |
| Ejemplos | `ejemplos/validos`, `ejemplos/invalidos`, `ejemplos/aplicar`, `ejemplos/exportar` |
| Especificación v0.2 y semántica | `docs/especificacion/` |
| Actas de cada sprint | `docs/sprints/sprint-1` a `sprint-4` |
| Entregas (PDF y Word) | `docs/semana-0` a `docs/semana-4` |
| Copias de las entregas fuera del repo | `Downloads\datos entrenamiento\trabajos hechos\Metalenguaje - Semana N (...)` |
