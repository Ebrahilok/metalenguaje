"""Pruebas del intérprete: aplicar el cuestionario en la consola (HU-06),
la comparación flexible de respuestas abiertas (HU-03) y la calificación
por sección (HU-04)."""

import io

import pytest

from cuestiona import procesar
from cuestiona.interprete import EntradaTerminada, aplicar, es_aceptada, normalizar

REPASO = '''cuestionario "Repaso"

pregunta vf "Un token es la pieza más pequeña con significado."
  respuesta verdadero

seccion "Léxico"

pregunta opcion "¿Qué hace el léxico?" puntos 2
  * "Separa en tokens"
  - "Ejecuta el programa"
  - "Dibuja la interfaz"

pregunta abierta "¿Con qué se reconocen los tokens?" puntos 3
  acepta "expresiones regulares", "regex"
'''


def contestar(texto, *respuestas):
    cuestionario, errores = procesar(texto, "p.cst")
    assert errores == []
    entrada = io.StringIO("".join(r + "\n" for r in respuestas))
    salida = io.StringIO()
    resultado = aplicar(cuestionario, entrada, salida)
    return resultado, salida.getvalue()


# ---------------------------------------------------------------- HU-03 CA3

@pytest.mark.parametrize("respuesta", [
    "expresiones regulares",
    "Expresiones Regulares",
    "EXPRESIONES REGULARES",
    "  expresiones    regulares  ",
    "expresiónes regulares",
])
def test_comparacion_flexible(respuesta):
    assert es_aceptada(respuesta, ["expresiones regulares", "regex"])


def test_comparacion_acepta_cualquiera_de_la_lista():
    # HU-03 CA1
    assert es_aceptada("REGEX", ["expresiones regulares", "regex"])


def test_respuesta_distinta_no_se_acepta():
    assert not es_aceptada("autómatas", ["expresiones regulares", "regex"])


def test_normalizar_respeta_la_enie():
    assert normalizar("  Año ") == "año"
    assert normalizar("año") != normalizar("ano")


def test_la_respuesta_aceptada_tambien_se_normaliza():
    assert es_aceptada("lenguaje de dominio especifico", ["Lenguaje de Dominio Específico"])


# ---------------------------------------------------------------- HU-06

def test_todas_bien():
    resultado, salida = contestar(REPASO, "v", "a", "regex")
    assert (resultado.obtenido, resultado.total) == (6, 6)
    assert resultado.falladas == []
    assert "Calificación: 6 de 6 puntos (100%)." in salida
    assert "Contestaste todas bien." in salida


def test_muestra_las_preguntas_una_por_una_con_seccion_y_puntos():
    # HU-06 CA1
    _, salida = contestar(REPASO, "v", "a", "regex")
    assert "Pregunta 1 de 3 (sección General, 1 punto)" in salida
    assert "Pregunta 2 de 3 (sección Léxico, 2 puntos)" in salida
    assert "Pregunta 3 de 3 (sección Léxico, 3 puntos)" in salida
    assert salida.index("Pregunta 1 de 3") < salida.index("Pregunta 2 de 3") < salida.index("Pregunta 3 de 3")
    assert "  a) Separa en tokens" in salida


def test_respuesta_invalida_en_opcion_se_vuelve_a_preguntar():
    # HU-06 CA2
    resultado, salida = contestar(REPASO, "v", "z", "4", "", "b", "regex")
    assert salida.count("Escribe solo la letra de una opción, de la a a la c.") == 3
    assert resultado.obtenido == 4  # la b estaba mal


def test_respuesta_invalida_en_vf_se_vuelve_a_preguntar():
    # HU-06 CA2
    resultado, salida = contestar(REPASO, "si", "x", "Verdadero", "a", "regex")
    assert salida.count("Escribe v si es verdadero o f si es falso.") == 2
    assert resultado.obtenido == 6


def test_respuesta_abierta_vacia_se_vuelve_a_preguntar():
    _, salida = contestar(REPASO, "v", "a", "   ", "regex")
    assert "La respuesta no puede ir vacía, escribe algo." in salida


def test_letra_con_parentesis_y_mayuscula():
    resultado, _ = contestar(REPASO, "V", "A)", "regex")
    assert resultado.obtenido == 6


def test_calificacion_total_y_por_seccion():
    # HU-06 CA3 y HU-04 CA7
    resultado, salida = contestar(REPASO, "f", "a", "automatas")
    assert (resultado.obtenido, resultado.total) == (2, 6)
    assert [(s.nombre, s.obtenido, s.total) for s in resultado.por_seccion] == [
        ("General", 0, 1),
        ("Léxico", 2, 5),
    ]
    assert "  General: 0 de 1 punto" in salida
    assert "  Léxico: 2 de 5 puntos" in salida
    assert "Calificación: 2 de 6 puntos (33%)." in salida


def test_muestra_las_falladas_con_la_respuesta_correcta():
    # HU-06 CA4
    resultado, salida = contestar(REPASO, "f", "c", "automatas")
    assert [f.numero for f in resultado.falladas] == [1, 2, 3]
    assert "Contestaste: falso" in salida
    assert "Respuesta correcta: verdadero" in salida
    assert "Contestaste: c) Dibuja la interfaz" in salida
    assert "Respuesta correcta: a) Separa en tokens" in salida
    assert "Respuesta correcta: expresiones regulares (también se acepta: regex)" in salida


def test_pregunta_sin_puntos_vale_uno():
    # HU-04 CA2
    resultado, _ = contestar('cuestionario "A"\npregunta vf "x"\n respuesta falso', "f")
    assert (resultado.obtenido, resultado.total) == (1, 1)


def test_entrada_que_se_acaba():
    cuestionario, _ = procesar(REPASO, "p.cst")
    with pytest.raises(EntradaTerminada):
        aplicar(cuestionario, io.StringIO("v\n"), io.StringIO())


# ---------------------------------------------------------------- HU-07 (Sprint 4)

import random

from cuestiona.interprete import LETRAS

CON_EXPLICACION = '''cuestionario "Explicaciones"

pregunta vf "El léxico arma el árbol."
  respuesta falso
  explicacion "El árbol lo arma el sintáctico."

pregunta vf "Un comentario se ignora."
  respuesta verdadero
'''


def test_explicacion_cuando_contesta_mal():
    # HU-07 CA1
    _, salida = contestar(CON_EXPLICACION, "v", "v")
    assert "Explicación: El árbol lo arma el sintáctico." in salida.split("Resultado")[0]


def test_sin_explicacion_cuando_contesta_bien():
    # HU-07 CA2
    _, salida = contestar(CON_EXPLICACION, "f", "v")
    assert "Explicación" not in salida


def test_pregunta_sin_explicacion_funciona_igual():
    # HU-07 CA3: la segunda pregunta no tiene explicación.
    resultado, salida = contestar(CON_EXPLICACION, "f", "f")
    assert resultado.obtenido == 1
    assert "Explicación" not in salida


ALEATORIO = 'cuestionario "Revuelto" aleatorio\n' + "".join(
    f'pregunta opcion "Pregunta {n}"\n  * "Correcta {n}"\n  - "Mal A{n}"\n  - "Mal B{n}"\n  - "Mal C{n}"\n'
    for n in range(1, 7)
)


def _aplicar_viendo(texto, azar, elegir):
    """Aplica el cuestionario contestando con elegir(lineas_de_opciones) en cada pregunta."""
    cuestionario, errores = procesar(texto, "p.cst")
    assert errores == []

    class Entrada:
        """Contesta mirando lo que ya se escribió en la salida."""

        def readline(self):
            bloque = salida.getvalue().split("Pregunta ")[-1]
            opciones = [l.strip() for l in bloque.splitlines() if l.startswith("  ") and ") " in l]
            return elegir(opciones) + "\n"

    salida = io.StringIO()
    resultado = aplicar(cuestionario, Entrada(), salida, azar)
    return cuestionario, resultado, salida.getvalue()


def _letra_correcta(opciones):
    return next(o[0] for o in opciones if "Correcta" in o)


def test_aleatorio_revuelve_preguntas_y_opciones():
    # HU-07 CA4
    _, _, salida = _aplicar_viendo(ALEATORIO, random.Random(1), _letra_correcta)
    enunciados = [l for l in salida.splitlines() if l.startswith("Pregunta ") and " de " not in l]
    assert sorted(enunciados) == [f"Pregunta {n}" for n in range(1, 7)]
    assert enunciados != [f"Pregunta {n}" for n in range(1, 7)]
    primeras = [l for l in salida.splitlines() if l.startswith("  a) ")]
    assert any("Correcta" not in l for l in primeras)


def test_aleatorio_califica_bien_aunque_cambie_de_lugar():
    # HU-07 CA5
    cuestionario, resultado, _ = _aplicar_viendo(ALEATORIO, random.Random(5), _letra_correcta)
    assert resultado.obtenido == resultado.total == 6
    # El cuestionario original no se modificó.
    assert [p.enunciado for p in cuestionario.preguntas()] == [f"Pregunta {n}" for n in range(1, 7)]
    assert all(p.opciones[0].correcta for p in cuestionario.preguntas())


def test_aleatorio_respuesta_correcta_con_la_letra_que_se_vio():
    _, resultado, _ = _aplicar_viendo(ALEATORIO, random.Random(5), lambda ops: "a" if "Correcta" not in ops[0] else "b")
    for fallada in resultado.falladas:
        assert "Correcta" in fallada.respuesta_correcta
        assert fallada.respuesta_correcta[0] in LETRAS


def test_sin_aleatorio_el_orden_es_el_del_archivo():
    # HU-07 CA6: aunque se le pase un azar, sin "aleatorio" no se revuelve.
    texto = ALEATORIO.replace(" aleatorio", "")
    _, _, salida = _aplicar_viendo(texto, random.Random(1), lambda ops: "a")
    enunciados = [l for l in salida.splitlines() if l.startswith("Pregunta ") and " de " not in l]
    assert enunciados == [f"Pregunta {n}" for n in range(1, 7)]
    assert all("Correcta" in l for l in salida.splitlines() if l.startswith("  a) "))
