import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

from .feed import load, search


class JobsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/jobs":
            self.send_error(404)
            return

        params = parse_qs(url.query)
        city = params.get("city", [None])[0]
        role = params.get("q", [None])[0]
        body = json.dumps(search(self.server.jobs, city, role)).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    with ThreadingHTTPServer((host, port), JobsHandler) as server:
        server.jobs = load()
        server.serve_forever()
