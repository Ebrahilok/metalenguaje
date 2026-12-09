"""Intérprete de Cuestiona: aplica un cuestionario en la consola (HU-06).

Recibe un Cuestionario que ya pasó por el validador sin errores, le hace
las preguntas al estudiante una por una y al final le dice su calificación,
el puntaje de cada sección y las preguntas que tuvo mal (contrato de la
HT-03, sección 4).

Lee y escribe en los objetos que se le pasan (entrada y salida) en lugar de
usar input() y print() directo. En la consola son el teclado y la pantalla;
en las pruebas son textos, así se puede probar sin que alguien escriba.

Si el cuestionario dice "aleatorio", las preguntas de cada sección y las
opciones de cada pregunta salen en desorden; las secciones se quedan en su
orden para que el puntaje por sección se siga entendiendo. Si el alumno
contesta mal una pregunta que tiene explicacion, se le muestra en ese
momento (HU-07, Sprint 4).
"""

import random
import unicodedata
from dataclasses import dataclass, field

from .modelo import Cuestionario, Opcion, Pregunta

LETRAS = "abcdefghijklmnopqrstuvwxyz"
_VERDADERO = ("v", "verdadero")
_FALSO = ("f", "falso")


class EntradaTerminada(Exception):
    """La entrada se acabó antes de contestar todo (por ejemplo, con Ctrl+Z)."""


@dataclass
class ResultadoSeccion:
    nombre: str
    obtenido: int
    total: int


@dataclass
class Fallada:
    numero: int  # número de la pregunta, contando desde 1
    pregunta: Pregunta
    respuesta_dada: str
    respuesta_correcta: str


@dataclass
class Resultado:
    obtenido: int = 0
    total: int = 0
    por_seccion: list[ResultadoSeccion] = field(default_factory=list)
    falladas: list[Fallada] = field(default_factory=list)

    def porcentaje(self) -> int:
        return round(self.obtenido * 100 / self.total) if self.total else 0


# ----------------------------------------------------------------------
# Comparación flexible de respuestas abiertas (HU-03 CA3)

def normalizar(texto: str) -> str:
    """Deja el texto listo para comparar.

    Pasa todo a minúsculas, quita los acentos y deja un solo espacio entre
    palabras. La ñ se respeta porque no es un acento: "año" y "ano" son
    palabras distintas.
    """
    descompuesto = unicodedata.normalize("NFD", texto.lower())
    letras = []
    for c in descompuesto:
        if unicodedata.category(c) == "Mn":
            # La tilde de la ñ (U+0303 después de una n) sí se queda.
            if c == "̃" and letras and letras[-1] == "n":
                letras.append(c)
            continue
        letras.append(c)
    sin_acentos = unicodedata.normalize("NFC", "".join(letras))
    return " ".join(sin_acentos.split())


def es_aceptada(respuesta: str, aceptadas: list[str]) -> bool:
    normal = normalizar(respuesta)
    return any(normal == normalizar(a) for a in aceptadas)


# ----------------------------------------------------------------------

def _puntos(n: int) -> str:
    return f"{n} punto" if n == 1 else f"{n} puntos"


def respuesta_correcta(pregunta: Pregunta, opciones: list[Opcion] | None = None) -> str:
    """Cómo se le muestra al estudiante la respuesta correcta (HU-06 CA4).

    opciones es el orden en que se le mostraron las opciones; si no se da,
    es el orden del archivo.
    """
    if pregunta.tipo == "opcion":
        for letra, opcion in zip(LETRAS, opciones or pregunta.opciones):
            if opcion.correcta:
                return f"{letra}) {opcion.texto}"
    if pregunta.tipo == "vf":
        return "verdadero" if pregunta.respuesta_vf else "falso"
    texto = pregunta.aceptadas[0]
    if len(pregunta.aceptadas) > 1:
        texto += " (también se acepta: " + ", ".join(pregunta.aceptadas[1:]) + ")"
    return texto


def aplicar(cuestionario: Cuestionario, entrada, salida, azar: random.Random | None = None) -> Resultado:
    """Hace las preguntas y devuelve el Resultado.

    azar sirve para revolver las preguntas cuando el cuestionario dice
    aleatorio. Las pruebas le pasan uno con semilla fija para que el orden
    salga siempre igual. Lanza EntradaTerminada si la entrada se acaba antes
    de terminar.
    """
    if cuestionario.aleatorio and azar is None:
        azar = random.Random()

    def escribir(texto: str = "", fin: str = "\n") -> None:
        print(texto, end=fin, file=salida, flush=True)

    def leer() -> str:
        escribir("Tu respuesta: ", fin="")
        linea = entrada.readline()
        if linea == "":
            raise EntradaTerminada()
        # Si la entrada no viene del teclado (por ejemplo, de un archivo),
        # se repite lo que se leyó para que la salida se entienda igual.
        if not getattr(entrada, "isatty", lambda: False)():
            escribir(linea.rstrip("\n"))
        return linea.strip()

    preguntas = cuestionario.preguntas()
    resultado = Resultado(total=cuestionario.total_puntos())

    escribir(cuestionario.titulo)
    escribir(
        f"{len(preguntas)} pregunta{'' if len(preguntas) == 1 else 's'}, "
        f"{_puntos(resultado.total)} en total. Escribe tu respuesta y presiona Enter."
    )

    numero = 0
    for seccion in cuestionario.secciones:
        obtenido_seccion = 0
        for pregunta, opciones in _en_orden(seccion.preguntas, cuestionario.aleatorio, azar):
            numero += 1
            escribir()
            escribir(
                f"Pregunta {numero} de {len(preguntas)} "
                f"(sección {seccion.nombre}, {_puntos(pregunta.puntos)})"
            )
            escribir(pregunta.enunciado)
            dada, bien = _preguntar(pregunta, opciones, escribir, leer)
            if bien:
                obtenido_seccion += pregunta.puntos
            else:
                if pregunta.explicacion:
                    # HU-07 CA1: solo cuando contestó mal y hay explicación.
                    escribir(f"Explicación: {pregunta.explicacion}")
                resultado.falladas.append(
                    Fallada(numero, pregunta, dada, respuesta_correcta(pregunta, opciones))
                )
        resultado.obtenido += obtenido_seccion
        resultado.por_seccion.append(
            ResultadoSeccion(seccion.nombre, obtenido_seccion, seccion.total_puntos())
        )

    _mostrar_resultado(resultado, escribir)
    return resultado


def _en_orden(preguntas: list[Pregunta], aleatorio: bool, azar):
    """Devuelve (pregunta, opciones) en el orden en que se van a mostrar.

    Sin aleatorio es el orden del archivo (HU-07 CA6). Con aleatorio se
    revuelven copias de las listas; el cuestionario no se modifica.
    """
    orden = list(preguntas)
    if aleatorio:
        azar.shuffle(orden)
    for pregunta in orden:
        opciones = list(pregunta.opciones)
        if aleatorio:
            azar.shuffle(opciones)
        yield pregunta, opciones


def _preguntar(pregunta: Pregunta, opciones: list[Opcion], escribir, leer) -> tuple[str, bool]:
    """Hace una pregunta hasta que la respuesta sea válida (HU-06 CA2).

    Devuelve lo que contestó el estudiante (como se le muestra al final) y
    si estuvo bien.
    """
    if pregunta.tipo == "opcion":
        letras = LETRAS[: len(opciones)]
        for letra, opcion in zip(letras, opciones):
            escribir(f"  {letra}) {opcion.texto}")
        while True:
            respuesta = leer().lower().rstrip(")")
            if len(respuesta) == 1 and respuesta in letras:
                # HU-07 CA5: se califica con la opción que vio, no con su lugar en el archivo.
                opcion = opciones[letras.index(respuesta)]
                return f"{respuesta}) {opcion.texto}", opcion.correcta
            escribir(f"Escribe solo la letra de una opción, de la a a la {letras[-1]}.")

    if pregunta.tipo == "vf":
        escribir("  v) verdadero")
        escribir("  f) falso")
        while True:
            respuesta = normalizar(leer())
            if respuesta in _VERDADERO or respuesta in _FALSO:
                dijo_verdadero = respuesta in _VERDADERO
                dada = "verdadero" if dijo_verdadero else "falso"
                return dada, dijo_verdadero == pregunta.respuesta_vf
            escribir("Escribe v si es verdadero o f si es falso.")

    # abierta
    while True:
        respuesta = leer()
        if respuesta:
            return respuesta, es_aceptada(respuesta, pregunta.aceptadas)
        escribir("La respuesta no puede ir vacía, escribe algo.")


def _mostrar_resultado(resultado: Resultado, escribir) -> None:
    escribir()
    escribir("Resultado")
    for seccion in resultado.por_seccion:
        escribir(f"  {seccion.nombre}: {seccion.obtenido} de {_puntos(seccion.total)}")
    escribir(
        f"Calificación: {resultado.obtenido} de {_puntos(resultado.total)} "
        f"({resultado.porcentaje()}%)."
    )

    escribir()
    if not resultado.falladas:
        escribir("Contestaste todas bien.")
        return
    escribir("Preguntas que tuviste mal:")
    for fallada in resultado.falladas:
        escribir(f"  {fallada.numero}. {fallada.pregunta.enunciado}")
        escribir(f"     Contestaste: {fallada.respuesta_dada}")
        escribir(f"     Respuesta correcta: {fallada.respuesta_correcta}")
        if fallada.pregunta.explicacion:
            escribir(f"     Explicación: {fallada.pregunta.explicacion}")
