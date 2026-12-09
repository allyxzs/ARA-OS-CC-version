#!/usr/bin/env python3
"""ARA OS CC 5.0 — ponto de entrada (o arquivo que o README promete).

Uso:
    python run.py              # painel + janela desktop (se tiver pywebview)
    python run.py --api-only   # só o servidor Flask, sem janela
    python run.py --port 8080  # outra porta

Só precisa de flask + psutil instalados (`pip install -r requirements.txt`).
"""

import argparse
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from ara.core.araos12 import run_server, create_window, HAS_WEBVIEW


def main():
    parser = argparse.ArgumentParser(description="ARA OS CC 5.0 — painel desktop")
    parser.add_argument("--port", type=int, default=5000,
                        help="porta do painel local (padrão: 5000)")
    parser.add_argument("--api-only", action="store_true",
                        help="só o servidor Flask, sem abrir a janela desktop")
    args = parser.parse_args()

    thread = threading.Thread(
        target=run_server, kwargs={"port": args.port}, daemon=True
    )
    thread.start()
    time.sleep(1)

    url = f"http://127.0.0.1:{args.port}"
    print(f"ARA OS CC 5.0 rodando em {url}")

    if args.api_only or not HAS_WEBVIEW:
        if not HAS_WEBVIEW and not args.api_only:
            print("pywebview não instalado: abra a URL no navegador.")
        print("Ctrl+C para parar.")
        try:
            while True:
                time.sleep(3600)
        except KeyboardInterrupt:
            print("\nEncerrando ARA OS.")
            return 0

    create_window(port=args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
