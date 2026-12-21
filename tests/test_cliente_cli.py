import sys

import pytest

from agente_mcp import cliente

_conectar_real = cliente.conectar


@pytest.fixture
def cli(servidor, monkeypatch, capsys):
    """Ejecuta `main()` del cliente contra el servidor en memoria y devuelve (código, stdout)."""
    monkeypatch.setattr(cliente, "conectar", lambda: _conectar_real(servidor))

    def ejecutar(*argumentos):
        monkeypatch.setattr(sys, "argv", ["cliente", *argumentos])
        codigo = cliente.main()
        return codigo, capsys.readouterr().out

    return ejecutar


def test_recursos_lista_recursos_plantillas_y_prompts(cli):
    codigo, salida = cli("--recursos")
    assert codigo == 0
    for esperado in ("notas://indice", "notas://nota/{titulo}", "resumir_nota", "buscar_y_resumir"):
        assert esperado in salida


def test_recurso_muestra_su_contenido(cli):
    assert cli("--recurso", "notas://indice") == (0, "No hay notas guardadas.\n")


def test_prompt_muestra_el_texto_con_sus_argumentos(cli):
    codigo, salida = cli("--prompt", "resumir_nota", "--argumentos", '{"titulo": "compra"}')
    assert codigo == 0
    assert "compra" in salida


def test_un_recurso_inexistente_da_error_y_codigo_1(cli):
    codigo, salida = cli("--recurso", "notas://nota/fantasma")
    assert codigo == 1
    assert salida == ""
