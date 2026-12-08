"""Estructura de un cuestionario ya leído (sintaxis abstracta).

Son las mismas piezas del metamodelo de la especificación, escritas como
clases de Python. El analizador sintáctico las llena y el validador, el
intérprete y los exportadores las leen.
"""

from dataclasses import dataclass, field


@dataclass
class Opcion:
    texto: str
    correcta: bool
    linea: int


@dataclass
class Pregunta:
    tipo: str  # "opcion", "vf" o "abierta"
    enunciado: str
    linea: int
    columna: int = 1
    puntos: int = 1  # si no se escribe, vale 1
    opciones: list[Opcion] = field(default_factory=list)  # solo tipo opcion
    respuesta_vf: bool | None = None  # solo tipo vf
    aceptadas: list[str] = field(default_factory=list)  # solo tipo abierta
    explicacion: str | None = None


@dataclass
class Seccion:
    nombre: str
    linea: int  # 0 para la sección "General", que no se escribe en el archivo
    preguntas: list[Pregunta] = field(default_factory=list)

    def total_puntos(self) -> int:
        """Lo que vale la sección: la suma de los puntos de sus preguntas (HU-04)."""
        return sum(p.puntos for p in self.preguntas)


@dataclass
class Cuestionario:
    # None quiere decir que el archivo no tenía la línea "cuestionario".
    # "" quiere decir que sí la tenía, pero con las comillas vacías.
    titulo: str | None
    archivo: str
    aleatorio: bool = False
    secciones: list[Seccion] = field(default_factory=list)
    # Dónde está el título, para señalarlo en los errores.
    linea: int = 1
    columna: int = 1

    def preguntas(self) -> list[Pregunta]:
        """Todas las preguntas, en el orden del archivo."""
        return [p for s in self.secciones for p in s.preguntas]

    def total_puntos(self) -> int:
        """Lo que vale todo el cuestionario (HU-04 CA4)."""
        return sum(s.total_puntos() for s in self.secciones)
