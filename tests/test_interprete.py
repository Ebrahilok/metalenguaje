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
