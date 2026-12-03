"""Validador de Cuestiona.

La gramática revisa que el archivo esté bien escrito, pero hay reglas que
no puede revisar sola, por ejemplo que una pregunta tenga exactamente una
opción correcta. Esas reglas (sección 2.4 de la especificación) se revisan
aquí, sobre el Cuestionario que ya armó el analizador sintáctico.

Reglas que se revisan en el Sprint 2:
  1. El título no puede estar vacío (HU-01).
  3. Una pregunta opcion tiene al menos 2 opciones y exactamente una con * (HU-02).
  4. Una pregunta vf tiene respuesta verdadero o falso (HU-02).

La regla 2 (al menos una pregunta) la revisa el analizador sintáctico,
porque solo él sabe si hubo preguntas que se descartaron por tener errores.
Las reglas 5 (acepta en preguntas abiertas) y 6 (puntos mayores a 0) son
del Sprint 3 (HU-03 y HU-04).
"""

from .errores import Error
from .modelo import Cuestionario, Pregunta


def validar(cuestionario: Cuestionario) -> list[Error]:
    errores: list[Error] = []

    def error(linea: int, columna: int, mensaje: str) -> None:
        errores.append(Error(cuestionario.archivo, linea, columna, mensaje, "semantico"))

    # Regla 1. Si el título es None, el sintáctico ya avisó que falta la línea.
    if cuestionario.titulo is not None and not cuestionario.titulo.strip():
        error(
            cuestionario.linea, cuestionario.columna,
            "el cuestionario no tiene título. Escribe el nombre entre las comillas.",
        )

    for pregunta in cuestionario.preguntas():
        if pregunta.tipo == "opcion":
            _validar_opcion(pregunta, error)
        elif pregunta.tipo == "vf":
            _validar_vf(pregunta, error)

    return errores


def _validar_opcion(pregunta: Pregunta, error) -> None:
    cantidad = len(pregunta.opciones)
    correctas = sum(1 for o in pregunta.opciones if o.correcta)
    lugar = (pregunta.linea, pregunta.columna)

    if cantidad == 0:
        error(*lugar, "la pregunta no tiene opciones. Agrega al menos 2, marcando la correcta con *.")
        return
    if cantidad == 1:
        error(*lugar, "la pregunta solo tiene 1 opción y necesita al menos 2.")
    if correctas == 0:
        error(*lugar, "la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.")
    elif correctas > 1:
        error(
            *lugar,
            f"la pregunta tiene {correctas} opciones marcadas con * y solo una puede ser la correcta.",
        )


def _validar_vf(pregunta: Pregunta, error) -> None:
    if pregunta.respuesta_vf is None:
        error(
            pregunta.linea, pregunta.columna,
            "la pregunta de verdadero o falso no tiene respuesta. "
            "Agrega una línea respuesta verdadero o respuesta falso.",
        )
