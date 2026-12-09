"""Comandos de consola de Cuestiona.

    cuestiona revisar repaso.cst
    cuestiona aplicar repaso.cst [--semilla N]
    cuestiona exportar repaso.cst [--json] [--html]

"revisar" es del Sprint 2, "aplicar" del Sprint 3 y "exportar" del
Sprint 4. El programa termina con código 0 si no hubo errores y con 1 si
hubo alguno.
"""

import random
import sys
from pathlib import Path

from . import procesar
from .errores import resumen
from .exportadores import a_html, a_json
from .interprete import EntradaTerminada, aplicar

AYUDA = """Uso:
  cuestiona revisar ARCHIVO.cst              revisa que el cuestionario esté bien escrito
  cuestiona aplicar ARCHIVO.cst              contesta el cuestionario en la consola
  cuestiona exportar ARCHIVO.cst             crea ARCHIVO.json y ARCHIVO.html

Opciones:
  aplicar ... --semilla N     con "aleatorio", repite siempre el mismo orden (N es un número)
  exportar ... --json         crea solo el JSON
  exportar ... --html         crea solo la página HTML"""

COMANDOS = ("revisar", "aplicar", "exportar")


def main(argv: list[str] | None = None, salida=None, entrada=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    salida = salida or sys.stdout
    entrada = entrada or sys.stdin

    def escribir(texto: str = "") -> None:
        print(texto, file=salida)

    if not argv or argv[0] in ("-h", "--help", "ayuda"):
        escribir(AYUDA)
        return 0 if argv else 1

    comando, argumentos = argv[0], argv[1:]
    if comando not in COMANDOS:
        escribir(f"No existe el comando '{comando}'.\n")
        escribir(AYUDA)
        return 1

    archivos = [a for a in argumentos if not a.startswith("--")]
    opciones = [a for a in argumentos if a.startswith("--")]

    semilla = None
    if comando == "aplicar" and "--semilla" in opciones:
        # El número va después de --semilla y no empieza con --.
        i = argumentos.index("--semilla")
        if i + 1 >= len(argumentos) or not argumentos[i + 1].isdigit():
            escribir("Después de --semilla va un número, por ejemplo: --semilla 7")
            return 1
        semilla = int(argumentos[i + 1])
        archivos.remove(argumentos[i + 1])
        opciones.remove("--semilla")

    permitidas = {"revisar": set(), "aplicar": set(), "exportar": {"--json", "--html"}}[comando]
    desconocidas = [o for o in opciones if o not in permitidas]
    if desconocidas:
        escribir(f"La opción {desconocidas[0]} no existe para {comando}.\n")
        escribir(AYUDA)
        return 1
    if len(archivos) != 1:
        escribir(
            f"Escribe el archivo que quieres {comando}, "
            f"por ejemplo: cuestiona {comando} repaso.cst"
        )
        return 1

    if comando == "revisar":
        return revisar(archivos[0], escribir)
    if comando == "aplicar":
        azar = random.Random(semilla) if semilla is not None else None
        return aplicar_archivo(archivos[0], escribir, entrada, salida, azar)
    formatos = [o[2:] for o in ("--json", "--html") if o in opciones] or ["json", "html"]
    return exportar(archivos[0], formatos, escribir)


def _leer(ruta: str, escribir) -> str | None:
    try:
        # utf-8-sig quita la marca BOM que algunos editores de Windows agregan.
        with open(ruta, encoding="utf-8-sig") as f:
            return f.read()
    except FileNotFoundError:
        escribir(f"No se encontró el archivo {ruta}.")
    except UnicodeDecodeError:
        escribir(f"El archivo {ruta} no está guardado en UTF-8. Guárdalo con esa codificación.")
    except OSError as e:
        escribir(f"No se pudo abrir el archivo {ruta}: {e.strerror}.")
    return None


def _procesar_archivo(ruta: str, escribir):
    """Lee y revisa el archivo.

    Devuelve (cuestionario, se_leyo). El cuestionario es None si no se pudo
    abrir el archivo (se_leyo es False) o si tiene errores (se_leyo es True).
    """
    texto = _leer(ruta, escribir)
    if texto is None:
        return None, False
    cuestionario, errores = procesar(texto, ruta)
    if errores:
        for error in errores:
            escribir(str(error))
        escribir(resumen(len(errores)))
        return None, True
    return cuestionario, True


def revisar(ruta: str, escribir) -> int:
    cuestionario, _ = _procesar_archivo(ruta, escribir)
    if cuestionario is None:
        return 1

    cantidad = len(cuestionario.preguntas())
    secciones = len(cuestionario.secciones)
    total = cuestionario.total_puntos()
    escribir(f'{ruta}: el cuestionario "{cuestionario.titulo}" no tiene errores.')
    escribir(
        f"Se encontr{'ó' if cantidad == 1 else 'aron'} {cantidad} "
        f"pregunta{'' if cantidad == 1 else 's'} en {secciones} "
        f"secci{'ón' if secciones == 1 else 'ones'}."
    )
    escribir(f"En total vale {total} punto{'' if total == 1 else 's'}.")  # HU-04 CA4
    return 0


def aplicar_archivo(ruta: str, escribir, entrada, salida, azar=None) -> int:
    cuestionario, se_leyo = _procesar_archivo(ruta, escribir)
    if cuestionario is None:
        if se_leyo:
            # HU-06 CA5: con errores no se aplica.
            escribir("El cuestionario no se puede aplicar hasta que se corrijan los errores.")
        return 1
    try:
        aplicar(cuestionario, entrada, salida, azar)
    except EntradaTerminada:
        escribir()
        escribir("Se terminó la entrada antes de contestar todas las preguntas.")
        return 1
    except KeyboardInterrupt:
        escribir()
        escribir("Se canceló el cuestionario.")
        return 1
    return 0


def exportar(ruta: str, formatos: list[str], escribir) -> int:
    cuestionario, se_leyo = _procesar_archivo(ruta, escribir)
    if cuestionario is None:
        if se_leyo:
            # HU-08 CA6: con errores no se crea ningún archivo.
            escribir("No se creó ningún archivo porque el cuestionario tiene errores.")
        return 1

    generadores = {"json": a_json, "html": a_html}
    for formato in formatos:
        destino = Path(ruta).with_suffix("." + formato)
        try:
            destino.write_text(generadores[formato](cuestionario), encoding="utf-8")
        except OSError as e:
            escribir(f"No se pudo guardar {destino}: {e.strerror}.")
            return 1
        escribir(f"Se creó {destino}.")
    return 0
