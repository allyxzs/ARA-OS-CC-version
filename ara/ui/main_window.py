"""Janela desktop do ARA OS (5.0).

Antes este arquivo estava vazio (0 linhas). Agora ele sobe o painel
Flask e abre a janela pywebview — ou, sem o pywebview instalado,
apenas informa a URL para abrir no navegador.
"""

import socket
import threading
import time


def _is_serving(port):
    """True se já houver algo respondendo na porta local."""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.5):
            return True
    except OSError:
        return False


def open_window(port=5000):
    """Sobe o servidor (se preciso) e abre a janela desktop.

    Devolve a janela criada, ou None quando o pywebview não está
    instalado (o painel segue em http://127.0.0.1:<porta>).
    """
    from ara.core.araos12 import run_server, create_window

    if not _is_serving(port):
        thread = threading.Thread(
            target=run_server, kwargs={"port": port}, daemon=True
        )
        thread.start()
        time.sleep(1)
    return create_window(port=port)


if __name__ == "__main__":
    open_window()
