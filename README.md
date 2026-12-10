# Cuestiona: un metalenguaje para describir cuestionarios

Proyecto de la materia **Procesadores de Lenguajes** (Ingeniería de Software, Grupo “04” J303, Universidad Autónoma de Occidente). Profesora: Nidia Deniss Lugo.

**Cuestiona** es un lenguaje de dominio específico (DSL), o sea, un lenguaje pequeño hecho para un solo tema. En este caso el tema son los cuestionarios y exámenes. La idea es que un docente pueda escribir un examen en un archivo de texto sencillo (`.cst`) y que la herramienta revise si está bien escrito, lo aplique en la consola y lo convierta a otros formatos como HTML o JSON.

El proyecto se trabaja con **Scrum** en 4 sprints de una semana.

## Estado actual

| Etapa | Contenido | Estado |
|---|---|---|
| Semana 0: Preparación | Visión, backlog inicial, Definition of Done, roles | ✅ Entregada |
| Sprint 1: Fundamentos y especificación | Investigación de metalenguajes, gramática y notación v0.1, contratos entre las partes del programa | ✅ Entregado |
| Sprint 2: Núcleo | Analizador léxico y sintáctico, validador, semántica, pruebas unitarias | ✅ Entregado |
| Sprint 3: Ampliación y validación | Preguntas abiertas, puntos y secciones, aplicar el cuestionario en consola, validación con la docente (HU-10) | ✅ Entregado |
| Sprint 4: Cierre | Orden aleatorio y explicaciones, exportar a JSON y HTML, manual de usuario, documentación técnica, demo final | ✅ Entregado |

## Así se ve un cuestionario

Así se ve un archivo `.cst` con la [especificación v0.2](docs/especificacion/especificacion-v0.2.md).

```text
cuestionario "Repaso de Procesadores de Lenguajes"

seccion "Conceptos básicos"

pregunta opcion "¿Qué es un metalenguaje?" puntos 2
  - "Un formato de imagen"
  * "Un lenguaje que sirve para describir otros lenguajes"
  - "Un sistema operativo"

pregunta vf "Un analizador léxico separa el texto en tokens." puntos 1
  respuesta verdadero

pregunta abierta "¿Qué significan las siglas DSL?" puntos 1
  acepta "lenguaje de dominio especifico", "domain specific language"
```

## Cómo usarlo (versión 1.0)

Se necesita Python 3.11 o superior. Desde la carpeta del repositorio:

```text
pip install -e .[pruebas]
cuestiona revisar ejemplos/validos/03-repaso-completo.cst
```

Sin instalar nada también funciona así (en PowerShell: `$env:PYTHONPATH="src"`):

```text
PYTHONPATH=src python -m cuestiona revisar ejemplos/validos/03-repaso-completo.cst
```

Si el archivo está bien, dice cuántas preguntas encontró y cuántos puntos vale. Si tiene errores, los muestra todos con su línea y columna:

```text
$ cuestiona revisar ejemplos/invalidos/01-sin-titulo.cst
ejemplos/invalidos/01-sin-titulo.cst:1:14: el cuestionario no tiene título. Escribe el nombre entre las comillas.
ejemplos/invalidos/01-sin-titulo.cst:2:1: la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.
Se encontraron 2 errores.
```

Para contestar el cuestionario en la consola:

```text
cuestiona aplicar ejemplos/validos/03-repaso-completo.cst
```

Hace las preguntas una por una y al final muestra la calificación, los puntos de cada sección y las preguntas que estuvieron mal con su respuesta correcta. Si el archivo tiene errores no lo aplica. En [`ejemplos/aplicar/`](ejemplos/aplicar/) hay una sesión completa de ejemplo.

Para crear la página web y el JSON del cuestionario:

```text
cuestiona exportar ejemplos/validos/03-repaso-completo.cst
```

Crea `03-repaso-completo.json` (todo el cuestionario, con respuestas) y `03-repaso-completo.html`, una página que se abre sin internet, se contesta y se califica sola, sin que las respuestas se vean en su código. Hay un ejemplo de cada uno en [`ejemplos/exportar/`](ejemplos/exportar/).

Todo con más detalle en el [manual de usuario](docs/manual-de-usuario.md).

Para correr las pruebas: `python -m pytest`.

Para escribir tus propios cuestionarios, revisa la [guía rápida](docs/guia-rapida.md): palabras clave, cómo hacer cada tipo de pregunta y cómo arreglar los errores más comunes.

## Equipo

| Integrante | Rol Scrum |
|---|---|
| Ebrahim Ali | Product Owner y Development Team |
| Rey David Ayala Noriega | Scrum Master y Development Team |
| Jesus Armando Molina Garcia | Development Team |
| Juan Anyelo Valberde Lopez | Development Team |
| Xavier Estavillo Servin | Development Team |

Todos participamos en el desarrollo, aunque cada quien tenga un rol definido.

## Documentación

- [Manual de usuario](docs/manual-de-usuario.md)
- [Guía rápida para escribir un cuestionario](docs/guia-rapida.md)
- [Documentación técnica](docs/documentacion-tecnica.md)
- [Entrega final de la Semana 0 (PDF)](docs/semana-0/entrega-semana-0.pdf) y [Word](docs/semana-0/entrega-semana-0.docx)
- [Entrega del Sprint 1 (PDF)](docs/semana-1/entrega-semana-1.pdf) y [Word](docs/semana-1/entrega-semana-1.docx)
- [Entrega del Sprint 2 (PDF)](docs/semana-2/entrega-semana-2.pdf) y [Word](docs/semana-2/entrega-semana-2.docx)
- [Entrega del Sprint 3 (PDF)](docs/semana-3/entrega-semana-3.pdf) y [Word](docs/semana-3/entrega-semana-3.docx)
- [Entrega final, Sprint 4 (PDF)](docs/semana-4/entrega-semana-4.pdf) y [Word](docs/semana-4/entrega-semana-4.docx)
- [Investigación de metalenguajes](docs/especificacion/investigacion-metalenguajes.md)
- [Especificación del lenguaje v0.2](docs/especificacion/especificacion-v0.2.md) (la [v0.1](docs/especificacion/especificacion-v0.1.md) es la del Sprint 1)
- [Semántica del lenguaje](docs/especificacion/semantica.md)
- [Contratos entre las partes del programa](docs/especificacion/contratos.md)
- [Actas del Sprint 1](docs/sprints/sprint-1/), [del Sprint 2](docs/sprints/sprint-2/), [del Sprint 3](docs/sprints/sprint-3/) y [del Sprint 4](docs/sprints/sprint-4/)
- [Visión del producto](docs/semana-0/vision-del-producto.md)
- [Product Backlog](docs/semana-0/product-backlog.md)
- [Definition of Done](docs/semana-0/definition-of-done.md)
- [Equipo y roles](docs/semana-0/equipo-y-roles.md)
- [Plantillas para los eventos de cada sprint](docs/sprints/plantillas/)
- [Declaración de uso de IA](docs/uso-de-ia.md)

## Tecnología

- **Python 3.11 o superior** para el analizador, el validador y el intérprete.
- **pytest** para las pruebas.
- **GitHub Projects** como tablero Scrum.

## Estructura del repositorio

```text
metalenguaje/
├── README.md
├── pyproject.toml         # Datos del paquete y configuración de pytest
├── docs/
│   ├── semana-0/          # Visión, backlog, DoD y roles
│   ├── semana-1/          # Entrega del Sprint 1 (PDF y Word)
│   ├── semana-2/          # Entrega del Sprint 2 (PDF y Word)
│   ├── semana-3/          # Entrega del Sprint 3 (PDF y Word)
│   ├── semana-4/          # Entrega final del Sprint 4 (PDF y Word)
│   ├── manual-de-usuario.md
│   ├── documentacion-tecnica.md
│   ├── especificacion/    # Investigación, especificación, semántica y contratos
│   ├── sprints/           # Actas, sprint backlogs y burndown de cada sprint
│   │   └── plantillas/
│   └── uso-de-ia.md
├── src/cuestiona/
│   ├── lexico.py          # Analizador léxico: texto → tokens
│   ├── sintactico.py      # Analizador sintáctico: tokens → Cuestionario
│   ├── validador.py       # Reglas que la gramática no revisa
│   ├── modelo.py          # Clases Cuestionario, Seccion, Pregunta y Opcion
│   ├── interprete.py      # Aplica el cuestionario en la consola
│   ├── exportadores.py    # Exporta a JSON y a una página HTML
│   ├── errores.py         # Formato de los errores
│   └── cli.py             # Comandos revisar, aplicar y exportar
├── ejemplos/
│   ├── validos/           # Cuestionarios bien escritos
│   ├── invalidos/         # Cuestionarios con errores y su salida esperada (.esperado)
│   ├── aplicar/           # Respuestas grabadas de cuestiona aplicar y su salida esperada
│   └── exportar/          # Ejemplo de JSON y HTML generados
└── tests/                 # Pruebas unitarias y de integración (pytest)
```
