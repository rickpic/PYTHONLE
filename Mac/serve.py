# PYTHONLE — server locale senza cache (così il browser vede sempre i file aggiornati)
# con il supporto alle richieste Range, necessario per spostarsi avanti e indietro nel video del corso.
# e, solo per le pagine di questo sito, le richieste /api/… che compilano ed eseguono C e C++ (nativo.py).
# Uso:  python3 serve.py      poi apri http://localhost:8778
import http.server, json, os, re, secrets, sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8778


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def send_head(self):
        rng = self.headers.get("Range")
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path):
            return super().send_head()
        m = re.match(r"bytes=(\d*)-(\d*)", rng)
        size = os.path.getsize(path)
        start = int(m.group(1)) if m and m.group(1) else 0
        end = int(m.group(2)) if m and m.group(2) else size - 1
        if m and not m.group(1) and m.group(2):  # bytes=-N: gli ultimi N byte
            start, end = size - int(m.group(2)), size - 1
        end = min(end, size - 1)
        if start > end or start >= size:
            self.send_error(416)
            return None
        f = open(path, "rb")
        f.seek(start)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end - start + 1))
        self.end_headers()
        self._left = end - start + 1
        return f

    def copyfile(self, source, outputfile):
        left = getattr(self, "_left", None)
        if left is None:
            return super().copyfile(source, outputfile)
        try:
            while left > 0:
                buf = source.read(min(1 << 16, left))
                if not buf:
                    break
                outputfile.write(buf)
                left -= len(buf)
        except (BrokenPipeError, ConnectionResetError):
            pass  # il browser interrompe spesso il download del video quando ci si sposta: è normale


    # ---- C e C++: compilazione ed esecuzione in locale (nativo.py), solo per le pagine di questo sito.
    # Tre controlli contro le altre pagine aperte nel browser: l'indirizzo chiamato deve essere proprio
    # localhost:porta (niente DNS rebinding), la richiesta deve venire da questo sito (Origin) e portare
    # il codice segreto di questo avvio, che le altre pagine non possono leggere.
    def _nostro(self):
        ok_host = {f"localhost:{PORT}", f"127.0.0.1:{PORT}"}
        origin = self.headers.get("Origin")
        return (self.client_address[0] in ("127.0.0.1", "::1", "::ffff:127.0.0.1")
                and self.headers.get("Host") in ok_host
                and (origin is None or origin in {"http://" + h for h in ok_host}))

    def _json(self, res):
        data = json.dumps(res).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/token":
            return self._json({"token": TOKEN}) if self._nostro() else self.send_error(403)
        return super().do_GET()

    def do_POST(self):
        if not self.path.startswith("/api/") or not self._nostro() or not self.headers.get("Origin") \
                or not secrets.compare_digest(self.headers.get("X-Pythonle-Token", ""), TOKEN):
            return self.send_error(403)
        try:
            body = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length", 0)), 1_000_000)) or b"{}")
            import nativo
            res = nativo.api(self.path, body)
        except Exception as e:
            res = {"error": f"errore del server: {e}"}
        self._json(res)


TOKEN = secrets.token_hex(16)
Handler.extensions_map = {**Handler.extensions_map, ".vtt": "text/vtt", ".mp4": "video/mp4"}

os.chdir(os.path.dirname(os.path.abspath(__file__)))
print(f"PYTHONLE su http://localhost:{PORT}")
http.server.ThreadingHTTPServer(("", PORT), Handler).serve_forever()
