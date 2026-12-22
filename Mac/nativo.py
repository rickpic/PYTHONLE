# PYTHONLE — C e C++ compilati in locale con clang (lo usa serve.py per le richieste /api/…).
# Compilazione in una cartella temporanea, esecuzione con limite di tempo e di output.
# - check:  solo diagnostica (clang -fsyntax-only), per i problemi nell'editor
# - test:   esegue i test di un esercizio (programma: stdin → stdout; funzione: il tuo codice + un main di prova)
# - script: il programma nel terminale, interattivo: si ferma quando aspetta una riga di input
import hashlib, json, os, re, shutil, signal, subprocess, tempfile, threading, time, uuid

from harness import confronta_output

BASE = os.path.join(tempfile.gettempdir(), "pythonle-nativo")
os.makedirs(BASE, exist_ok=True)
def _libcxx():
    """Con i soli Command Line Tools clang++ non trova le intestazioni della libreria standard: stanno nell'SDK."""
    try:
        sdk = subprocess.run(["xcrun", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
        inc = os.path.join(sdk, "usr", "include", "c++", "v1")
        return ["-nostdinc++", "-isystem", inc] if os.path.exists(os.path.join(inc, "iostream")) else []
    except Exception:
        return []


COMP = {
    "c": (["clang", "-std=c17", "-x", "c"], "main.c"),
    "cpp": (["clang++", "-std=c++17", *_libcxx(), "-x", "c++"], "main.cpp"),
}
WARN = ["-Wall", "-Wextra", "-Wno-unused-parameter", "-fno-color-diagnostics", "-fno-caret-diagnostics"]
# stdout senza buffer: il testo delle domande compare prima che il programma si fermi su scanf
UNBUF = '#include <stdio.h>\n__attribute__((constructor)) static void pyl_unbuf(void) { setvbuf(stdout, NULL, _IONBF, 0); }\n'
TEMPO, TEMPO_SCRIPT, MAX_OUT = 3.0, 20.0, 64_000

# i messaggi più comuni di clang, tradotti (il testo originale resta tra parentesi nell'editor)
TRAD = [
    (r"use of undeclared identifier '(.+)'", r"nome non dichiarato «\1»: dichiaralo prima di usarlo (o controlla come è scritto)"),
    (r"expected ';' after (.+)", r"manca il punto e virgola ; dopo \1"),
    (r"expected ';'.*", "manca un punto e virgola ;"),
    (r"expected '\}'", "manca una parentesi graffa chiusa }"),
    (r"expected '\)'", "manca una parentesi tonda chiusa )"),
    (r"expected expression", "qui manca un'espressione"),
    (r"call to undeclared function '(.+)'.*", r"la funzione «\1» non è dichiarata: manca un #include o il prototipo?"),
    (r"implicit declaration of function '(.+)'.*", r"la funzione «\1» non è dichiarata: manca un #include o il prototipo?"),
    (r"unused variable '(.+)'", r"la variabile «\1» non viene mai usata"),
    (r"variable '(.+)' is uninitialized when used here", r"la variabile «\1» viene usata prima di avere un valore"),
    (r"format specifies type '(.+)' but the argument has type '(.+)'", r"il formato chiede «\1» ma il valore è «\2»"),
    (r"no member named '(.+)' in '(.+)'", r"«\2» non ha un campo o metodo «\1»"),
    (r"redefinition of '(.+)'", r"«\1» è già definito"),
    (r"too few arguments to function call.*", "mancano degli argomenti nella chiamata"),
    (r"too many arguments to function call.*", "troppi argomenti nella chiamata"),
    (r"non-void function does not return a value.*", "la funzione dovrebbe restituire un valore con return"),
    (r"incompatible (.+) to (.+) conversion.*", r"tipi incompatibili: \1 → \2"),
    (r"using the result of an assignment as a condition without parentheses", "nella condizione c'è = (assegnazione): forse volevi =="),
    (r"comparison of integers of different signs.*", "confronti un intero con segno e uno senza segno"),
    (r"no matching function for call to '(.+)'", r"nessuna versione di «\1» accetta questi argomenti"),
]


def traduci(msg):
    for pat, rep in TRAD:
        if re.search(pat, msg):
            return re.sub(pat, rep, msg, count=1)
    return msg


def _dir(nome):
    d = os.path.join(BASE, nome)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    return d


def _diagnostica(err, file):
    out = []
    for m in re.finditer(rf"^(?:.*/)?{re.escape(file)}:(\d+):(\d+): (error|warning|note): (.*)$", err, re.M):
        line, col, sev, msg = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
        if sev == "note":
            continue
        msg = re.sub(r"\s*\[-W[^\]]+\]$", "", msg)
        out.append({"line": line, "col": col, "sev": sev, "msg": traduci(msg), "orig": msg})
    return out


_cache = {}


def compila(lang, src, extra=None):
    """Compila src (più un eventuale file extra con il main di prova). (eseguibile, diagnostica, errore)."""
    cmd, file = COMP[lang]
    key = hashlib.sha1(f"{lang}\0{src}\0{extra}".encode()).hexdigest()[:16]
    exe = os.path.join(BASE, "bin", key)
    if key in _cache and os.path.exists(exe):
        return exe, _cache[key], None
    os.makedirs(os.path.dirname(exe), exist_ok=True)
    d = _dir("c-" + key)
    with open(os.path.join(d, file), "w") as f:
        f.write(src)
    ux, ext = ("c", "c") if lang == "c" else ("c++", "cpp")
    with open(os.path.join(d, "unbuf." + ext), "w") as f:
        f.write(UNBUF)
    args = cmd + WARN + [file]
    if extra is not None:
        # funzione: il tuo file non deve avere un main; se c'è, viene rinominato e non dà fastidio
        args = cmd + WARN + ["-Dmain=pyl_main_utente", "-c", file, "-o", "u.o"]
    p = subprocess.run(args if extra is not None else args + ["-x", ux, "unbuf." + ext, "-o", exe, "-lm"],
                       cwd=d, capture_output=True, text=True, timeout=30)
    diag = _diagnostica(p.stderr, file)
    if p.returncode != 0:
        return None, diag, p.stderr
    if extra is not None:
        with open(os.path.join(d, "prova." + ext), "w") as f:
            f.write(extra)
        p = subprocess.run(cmd[:-2] + ["-x", ux, "prova." + ext, "unbuf." + ext, "-x", "none", "u.o", "-o", exe, "-lm"],
                           cwd=d, capture_output=True, text=True, timeout=30)
        if p.returncode != 0:
            err = p.stderr
            m = re.search(r"Undefined symbols.*?\"_?(\w+)", err, re.S)
            msg = f"manca la funzione «{m.group(1)}»: l'hai scritta con questo nome e questi parametri?" if m else err[-600:]
            return None, diag + [{"line": 1, "col": 1, "sev": "error", "msg": msg, "orig": err[-300:]}], err
    # macOS controlla ogni eseguibile nuovo al primo avvio (a volte per qualche secondo): un primo avvio
    # a vuoto, in una cartella temporanea e senza input, fa sì che il tempo dei test sia solo quello del programma
    d2 = tempfile.mkdtemp(dir=BASE, prefix="warm-")
    try:
        subprocess.run([exe], input="", cwd=d2, capture_output=True, timeout=12, preexec_fn=_limiti)
    except Exception:
        pass
    finally:
        shutil.rmtree(d2, ignore_errors=True)
    _cache[key] = diag
    return exe, diag, None


def _limiti():
    import resource
    resource.setrlimit(resource.RLIMIT_CPU, (5, 6))
    resource.setrlimit(resource.RLIMIT_FSIZE, (2_000_000, 2_000_000))
    os.setsid()


def _cartella(files):
    d = tempfile.mkdtemp(dir=BASE, prefix="run-")
    for nome, testo in (files or {}).items():
        with open(os.path.join(d, os.path.basename(nome)), "w") as f:
            f.write(testo)
    return d


def esegui(exe, stdin_lines, files=None, tempo=TEMPO):
    """Esegue con tutto l'input già pronto. (output, codice di uscita, errore)"""
    d = _cartella(files)
    inp = "".join(str(x) + "\n" for x in stdin_lines)
    try:
        p = subprocess.run([exe], input=inp, cwd=d, capture_output=True, text=True, timeout=tempo,
                           preexec_fn=_limiti, errors="replace")
        out = p.stdout[:MAX_OUT]
        if p.returncode < 0:
            sig = -p.returncode
            nome = {signal.SIGSEGV: "Segmentation fault: accesso a memoria non valida (indice fuori dall'array, puntatore NULL?)",
                    signal.SIGFPE: "Errore aritmetico: divisione per zero?", signal.SIGABRT: "Il programma si è interrotto (abort)",
                    signal.SIGXCPU: "Tempo di CPU scaduto: ciclo infinito?"}.get(sig, f"Il programma si è fermato con il segnale {sig}")
            return out, p.returncode, nome
        return out, p.returncode, None
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"")
        out = out.decode(errors="replace") if isinstance(out, bytes) else out
        return out[:MAX_OUT], None, f"Tempo scaduto: più di {tempo:g} secondi. Ciclo infinito, o il programma aspetta più input di quelli del test?"
    finally:
        shutil.rmtree(d, ignore_errors=True)


def _err_compilazione(diag, raw):
    errs = [x for x in diag if x["sev"] == "error"] or [{"line": None, "msg": (raw or "")[-600:]}]
    e = errs[0]
    return {"error": e["msg"], "etype": "Errore di compilazione", "line": e.get("line"),
            "problems": diag, "raw": (raw or "")[-2000:]}


def check(lang, src):
    cmd, file = COMP[lang]
    d = _dir("check")
    with open(os.path.join(d, file), "w") as f:
        f.write(src)
    p = subprocess.run(cmd + WARN + ["-fsyntax-only", file], cwd=d, capture_output=True, text=True, timeout=20)
    return {"problems": _diagnostica(p.stderr, file)}


def test(lang, src, tests):
    """Ogni test: {"stdin": [...], "expected": "...", "files": {...}} oppure, per le funzioni, {"driver": "main di prova", "expected": "..."}"""
    results, exe_semplice = [], None
    for t in tests:
        if "driver" in t:
            exe, diag, raw = compila(lang, src, t["driver"])
        else:
            if exe_semplice is None:
                exe_semplice = compila(lang, src)
            exe, diag, raw = exe_semplice
        if exe is None:
            return {**_err_compilazione(diag, raw), "results": None}
        out, code, err = esegui(exe, t.get("stdin", []), t.get("files"))
        r = {"out": out[-1500:], "got": out.rstrip("\n")[-1500:] or "(niente)"}
        if err:
            r.update(ok=False, why=err)
        elif t.get("esatto"):
            # figure fatte di caratteri: contano anche gli spazi all'inizio delle righe (solo quelli in fondo no)
            g = [x.rstrip() for x in out.rstrip("\n").split("\n")]
            e = [x.rstrip() for x in t["expected"].split("\n")]
            diversa = next((i for i, (a, b) in enumerate(zip(e, g)) if a != b), None)
            ok = g == e
            r.update(ok=ok, **({} if ok else {"why": f"la riga {diversa + 1} dovrebbe essere {e[diversa]!r}, invece è {g[diversa]!r} (qui contano anche gli spazi)" if diversa is not None
                                                        else f"le righe dovrebbero essere {len(e)}, ne hai stampate {len(g)}"}))
        else:
            ok, nota = confronta_output(out, t["expected"])
            r.update(ok=ok, **({"note": [nota]} if ok and nota else {}), **({} if ok else {"why": nota}))
        results.append(r)
    return {"results": results, "notes": sorted({n for r in results for n in r.get("note", [])})}


# ---- terminale interattivo: una sessione per programma in esecuzione
SESSIONI = {}


class Sessione:
    def __init__(self, exe, files):
        self.dir = _cartella(files)
        self.p = subprocess.Popen([exe], cwd=self.dir, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                  preexec_fn=_limiti, bufsize=0)
        self.out, self.t0, self.usato = b"", time.time(), time.time()
        self.lock = threading.Lock()
        threading.Thread(target=self._leggi, daemon=True).start()

    def _leggi(self):
        while True:
            b = self.p.stdout.read(1)
            if not b:
                break
            with self.lock:
                if len(self.out) < MAX_OUT:
                    self.out += b

    def _stato(self):
        try:
            return subprocess.run(["ps", "-o", "stat=", "-p", str(self.p.pid)], capture_output=True, text=True).stdout.strip()
        except Exception:
            return ""

    def aspetta(self):
        """Fino a quando il programma finisce o si ferma ad aspettare input (fermo e senza nuovo output per 250 ms)."""
        fermo, ultimo = 0, -1
        while True:
            if self.p.poll() is not None:
                time.sleep(0.05)
                return self._fine()
            if time.time() - self.t0 > TEMPO_SCRIPT:
                self.chiudi()
                return {"out": self.testo(), "state": "done", "error": f"Tempo scaduto: il programma gira da più di {TEMPO_SCRIPT:g} secondi."}
            n = len(self.out)
            fermo = fermo + 1 if n == ultimo and self._stato().startswith("S") else 0
            ultimo = n
            # un eseguibile appena compilato parte lento (macOS lo controlla al primo avvio): senza output
            # ancora, prima di dire "aspetta input" si lascia passare un secondo e mezzo
            if fermo >= 5 and (n > 0 or time.time() - self.t0 > 1.5):
                return {"out": self.testo(), "state": "input"}
            time.sleep(0.05)

    def testo(self):
        with self.lock:
            return self.out.decode(errors="replace")

    def _fine(self):
        code = self.p.returncode
        r = {"out": self.testo(), "state": "done", "exit": code}
        if code is not None and code < 0:
            r["error"] = {signal.SIGSEGV: "Segmentation fault: accesso a memoria non valida", signal.SIGFPE: "Errore aritmetico: divisione per zero?"}.get(-code, f"segnale {-code}")
        self.chiudi()
        return r

    def scrivi(self, riga):
        self.usato = time.time()
        try:
            self.p.stdin.write((riga + "\n").encode())
            self.p.stdin.flush()
        except (BrokenPipeError, OSError):
            pass
        # l'input scritto compare nel terminale come in un vero terminale
        return self.aspetta()

    def chiudi(self):
        try:
            os.killpg(self.p.pid, signal.SIGKILL)
        except Exception:
            pass
        shutil.rmtree(self.dir, ignore_errors=True)


def script(lang, src, files):
    for k, s in list(SESSIONI.items()):  # un programma alla volta
        s.chiudi(); SESSIONI.pop(k, None)
    exe, diag, raw = compila(lang, src)
    if exe is None:
        return {**_err_compilazione(diag, raw), "state": "done"}
    s = Sessione(exe, files)
    sid = uuid.uuid4().hex[:12]
    SESSIONI[sid] = s
    r = s.aspetta()
    if r["state"] == "done":
        SESSIONI.pop(sid, None)
    return {**r, "sid": sid, "problems": diag}


def input_(sid, riga):
    s = SESSIONI.get(sid)
    if not s:
        return {"state": "done", "error": "Il programma non è più in esecuzione."}
    r = s.scrivi(riga)
    if r["state"] == "done":
        SESSIONI.pop(sid, None)
    return r


def stop(sid):
    s = SESSIONI.pop(sid, None)
    if s:
        s.chiudi()
    return {"state": "done"}


def api(path, body):
    lang = body.get("lang")
    if path != "/api/input" and path != "/api/stop" and lang not in COMP:
        return {"error": "linguaggio non supportato"}
    if path == "/api/check":
        return check(lang, body["src"])
    if path == "/api/test":
        return test(lang, body["src"], body["tests"])
    if path == "/api/script":
        return script(lang, body["src"], body.get("files"))
    if path == "/api/input":
        return input_(body["sid"], body.get("line", ""))
    if path == "/api/stop":
        return stop(body.get("sid"))
    return {"error": "richiesta sconosciuta"}
