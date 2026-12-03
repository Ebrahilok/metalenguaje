"""Formato de los errores de Cuestiona (contrato de la HT-03, sección 3).

Todas las partes del programa (léxico, sintáctico y validador) devuelven
sus problemas como objetos Error. Así la consola los puede juntar,
ordenar por línea y mostrarlos todos al final (HU-05).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Error:
    archivo: str
    linea: int
    columna: int
    mensaje: str
    # "lexico", "sintactico" o "semantico". Es solo para el equipo,
    # no se le muestra al docente (HU-05 CA2).
    etapa: str

    def __str__(self) -> str:
        return f"{self.archivo}:{self.linea}:{self.columna}: {self.mensaje}"


def ordenar(errores: list[Error]) -> list[Error]:
    """Ordena los errores como aparecen en el archivo, de arriba hacia abajo."""
    return sorted(errores, key=lambda e: (e.linea, e.columna))


def resumen(cantidad: int) -> str:
    """Última línea que se muestra cuando hay errores (HU-05 CA4)."""
    if cantidad == 1:
        return "Se encontró 1 error."
    return f"Se encontraron {cantidad} errores."
