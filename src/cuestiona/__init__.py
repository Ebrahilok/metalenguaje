"""Cuestiona: un metalenguaje para describir cuestionarios."""

from .errores import Error
from .lexico import tokenizar
from .modelo import Cuestionario, Opcion, Pregunta, Seccion
from .sintactico import analizar
from .validador import validar
from .interprete import Resultado, aplicar

__version__ = "1.0.0"


def procesar(texto: str, archivo: str = "cuestionario.cst"):
    """Pasa el texto por las tres partes: léxico, sintáctico y validador.

    Devuelve el Cuestionario y la lista de todos los errores, ordenados por
    línea. Si la lista está vacía, el cuestionario se puede usar.
    """
    from .errores import ordenar

    tokens, errores = tokenizar(texto, archivo)
    cuestionario, errores_sintacticos = analizar(tokens, archivo)
    errores += errores_sintacticos
    if cuestionario is not None:
        errores += validar(cuestionario)
    return cuestionario, ordenar(errores)
