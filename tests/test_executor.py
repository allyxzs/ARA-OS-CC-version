"""Testes do executor seguro de código (ara/core/executor.py)."""

from ara.core.executor import SafeExecutor


def test_run_ok():
    ok, out = SafeExecutor().run("print(40 + 2)")
    assert ok is True
    assert "42" in out


def test_run_erro():
    ok, out = SafeExecutor().run("raise ValueError('ops')")
    assert ok is False
    assert "ValueError" in out


def test_run_timeout():
    ok, out = SafeExecutor(timeout=1).run("import time; time.sleep(5)")
    assert ok is False
    assert "timed out" in out.lower() or "expir" in out.lower() or "erro" in out.lower()
