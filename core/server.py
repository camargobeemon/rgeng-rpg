import os
import json
import time
import secrets

from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer

from dotenv import load_dotenv

load_dotenv()
PORT = os.getenv("SERVER_PORT", 8000)


class GameHandler(SimpleHTTPRequestHandler):
    def _get_data(self):
        content_length = int(self.headers["Content-Length"])
        post_data = self.rfile.read(content_length)
        return json.loads(post_data)

    def _generate_token(self):
        return f"{int(time.time())}_{secrets.token_hex(4)}"

    def _send_headers(self):
        self.send_header("Content-type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    def _send_response(self, status_code, data):
        self.send_response(status_code)
        self._send_headers()
        self.wfile.write(json.dumps(data).encode())

    def _save_map(self):
        data = self._get_data()

        map_content = data.get("content", "")
        map_name = data.get("name", f"custom_map_{self._generate_token()}")

        os.makedirs("maps", exist_ok=True)
        with open(f"maps/{map_name}.txt", "w", encoding="utf-8") as f:
            f.write(map_content)

        self._send_response(
            status_code=HTTPStatus.OK,
            data={
                "message": "Map saved successfully",
                "name": map_name,
            },
        )

    def list_directory(self, path):
        self.send_error(403, "Directory listing is not allowed")
        return None

    def do_GET(self):
        if self.path.startswith("/web/"):
            super().do_GET()
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")

    def do_POST(self):
        paths = {
            "/maps/save": self._save_map,
        }

        if handler := paths.get(self.path):
            handler()
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")


with TCPServer(("", PORT), GameHandler) as httpd:
    print(f"Server started at http://localhost:{PORT}")
    print("Press Ctrl+C to stop the server.")
    httpd.serve_forever()
