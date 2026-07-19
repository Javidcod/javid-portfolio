#!/usr/bin/env python3
"""
Simple local dev server for Javid Akthar's portfolio.
Usage:  python server.py
        Then open http://localhost:8080 in your browser.
"""

import http.server
import socketserver
import os
import webbrowser
import threading

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def log_message(self, fmt, *args):
        print(f"  [{self.address_string()}]  {fmt % args}")


def open_browser():
    import time
    time.sleep(0.8)          # brief delay so the server is ready
    webbrowser.open(f"http://localhost:{PORT}")


if __name__ == "__main__":
    os.chdir(DIRECTORY)

    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("\n" + "═" * 50)
        print(f"  🚀  Portfolio server running!")
        print(f"  🌐  http://localhost:{PORT}")
        print(f"  📁  Serving: {DIRECTORY}")
        print(f"\n  Press  Ctrl + C  to stop the server.")
        print("═" * 50 + "\n")

        threading.Thread(target=open_browser, daemon=True).start()

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n  Server stopped. Goodbye! 👋\n")
