"""Pruebas de integración: el comando "cuestiona revisar" con los archivos de ejemplos/."""

import io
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


def test_comandos_de_sprints_siguientes():
    codigo, salida = correr("aplicar", "a.cst")
    assert codigo == 1
    assert "todavía no está disponible" in salida
