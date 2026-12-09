"""Testes do sistema de chat (ara/core/chat_system.py) sem ChatterBot."""

from ara.core.chat_system import ARAChatSystem


def test_chat_sem_chatterbot():
    chat = ARAChatSystem()
    assert "CPU" in chat.get_response("!status")
    assert "ARA" in chat.get_response("olá")
    assert "42" in chat.get_response("!executar print(40 + 2)")
    assert "!ajuda" in chat.get_response("!ajuda")
