"""Analizador sintáctico de Cuestiona.

Recibe los tokens del analizador léxico y revisa que estén en el orden que
dice la gramática EBNF de la especificación. Mientras lo hace va armando el
Cuestionario (con sus secciones, preguntas y opciones).

Como en Cuestiona cada instrucción va en su propia línea, el analizador
trabaja línea por línea: primero junta los tokens de cada línea y luego
decide qué es esa línea según su primera palabra.

Cuando una pregunta tiene un error de escritura no se detiene. Anota el
error, descarta esa pregunta y se salta las líneas hasta la siguiente
"pregunta" o "seccion" (a esto se le llama recuperación en modo pánico).
Así puede seguir buscando los demás errores del archivo (HU-05 CA3).
"""

import difflib
import unicodedata

from .errores import Error
from .lexico import COMA, ENTERO, ERROR, FIN, MARCA, PALABRA, TEXTO, Token
from .modelo import Cuestionario, Opcion, Pregunta, Seccion

PALABRAS_CLAVE = (
    "cuestionario", "aleatorio", "seccion", "pregunta", "opcion", "vf",
    "abierta", "puntos", "respuesta", "verdadero", "falso", "acepta",
    "explicacion",
)
TIPOS = ("opcion", "vf", "abierta")
# Palabras con las que empieza una línea nueva de nivel superior.
_INICIOS = ("cuestionario", "seccion", "pregunta")


class _ErrorDeLinea(Exception):
    """Se usa por dentro para cortar el análisis de una línea con error."""

    def __init__(self, token: Token, mensaje: str):
        super().__init__(mensaje)
        self.token = token
        self.mensaje = mensaje


def _sin_acentos(palabra: str) -> str:
    descompuesta = unicodedata.normalize("NFD", palabra.lower())
    return "".join(c for c in descompuesta if unicodedata.category(c) != "Mn")


def _palabra_desconocida(palabra: str, opciones=PALABRAS_CLAVE) -> str:
    """Mensaje para una palabra que no es del lenguaje, con una sugerencia."""
    normal = _sin_acentos(palabra)
    if normal in opciones:
        return (f"'{palabra}' se escribe '{normal}', en minúsculas y sin acento.")
    parecida = difflib.get_close_matches(normal, opciones, n=1, cutoff=0.6)
    if parecida:
        return f"no se reconoce '{palabra}'. ¿Quisiste decir '{parecida[0]}'?"
    return f"no se reconoce '{palabra}'."


def _describir(token: Token) -> str:
    """Cómo se le nombra un token al docente, sin palabras internas."""
    if token.tipo == TEXTO:
        return f'el texto "{token.valor}"'
    if token.tipo == FIN:
        return "el final de la línea"
    return f"'{token.valor}'"


def _es(token: Token, palabra: str) -> bool:
    return token.tipo == PALABRA and token.valor == palabra


class _Linea:
    """Recorre los tokens de una sola línea, de izquierda a derecha."""

    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0
        for t in tokens:
            if t.tipo == ERROR:
                # El error ya lo anotó el léxico; aquí solo se corta la línea.
                raise _ErrorDeLinea(t, "")

    def actual(self) -> Token:
        return self.tokens[self.pos]

    def avanzar(self) -> Token:
        token = self.tokens[self.pos]
        if token.tipo != FIN:
            self.pos += 1
        return token

    def esperar_texto(self, que_falta: str) -> Token:
        token = self.actual()
        if token.tipo != TEXTO:
            raise _ErrorDeLinea(
                token, f"falta {que_falta} entre comillas, se encontró {_describir(token)}."
            )
        return self.avanzar()

    def terminar(self) -> None:
        """Revisa que ya no quede nada en la línea."""
        token = self.actual()
        if token.tipo != FIN:
            raise _ErrorDeLinea(token, f"sobra {_describir(token)} en esta línea.")


def _agrupar_por_linea(tokens: list[Token]) -> list[list[Token]]:
    lineas, actual = [], []
    for t in tokens:
        actual.append(t)
        if t.tipo == FIN:
            lineas.append(actual)
            actual = []
    return lineas


def analizar(tokens: list[Token], archivo: str) -> tuple[Cuestionario | None, list[Error]]:
    """Arma el Cuestionario a partir de los tokens.

    Siempre devuelve un Cuestionario (aunque esté incompleto) para que el
    validador pueda revisar las preguntas que sí se leyeron bien. Solo
    devuelve None si el archivo no tiene nada.
    """
    return _Analizador(archivo).analizar(tokens)


class _Analizador:
    def __init__(self, archivo: str):
        self.archivo = archivo
        self.errores: list[Error] = []
        self.cuestionario = Cuestionario(titulo=None, archivo=archivo)
        self.general = Seccion("General", 0)
        self.seccion = self.general
        self.pregunta: Pregunta | None = None
        self.en_panico = False
        self.preguntas_escritas = 0

    def error(self, token: Token, mensaje: str, etapa: str = "sintactico") -> None:
        if mensaje:
            self.errores.append(Error(self.archivo, token.linea, token.columna, mensaje, etapa))

    # ------------------------------------------------------------------
    def analizar(self, tokens: list[Token]):
        lineas = _agrupar_por_linea(tokens)
        if not lineas:
            self.errores.append(Error(
                self.archivo, 1, 1,
                'el archivo está vacío o solo tiene comentarios, así que no tiene título. '
                'La primera línea debe ser cuestionario "Título".',
                "sintactico",
            ))
            return None, self.errores

        primera = lineas[0]
        if _es(primera[0], "cuestionario"):
            self._linea_segura(self._encabezado, primera)
            resto = lineas[1:]
        else:
            self.error(primera[0], 'el archivo tiene que empezar con cuestionario "Título".')
            resto = lineas

        for linea in resto:
            self._linea_segura(self._linea, linea)
        self._cerrar_pregunta()

        # La sección "General" solo se queda si tiene preguntas o si no hay otra.
        if self.general.preguntas or not self.cuestionario.secciones:
            self.cuestionario.secciones.insert(0, self.general)

        if self.preguntas_escritas == 0:
            self.errores.append(Error(
                self.archivo, self.cuestionario.linea, 1,
                "el cuestionario no tiene preguntas. Agrega al menos una con pregunta.",
                "semantico",
            ))
        return self.cuestionario, self.errores

    def _linea_segura(self, funcion, linea: list[Token]) -> None:
        """Analiza una línea; si tiene un error lo anota y entra en modo pánico."""
        try:
            funcion(linea)
        except _ErrorDeLinea as e:
            self.error(e.token, e.mensaje)
            # La pregunta que tenía el error ya no se valida, para no
            # mostrar errores que en realidad son consecuencia del primero.
            self.pregunta = None
            self.en_panico = True

    # ------------------------------------------------------------------
    def _encabezado(self, tokens: list[Token]) -> None:
        # encabezado = "cuestionario" , TEXTO , [ "aleatorio" ] , FIN ;
        linea = _Linea(tokens)
        linea.avanzar()
        titulo = linea.esperar_texto('el título del cuestionario')
        self.cuestionario.titulo = titulo.valor
        self.cuestionario.linea = titulo.linea
        self.cuestionario.columna = titulo.columna
        if _es(linea.actual(), "aleatorio"):
            linea.avanzar()
            self.cuestionario.aleatorio = True
        linea.terminar()

    def _linea(self, tokens: list[Token]) -> None:
        primero = tokens[0]

        if primero.tipo == PALABRA and primero.valor in _INICIOS:
            self.en_panico = False
            self._cerrar_pregunta()
            if primero.valor == "cuestionario":
                raise _ErrorDeLinea(
                    primero, "el archivo ya tiene título; cuestionario solo va en la primera línea."
                )
            if primero.valor == "seccion":
                self._seccion(tokens)
            else:
                self._encabezado_pregunta(tokens)
            return

        if self.en_panico:
            return  # se salta hasta la siguiente pregunta o sección

        if primero.tipo == ERROR:
            _Linea(tokens)  # lanza el error para cortar la pregunta actual

        if primero.tipo == PALABRA and primero.valor not in PALABRAS_CLAVE:
            raise _ErrorDeLinea(primero, _palabra_desconocida(primero.valor))

        if self.pregunta is None:
            raise _ErrorDeLinea(
                primero, "esta línea tiene que ir debajo de una pregunta."
            )
        self._detalle_pregunta(tokens)

    def _seccion(self, tokens: list[Token]) -> None:
        # seccion = "seccion" , TEXTO , FIN ;
        linea = _Linea(tokens)
        inicio = linea.avanzar()
        nombre = linea.esperar_texto("el nombre de la sección")
        linea.terminar()
        self.seccion = Seccion(nombre.valor, inicio.linea)
        self.cuestionario.secciones.append(self.seccion)

    def _encabezado_pregunta(self, tokens: list[Token]) -> None:
        # "pregunta" , ( "opcion" | "vf" | "abierta" ) , TEXTO , [ puntos ] , FIN
        self.preguntas_escritas += 1
        linea = _Linea(tokens)
        inicio = linea.avanzar()

        tipo = linea.actual()
        if tipo.tipo != PALABRA:
            raise _ErrorDeLinea(
                tipo, "falta el tipo de pregunta después de pregunta: opcion, vf o abierta."
            )
        if tipo.valor not in TIPOS:
            raise _ErrorDeLinea(
                tipo,
                _palabra_desconocida(tipo.valor, TIPOS) + " Los tipos son opcion, vf o abierta.",
            )
        linea.avanzar()

        enunciado = linea.esperar_texto("el enunciado de la pregunta")
        pregunta = Pregunta(tipo.valor, enunciado.valor, inicio.linea, inicio.columna)

        if _es(linea.actual(), "puntos"):
            # puntos = "puntos" , ENTERO ;
            linea.avanzar()
            numero = linea.actual()
            if numero.tipo == MARCA and numero.valor == "-":
                # El léxico separa "-2" en una marca y un número (HU-04 CA3).
                raise _ErrorDeLinea(
                    numero, "los puntos no pueden ser negativos. Escribe un número mayor a 0."
                )
            if numero.tipo != ENTERO:
                raise _ErrorDeLinea(
                    numero, f"después de puntos va un número entero, se encontró {_describir(numero)}."
                )
            linea.avanzar()
            pregunta.puntos = int(numero.valor)
        linea.terminar()
        self.pregunta = pregunta

    def _detalle_pregunta(self, tokens: list[Token]) -> None:
        """Las líneas que van debajo de una pregunta: opciones, respuesta, acepta y explicacion."""
        pregunta = self.pregunta
        linea = _Linea(tokens)
        primero = linea.actual()

        if primero.tipo == MARCA:
            # opcion = ( "*" | "-" ) , TEXTO , FIN ;
            if pregunta.tipo != "opcion":
                raise _ErrorDeLinea(
                    primero, "las opciones con * o - solo van en preguntas de tipo opcion."
                )
            linea.avanzar()
            texto = linea.esperar_texto("el texto de la opción")
            linea.terminar()
            pregunta.opciones.append(Opcion(texto.valor, primero.valor == "*", primero.linea))

        elif _es(primero, "respuesta"):
            # "respuesta" , ( "verdadero" | "falso" ) , FIN
            if pregunta.tipo != "vf":
                raise _ErrorDeLinea(
                    primero, "respuesta solo va en preguntas de tipo vf (verdadero o falso)."
                )
            if pregunta.respuesta_vf is not None:
                raise _ErrorDeLinea(primero, "esta pregunta ya tiene una respuesta.")
            linea.avanzar()
            valor = linea.actual()
            if not (_es(valor, "verdadero") or _es(valor, "falso")):
                raise _ErrorDeLinea(
                    valor,
                    f"la respuesta solo puede ser verdadero o falso, se encontró {_describir(valor)}.",
                )
            linea.avanzar()
            linea.terminar()
            pregunta.respuesta_vf = valor.valor == "verdadero"

        elif _es(primero, "acepta"):
            # "acepta" , TEXTO , { "," , TEXTO } , FIN
            if pregunta.tipo != "abierta":
                raise _ErrorDeLinea(primero, "acepta solo va en preguntas de tipo abierta.")
            linea.avanzar()
            pregunta.aceptadas.append(linea.esperar_texto("la respuesta aceptada").valor)
            while linea.actual().tipo == COMA:
                linea.avanzar()
                pregunta.aceptadas.append(
                    linea.esperar_texto("otra respuesta aceptada después de la coma").valor
                )
            linea.terminar()

        elif _es(primero, "explicacion"):
            # explicacion = "explicacion" , TEXTO , FIN ;
            if pregunta.explicacion is not None:
                raise _ErrorDeLinea(primero, "esta pregunta ya tiene una explicación.")
            linea.avanzar()
            pregunta.explicacion = linea.esperar_texto("la explicación").valor
            linea.terminar()

        else:
            raise _ErrorDeLinea(
                primero, f"no se esperaba {_describir(primero)} al inicio de la línea."
            )

    def _cerrar_pregunta(self) -> None:
        if self.pregunta is not None:
            self.seccion.preguntas.append(self.pregunta)
            self.pregunta = None
