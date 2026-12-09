"""Pruebas de los exportadores a JSON y HTML (HU-08)."""

import json
import shutil
import subprocess

import pytest

from cuestiona import procesar
from cuestiona.exportadores import SCRIPT, a_html, a_json, huella
from cuestiona.interprete import normalizar

TEXTO = '''cuestionario "Repaso <final>" aleatorio

pregunta vf "EBNF sirve para escribir reglas."
  respuesta verdadero

seccion "Léxico"

pregunta opcion "¿Qué hace el léxico?" puntos 2
  - "Ejecuta el programa"
  * "Separa en tokens"
  explicacion "El léxico corta el texto en piezas."

pregunta abierta "¿Con qué se reconocen los tokens?" puntos 3
  acepta "Expresiones regulares", "regex"
'''


@pytest.fixture
def cuestionario():
    c, errores = procesar(TEXTO, "p.cst")
    assert errores == []
    return c


def test_json_valido(cuestionario):
    # HU-08 CA1
    datos = json.loads(a_json(cuestionario))
    assert datos["titulo"] == "Repaso <final>"


def test_json_conserva_todo(cuestionario):
    # HU-08 CA2
    datos = json.loads(a_json(cuestionario))
    assert datos["aleatorio"] is True
    assert datos["total_puntos"] == 6
    general, lexico = datos["secciones"]
    assert (general["nombre"], general["total_puntos"]) == ("General", 1)
    assert general["preguntas"][0] == {
        "tipo": "vf", "enunciado": "EBNF sirve para escribir reglas.", "puntos": 1,
        "respuesta": True, "explicacion": None, "linea": 3,
    }
    opcion, abierta = lexico["preguntas"]
    assert opcion["opciones"] == [
        {"texto": "Ejecuta el programa", "correcta": False},
        {"texto": "Separa en tokens", "correcta": True},
    ]
    assert opcion["puntos"] == 2
    assert opcion["explicacion"] == "El léxico corta el texto en piezas."
    assert abierta["aceptadas"] == ["Expresiones regulares", "regex"]


def test_html_tiene_las_preguntas(cuestionario):
    # HU-08 CA3
    pagina = a_html(cuestionario, sal="fija")
    assert pagina.startswith("<!DOCTYPE html>")
    assert "<title>Repaso &lt;final&gt;</title>" in pagina
    for texto in ("EBNF sirve para escribir reglas.", "¿Qué hace el léxico?",
                  "Ejecuta el programa", "Separa en tokens", "¿Con qué se reconocen los tokens?"):
        assert texto in pagina


def test_html_no_necesita_nada_externo(cuestionario):
    # HU-08 CA4: todo va dentro del archivo.
    pagina = a_html(cuestionario, sal="fija")
    assert "<script src" not in pagina
    assert "<link" not in pagina
    assert "@import" not in pagina


def test_html_no_muestra_las_respuestas(cuestionario):
    # HU-08 CA5
    pagina = a_html(cuestionario, sal="fija").lower()
    assert "expresiones regulares" not in pagina
    assert "regex" not in pagina
    assert '"correcta":' not in pagina  # la marca de opción correcta del JSON no va en la página
    assert '"aceptadas"' not in pagina and '"respuesta"' not in pagina
    assert "el léxico corta el texto en piezas" not in pagina  # la explicación tampoco


def test_html_guarda_la_huella_de_la_correcta(cuestionario):
    pagina = a_html(cuestionario, sal="fija")
    assert huella("fijap1", "v") in pagina
    assert huella("fijap1", "f") not in pagina
    assert huella("fijap2", "1") in pagina
    assert huella("fijap2", "0") not in pagina
    assert huella("fijap3", normalizar("Expresiones regulares")) in pagina


def test_html_sal_distinta_en_cada_exportacion(cuestionario):
    assert a_html(cuestionario) != a_html(cuestionario)


def test_html_texto_que_parece_script():
    c, _ = procesar('cuestionario "</script><b>x"\npregunta vf "a"\n respuesta falso', "p.cst")
    pagina = a_html(c, sal="fija")
    assert pagina.count("</script>") == 1


@pytest.mark.skipif(shutil.which("node") is None, reason="se necesita Node.js")
def test_js_igual_que_python(tmp_path):
    # La página califica con sha256() y normalizar() de JavaScript; tienen
    # que dar exactamente lo mismo que las de Python.
    casos = ["", "regex", "  Expresiones   Regulares ", "Año ÑANDÚ", "árbol", "x" * 150, "¿Qué?"]
    prueba = tmp_path / "prueba.js"
    prueba.write_text(
        SCRIPT + "\nconst casos = " + json.dumps(casos, ensure_ascii=False) + ";\n"
        "console.log(JSON.stringify(casos.map(c => [normalizar(c), sha256('s|' + c)])));\n",
        encoding="utf-8",
    )
    salida = subprocess.run(["node", str(prueba)], capture_output=True, text=True, encoding="utf-8", check=True)
    assert json.loads(salida.stdout) == [[normalizar(c), huella("s", c)] for c in casos]
