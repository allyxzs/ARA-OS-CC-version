"""Testes da API Flask do painel (ara/core/araos12.py).

Roda com o cliente de testes do Flask, sem servidor e sem as
dependências opcionais (ChatterBot, pywebview, GPUtil).
"""

import json
import tempfile
from pathlib import Path

import pytest

from ara.core import araos12
from ara.core.fallback_chat import FallbackChat


@pytest.fixture()
def client(tmp_path, monkeypatch):
    # Config isolada: não toca no ara_config.json de verdade.
    cfg = tmp_path / "ara_config.json"
    monkeypatch.setattr(araos12, "CONFIG_FILE", str(cfg))
    monkeypatch.setattr(araos12, "current_config", araos12.load_config())
    # Limpeza isolada: o endpoint limpa o tmp_path, não o /tmp real.
    monkeypatch.setattr(tempfile, "gettempdir", lambda: str(tmp_path))
    araos12.app.config["TESTING"] = True
    with araos12.app.test_client() as c:
        yield c


def test_chat_eh_fallback_sem_chatterbot():
    assert isinstance(araos12.chatbot, FallbackChat)


def test_dashboard(client):
    r = client.get("/")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert "ARA OS" in html
    assert "5.0" in html


def test_system_data(client):
    r = client.get("/system-data")
    data = r.get_json()
    assert r.status_code == 200
    for key in ("cpu_usage", "memory", "disk", "hostname", "os", "uptime"):
        assert key in data
    assert data["memory"]["percent"] >= 0


def test_generate_code_intent(client):
    r = client.post("/generate-code",
                    json={"description": "calcular o fatorial de um número",
                          "language": "Python"})
    assert r.status_code == 200
    assert "def fatorial" in r.get_json()["code"]


def test_generate_code_fibonacci_js(client):
    r = client.post("/generate-code",
                    json={"description": "sequência de fibonacci",
                          "language": "JavaScript"})
    assert "function fibonacci" in r.get_json()["code"]


def test_generate_code_generico(client):
    r = client.post("/generate-code",
                    json={"description": "fazer um bolo de chocolate",
                          "language": "Python"})
    assert "def main" in r.get_json()["code"]


def test_ai_assist(client):
    code = "def soma(a, b):\n    return a + b   \n\n\n\nprint(soma(1, 2))"
    r = client.post("/ai-assist", json={"code": code})
    assert r.status_code == 200
    data = r.get_json()
    assert "def soma" in data["assisted_code"]
    assert "   \n" not in data["assisted_code"]
    assert any("soma" in s for s in data["suggestions"])


def test_chat_fallback(client):
    r = client.post("/chat",
                    json={"message": "olá", "language": "portuguese"})
    assert r.status_code == 200
    assert "ARA" in r.get_json()["response"]


def test_chat_comando(client):
    r = client.post("/chat",
                    json={"message": "!status", "language": "portuguese"})
    assert r.status_code == 200
    assert "CPU" in r.get_json()["response"]


def test_clean_temp_files(client):
    d = Path(tempfile.gettempdir())
    (d / "lixo.txt").write_text("x")
    r = client.post("/clean-temp-files")
    data = r.get_json()
    assert data["status"] == "success"
    assert data["removed"] >= 1
    assert not (d / "lixo.txt").exists()


def test_save_and_reset_config(client):
    r = client.post("/save-config", json={"primary_color": "#123456"})
    assert r.get_json()["status"] == "success"
    saved = json.loads(Path(araos12.CONFIG_FILE).read_text())
    assert saved["primary_color"] == "#123456"

    r = client.post("/reset-config")
    assert r.get_json()["status"] == "success"
    saved = json.loads(Path(araos12.CONFIG_FILE).read_text())
    assert saved["primary_color"] == araos12.DEFAULT_CONFIG["primary_color"]


def test_task_history(client):
    r = client.get("/task-history")
    assert r.status_code == 200
    assert isinstance(r.get_json(), list)
