"""Pruebas de integración: el comando "cuestiona revisar" con los archivos de ejemplos/."""

import io
import json
import shutil
from pathlib import Path

import pytest

from cuestiona.cli import main

EJEMPLOS = Path(__file__).resolve().parent.parent / "ejemplos"
VALIDOS = sorted((EJEMPLOS / "validos").glob("*.cst"))
INVALIDOS = sorted((EJEMPLOS / "invalidos").glob("*.cst"))


def correr(*argumentos):
    salida = io.StringIO()
    codigo = main(list(argumentos), salida)
    return codigo, salida.getvalue()


@pytest.mark.parametrize("archivo", VALIDOS, ids=lambda p: p.name)
def test_ejemplos_validos(archivo):
    codigo, salida = correr("revisar", str(archivo))
    assert codigo == 0, salida
    assert "no tiene errores" in salida


@pytest.mark.parametrize("archivo", INVALIDOS, ids=lambda p: p.name)
def test_ejemplos_invalidos_dan_los_errores_esperados(archivo, monkeypatch):
    # Se corre desde la carpeta del ejemplo para que el nombre del archivo
    # en los mensajes sea igual al del archivo .esperado.
    monkeypatch.chdir(archivo.parent)
    codigo, salida = correr("revisar", archivo.name)
    esperado = archivo.with_suffix(".esperado").read_text(encoding="utf-8")
    assert codigo == 1
    assert salida.splitlines() == esperado.splitlines()


def test_cuenta_las_preguntas():
    # HU-01 CA3
    codigo, salida = correr("revisar", str(EJEMPLOS / "validos" / "03-repaso-completo.cst"))
    assert codigo == 0
    assert "Se encontraron 4 preguntas en 3 secciones." in salida


def test_conteo_final_de_errores():
    # HU-05 CA4
    _, salida = correr("revisar", str(EJEMPLOS / "invalidos" / "05-opciones-incorrectas.cst"))
    assert salida.splitlines()[-1] == "Se encontraron 4 errores."


def test_archivo_que_no_existe():
    codigo, salida = correr("revisar", "no-existe.cst")
    assert codigo == 1
    assert "No se encontró el archivo no-existe.cst." in salida


def test_archivo_con_bom(tmp_path):
    archivo = tmp_path / "bom.cst"
    archivo.write_text('cuestionario "Con BOM"\npregunta vf "x"\n respuesta falso', encoding="utf-8-sig")
    codigo, _ = correr("revisar", str(archivo))
    assert codigo == 0


def test_sin_argumentos_muestra_la_ayuda():
    codigo, salida = correr()
    assert codigo == 1
    assert "cuestiona revisar" in salida


def test_comando_desconocido():
    codigo, salida = correr("borrar", "a.cst")
    assert codigo == 1
    assert "No existe el comando 'borrar'" in salida


def test_opcion_que_no_existe():
    codigo, salida = correr("revisar", "a.cst", "--json")
    assert codigo == 1
    assert "La opción --json no existe para revisar." in salida


# ---------------------------------------------------------------- Sprint 3

APLICAR = EJEMPLOS / "aplicar"


def test_revisar_muestra_el_total_de_puntos():
    # HU-04 CA4
    _, salida = correr("revisar", str(EJEMPLOS / "validos" / "03-repaso-completo.cst"))
    assert "En total vale 5 puntos." in salida


def test_aplicar_con_respuestas_grabadas():
    # HU-06 y HU-07: la sesión de ejemplos/aplicar/ tiene que salir igual.
    # El repaso dice "aleatorio", por eso se usa siempre la semilla 7.
    entrada = io.StringIO((APLICAR / "03-repaso.respuestas").read_text(encoding="utf-8"))
    salida = io.StringIO()
    codigo = main(
        ["aplicar", str(EJEMPLOS / "validos" / "03-repaso-completo.cst"), "--semilla", "7"],
        salida, entrada,
    )
    esperado = (APLICAR / "03-repaso.esperado").read_text(encoding="utf-8")
    assert codigo == 0
    assert salida.getvalue().splitlines() == esperado.splitlines()


def test_aplicar_archivo_con_errores_no_se_aplica():
    # HU-06 CA5
    salida = io.StringIO()
    codigo = main(
        ["aplicar", str(EJEMPLOS / "invalidos" / "10-puntos-invalidos.cst")],
        salida, io.StringIO("v\n"),
    )
    texto = salida.getvalue()
    assert codigo == 1
    assert "Se encontraron 3 errores." in texto
    assert "no se puede aplicar hasta que se corrijan los errores" in texto
    assert "Pregunta 1" not in texto


def test_aplicar_archivo_que_no_existe():
    codigo, salida = correr("aplicar", "no-existe.cst")
    assert codigo == 1
    assert salida.strip() == "No se encontró el archivo no-existe.cst."


def test_aplicar_con_entrada_incompleta():
    salida = io.StringIO()
    codigo = main(
        ["aplicar", str(EJEMPLOS / "validos" / "03-repaso-completo.cst")],
        salida, io.StringIO("v\n"),
    )
    assert codigo == 1
    assert "Se terminó la entrada antes de contestar todas las preguntas." in salida.getvalue()


def test_ayuda_incluye_aplicar():
    _, salida = correr("ayuda")
    assert "cuestiona aplicar" in salida


# ---------------------------------------------------------------- Sprint 4

def _copiar(tmp_path, carpeta, nombre):
    destino = tmp_path / nombre
    shutil.copy(EJEMPLOS / carpeta / nombre, destino)
    return destino


def test_exportar_crea_json_y_html(tmp_path):
    archivo = _copiar(tmp_path, "validos", "03-repaso-completo.cst")
    codigo, salida = correr("exportar", str(archivo))
    assert codigo == 0
    assert json.loads(archivo.with_suffix(".json").read_text(encoding="utf-8"))["total_puntos"] == 5
    assert archivo.with_suffix(".html").read_text(encoding="utf-8").startswith("<!DOCTYPE html>")
    assert f"Se creó {archivo.with_suffix('.json')}." in salida


def test_exportar_solo_json(tmp_path):
    archivo = _copiar(tmp_path, "validos", "01-minimo.cst")
    codigo, _ = correr("exportar", str(archivo), "--json")
    assert codigo == 0
    assert archivo.with_suffix(".json").exists()
    assert not archivo.with_suffix(".html").exists()


def test_exportar_con_errores_no_crea_nada(tmp_path):
    # HU-08 CA6
    archivo = _copiar(tmp_path, "invalidos", "05-opciones-incorrectas.cst")
    codigo, salida = correr("exportar", str(archivo))
    assert codigo == 1
    assert "No se creó ningún archivo porque el cuestionario tiene errores." in salida
    assert not archivo.with_suffix(".json").exists()
    assert not archivo.with_suffix(".html").exists()


def test_aplicar_semilla_sin_numero():
    codigo, salida = correr("aplicar", "a.cst", "--semilla")
    assert codigo == 1
    assert "Después de --semilla va un número" in salida
