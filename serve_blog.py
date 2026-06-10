import base64
import json
import mimetypes
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib import request, error


BLOG_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BLOG_DIR)
HOST = "127.0.0.1"
PORT = 8000


class BlogHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "content-type")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,OPTIONS")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def do_POST(self):
        if self.path not in ("/music-proxy", "/my-blogs/music-proxy"):
            self.send_error(404, "Not found")
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            target = payload.get("url", "")
            user = payload.get("user", "")
            password = payload.get("pass", "")
            if not target.startswith(("http://", "https://")):
                self.send_error(400, "Invalid url")
                return

            headers = {"User-Agent": "AnRan-Blog-Music-Proxy/1.0"}
            if user or password:
                token = base64.b64encode(f"{user}:{password}".encode("utf-8")).decode("ascii")
                headers["Authorization"] = f"Basic {token}"

            req = request.Request(target, headers=headers, method="GET")
            with request.urlopen(req, timeout=30) as resp:
                data = resp.read()
                content_type = resp.headers.get_content_type()
                if not content_type or content_type == "application/octet-stream":
                    guessed, _ = mimetypes.guess_type(target)
                    content_type = guessed or "application/octet-stream"
                self.send_response(200)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(data)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(data)
        except error.HTTPError as exc:
            self.send_error(exc.code, exc.reason)
        except Exception as exc:
            self.send_error(502, str(exc))


def main():
    server = ThreadingHTTPServer((HOST, PORT), BlogHandler)
    print(f"Serving blog at http://{HOST}:{PORT}/my-blogs/")
    print("Music proxy endpoint: /my-blogs/music-proxy")
    server.serve_forever()


if __name__ == "__main__":
    main()
