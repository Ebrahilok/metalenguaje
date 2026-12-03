"""Comandos de consola de Cuestiona.

    cuestiona revisar repaso.cst

En el Sprint 2 solo funciona "revisar". "aplicar" es del Sprint 3 y
"exportar" del Sprint 4. El programa termina con código 0 si no hubo
errores y con 1 si hubo alguno.
"""

import sys

from . import procesar
from .errores import resumen

AYUDA = """Uso:
  cuestiona revisar ARCHIVO.cst     revisa que el cuestionario esté bien escrito

Próximamente:
  cuestiona aplicar ARCHIVO.cst     contestar el cuestionario en la consola (Sprint 3)
  cuestiona exportar ARCHIVO.cst    pasarlo a JSON o HTML (Sprint 4)"""


def main(argv: list[str] | None = None, salida=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    salida = salida or sys.stdout

    def escribir(texto: str = "") -> None:
        print(texto, file=salida)

    if not argv or argv[0] in ("-h", "--help", "ayuda"):
        escribir(AYUDA)
        return 0 if argv else 1

    comando, argumentos = argv[0], argv[1:]
    if comando in ("aplicar", "exportar"):
        escribir(f"El comando {comando} todavía no está disponible en esta versión.")
        return 1
    if comando != "revisar":
        escribir(f"No existe el comando '{comando}'.\n")
        escribir(AYUDA)
        return 1
    if len(argumentos) != 1:
        escribir("Escribe el archivo que quieres revisar, por ejemplo: cuestiona revisar repaso.cst")
        return 1

    return revisar(argumentos[0], escribir)


def revisar(ruta: str, escribir) -> int:
    try:
        # utf-8-sig quita la marca BOM que algunos editores de Windows agregan.
        with open(ruta, encoding="utf-8-sig") as f:
            texto = f.read()
    except FileNotFoundError:
        escribir(f"No se encontró el archivo {ruta}.")
        return 1
    except UnicodeDecodeError:
        escribir(f"El archivo {ruta} no está guardado en UTF-8. Guárdalo con esa codificación.")
        return 1
    except OSError as e:
        escribir(f"No se pudo abrir el archivo {ruta}: {e.strerror}.")
        return 1

    cuestionario, errores = procesar(texto, ruta)

    if errores:
        for error in errores:
            escribir(str(error))
        escribir(resumen(len(errores)))
        return 1

    cantidad = len(cuestionario.preguntas())
    secciones = len(cuestionario.secciones)
    escribir(f'{ruta}: el cuestionario "{cuestionario.titulo}" no tiene errores.')
    escribir(
        f"Se encontr{'ó' if cantidad == 1 else 'aron'} {cantidad} "
        f"pregunta{'' if cantidad == 1 else 's'} en {secciones} "
        f"secci{'ón' if secciones == 1 else 'ones'}."
    )
    return 0
