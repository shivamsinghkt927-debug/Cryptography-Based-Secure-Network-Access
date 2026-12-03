"""Launch both the Project A TCP server and its local Web Portal UI."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.init_lab import init_lab
from src.config import Settings
from src.server.tcp_server import SecureNetworkServer
from src.web.server import WebPortalServer


def main() -> None:
    default_port = int(os.environ.get("PORT", "8080"))
    default_host = "0.0.0.0" if "PORT" in os.environ else "127.0.0.1"

    parser = argparse.ArgumentParser(description="Run Secure Network Access TCP + Web Portal")
    parser.add_argument("--web-host", default=default_host, help=f"Web portal bind host (default: {default_host})")
    parser.add_argument("--web-port", type=int, default=default_port, help=f"Web portal bind port (default: {default_port})")
    args = parser.parse_args()

    settings = Settings.from_env(base_dir=ROOT)
    init_lab(settings)

    tcp_server = SecureNetworkServer(settings)
    tcp_host, tcp_port = tcp_server.start_in_background()
    web_server = WebPortalServer(settings, tcp_host, tcp_port, web_host=args.web_host, web_port=args.web_port)

    print(f"[SNA TCP Server] Listening on {tcp_host}:{tcp_port} (X25519+Ed25519+AES-256-GCM)")
    print(f"[SNA Web Portal] Open in browser: {web_server.url}")
    print("Press Ctrl+C to stop both servers.")
    try:
        web_server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down servers...")
    finally:
        web_server.close()
        tcp_server.close()


if __name__ == "__main__":
    main()
