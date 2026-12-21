import importlib
import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"


def _proyecto():
    return tomllib.loads(PYPROJECT.read_text(encoding="utf-8")).get("project", {})


def test_declara_metadatos_instalables():
    proyecto = _proyecto()
    assert proyecto.get("name") == "mcp-groq-agent"
    assert proyecto.get("requires-python") == ">=3.11"
    dependencias = " ".join(proyecto.get("dependencies", []))
    for paquete in ("mcp", "groq", "python-dotenv"):
        assert paquete in dependencias


def test_los_comandos_apuntan_a_funciones_existentes():
    comandos = _proyecto().get("scripts", {})
    assert set(comandos) == {"mcp-groq-agent", "mcp-groq-server"}
    for destino in comandos.values():
        modulo, funcion = destino.split(":")
        assert callable(getattr(importlib.import_module(modulo), funcion))


def test_el_servidor_anuncia_la_version_del_paquete():
    from agente_mcp.servidor import crear_servidor

    assert crear_servidor().version == _proyecto()["version"]
