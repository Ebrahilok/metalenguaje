"""Analizador léxico de Cuestiona.

Lee el texto del archivo .cst línea por línea y lo separa en tokens, que
son las piezas más pequeñas con significado: palabras, textos entre
comillas, números, las marcas * y -, comas y el fin de cada línea.

Los comentarios (#) y las líneas vacías se quitan aquí, así que el
analizador sintáctico ya no los ve.
"""

import re
from dataclasses import dataclass

from .errores import Error

# Tipos de token
PALABRA = "PALABRA"  # cuestionario, pregunta, opcion... (o una palabra mal escrita)
TEXTO = "TEXTO"  # "lo que va entre comillas"
ENTERO = "ENTERO"  # 2
MARCA = "MARCA"  # * o -
COMA = "COMA"  # ,
FIN = "FIN"  # fin de la línea
ERROR = "ERROR"  # la línea tiene un error léxico y no se pudo leer completa

# Cada patrón reconoce un tipo de token. El orden importa: se prueba de
# arriba hacia abajo y se queda con el primero que coincida.
_PATRON = re.compile(
    r"""
      (?P<espacio>[ \t\r\f]+)
    | (?P<comentario>\#.*)
    | (?P<texto>"[^"]*")
    | (?P<sin_cerrar>")
    | (?P<entero>[0-9]+)
    | (?P<palabra>[^\W\d_]+)
    | (?P<marca>[*\-])
    | (?P<coma>,)
    """,
    re.VERBOSE,
)


@dataclass(frozen=True)
class Token:
    tipo: str
    valor: str
    linea: int
    columna: int


def tokenizar(texto: str, archivo: str) -> tuple[list[Token], list[Error]]:
    """Convierte el texto de un .cst en una lista de tokens.

    Cada línea que tiene algo útil termina con un token FIN. Si una línea
    tiene un carácter que no se reconoce o unas comillas sin cerrar, se
    anota el error y en lugar del resto de la línea se pone un token ERROR,
    para que el analizador sintáctico sepa que esa línea no está completa.
    """
    tokens: list[Token] = []
    errores: list[Error] = []

    for numero, linea in enumerate(texto.splitlines(), start=1):
        de_la_linea: list[Token] = []
        pos = 0
        fin_util = 0  # hasta dónde hay algo que no es espacio ni comentario

        while pos < len(linea):
            m = _PATRON.match(linea, pos)
            columna = pos + 1

            if m is None:
                caracter = linea[pos]
                errores.append(Error(
                    archivo, numero, columna,
                    f"no se reconoce el carácter '{caracter}'. "
                    "Si es parte de un texto, ponlo dentro de las comillas.",
                    "lexico",
                ))
                de_la_linea.append(Token(ERROR, caracter, numero, columna))
                break

            tipo = m.lastgroup
            valor = m.group()
            pos = m.end()

            if tipo == "espacio":
                continue
            if tipo == "comentario":
                break  # lo que sigue del # se ignora (HU-01 CA4)
            if tipo == "sin_cerrar":
                errores.append(Error(
                    archivo, numero, columna,
                    "falta cerrar las comillas del texto.",
                    "lexico",
                ))
                de_la_linea.append(Token(ERROR, valor, numero, columna))
                break

            fin_util = pos
            if tipo == "texto":
                # Se guarda el texto sin las comillas. Un # dentro de las
                # comillas no es comentario (HU-01 CA5).
                de_la_linea.append(Token(TEXTO, valor[1:-1], numero, columna))
            elif tipo == "entero":
                de_la_linea.append(Token(ENTERO, valor, numero, columna))
            elif tipo == "palabra":
                de_la_linea.append(Token(PALABRA, valor, numero, columna))
            elif tipo == "marca":
                de_la_linea.append(Token(MARCA, valor, numero, columna))
            elif tipo == "coma":
                de_la_linea.append(Token(COMA, valor, numero, columna))

        if de_la_linea:
            tokens.extend(de_la_linea)
            tokens.append(Token(FIN, "", numero, fin_util + 1))

    return tokens, errores
