from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs

RULES = ["كود التحقق", "رقم الكارت", "مبروك", "bit.ly", "فورا", "آخر تحذير"]


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.show("")

    def do_POST(self):
        n = int(self.headers["Content-Length"])
        text = parse_qs(self.rfile.read(n).decode())["text"][0]
        hits = [r for r in RULES if r in text]
        res = "<h3>%s</h3><p>%s</p>" % (
            "مشبوه" if hits else "مفيش علامات واضحة", " | ".join(hits))
        self.show(res)

    def show(self, res):
        html = ("<meta charset=utf-8><h2>فاحص النصب</h2>"
                "<form method=post><textarea name=text></textarea>"
                "<button>افحص</button></form>" + res)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode())


HTTPServer(("0.0.0.0", 8000), H).serve_forever()
