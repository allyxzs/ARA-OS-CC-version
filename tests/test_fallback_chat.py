"""Testes do chat local sem ChatterBot (ara/core/fallback_chat.py)."""

from ara.core.fallback_chat import FallbackChat


def test_saudacao():
    assert "ARA" in FallbackChat().get_response("olá").text


def test_comando_status():
    assert "CPU" in FallbackChat().get_response("!status").text


def test_pergunta_status_natural():
    assert "CPU" in FallbackChat().get_response("como está o sistema?").text


def test_ajuda():
    assert "!executar" in FallbackChat().get_response("!ajuda").text


def test_nao_entendi():
    assert "não entendi" in FallbackChat().get_response("xyzzy plugh").text


def test_vazio():
    assert FallbackChat().get_response("").text


def test_str_eh_o_texto():
    assert "ARA" in str(FallbackChat().get_response("oi"))
