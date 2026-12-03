"""Pruebas del validador: las reglas que la gramática no puede revisar sola."""

from cuestiona import procesar
from cuestiona.validador import validar


def errores_de(texto):
    _, errores = procesar(texto, "p.cst")
    return [(e.linea, e.columna, e.mensaje) for e in errores]


def test_cuestionario_valido_no_tiene_errores():
    # HU-01 CA1
    assert errores_de('cuestionario "Título"\npregunta vf "x"\n respuesta verdadero') == []


def test_titulo_vacio():
    # HU-01 CA2
    assert errores_de('cuestionario ""\npregunta vf "x"\n respuesta verdadero') == [
        (1, 14, "el cuestionario no tiene título. Escribe el nombre entre las comillas.")
    ]


def test_titulo_con_solo_espacios():
    assert len(errores_de('cuestionario "   "\npregunta vf "x"\n respuesta verdadero')) == 1


def test_opcion_con_menos_de_dos_opciones():
    # HU-02 CA2
    assert errores_de('cuestionario "A"\npregunta opcion "x"\n * "única"') == [
        (2, 1, "la pregunta solo tiene 1 opción y necesita al menos 2.")
    ]


def test_opcion_sin_opciones():
    errores = errores_de('cuestionario "A"\npregunta opcion "x"')
    assert len(errores) == 1
    assert "no tiene opciones" in errores[0][2]


def test_opcion_sin_correcta():
    # HU-02 CA3
    assert errores_de('cuestionario "A"\npregunta opcion "x"\n - "a"\n - "b"') == [
        (2, 1, "la pregunta no tiene ninguna opción correcta. Marca la correcta con * en vez de -.")
    ]


def test_opcion_con_varias_correctas():
    # HU-02 CA4
    errores = errores_de('cuestionario "A"\npregunta opcion "x"\n * "a"\n * "b"\n - "c"')
    assert len(errores) == 1
    assert "2 opciones marcadas con *" in errores[0][2]


def test_vf_sin_respuesta():
    # HU-02 CA7
    errores = errores_de('cuestionario "A"\n  pregunta vf "x"')
    assert errores == [(
        2, 3,
        "la pregunta de verdadero o falso no tiene respuesta. "
        "Agrega una línea respuesta verdadero o respuesta falso.",
    )]


def test_errores_ordenados_por_linea():
    # HU-05 CA1 y CA3: errores del léxico, sintáctico y validador juntos y en orden
    errores = errores_de(
        'cuestionario ""\n'
        'pregunta vf "sin respuesta"\n'
        'pregunta vf "x" @\n'
        'pregunta opcion "y"\n - "a"\n - "b"\n'
    )
    assert [e[0] for e in errores] == [1, 2, 3, 4]


def test_validar_no_cambia_el_cuestionario():
    cuestionario, _ = procesar('cuestionario "A"\npregunta opcion "x"\n * "a"\n - "b"', "p.cst")
    antes = repr(cuestionario)
    assert validar(cuestionario) == []
    assert repr(cuestionario) == antes
