"""Pruebas del analizador sintáctico: arma el Cuestionario y encuentra errores de escritura."""

from cuestiona.lexico import tokenizar
from cuestiona.sintactico import analizar


def leer(texto):
    tokens, errores_lexicos = tokenizar(texto, "p.cst")
    cuestionario, errores = analizar(tokens, "p.cst")
    return cuestionario, errores_lexicos + errores


def mensajes(texto):
    return [(e.linea, e.columna, e.mensaje) for e in leer(texto)[1]]


# --- HU-01: título y estructura general ---------------------------------

def test_cuestionario_minimo():
    c, errores = leer('cuestionario "Prueba"\npregunta vf "¿Sí?"\n respuesta verdadero')
    assert errores == []
    assert c.titulo == "Prueba"
    assert c.aleatorio is False
    assert len(c.preguntas()) == 1


def test_aleatorio_en_el_encabezado():
    c, _ = leer('cuestionario "Prueba" aleatorio\npregunta vf "x"\n respuesta falso')
    assert c.aleatorio is True


def test_archivo_vacio_es_error():
    # HU-01 CA6
    c, errores = leer("")
    assert c is None
    assert len(errores) == 1
    assert "no tiene título" in errores[0].mensaje


def test_archivo_solo_con_comentarios_es_error():
    # HU-01 CA6
    c, errores = leer("# nada\n# todavía nada\n")
    assert c is None
    assert "no tiene título" in errores[0].mensaje


def test_falta_la_linea_cuestionario():
    # HU-01 CA2
    errores = mensajes('pregunta vf "x"\n respuesta verdadero')
    assert errores == [(1, 1, 'el archivo tiene que empezar con cuestionario "Título".')]


def test_cuestionario_sin_comillas():
    errores = mensajes('cuestionario Examen\npregunta vf "x"\n respuesta verdadero')
    assert errores[0][:2] == (1, 14)
    assert "falta el título del cuestionario" in errores[0][2]


def test_cuestionario_sin_preguntas():
    errores = mensajes('cuestionario "Vacío"\nseccion "Tema 1"')
    assert errores == [(1, 1, "el cuestionario no tiene preguntas. Agrega al menos una con pregunta.")]


def test_cuestionario_repetido():
    errores = mensajes('cuestionario "A"\npregunta vf "x"\n respuesta verdadero\ncuestionario "B"')
    assert errores[0][:2] == (4, 1)


# --- Secciones ----------------------------------------------------------

def test_preguntas_antes_de_una_seccion_quedan_en_general():
    c, _ = leer(
        'cuestionario "A"\npregunta vf "1"\n respuesta verdadero\n'
        'seccion "Tema"\npregunta vf "2"\n respuesta falso'
    )
    assert [s.nombre for s in c.secciones] == ["General", "Tema"]
    assert [len(s.preguntas) for s in c.secciones] == [1, 1]


def test_sin_preguntas_sueltas_no_se_crea_general():
    c, _ = leer('cuestionario "A"\nseccion "Tema"\npregunta vf "2"\n respuesta falso')
    assert [s.nombre for s in c.secciones] == ["Tema"]


# --- HU-02: opción múltiple y verdadero/falso ---------------------------

def test_opciones_correcta_e_incorrectas():
    # HU-02 CA1
    c, errores = leer(
        'cuestionario "A"\npregunta opcion "¿Cuál?" puntos 3\n'
        '  - "No"\n  * "Sí"\n  - "Tampoco"'
    )
    assert errores == []
    p = c.preguntas()[0]
    assert p.tipo == "opcion"
    assert p.puntos == 3
    assert [(o.texto, o.correcta) for o in p.opciones] == [("No", False), ("Sí", True), ("Tampoco", False)]


def test_puntos_por_defecto_es_uno():
    c, _ = leer('cuestionario "A"\npregunta vf "x"\n respuesta verdadero')
    assert c.preguntas()[0].puntos == 1


def test_respuesta_verdadero_y_falso():
    # HU-02 CA5
    c, errores = leer(
        'cuestionario "A"\npregunta vf "1"\n respuesta verdadero\npregunta vf "2"\n respuesta falso'
    )
    assert errores == []
    assert [p.respuesta_vf for p in c.preguntas()] == [True, False]


def test_respuesta_con_otro_valor():
    # HU-02 CA6
    errores = mensajes('cuestionario "A"\npregunta vf "x"\n  respuesta si')
    assert errores == [(3, 13, "la respuesta solo puede ser verdadero o falso, se encontró 'si'.")]


def test_respuesta_en_pregunta_de_opcion():
    errores = mensajes('cuestionario "A"\npregunta opcion "x"\n  respuesta verdadero')
    assert "solo va en preguntas de tipo vf" in errores[0][2]


def test_opcion_en_pregunta_vf():
    errores = mensajes('cuestionario "A"\npregunta vf "x"\n  * "Sí"')
    assert "solo van en preguntas de tipo opcion" in errores[0][2]


def test_abierta_y_explicacion_se_leen():
    c, errores = leer(
        'cuestionario "A"\npregunta abierta "¿DSL?"\n'
        '  acepta "lenguaje de dominio especifico", "dsl"\n  explicacion "Siglas en inglés."'
    )
    assert errores == []
    p = c.preguntas()[0]
    assert p.aceptadas == ["lenguaje de dominio especifico", "dsl"]
    assert p.explicacion == "Siglas en inglés."


# --- HU-05: mensajes claros y todos los errores ---------------------------

def test_palabra_clave_con_acento():
    errores = mensajes('cuestionario "A"\nsección "Tema"\npregunta vf "x"\n respuesta falso')
    assert errores == [(2, 1, "'sección' se escribe 'seccion', en minúsculas y sin acento.")]


def test_palabra_mal_escrita_sugiere_la_correcta():
    errores = mensajes('cuestionario "A"\npregunta vf "x"\n respuesta falso\n explicasion "y"')
    assert errores == [(4, 2, "no se reconoce 'explicasion'. ¿Quisiste decir 'explicacion'?")]


def test_tipo_de_pregunta_desconocido():
    errores = mensajes('cuestionario "A"\npregunta multiple "x"\n * "a"\n - "b"')
    assert len(errores) == 1  # las opciones de abajo no generan más errores
    assert errores[0][:2] == (2, 10)
    assert "opcion, vf o abierta" in errores[0][2]


def test_puntos_sin_numero():
    errores = mensajes('cuestionario "A"\npregunta vf "x" puntos dos\n respuesta falso')
    assert errores[0][:2] == (2, 24)
    assert "número entero" in errores[0][2]


def test_texto_de_mas_en_la_linea():
    errores = mensajes('cuestionario "A" "B"\npregunta vf "x"\n respuesta falso')
    assert errores == [(1, 18, 'sobra el texto "B" en esta línea.')]


def test_linea_suelta_fuera_de_una_pregunta():
    errores = mensajes('cuestionario "A"\n  * "Sin pregunta"\npregunta vf "x"\n respuesta falso')
    assert errores == [(2, 3, "esta línea tiene que ir debajo de una pregunta.")]


def test_no_se_detiene_en_el_primer_error():
    # HU-05 CA3: un error en cada pregunta, se reportan todos
    errores = mensajes(
        'cuestionario "A"\n'
        'pregunta vf "1"\n respuesta talvez\n'
        'pregunta opcion "2"\n * "a"\n respuesta falso\n'
        'pregunta vf "3" puntos x\n respuesta verdadero\n'
    )
    assert [e[0] for e in errores] == [3, 6, 7]


def test_los_mensajes_no_usan_palabras_internas():
    # HU-05 CA2
    errores = mensajes('cuestionario\npregunta vf "x" puntos\n respuesta')
    for _, _, mensaje in errores:
        for interna in ("token", "EOF", "FIN", "TEXTO", "ENTERO", "PALABRA"):
            assert interna not in mensaje
