"""Pruebas del analizador léxico (HU-01 CA4 y CA5, HU-05 CA1)."""

from cuestiona.lexico import ENTERO, ERROR, FIN, MARCA, PALABRA, TEXTO, COMA, tokenizar


def tipos(texto):
    tokens, _ = tokenizar(texto, "prueba.cst")
    return [t.tipo for t in tokens]


def test_reconoce_cada_tipo_de_token():
    tokens, errores = tokenizar('pregunta opcion "Hola" puntos 2\n  * "A", "B"', "p.cst")
    assert errores == []
    assert [t.tipo for t in tokens] == [
        PALABRA, PALABRA, TEXTO, PALABRA, ENTERO, FIN,
        MARCA, TEXTO, COMA, TEXTO, FIN,
    ]


def test_el_texto_se_guarda_sin_comillas():
    tokens, _ = tokenizar('cuestionario "Examen 1"', "p.cst")
    assert tokens[1].valor == "Examen 1"


def test_guarda_linea_y_columna():
    tokens, _ = tokenizar('\n  pregunta vf "X"', "p.cst")
    assert (tokens[0].linea, tokens[0].columna) == (2, 3)
    assert (tokens[2].linea, tokens[2].columna) == (2, 15)


def test_comentario_se_ignora():
    # HU-01 CA4: todo lo que va después del # se ignora
    assert tipos('cuestionario "A"   # nota para mí') == [PALABRA, TEXTO, FIN]


def test_linea_que_solo_es_comentario_no_genera_tokens():
    assert tipos("# solo un comentario\n\n   \n") == []


def test_gato_dentro_de_comillas_no_es_comentario():
    # HU-01 CA5
    tokens, _ = tokenizar('cuestionario "Tema #3" # este sí', "p.cst")
    assert [t.tipo for t in tokens] == [PALABRA, TEXTO, FIN]
    assert tokens[1].valor == "Tema #3"


def test_acepta_acentos_en_palabras_y_textos():
    tokens, errores = tokenizar('sección "Análisis léxico"', "p.cst")
    assert errores == []
    assert tokens[0].valor == "sección"
    assert tokens[1].valor == "Análisis léxico"


def test_comillas_sin_cerrar():
    tokens, errores = tokenizar('pregunta vf "Sin cerrar', "p.cst")
    assert len(errores) == 1
    assert (errores[0].linea, errores[0].columna) == (1, 13)
    assert "comillas" in errores[0].mensaje
    assert tokens[-2].tipo == ERROR


def test_caracter_desconocido():
    _, errores = tokenizar('pregunta vf ¿Hola?', "p.cst")
    assert len(errores) == 1
    assert errores[0].columna == 13
    assert "'¿'" in errores[0].mensaje
    assert errores[0].etapa == "lexico"


def test_sigue_revisando_las_demas_lineas_despues_de_un_error():
    _, errores = tokenizar('pregunta vf "a\nrespuesta @\ncuestionario "ok"', "p.cst")
    assert [e.linea for e in errores] == [1, 2]


def test_fin_de_linea_apunta_despues_del_ultimo_token():
    tokens, _ = tokenizar('seccion "A"   # comentario', "p.cst")
    assert tokens[-1].tipo == FIN
    assert tokens[-1].columna == 12
