# PYTHONLE — costruisce challenges.js da tutte le sfide in tools/sfide/.
# Per ogni esercizio esegue la soluzione di riferimento sui test (risultati attesi sempre corretti),
# controlla che il codice iniziale NON passi i test e calcola il par in token.
# Uso:  python3 tools/build.py
import ast, copy, io, json, os, random, sys, importlib, contextlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from metrics import analyze
from analisi import Analisi
from linter import lint
import harness
import senza_def

sys.modules.setdefault("build", sys.modules[__name__])  # i moduli in sfide/ fanno "from build import …"

CHAPTERS = {
    2: "Numeri e stringhe", 3: "Decisioni", 4: "Cicli", 5: "Funzioni", 6: "Liste e tabelle",
    7: "File ed eccezioni", 8: "Insiemi e dizionari", 9: "Oggetti e classi", 10: "Ereditarietà",
    11: "Ricorsione", 12: "Ordinamento e ricerca", 13: "Sfide extra",
}
DIFFS = ["facile", "medio", "difficile", "boss"]
ALL, IDS, QSEEN = [], set(), set()


def rng(seed):
    return random.Random(str(seed))


class T:
    """Un test: argomenti della funzione, oppure codice libero (setup + espressione)."""
    def __init__(self, *args, files=None, setup=None, code=None, cmp=None, anyexc=False, kw=None):
        self.args, self.files, self.setup, self.code, self.cmp, self.anyexc, self.kw = args, files, setup, code, cmp, anyexc, kw or {}


def ts(*xs):
    """Scorciatoia: ts((1, 2), 3, T(...)) → [T(1, 2), T(3), T(...)]."""
    return [x if isinstance(x, T) else T(*x) if isinstance(x, tuple) else T(x) for x in xs]


def _main_name(ref):
    tree = ast.parse(ref)
    defs = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
    return defs[-1].name


def _stub(node, main):
    node = copy.deepcopy(node)
    node.decorator_list = []
    if isinstance(node, ast.FunctionDef):
        node.body = [ast.Pass()]
        s = ast.unparse(node)
        return s.replace("    pass", "    # scrivi qui la tua soluzione\n    pass") if main else s
    meths = []
    for m in node.body:
        if isinstance(m, ast.FunctionDef):
            m.body = [ast.Pass()]
            meths.append(m)
    keep = [m for m in node.body if isinstance(m, ast.Assign)]
    node.body = keep + meths or [ast.Pass()]
    return ast.unparse(node)


def _starter(ref, fn):
    """Lo scheletro: tutte le funzioni e classi di primo livello, con il corpo sostituito da pass."""
    tree = ast.parse(ref)
    defs = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
    return "\n\n\n".join(_stub(n, n.name == fn) for n in defs) + "\n"


def C(id, title, ch, diff, text, ref, tests, hidden=(), fn=None, starter=None, note=None, req=None):
    assert id not in IDS, id
    assert diff in DIFFS and ch in CHAPTERS, id
    IDS.add(id)
    fn = fn or _main_name(ref)
    ALL.append(dict(kind="code", id=id, title=title, ch=ch, diff=diff, text=text.strip(), ref=ref.strip() + "\n",
                    fn=fn, starter=starter, tests=list(tests), hidden=list(hidden), note=note, req=req))


def P(id, title, ch, diff, text, ref, tests, hidden=(), files=None, starter=None):
    """Esercizio "programma": legge con input() e stampa con print(). tests: liste di righe di input
    (oppure dict {"stdin": [...], "files": {...}}). L'output atteso si ricava eseguendo la soluzione."""
    assert id not in IDS, id
    assert diff in DIFFS and ch in CHAPTERS, id
    IDS.add(id)
    def spec(x):
        d = dict(x) if isinstance(x, dict) else {"stdin": list(x)}
        d["stdin"] = [str(v) for v in d.get("stdin", [])]
        if files and "files" not in d:
            d["files"] = files
        return d
    ALL.append(dict(kind="code", fmt="programma", id=id, title=title, ch=ch, diff=diff, text=text.strip(), ref=ref.strip() + "\n",
                    fn=None, starter=starter or "# scrivi qui il programma: leggi i dati con input() e stampa i risultati con print()\n",
                    tests=[spec(x) for x in tests], hidden=[spec(x) for x in hidden], note=None, req=None))


OSEEN = set()


def O(id, title, ch, diff, snippet, explain, files=None):
    """Esercizio "che cosa stampa": si scrive l'output esatto del frammento."""
    snippet = snippet.strip("\n")
    if snippet in OSEEN:
        return
    assert id not in IDS, id
    OSEEN.add(snippet)
    IDS.add(id)
    out = output_of(snippet)
    assert not out.startswith("Errore:"), (id, out)
    ALL.append(dict(kind="output", fmt="output", id=id, title=title, ch=ch, diff=diff, text="Che cosa stampa questo codice? Scrivi l'output esatto, riga per riga.",
                    snippet=snippet, answer=out, explain=explain.strip()))


def Q(id, title, ch, diff, question, options, answer, explain, snippet=None):
    """Domanda a risposta multipla. answer è il testo dell'opzione corretta."""
    assert id not in IDS, id
    firma = (question, snippet)
    if firma in QSEEN:  # due istanze casuali identiche: ne teniamo una
        return
    QSEEN.add(firma)
    IDS.add(id)
    opts = list(dict.fromkeys(str(o) for o in options))
    assert str(answer) in opts and len(opts) >= 2, (id, opts, answer)
    r = rng(id)
    r.shuffle(opts)
    ALL.append(dict(kind="quiz", id=id, title=title, ch=ch, diff=diff, text=question.strip(),
                    snippet=snippet.strip("\n") if snippet else None, options=opts, answer=opts.index(str(answer)),
                    explain=explain.strip()))


def output_of(snippet):
    """Cosa stampa davvero uno snippet (o l'errore che solleva)."""
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            exec(snippet, {"__name__": "__main__"})
    except Exception as e:
        return f"Errore: {type(e).__name__}"
    return out.getvalue().rstrip("\n")


# ---------------------------------------------------------------- costruzione
def _test(c, t):
    code = t.code or f"{c['fn']}({', '.join([repr(a) for a in t.args] + [f'{k}={v!r}' for k, v in t.kw.items()])})"
    spec = {"code": code}
    if t.setup:
        spec["setup"] = t.setup
    if t.files:
        spec["files"] = t.files
    if t.cmp:
        spec["cmp"] = t.cmp
    got, err, _ = harness.run_one(c["ref"], spec)
    if err is not None:
        spec["raises"] = "Exception" if t.anyexc else type(err).__name__
    else:
        rep = repr(got)
        back = ast.literal_eval(rep)
        assert harness.same(back, got), (c["id"], rep)
        spec["expected"] = rep
    return spec


def build_prog(c):
    for t in c["tests"] + c["hidden"]:
        out, err = harness.run_prog(c["ref"], t)
        assert err is None, (c["id"], t, err)
        t["expected"] = out.rstrip("\n")
        assert t["expected"] or t.get("vars"), (c["id"], "la soluzione non stampa niente")
    for t in c["tests"]:
        if t.get("vars"):
            t["show"] = "\n".join(f"{k} = {v}" for k, v in t["vars"].items())
        else:
            t["show"] = "input: " + (" · ".join(t["stdin"]) if t["stdin"] else "(nessuno)")
        t["want"] = t["expected"]
    every = c["tests"] + c["hidden"]
    for t in every:
        r, _ = harness.check(c["ref"], t)
        assert r["ok"], (c["id"], t, r)
    assert not all(harness.check(c["starter"], t)[0]["ok"] for t in every), ("il codice iniziale passa già i test", c["id"])
    m = analyze(c["ref"])
    assert not m["banned"], c["id"]
    c["par"] = m["tokens"]
    c["sig"] = "programma: input() → print()"
    probs = [p["msg"] for p in lint(c["ref"]) if p["sev"] in ("error", "warning")]
    assert not probs, (c["id"], probs)
    for k in ("note", "req"):
        c.pop(k, None)


def build_code(c):
    if c.get("fmt") == "programma":
        return build_prog(c)
    c["tests"] = [_test(c, t) for t in c["tests"]]
    c["hidden"] = [_test(c, t) for t in c["hidden"]]
    for t in c["tests"]:
        t["show"] = ((t["setup"] + "\n") if t.get("setup") else "") + t["code"]
        t["want"] = f"solleva {t['raises'] if t['raises'] != 'Exception' else 'un’eccezione'}" if "raises" in t else t["expected"]
    every = c["tests"] + c["hidden"]
    for t in every:
        r, _ = harness.check(c["ref"], t)
        assert r["ok"], (c["id"], t, r)
    c["starter"] = c["starter"] or _starter(c["ref"], c["fn"])
    bad = [harness.check(c["starter"], t)[0]["ok"] for t in every]
    assert not all(bad), ("il codice iniziale passa già i test", c["id"])
    m = analyze(c["ref"])
    assert not m["banned"], c["id"]
    c["par"] = m["tokens"]
    fdef = next((n for n in ast.parse(c["ref"]).body if isinstance(n, ast.FunctionDef) and n.name == c["fn"]), None)
    if fdef is not None and Analisi.ret_type(fdef) == "NoneType":
        c["inplace"] = True  # modifica la lista o scrive un file: il return non serve
    # nessuna segnalazione sulla soluzione di riferimento: l'analisi non deve dare falsi allarmi
    probs = [p["msg"] for p in lint(c["ref"], c["fn"], not c.get("inplace")) if p["sev"] in ("error", "warning")]
    assert not probs, (c["id"], probs)
    first = c["starter"].splitlines()[0].rstrip(":")
    c["sig"] = first
    for k in ("note", "req"):
        if c[k] is None:
            del c[k]
    for k in c.get("req") or []:
        assert k in {f["key"] for f in m["features"]}, (c["id"], "la soluzione di riferimento non usa", k)


FMT_ORDER = ["programma", "funzione", "output", "quiz"]
# capitoli in cui la funzione è l'argomento stesso: lì gli esercizi restano "scrivi la funzione"
CAP_FUNZIONI = {"5", "9", "10", "11"}


def senza_funzioni():
    """Negli altri capitoli gli esercizi funzione diventano programmi senza def (dati in variabili, risultato con print)."""
    fatti = scartati = 0
    for i, c in enumerate(ALL):
        if c["kind"] != "code" or c.get("fmt", "funzione") != "funzione" or c["ch"] in CAP_FUNZIONI:
            continue
        new = senza_def.converti(c)
        ok = new is not None
        if ok:
            for t in new["tests"] + new["hidden"]:
                orig = ast.literal_eval(t.pop("orig"))
                if isinstance(orig, (set, frozenset)) or new.get("cmp"):
                    ok = False  # l'ordine di stampa di un insieme non è garantito
                    continue
                out, err = harness.run_prog(new["ref"], t)
                # una coppia restituita diventa print(a, b): si stampano i valori separati da spazio
                atteso = {str(orig)} | ({" ".join(map(str, orig))} if isinstance(orig, tuple) else set())
                if err is not None or out.rstrip("\n") not in atteso:
                    ok = False
        if not ok:
            scartati += 1
            continue
        new.pop("cmp", None)
        try:
            build_prog(new)
        except AssertionError as e:
            print("  non convertito", c["id"], str(e)[:120])
            scartati += 1
            continue
        IDS.add(new["id"])
        ALL[i] = new
        fatti += 1
    print(f"senza def: {fatti} convertiti, {scartati} restano funzioni")
# capitoli in cui la funzione è l'argomento stesso: lì gli esercizi restano "scrivi la funzione"
CAP_FUNZIONI = {"5", "9", "10", "11"}


def senza_funzioni():
    """Negli altri capitoli gli esercizi funzione diventano programmi senza def (dati in variabili, risultato con print)."""
    fatti = scartati = 0
    for i, c in enumerate(ALL):
        if c["kind"] != "code" or c.get("fmt", "funzione") != "funzione" or c["ch"] in CAP_FUNZIONI:
            continue
        new = senza_def.converti(c)
        ok = new is not None
        if ok:
            for t in new["tests"] + new["hidden"]:
                orig = ast.literal_eval(t.pop("orig"))
                if isinstance(orig, (set, frozenset)) or new.get("cmp"):
                    ok = False  # l'ordine di stampa di un insieme non è garantito
                    continue
                out, err = harness.run_prog(new["ref"], t)
                # una coppia restituita diventa print(a, b): si stampano i valori separati da spazio
                atteso = {str(orig)} | ({" ".join(map(str, orig))} if isinstance(orig, tuple) else set())
                if err is not None or out.rstrip("\n") not in atteso:
                    ok = False
        if not ok:
            scartati += 1
            continue
        new.pop("cmp", None)
        try:
            build_prog(new)
        except AssertionError as e:
            print("  non convertito", c["id"], str(e)[:120])
            scartati += 1
            continue
        IDS.add(new["id"])
        ALL[i] = new
        fatti += 1
    print(f"senza def: {fatti} convertiti, {scartati} restano funzioni")
# quanti esercizi derivati per tipo (scelti a rotazione tra capitoli e livelli)
N_FIX, N_GAP = 460, 460


def main():
    mods = sorted(f[:-3] for f in os.listdir(os.path.join(os.path.dirname(__file__), "sfide")) if f.endswith(".py") and not f.startswith("_"))
    for m in mods:
        importlib.import_module("sfide." + m)
    for c in list(ALL):
        if c["kind"] == "code":
            build_code(c)
    senza_funzioni()
    # ordine dell'allenamento: capitolo, poi difficoltà, poi prima il codice e poi i quiz
    for c in ALL:
        c.setdefault("fmt", "quiz" if c["kind"] == "quiz" else "funzione")
    # ordine dell'allenamento: capitolo e livello; dentro, i tipi si alternano (funzione, programma, correggi, …)
    # così scorrendo con "Successiva" non si fanno mai dieci esercizi uguali di fila
    gruppi = {}
    for c in ALL:
        gruppi.setdefault((c["ch"], DIFFS.index(c["diff"])), {}).setdefault(c["fmt"], []).append(c)
    ordinati = []
    for k in sorted(gruppi):
        code = [gruppi[k][f] for f in FMT_ORDER if f in gruppi[k]]
        while any(code):
            for lst in code:
                if lst:
                    ordinati.append(lst.pop(0))
    ALL[:] = ordinati
    with open(os.path.join(ROOT, "challenges.js"), "w") as fh:
        fh.write("// Generato da tools/build.py — non modificare a mano\n")
        fh.write("const CHAPTERS = " + json.dumps(CHAPTERS, ensure_ascii=False) + ";\n")
        fh.write("const CHALLENGES = " + json.dumps(ALL, ensure_ascii=False, separators=(",", ":")) + ";\n")
    tab = {}
    for c in ALL:
        k = (c["ch"], c["fmt"])
        tab.setdefault(k, {d: 0 for d in DIFFS})[c["diff"]] += 1
    for (ch, kind), d in sorted(tab.items()):
        print(f"{ch:2} {CHAPTERS[ch]:22} {kind:9} " + "  ".join(f"{k[:4]} {v:3}" for k, v in d.items()) + f"  = {sum(d.values())}")
    from collections import Counter
    print(f"TOTALE {len(ALL)} sfide:", dict(Counter(c["fmt"] for c in ALL)))


if __name__ == "__main__":
    main()
