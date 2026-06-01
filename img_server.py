"""图片生成 HTTP 服务 — 浏览器调这个生图"""
import http.server, json, sys, io, os, urllib.parse
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, os.path.dirname(__file__))
from genimg import genimg

PORT = 8765
IMG_DIR = os.path.join(os.path.dirname(__file__), "Desktop")

class Handler(http.server.BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        fpath = os.path.join(IMG_DIR, path.lstrip("/"))
        if os.path.isfile(fpath):
            self.send_response(200)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Type", "image/png")
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            with open(fpath, "rb") as f:
                self.wfile.write(f.read())
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/generate":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length))
            prompt = body.get("prompt", "")
            filename = body.get("filename", "char.png")

            print(f"🎨 生成中: {prompt[:60]}...")
            result = genimg(prompt, os.path.join(IMG_DIR, filename))

            self.send_response(200)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            resp = {"success": "API错误" not in str(result), "path": filename, "detail": result}
            self.wfile.write(json.dumps(resp, ensure_ascii=False).encode())
        else:
            self.send_error(404)

    def log_message(self, format, *args):
        print(f"[img_server] {args[0]}")

if __name__ == "__main__":
    print(f"🖼 图片服务启动: http://localhost:{PORT}")
    print(f"   POST /generate → 生图")
    print(f"   GET /char.png → 查看图片")
    http.server.HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
