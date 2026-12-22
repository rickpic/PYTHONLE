# PYTHONLE — costruzione degli esercizi di C e C++ (e la parte comune con HTML).
# Ogni esercizio ha una soluzione di riferimento: il build la compila con clang, la esegue sui test
# e da lì ricava l'output atteso. Un esercizio che non compila senza avvisi o non produce output fa fallire il build.
import json, os, random, re, sys
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
import nativo  # noqa: E402

DIFFS = ["facile", "medio", "difficile", "boss"]


def rng(seed):
    return random.Random(f"pythonle-{seed}")


def token(src, lang):
    """La lunghezza della soluzione, contata come contaToken() in app.js."""
    if lang == "html":
        s = re.sub(r"<!--[\s\S]*?-->", "", src)
        return len(re.findall(r'</?[a-zA-Z][\w-]*|[\w-]+(?==)|"[^"]*"|[{}:;]|[^\s<>"{}:;=/]+', s))
    s = re.sub(r"//.*$", "", src, flags=re.M)
    s = re.sub(r"/\*[\s\S]*?\*/", "", s)
    return len(re.findall(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[A-Za-z_]\w*|\d+(?:\.\d+)?|==|!=|<=|>=|&&|\|\||\+\+|--|->|<<|>>|::|[+\-*/%=<>!&|^~?:;,.(){}\[\]#]', s))


class Raccolta:
    """Gli esercizi di un linguaggio, nell'ordine in cui vengono definiti."""

    def __init__(self, lang, capitoli):
        self.lang, self.capitoli, self.tutti, self.ids, self.visti = lang, capitoli, [], set(), set()

    def _nuovo(self, d):
        assert d["id"] not in self.ids, d["id"]
        assert d["diff"] in DIFFS and str(d["ch"]) in self.capitoli, (d["id"], d["ch"], d["diff"])
        self.ids.add(d["id"])
        self.tutti.append(d)

    # programma completo: stdin → stdout
    def P(self, id, title, ch, diff, text, ref, inputs, files=None, n_vis=3, esatto=False):
        ins = [[str(x) for x in i] for i in inputs]
        extra = {**({"files": files} if files else {}), **({"esatto": True} if esatto else {})}
        self._nuovo(dict(kind="code", fmt="programma", id=id, title=title, ch=ch, diff=diff, text=text.strip(), ref=ref.strip() + "\n",
                         tests=[{"stdin": i, **extra} for i in ins[:n_vis]], hidden=[{"stdin": i, **extra} for i in ins[n_vis:]]))

    # funzione: la scrive chi risolve, il main di prova sceglie la chiamata dal numero letto su stdin
    def F(self, id, title, ch, diff, text, ref, sig, driver, shows, n_vis=3):
        tests = [{"driver": driver, "stdin": [str(k)], "show": s} for k, s in enumerate(shows)]
        self._nuovo(dict(kind="code", fmt="funzione", id=id, title=title, ch=ch, diff=diff, text=text.strip(), ref=ref.strip() + "\n",
                         sig=sig, tests=tests[:n_vis], hidden=tests[n_vis:]))

    # che cosa stampa: il programma completo, l'output si ricava compilandolo
    def O(self, id, title, ch, diff, prog, explain):
        prog = prog.strip("\n")
        if prog in self.visti:
            return
        self.visti.add(prog)
        self._nuovo(dict(kind="output", fmt="output", id=id, title=title, ch=ch, diff=diff,
                         text="Che cosa stampa questo programma? Scrivi l'output esatto, riga per riga.", snippet=prog, explain=explain.strip()))

    # domanda a risposta multipla
    def Q(self, id, title, ch, diff, question, options, answer, explain, snippet=None):
        firma = (question, snippet)
        if firma in self.visti:
            return
        self.visti.add(firma)
        opts = list(dict.fromkeys(str(o) for o in options))
        assert str(answer) in opts and len(opts) >= 2, (id, opts, answer)
        rng(id).shuffle(opts)
        self._nuovo(dict(kind="quiz", fmt="quiz", id=id, title=title, ch=ch, diff=diff, text=question.strip(),
                         snippet=snippet.strip("\n") if snippet else None, options=opts, answer=opts.index(str(answer)), explain=explain.strip()))


# ---------------------------------------------------------------- verifica (in parallelo)
def _costruisci(arg):
    lang, c = arg
    try:
        if c["kind"] == "output":
            exe, diag, raw = nativo.compila(lang, c["snippet"])
            assert exe, ("non compila", raw)
            assert not diag, ("avvisi", [d["orig"] for d in diag])
            out, code, err = nativo.esegui(exe, [], tempo=15)
            assert not err and code == 0, err
            out = out.rstrip("\n")
            assert out.strip(), "non stampa niente"
            c["answer"] = out
            return c, None
        if c["kind"] == "quiz":
            return c, None
        every = c["tests"] + c["hidden"]
        exe_p = None
        for t in every:
            if "driver" in t:
                exe, diag, raw = nativo.compila(lang, c["ref"], t["driver"])
            else:
                if exe_p is None:
                    exe_p = nativo.compila(lang, c["ref"])
                exe, diag, raw = exe_p
            assert exe, ("non compila", raw)
            assert not diag, ("avvisi nella soluzione", [d["orig"] for d in diag])
            # nel build girano tanti processi insieme e macOS controlla ogni eseguibile nuovo al primo avvio:
            # il limite è più largo che nel sito
            out, code, err = nativo.esegui(exe, t["stdin"], t.get("files"), tempo=15)
            assert not err, (err, t["stdin"])
            t["expected"] = out.rstrip("\n")
            assert t["expected"].strip(), ("la soluzione non stampa niente", t["stdin"])
        # esercizi diversi su test diversi: almeno due output distinti
        assert len({t["expected"] for t in every}) >= 2 or len(every) < 2, "tutti i test danno lo stesso risultato"
        for t in c["tests"]:
            if c["fmt"] == "funzione":
                t["want"] = t["expected"]
            else:
                t["show"] = "input: " + (" · ".join(t["stdin"]) if t["stdin"] else "(nessuno)")
                t["want"] = t["expected"]
        c["par"] = token(c["ref"], lang)
        return c, None
    except AssertionError as e:
        return c, str(e)[:400]


def costruisci(R, scrivi_in):
    lang = R.lang
    for c in R.tutti:
        if c["kind"] == "code":
            c["starter"] = ("// " if lang != "html" else "<!-- ") + ("scrivi qui tutto il programma" if c["fmt"] == "programma" else "scrivi qui la funzione") + ("" if lang != "html" else " -->") + "\n"
            if c["fmt"] == "programma":
                c["sig"] = "programma"
    with ProcessPoolExecutor(max_workers=os.cpu_count()) as ex:
        res = list(ex.map(_costruisci, [(lang, c) for c in R.tutti], chunksize=4))
    errori = [(c["id"], e) for c, e in res if e]
    for i, e in errori[:20]:
        print("  ✗", i, e)
    assert not errori, f"{len(errori)} esercizi non validi"
    tutti = [c for c, _ in res]
    scrivi(R, tutti, scrivi_in)


FMT_ORDER = ["programma", "funzione", "output", "quiz"]


def scrivi(R, tutti, cartella):
    # come per Python: capitolo, livello, e dentro i tipi si alternano
    gruppi = {}
    for c in tutti:
        gruppi.setdefault((int(c["ch"]), DIFFS.index(c["diff"])), {}).setdefault(c["fmt"], []).append(c)
    ordinati = []
    for k in sorted(gruppi):
        liste = [gruppi[k][f] for f in FMT_ORDER if f in gruppi[k]]
        while any(liste):
            for l in liste:
                if l:
                    ordinati.append(l.pop(0))
    for c in ordinati:
        c["ch"] = int(c["ch"])
    os.makedirs(cartella, exist_ok=True)
    with open(os.path.join(cartella, "challenges.js"), "w") as fh:
        fh.write("// Generato da tools/build_lingue.py — non modificare a mano\n")
        fh.write("const CHAPTERS = " + json.dumps(R.capitoli, ensure_ascii=False) + ";\n")
        fh.write("const CHALLENGES = " + json.dumps(ordinati, ensure_ascii=False, separators=(",", ":")) + ";\n")
    from collections import Counter
    tab = Counter((c["ch"], c["fmt"]) for c in ordinati)
    for ch in sorted({c["ch"] for c in ordinati}):
        print(f"  {ch:2} {R.capitoli[str(ch)]:28} " + "  ".join(f"{f} {tab[(ch, f)]:3}" for f in FMT_ORDER))
    print(f"  TOTALE {R.lang}: {len(ordinati)}", dict(Counter(c["fmt"] for c in ordinati)))
