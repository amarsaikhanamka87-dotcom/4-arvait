"""Дөрвөн Арвайт сайтыг локал дээр ажиллуулах Python сервер.

Ажиллуулах:  python3 server.py          (порт 8000)
             python3 server.py 9000     (өөр порт)
"""
import http.server
import socketserver
import sys
import webbrowser
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent
PAGE = "Durvun-Arvait-website.html"
DEFAULT_PORT = 8000


class SiteHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE_DIR), **kwargs)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.path = "/" + PAGE
        return super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, format, *args):
        pass


def read_port() -> int:
    if len(sys.argv) < 2:
        return DEFAULT_PORT
    try:
        return int(sys.argv[1])
    except ValueError:
        print("Порт нь тоо байх ёстой. Жишээ: python3 server.py 8000")
        sys.exit(1)


def main() -> None:
    port = read_port()
    socketserver.TCPServer.allow_reuse_address = True
    try:
        server = socketserver.ThreadingTCPServer(("127.0.0.1", port), SiteHandler)
    except OSError:
        print(f"{port} порт ашиглагдаж байна. Өөр порт сонгоно уу: python3 server.py {port + 1}")
        sys.exit(1)

    url = f"http://localhost:{port}/"
    print(f"Сайт ажиллаж байна: {url}")
    print("Зогсоох: Ctrl+C")
    webbrowser.open(url)
    with server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nСервер зогслоо.")


if __name__ == "__main__":
    main()
