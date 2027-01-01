#!/usr/bin/env python3
"""One-click launcher: local HTTP server + default browser."""
from __future__ import annotations

import functools
import http.server
import os
import socket
import socketserver
import sys
import threading
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "webpanel"
PORT_RANGE = range(8765, 8785)


def find_port() -> int:
    for port in PORT_RANGE:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise RuntimeError("Kein freier Port 8765–8784")


def main() -> int:
    if not (WEB / "index.html").is_file():
        print("FEHLER: webpanel/index.html fehlt.")
        return 1
    os.chdir(WEB)
    port = find_port()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(WEB))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    url = f"http://127.0.0.1:{port}/index.html"
    print("=" * 50)
    print("  Omni Verification Panel")
    print("  " + url)
    print("  Browser wird geöffnet …")
    print("  Zum Beenden: Strg+C")
    print("=" * 50)
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nBeendet.")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
