"""Sample API served behind Nginx. Uses only the Python standard library."""
import json
import os
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] == "/api/":
            self.reply(200, {
                "status": "ok",
                "message": "Hello from the sample app",
                "environment": os.environ.get("APP_ENV", "unknown"),
                "host": socket.gethostname(),
            })
        else:
            self.reply(404, {"status": "error", "message": "Not found"})

    def reply(self, status, data):
        body = (json.dumps(data) + "\n").encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    address = (os.environ.get("APP_HOST", "127.0.0.1"), int(os.environ.get("APP_PORT", "3000")))
    ThreadingHTTPServer(address, Handler).serve_forever()
