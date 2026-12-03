# Especificación del lenguaje Cuestiona, versión 0.2

**Versión:** 0.2 (la 0.1 se entregó en el Sprint 1 y se conserva en [especificacion-v0.1.md](especificacion-v0.1.md))
**Fecha:** 3 de diciembre de 2026
**Responsables:** Ebrahim Ali y Xavier Estavillo Servin
**Revisó:** Rey David Ayala Noriega

Este documento dice qué se puede escribir en un archivo `.cst` y qué no. Tiene dos partes: la **sintaxis abstracta**, que son las piezas que forman un cuestionario y cómo se relacionan (sin importar cómo se escriben), y la **sintaxis concreta**, que es la forma exacta en que el docente las escribe en el archivo. La versión 0.2 tiene los cambios que salieron al programar el analizador en el Sprint 2; están en la sección 5. Lo que significa cada construcción está en [semantica.md](semantica.md).

## 1. Sintaxis abstracta (metamodelo)

Un cuestionario está formado por estas piezas:

```text
Cuestionario
 ├─ titulo: texto
 ├─ aleatorio: sí / no                    (por defecto: no)
 └─ secciones: 1 o más Seccion
     Seccion
      ├─ nombre: texto                    ("General" si no se escribe)
      └─ preguntas: 0 o más Pregunta
          Pregunta
           ├─ tipo: opcion | vf | abierta
           ├─ enunciado: texto
           ├─ puntos: entero mayor a 0    (por defecto: 1)
           ├─ explicacion: texto          (opcional)
           ├─ opciones: 2 o más Opcion    (solo tipo opcion)
           │   Opcion
           │    ├─ texto: texto
           │    └─ correcta: sí / no
           ├─ respuesta: verdadero | falso   (solo tipo vf)
           └─ aceptadas: 1 o más textos      (solo tipo abierta)
```

| Pieza | Qué es | Reglas |
|---|---|---|
| Cuestionario | El archivo completo | Tiene un título que no puede estar vacío y al menos una pregunta. |
| Seccion | Un grupo de preguntas del mismo tema | Las preguntas que van antes de la primera sección quedan en la sección "General". |
| Pregunta | Una pregunta del examen | Siempre tiene tipo, enunciado y puntos. Lo demás depende del tipo. |
| Opcion | Una respuesta posible de una pregunta de opción múltiple | Exactamente una opción por pregunta es la correcta. |

## 2. Sintaxis concreta

### 2.1 Reglas generales

- El archivo es de texto en UTF-8 y tiene extensión `.cst`.
- Cada instrucción va en su propia línea. La sangría (los espacios al inicio) es opcional y solo sirve para que se lea mejor.
- Los textos van entre comillas dobles: `"¿Qué es un token?"`.
- Todo lo que va después de `#` es un comentario y se ignora, menos si el `#` está dentro de comillas.
- Las palabras clave se escriben en minúsculas y sin acento (`seccion`, `explicacion`), para que no haya problemas con el teclado.

### 2.2 Palabras clave

| Palabra clave | Dónde va | Para qué sirve |
|---|---|---|
| `cuestionario` | Primera línea | Da el título del cuestionario. |
| `aleatorio` | Después del título, en la misma línea | Hace que las preguntas y opciones salgan en desorden. |
| `seccion` | En su propia línea | Empieza un grupo de preguntas. |
| `pregunta` | En su propia línea | Empieza una pregunta. Le sigue el tipo: `opcion`, `vf` o `abierta`. |
| `puntos` | Al final de la línea de la pregunta | Dice cuánto vale la pregunta. |
| `*` y `-` | Debajo de una pregunta `opcion` | `*` marca la opción correcta y `-` las incorrectas. |
| `respuesta` | Debajo de una pregunta `vf` | Lleva `verdadero` o `falso`. |
| `acepta` | Debajo de una pregunta `abierta` | Lista de respuestas que se dan por buenas, separadas por coma. |
| `explicacion` | Al final de cualquier pregunta | Texto que se le muestra al alumno si se equivoca. |
| `#` | En cualquier lugar | Comentario. |

### 2.3 Gramática en EBNF

Los comentarios y las líneas vacías pueden ir en cualquier parte, así que el analizador léxico los quita antes y no aparecen en la gramática. `FIN` es el final de una línea.

```ebnf
archivo       = encabezado , { bloque } ;
encabezado    = "cuestionario" , TEXTO , [ "aleatorio" ] , FIN ;
bloque        = seccion | pregunta ;
seccion       = "seccion" , TEXTO , FIN ;

pregunta      = preg_opcion | preg_vf | preg_abierta ;
preg_opcion   = "pregunta" , "opcion" , TEXTO , [ puntos ] , FIN ,
                { opcion | explicacion } ;
preg_vf       = "pregunta" , "vf" , TEXTO , [ puntos ] , FIN ,
                { respuesta | explicacion } ;
preg_abierta  = "pregunta" , "abierta" , TEXTO , [ puntos ] , FIN ,
                { acepta | explicacion } ;

opcion        = ( "*" | "-" ) , TEXTO , FIN ;
respuesta     = "respuesta" , ( "verdadero" | "falso" ) , FIN ;
acepta        = "acepta" , TEXTO , { "," , TEXTO } , FIN ;
puntos        = "puntos" , ENTERO ;
explicacion   = "explicacion" , TEXTO , FIN ;
```

Tokens (lo que reconoce el analizador léxico):

| Token | Expresión regular | Ejemplo |
|---|---|---|
| `TEXTO` | `"[^"\n]*"` | `"Conceptos básicos"` |
| `ENTERO` | `[0-9]+` | `2` |
| `PALABRA` | `[^\W\d_]+` (letras, con o sin acento) | `pregunta` |
| Marca de opción | `\*` o `-` | `*` |
| Coma | `,` | `,` |
| Comentario | `#[^\n]*` (fuera de comillas) | `# tema 3` |
| `FIN` | `\n` | |

### 2.4 Reglas que revisa el validador

La gramática no puede revisar todo. Estas reglas se revisan después de leer el archivo, y si alguna falla se muestra un error con la línea:

1. El título no puede estar vacío (HU-01).
2. Tiene que haber al menos una pregunta (HU-01).
3. Una pregunta `opcion` tiene al menos 2 opciones y exactamente una con `*` (HU-02).
4. Una pregunta `vf` tiene `respuesta verdadero` o `respuesta falso` (HU-02).
5. Una pregunta `abierta` tiene al menos un texto en `acepta` (HU-03).
6. `puntos` es un número entero mayor a 0. Si no se escribe, vale 1 (HU-04).

Las líneas de abajo de una pregunta se dejan como `{ ... }` (cero o más) en la gramática a propósito: así el analizador no se detiene y el validador puede decir con palabras sencillas que faltan opciones o que falta la respuesta, en vez de un error de sintaxis. Que una pregunta `vf` tenga una sola `respuesta` y que `explicacion` no se repita lo revisa el analizador sintáctico.

Las reglas 1, 3 y 4 las revisa el validador. La regla 2 la revisa el analizador sintáctico, porque solo él sabe si hubo preguntas que se descartaron por tener errores; si no, un archivo donde todas las preguntas están mal escritas mostraría también "no tiene preguntas", que no es cierto. En el Sprint 2 se programaron las reglas 1 a 4. La 5 y la 6 son del Sprint 3 (HU-03 y HU-04).

## 3. Ejemplos por tipo de pregunta

### Opción múltiple

```text
pregunta opcion "¿Qué es un metalenguaje?" puntos 2
  - "Un formato de imagen"
  * "Un lenguaje que sirve para describir otros lenguajes"
  - "Un sistema operativo"
  explicacion "Un metalenguaje describe o define otros lenguajes."
```

### Verdadero o falso

```text
pregunta vf "Un analizador léxico separa el texto en tokens."
  respuesta verdadero
```

Como no tiene `puntos`, vale 1 punto.

### Respuesta abierta

```text
pregunta abierta "¿Qué significan las siglas DSL?" puntos 1
  acepta "lenguaje de dominio especifico", "domain specific language"
```

### Archivo completo

```text
# Repaso del primer parcial
cuestionario "Repaso de Procesadores de Lenguajes" aleatorio

pregunta vf "EBNF sirve para escribir reglas de un lenguaje."   # queda en "General"
  respuesta verdadero

seccion "Análisis léxico"

pregunta opcion "¿Qué hace el analizador léxico?" puntos 2
  * "Separa el texto en tokens"
  - "Ejecuta el programa"
  - "Dibuja la interfaz"

pregunta abierta "¿Con qué se reconocen los tokens?"
  acepta "expresiones regulares", "regex"
  explicacion "Cada token se puede describir con un patrón."
```

### Ejemplo inválido

```text
cuestionario ""
pregunta opcion "¿Cuál es la correcta?"
  - "Esta no"
  - "Esta tampoco"
```

Errores esperados:

```text
repaso.cst:1:14: el cuestionario no tiene título. Escribe el nombre entre las comillas.
repaso.cst:2:1: la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.
Se encontraron 2 errores.
```

## 4. Cambios respecto al boceto de la Semana 0 (v0.1)

- Se agrega `aleatorio` después del título y `explicacion` al final de cada pregunta (vienen de la HU-07).
- `puntos` ahora es opcional y vale 1 si no se escribe.
- La sintaxis de las preguntas no cambió, para que el boceto del README siga siendo válido.

## 5. Cambios en la versión 0.2 (Sprint 2)

Se avisaron en el grupo del equipo cuando salieron, como se acordó en la retrospectiva del Sprint 1.

| Cambio | Por qué |
|---|---|
| Las líneas de abajo de una pregunta (opciones, `respuesta`, `acepta` y `explicacion`) pueden ir en cualquier orden. | Al probar con ejemplos varias veces escribimos la `explicacion` antes de las opciones. No cambia lo que significa la pregunta y es más fácil de escribir. |
| `respuesta` y `acepta` ahora son reglas propias en la gramática. | Así cada línea de detalle se analiza con su propia parte del código y el código se parece más a la gramática. |
| El token de palabra clave ahora es `PALABRA` y acepta cualquier palabra, con o sin acento. | El analizador léxico ya no decide si una palabra es clave; lo decide el sintáctico, que puede sugerir la correcta (`sección` → `seccion`, `explicasion` → `explicacion`). |
| Una pregunta `vf` con dos líneas `respuesta`, o cualquier pregunta con dos `explicacion`, es un error. | En la v0.1 no se decía qué pasaba en ese caso. |
| La regla 2 (al menos una pregunta) se revisa en el analizador sintáctico. | Ver la explicación al final de la sección 2.4. |
