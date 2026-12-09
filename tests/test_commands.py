"""Testes do handler de comandos (ara/core/command_handlers.py)."""

from ara.core.command_handlers import CommandHandler


def test_status():
    out = CommandHandler().handle_command("status")
    assert "CPU" in out and "Memória" in out


def test_processos():
    out = CommandHandler().handle_command("processos")
    assert "Processos ativos" in out


def test_executar():
    out = CommandHandler().handle_command("executar print(6 * 7)")
    assert "42" in out


def test_rede():
    out = CommandHandler().handle_command("rede")
    assert "Enviado" in out and "Recebido" in out


def test_limpar_temp(tmp_path, monkeypatch):
    import tempfile
    (tmp_path / "lixo.txt").write_text("x")
    monkeypatch.setattr(tempfile, "gettempdir", lambda: str(tmp_path))
    out = CommandHandler().handle_command("limpar_temp")
    assert "1 arquivos" in out
    assert not (tmp_path / "lixo.txt").exists()


def test_ajuda():
    out = CommandHandler().handle_command("ajuda")
    assert "!status" in out
    assert "!limpar_temp" in out
    assert "!rede" in out


def test_desconhecido():
    out = CommandHandler().handle_command("banana")
    assert "desconhecido" in out.lower()
