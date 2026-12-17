"""Tiny web app used to demonstrate a Jenkins pipeline."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def response_for(path):
    if path == "/health":
        return 200, {"status": "ok"}
    if path == "/":
        return 200, {"app": "jenkins-pipeline-demo"}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code, body = response_for(self.path)
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
