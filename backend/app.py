import http.server
import socketserver
from typing import Any


RESPONSE_BODY = b"Hello from Effective Mobile!"


class Handler(http.server.BaseHTTPRequestHandler):
    # BaseHTTPRequestHandler logs requests to stderr by default; suppress noise.
    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return

    def do_GET(self) -> None:  # noqa: N802
        if self.path != "/":
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(RESPONSE_BODY)))
        self.end_headers()
        self.wfile.write(RESPONSE_BODY)


def main() -> None:
    host = "0.0.0.0"
    port = 8080

    # TCPServer by default does not allow address reuse; set it explicitly.
    class ReuseTCPServer(socketserver.TCPServer):
        allow_reuse_address = True

    with ReuseTCPServer((host, port), Handler) as httpd:
        httpd.serve_forever()


if __name__ == "__main__":
    main()

