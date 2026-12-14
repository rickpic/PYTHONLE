# PYTHONLE — esegue il codice del giocatore sui test e nel terminale.
# Gira nel browser (Pyodide) e anche in tools/build.py, che lo usa per calcolare i risultati attesi.
import ast, builtins, difflib, inspect, io, json, linecache, os, random, shutil, sys, tempfile, traceback
from metrics import analyze
from linter import lint, traduci_sintassi

FILE = "soluzione.py"  # il nome che compare nei traceback, come in VS Code
CONSOLE = "<console>"


def _register(src, name=FILE):
    # così i traceback mostrano anche il testo delle righe, come quando si esegue un file vero
    linecache.cache[name] = (len(src), None, src.splitlines(True), name)


class AttesaInput(BaseException):
    """input() senza valori da leggere. BaseException: un try/except Exception del giocatore non la ferma."""


# Valori già scritti dall'utente nel terminale. Il programma viene rieseguito da capo a ogni input()
# con le risposte precedenti (stesso seme casuale), così non servono thread né memoria condivisa.
_QUEUE = []


def _input(prompt=""):
    prompt = str(prompt)
    sys.stdout.write(prompt)
    if not _QUEUE:
        raise AttesaInput(prompt)
    v = _QUEUE.pop(0)
    sys.stdout.write(v + "\n")
    return v


def _ns(name="__main__"):
    return {"__name__": name, "input": _input}


def _error(e, files=(FILE,)):
    """Descrive un'eccezione: messaggio breve, riga del codice del giocatore e traceback come nel terminale."""
    if isinstance(e, AttesaInput):
        return {"error": "input() nei test: i valori arrivano dai parametri", "etype": "InputNeiTest", "emsg": "", "line": None,
                "tb": "la funzione chiede input(), ma nei test i valori arrivano già dai parametri"}
    frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename in files]
    if isinstance(e, SyntaxError):
        line, short = e.lineno, f"SyntaxError: {e.msg}"
        tb = f'  File "{e.filename or FILE}", line {e.lineno}\n'
        if e.text:
            tb += "    " + e.text.rstrip("\n").lstrip() + "\n"
        tb += short
        return {"error": short + (f" (riga {line})" if line else ""), "etype": "SyntaxError", "emsg": e.msg, "line": line, "tb": tb}
    msg = str(e)
    if isinstance(e, RecursionError):
        msg = "troppa ricorsione (la funzione si richiama all'infinito o troppe volte)"
    line = frames[-1].lineno if frames else None
    tb = ["Traceback (most recent call last):"]
    for f in frames[-6:]:
        tb.append(f'  File "{f.filename}", line {f.lineno}, in {f.name}')
        if f.line:
            tb.append("    " + f.line.strip())
    tb.append(f"{type(e).__name__}{': ' + msg if msg else ''}")
    short = f"{type(e).__name__}{': ' + msg if msg else ''}" + (f" (riga {line})" if line else "")
    return {"error": short, "etype": type(e).__name__, "emsg": msg, "line": line, "tb": "\n".join(tb),
            "name": getattr(e, "name", None) if isinstance(e, (NameError, AttributeError)) else None}


def same(a, b):
    """Uguaglianza stretta: tupla ≠ lista, True ≠ 1; i float si confrontano con tolleranza."""
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, float) or isinstance(b, float):
        return isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) <= 1e-6 * max(1, abs(b))
    if type(a) is not type(b):
        return False
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return a == b


def unordered(a, b):
    if not isinstance(a, (list, tuple)) or type(a) is not type(b) or len(a) != len(b):
        return False
    rest = list(b)
    for x in a:
        i = next((i for i, y in enumerate(rest) if same(x, y)), None)
        if i is None:
            return False
        rest.pop(i)
    return True


_TPL = set()  # parole fisse del testo da stampare/restituire, prese dalla soluzione di riferimento


def parole_fisse(ref):
    """Le parole scritte dentro le f-string e i testi con spazi della soluzione (\"dice\" in f'{nome} dice {verso}'):
    sono il contorno della frase, non i dati. Se il giocatore ne cambia una, il ragionamento è comunque giusto."""
    import re
    out = set()
    try:
        tree = ast.parse(ref or "")
    except SyntaxError:
        return out
    for n in ast.walk(tree):
        if isinstance(n, ast.JoinedStr):
            for v in n.values:
                if isinstance(v, ast.Constant) and isinstance(v.value, str):
                    out.update(w.lower() for w in re.findall(r"[^\W\d_]+", v.value))
        elif isinstance(n, ast.Constant) and isinstance(n.value, str) and (" " in n.value.strip() or "{" in n.value or "%" in n.value):
            out.update(w.lower() for w in re.findall(r"[^\W\d_]+", re.sub(r"\{[^}]*\}|%\w", " ", n.value)))
    return out


def _tok(s):
    import re
    return re.findall(r"-?\d+(?:[.,]\d+)?|[^\W\d_]+", s.lower())


def quasi_uguali(exp, got):
    """Stesso testo a meno di maiuscole, punteggiatura e spazi, o di UNA parola fissa della frase.
    Restituisce None se diversi, altrimenti la spiegazione (stringa vuota se cambiano solo maiuscole/punteggiatura)."""
    e, g = _tok(exp), _tok(got)
    if not e:
        return None
    if e == g:
        return ""
    if len(e) == len(g) >= 2:
        diff = [(a, b) for a, b in zip(e, g) if a != b]
        if len(diff) == 1:
            a, b = diff[0]
            if a.isalpha() and b.isalpha() and a in _TPL:
                return f"il testo chiedeva «{a}», hai scritto «{b}»"
    if len(g) == len(e) - 1 or len(g) == len(e) + 1:  # una parola fissa in più o in meno
        lungo, corto = (e, g) if len(e) > len(g) else (g, e)
        for i in range(len(lungo)):
            if lungo[:i] + lungo[i + 1:] == corto and lungo[i].isalpha() and lungo[i] in _TPL | ({lungo[i]} if lungo is g else set()):
                return f"il testo chiedeva anche «{lungo[i]}»" if lungo is e else f"hai aggiunto «{lungo[i]}»"
    return None


def simile(got, exp, note, cmp=None):
    """Confronto tollerante: accetta le risposte giuste scritte in modo diverso e spiega cosa ha accettato."""
    if same(got, exp):
        return True
    if isinstance(exp, (list, tuple)) and isinstance(got, (list, tuple)) and len(got) == len(exp):
        n = []
        ok = unordered(list(got), list(exp)) if cmp == "unordered" else all(simile(a, b, n) for a, b in zip(got, exp))
        if ok:
            if type(got) is not type(exp):
                note.append(f"hai restituito {_tipo(got)} invece di {_tipo(exp)}: va bene lo stesso")
            note.extend(n)
            return True
        return False
    if isinstance(exp, (set, frozenset)) and isinstance(got, (list, tuple, set, frozenset)) and len(set(got)) == len(got) == len(exp):
        if set(got) == set(exp):
            note.append(f"hai restituito {_tipo(got)} invece di un insieme: va bene lo stesso")
            return True
    if isinstance(got, (set, frozenset)) and isinstance(exp, (list, tuple)) and cmp == "unordered" and len(got) == len(exp) and got == set(exp):
        note.append("hai restituito un insieme invece di una lista: va bene lo stesso")
        return True
    if isinstance(exp, dict) and isinstance(got, dict) and got.keys() == exp.keys():
        n = []
        if all(simile(got[k], exp[k], n) for k in exp):
            note.extend(n)
            return True
        return False
    if isinstance(exp, bool) and isinstance(got, int) and not isinstance(got, bool) and got in (0, 1) and bool(got) == exp:
        note.append(f"hai restituito {got} invece di {exp}: va bene lo stesso, ma per un sì/no è più chiaro True/False")
        return True
    if isinstance(exp, str) and isinstance(got, str) and got.strip() == exp.strip() and got != exp:
        note.append("c'erano spazi o a capo in più all'inizio o alla fine: li ho ignorati")
        return True
    if isinstance(exp, str) and isinstance(got, str):
        q = quasi_uguali(exp, got)
        if q is not None:
            note.append((q + ": va bene lo stesso") if q else "maiuscole, spazi o punteggiatura diversi dal testo: va bene lo stesso")
            return True
    if isinstance(exp, (int, float)) and not isinstance(exp, bool) and isinstance(got, str):
        try:
            if same(float(got.strip()), float(exp)):
                note.append(f"hai restituito la stringa {got!r} invece del numero {exp!r}: va bene lo stesso")
                return True
        except ValueError:
            pass
    if isinstance(exp, str) and isinstance(got, (int, float)) and not isinstance(got, bool) and exp.strip() in (str(got), repr(got)):
        note.append(f"hai restituito il numero {got!r} invece della stringa {exp!r}: va bene lo stesso")
        return True
    if isinstance(exp, float) and isinstance(got, (int, float)) and not isinstance(got, bool):
        dec = len(repr(exp).split(".")[1]) if "." in repr(exp) and "e" not in repr(exp) else None
        if dec is not None and dec <= 4 and round(got, dec) == exp:
            note.append(f"il risultato è giusto ma non arrotondato: {got!r} invece di {exp!r}")
            return True
    return False


TIPI = {"list": "una lista", "tuple": "una tupla", "dict": "un dizionario", "set": "un insieme", "str": "una stringa",
        "int": "un intero", "float": "un float", "bool": "un booleano", "NoneType": "None"}


def _tipo(x):
    return TIPI.get(type(x).__name__, type(x).__name__)


def why(got, exp, cmp=None):
    """Spiega in italiano perché il risultato è diverso da quello atteso."""
    if got is None and exp is not None:
        return "la funzione ha restituito None: forse manca il return (o hai usato print invece di return)"
    if type(got) is not type(exp) and not (isinstance(got, (int, float)) and isinstance(exp, (int, float)) and not isinstance(got, bool)):
        return f"hai restituito {_tipo(got)}, ma serve {_tipo(exp)}"
    if isinstance(exp, (list, tuple, str)):
        if len(got) != len(exp):
            return f"la lunghezza è {len(got)}, ma dovrebbe essere {len(exp)}"
        if cmp == "unordered":
            return "gli elementi non sono gli stessi (l'ordine non conta)"
        for i, (x, y) in enumerate(zip(got, exp)):
            if not same(x, y):
                return f"la prima differenza è in posizione {i}: c'è {x!r} invece di {y!r}"
    if isinstance(exp, dict):
        manca, extra = [k for k in exp if k not in got], [k for k in got if k not in exp]
        if manca:
            return f"mancano le chiavi {', '.join(map(repr, manca[:3]))}"
        if extra:
            return f"ci sono chiavi in più: {', '.join(map(repr, extra[:3]))}"
        k = next(k for k in exp if not same(got[k], exp[k]))
        return f"la chiave {k!r} vale {got[k]!r} invece di {exp[k]!r}"
    if isinstance(exp, set):
        return f"mancano {sorted(map(repr, exp - got))[:3] or 'nessuno'}, in più {sorted(map(repr, got - exp))[:3] or 'nessuno'}"
    return None


BASE = os.path.join(tempfile.gettempdir(), "pythonle")


def _files(files, nome):
    """Ricrea la cartella BASE/nome con i file indicati e la restituisce (test e terminale hanno cartelle separate)."""
    os.makedirs(BASE, exist_ok=True)
    os.chdir(BASE)  # non si può cancellare la cartella in cui ci si trova
    work = os.path.join(BASE, nome)
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work, exist_ok=True)
    for name, text in (files or {}).items():
        p = os.path.join(work, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as fh:
            fh.write(text)
    return work


DEFS = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Assign, ast.AnnAssign)


def _load(src):
    """Carica il file come un modulo importato. Se il codice fuori dalle funzioni si ferma
    (input(), chiamate di prova con errori, …), tiene solo le definizioni e lo dice."""
    ns = _ns("soluzione")
    old, sys.stdout = sys.stdout, io.StringIO()  # quello che stampa il programma principale non conta nei test
    _QUEUE.clear()
    try:
        exec(compile(src, FILE, "exec"), ns)
        return ns, None
    except SyntaxError:
        raise
    except BaseException as e:
        ns = _ns("soluzione")
        for node in ast.parse(src).body:
            if isinstance(node, DEFS):
                try:
                    exec(compile(ast.Module(body=[node], type_ignores=[]), FILE, "exec"), ns)
                except BaseException:
                    pass
        why = "chiede input()" if isinstance(e, AttesaInput) else f"si ferma con {type(e).__name__}"
        return ns, f"il codice fuori dalle funzioni {why}: per i test ho usato solo le tue funzioni e classi"
    finally:
        sys.stdout = old


def _norm(s):
    return s.lower().replace("_", "")


def _somiglia(name, cands):
    """Il nome dell'utente che corrisponde a quello cercato (contaVocali per conta_vocali, …)."""
    by = {}
    for c in cands:
        by.setdefault(_norm(c), c)
    if _norm(name) in by:
        return by[_norm(name)]
    m = difflib.get_close_matches(_norm(name), list(by), 1, 0.75)
    return by[m[0]] if m else None


def _user_defs(ns, classes):
    return [k for k, v in ns.items() if not k.startswith("__") and (isinstance(v, type) if classes else inspect.isfunction(v))
            and getattr(v, "__module__", None) == ns["__name__"]]


def _test_names(t):
    names, attrs = set(), set()
    for part in (t.get("setup"), t["code"]):
        if part:
            for n in ast.walk(ast.parse(part)):
                if isinstance(n, ast.Name):
                    names.add(n.id)
                elif isinstance(n, ast.Attribute):
                    attrs.add(n.attr)
    return names, attrs


def _alias(ns, aliases):
    for (kind, owner, name), target in aliases.items():
        if kind == "name" and target in ns:
            ns[name] = ns[target]
        elif kind == "attr" and isinstance(ns.get(owner), type):
            cls = ns[owner]
            stat = next((k.__dict__[target] for k in cls.__mro__ if target in k.__dict__), None)
            if stat is not None:
                setattr(cls, name, stat)
            else:
                setattr(cls, name, property(lambda self, t=target: getattr(self, t), lambda self, v, t=target: setattr(self, t, v)))


def run_one(src, t, aliases=None, notes=None):
    """Esegue un test e restituisce (valore, eccezione, stdout).
    Se il test usa un nome che non esiste ma ce n'è uno molto simile (contaVocali / conta_vocali,
    get_saldo / saldo), usa quello e lo annota in notes."""
    aliases = {} if aliases is None else aliases
    notes = [] if notes is None else notes
    names, attrs = _test_names(t)
    for _ in range(5):
        out, old = io.StringIO(), sys.stdout
        os.chdir(_files(t.get("files"), "test"))
        _register(src)
        try:
            ns, why = _load(src)
            if why and why not in notes:
                notes.append(why)
            _alias(ns, aliases)
            sys.stdout = out
            _QUEUE.clear()
            if t.get("setup"):
                exec(compile(t["setup"], "<test>", "exec"), ns)
            return eval(compile(t["code"], "<test>", "eval"), ns), None, out.getvalue()
        except NameError as e:
            err = e
            if e.name in names and e.name not in ns:
                cls = e.name[:1].isupper()
                m = _somiglia(e.name, _user_defs(ns, cls))
                if m is None:  # un solo candidato possibile: è quasi certamente quello
                    cand = [c for c in _user_defs(ns, cls) if c not in names]
                    m = cand[0] if len(cand) == 1 else None
                if m:
                    aliases[("name", None, e.name)] = m
                    notes.append(f"hai chiamato {'la classe' if cls else 'la funzione'} «{m}» invece di «{e.name}»: l'ho riconosciuta lo stesso")
                    continue
            return None, err, out.getvalue()
        except AttributeError as e:
            err = e
            obj = getattr(e, "obj", None)
            cls = obj if isinstance(obj, type) else type(obj)
            owner = next((k for k, v in ns.items() if v is cls), None) if obj is not None else None
            if owner and e.name in attrs and getattr(cls, "__module__", None) == ns["__name__"]:
                m = _somiglia(e.name, [a for a in dir(obj) if not a.startswith("__")])
                if m and ("attr", owner, e.name) not in aliases:
                    aliases[("attr", owner, e.name)] = m
                    notes.append(f"hai chiamato «{m}» quello che nel testo si chiama «{e.name}»: l'ho riconosciuto lo stesso")
                    continue
            return None, err, out.getvalue()
        except BaseException as e:
            return None, e, out.getvalue()
        finally:
            sys.stdout = old
            os.chdir(BASE)
    return None, err, ""


def _sollevata(e):
    """L'eccezione viene da un raise scritto dal giocatore (non da un errore nel codice)?"""
    fr = traceback.extract_tb(e.__traceback__)
    return bool(fr) and fr[-1].filename == FILE and (fr[-1].line or "").strip().startswith("raise")


def _ultima_riga(out):
    righe = [r.strip() for r in out.strip().splitlines() if r.strip()]
    return righe[-1] if righe else None


# ---- esercizi "programma": il codice legge con input() e stampa con print(); si confronta quello che stampa
class InputFiniti(Exception):
    pass


def con_dati(src, vars):
    """Esercizi con i dati in variabili: toglie dal programma le assegnazioni di prova in cima
    (n = 75 prima di qualsiasi uso di n), così valgono i valori del test. Le righe restano, vuote,
    perché i numeri di riga degli errori coincidano con l'editor."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return src
    lines = src.splitlines(True)
    usati = set()
    for s in tree.body:
        if (isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name)
                and s.targets[0].id in vars and s.targets[0].id not in usati):
            try:
                ast.literal_eval(s.value)
            except ValueError:
                break
            for i in range(s.lineno - 1, s.end_lineno):
                lines[i] = "\n"
            continue
        if not isinstance(s, (ast.Import, ast.ImportFrom)):
            break
    return "".join(lines)


def run_prog(src, t, seed=0):
    """Esegue il programma con le righe di input del test. Restituisce (stampato, eccezione).
    Il testo delle domande di input() non viene stampato, così si confrontano solo i risultati."""
    out, old = io.StringIO(), sys.stdout
    os.chdir(_files(t.get("files"), "test"))
    vars = {k: ast.literal_eval(v) for k, v in (t.get("vars") or {}).items()}
    if vars:
        src = con_dati(src, vars)
    _register(src)
    queue = [str(x) for x in t.get("stdin", [])]

    def inp(prompt=""):
        if not queue:
            raise InputFiniti("il programma chiede più input di quelli previsti dal test (ha già letto: "
                              + ", ".join(repr(x) for x in t.get("stdin", [])) + ")")
        return queue.pop(0)
    random.seed(seed)
    sys.stdout = out
    try:
        exec(compile(src, FILE, "exec"), {"__name__": "__main__", "input": inp, **vars})
        return out.getvalue(), None
    except SystemExit:
        return out.getvalue(), None
    except BaseException as e:
        return out.getvalue(), e
    finally:
        sys.stdout = old
        os.chdir(BASE)


def _righe(s):
    return [" ".join(r.split()) for r in s.strip().splitlines() if r.strip()]


def _parole(s):
    import re
    return re.findall(r"-?\d+(?:[.,]\d+)?|[^\W\d_]+", s.lower())


def _num(x):
    try:
        return float(x.replace(",", "."))
    except ValueError:
        return None


def _sottosequenza(piccola, grande, uguali):
    i = 0
    for g in grande:
        if i < len(piccola) and uguali(piccola[i], g):
            i += 1
    return i == len(piccola)


def _tok_uguali(e, g):
    a, b = _num(e), _num(g)
    if a is not None and b is not None:
        dec = len(e.replace(",", ".").split(".")[1]) if "." in e.replace(",", ".") else 0
        return abs(round(b, dec) - a) < 1e-9 or abs(a - b) <= 1e-6 * max(1, abs(a))
    return e == g


def confronta_output(got, exp):
    """Confronto tollerante dell'output di un programma: (giusto, nota o spiegazione)."""
    g, e = _righe(got), _righe(exp)
    if g == e:
        return True, None
    if [x.lower() for x in g] == [x.lower() for x in e]:
        return True, "maiuscole e minuscole diverse dal testo: va bene lo stesso"
    if e and _sottosequenza([x.lower() for x in e], [x.lower() for x in g], lambda a, b: a == b):
        return True, "hai stampato anche altre righe (per esempio le domande): va bene lo stesso"
    if len(g) == len(e) and e:
        def valore(x):
            try:
                return True, ast.literal_eval(x)
            except Exception:
                return False, None
        vv = [(valore(a), valore(b)) for a, b in zip(e, g)]
        if all(a == b or (va[0] and vb[0] and va[1] == vb[1]) for (a, b), (va, vb) in zip(zip(e, g), vv)):
            return True, None  # stessi valori (per esempio un insieme stampato in un altro ordine)
        q = [quasi_uguali(a, b) for a, b in zip(e, g)]
        if all(x is not None for x in q):
            spieg = [x for x in q if x]
            return True, ("; ".join(dict.fromkeys(spieg)) + ": va bene lo stesso") if spieg else "maiuscole, spazi o punteggiatura diversi dal testo: va bene lo stesso"
    pe, pg = _parole(exp), _parole(got)
    if pe and _sottosequenza(pe, pg, _tok_uguali):
        return True, "i valori sono giusti, ma il testo intorno è scritto in modo diverso: va bene lo stesso"
    if not g:
        return False, "il programma non ha stampato niente"
    for i, (a, b) in enumerate(zip(e, g)):
        if a.lower() != b.lower():
            return False, f"la riga {i + 1} dovrebbe essere {a!r}, invece è {b!r}"
    if len(g) < len(e):
        return False, f"mancano delle righe: dovrebbero essere {len(e)}, ne hai stampate {len(g)}"
    return False, f"ci sono righe in più: dovrebbero essere {len(e)}, ne hai stampate {len(g)}"


def check_prog(src, t):
    out, err = run_prog(src, t)
    r = {"out": out[-1500:], "got": out.rstrip("\n")[-1500:] or "(niente)"}
    if err is not None and not isinstance(err, InputFiniti):
        return {**r, "ok": False, **_error(err)}
    if isinstance(err, InputFiniti):
        return {**r, "ok": False, "why": str(err)}
    global _TPL
    _TPL = parole_fisse(t.get("ref"))
    ok, nota = confronta_output(out, t["expected"])
    if ok:
        return {**r, "ok": True, **({"note": [nota]} if nota else {})}
    return {**r, "ok": False, "why": nota}


def _con_stampe(got, exp, out, note):
    """Il risultato ha None dove servivano dei valori, e quei valori sono stati stampati (print invece di return):
    mette al posto di ogni None la riga stampata corrispondente e riconfronta."""
    righe = [r for r in out.rstrip("\n").split("\n")]

    def ha_none(x):
        return x is None or (isinstance(x, (list, tuple)) and any(ha_none(y) for y in x)) or (isinstance(x, dict) and any(ha_none(y) for y in x.values()))

    if not ha_none(got) or ha_none(exp):
        return False
    it = iter(righe)

    def converti(riga, e):
        if isinstance(e, str):
            return riga
        try:
            return ast.literal_eval(riga.strip())
        except Exception:
            return riga

    def metti(x, e):
        if x is None:
            r = next(it, None)
            return None if r is None else converti(r, e)
        if isinstance(x, (list, tuple)) and isinstance(e, (list, tuple)) and len(x) == len(e):
            return type(x)(metti(a, b) for a, b in zip(x, e))
        if isinstance(x, dict) and isinstance(e, dict):
            return {k: metti(v, e.get(k)) for k, v in x.items()}
        return x

    nuovo = metti(got, exp)
    if nuovo is None and got is None and len(righe) > 1:  # una sola chiamata che stampa più righe
        nuovo = "\n".join(righe) if isinstance(exp, str) else nuovo
    if nuovo is None:
        return False
    if same(nuovo, exp) or simile(nuovo, exp, note):
        note.insert(0, repr(nuovo))  # il valore ricostruito, da mostrare al posto di None
        return True
    return False


def check(src, t, aliases=None, notes=None):
    if "stdin" in t:
        res = check_prog(src, t)
        return res, res.get("out", "")
    global _TPL
    _TPL = parole_fisse(t.get("ref"))
    got, err, out = run_one(src, t, aliases, notes)
    r = {"out": out[-1500:]} if out else {}
    if t.get("raises"):
        exc = getattr(builtins, t["raises"], Exception)
        if err is not None and isinstance(err, exc) and not isinstance(err, SyntaxError):
            return {**r, "ok": True, "got": f"solleva {type(err).__name__}"}, out
        if err is not None and isinstance(err, Exception) and _sollevata(err):
            return {**r, "ok": True, "got": f"solleva {type(err).__name__}",
                    "note": [f"il testo chiedeva {t['raises']}, hai sollevato {type(err).__name__}: va bene lo stesso"]}, out
        if err is not None:
            return {**r, "ok": False, **_error(err)}, out
        return {**r, "ok": False, "got": repr(got), "why": "doveva sollevare un'eccezione, invece ha restituito un valore"}, out
    if err is not None:
        return {**r, "ok": False, **_error(err)}, out
    exp = ast.literal_eval(t["expected"])
    ok = unordered(got, exp) if t.get("cmp") == "unordered" else same(got, exp)
    rep = repr(got)
    res = {**r, "ok": ok, "got": rep if len(rep) < 400 else rep[:399] + "…"}
    if not ok:
        note = []
        if simile(got, exp, note, t.get("cmp")):
            res.update(ok=True, note=list(dict.fromkeys(note)))
        elif out and _con_stampe(got, exp, out, note):
            res.update(ok=True, got=note[0] + "  (stampato, non restituito)", note=["hai stampato il risultato con print invece di restituirlo con return: lo accetto, "
                                               "ma ricorda che con return il valore si può riusare"] + list(dict.fromkeys(note[1:])))
        else:
            try:
                w = why(got, exp, t.get("cmp"))
            except Exception:
                w = None
            if w:
                res["why"] = w
    return res, out


def measure(src, fn="", ret=True):
    probs = lint(src, fn or None, bool(ret))
    try:
        m = analyze(src)
    except SyntaxError:
        m = {"syntax": next((p["msg"] for p in probs if p.get("syntax")), "errore di sintassi")}
    m["problems"] = probs
    return json.dumps(m)


def run_tests(src, tests_json):
    tests = json.loads(tests_json)
    try:
        compile(src, FILE, "exec")
        m = analyze(src)
    except SyntaxError as e:
        d = _error(e)
        d["hint"] = traduci_sintassi(e.msg)
        return json.dumps(d)
    if m["banned"]:
        return json.dumps({"error": "Non puoi usare: " + ", ".join(m["banned"])})
    aliases, notes = {}, []
    res = [check(src, t, aliases, notes)[0] for t in tests]
    return json.dumps({"results": res, "metrics": m, "notes": notes})


# ---- Terminale: esegue il file come "python soluzione.py" e poi valuta righe nello stesso namespace (>>>)
REPL = _ns()
REPL_DIR = None


def _capture(fn, files=(FILE,)):
    out, old = io.StringIO(), sys.stdout
    sys.stdout = out
    try:
        val = fn()
        return {"out": out.getvalue(), "val": val}
    except AttesaInput as e:
        return {"out": out.getvalue(), "need_input": True}
    except SystemExit as e:
        return {"out": out.getvalue(), "exit": str(e.code) if e.code not in (None, 0) else None}
    except BaseException as e:
        return {"out": out.getvalue(), **_error(e, files)}
    finally:
        sys.stdout = old


def run_script(src, files_json="{}", inputs_json="[]", seed=0):
    """Esegue il file. inputs_json: le risposte già date a input(); se ne serve un'altra restituisce need_input."""
    global REPL, REPL_DIR
    REPL = _ns()
    REPL_DIR = _files(json.loads(files_json), "terminale")
    os.chdir(REPL_DIR)
    _register(src)
    _QUEUE[:] = json.loads(inputs_json)
    random.seed(seed)
    r = _capture(lambda: exec(compile(src, FILE, "exec"), REPL))
    r.pop("val", None)
    if r.get("etype") == "SyntaxError":
        r["hint"] = traduci_sintassi(r["emsg"])
    # cosa ha definito il programma: serve per suggerire come provarlo
    r["defs"] = [k for k, v in REPL.items() if not k.startswith("_") and k != "input" and (callable(v) or isinstance(v, type))]
    return json.dumps(r)


def repl(line, inputs_json="[]"):
    if REPL_DIR and os.path.isdir(REPL_DIR):
        os.chdir(REPL_DIR)
    _register(line, CONSOLE)
    _QUEUE[:] = json.loads(inputs_json)

    def go():
        try:
            code = compile(line, CONSOLE, "eval")
        except SyntaxError:
            exec(compile(line, CONSOLE, "exec"), REPL)
            return None
        v = eval(code, REPL)
        return None if v is None else repr(v)
    r = _capture(go, (FILE, CONSOLE))
    if r.get("etype") == "SyntaxError":
        r["hint"] = traduci_sintassi(r["emsg"])
    return json.dumps(r)


# ---- IntelliSense con Jedi (se disponibile): completamenti, firme e documentazione
def _jedi(src):
    import jedi
    return jedi.Script(src, path=FILE)


def complete(src, line, col):
    try:
        out = []
        for c in _jedi(src).complete(line, col)[:80]:
            if c.name.startswith("__") and not c.name.endswith("__init__"):
                continue
            out.append({"label": c.name, "kind": c.type, "detail": c.description})
        return json.dumps(out)
    except Exception:
        return "[]"


def signature(src, line, col):
    try:
        sigs = _jedi(src).get_signatures(line, col)
        return json.dumps([{"label": s.to_string(), "params": [p.to_string() for p in s.params], "index": s.index,
                            "doc": (s.docstring(raw=True) or "")[:600]} for s in sigs[:1]])
    except Exception:
        return "[]"


def hover(src, line, col):
    try:
        for n in _jedi(src).help(line, col)[:1]:
            doc = n.docstring() or ""
            if doc:
                return json.dumps({"doc": doc[:1200], "type": n.type})
        return "{}"
    except Exception:
        return "{}"


# ---- Esami del prof. Bottoni: i test ufficiali (grade.py + testlib.py) eseguiti così come sono sul codice del giocatore
def _err_b(e, d):
    r = _error(e, (os.path.join(d, "program.py"),))
    for k in ("tb", "error"):
        if r.get(k):
            r[k] = r[k].replace(d + os.sep, "")
    return r


def run_bottoni(src, grade, testlib, files_json, tests_json, cartella):
    import importlib, shutil, contextlib
    files, tests = json.loads(files_json), json.loads(tests_json)
    d = os.path.join(BASE, "_bottoni", cartella)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d, exist_ok=True)
    for nome, testo in files.items():
        p = os.path.join(d, nome)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(testo)
    # program.py è il codice del giocatore, con i dati anagrafici che grade.py controlla
    with open(os.path.join(d, "program.py"), "w", encoding="utf-8") as f:
        f.write(src)
    with open(os.path.join(d, "grade.py"), "w", encoding="utf-8") as f:
        f.write(grade)
    with open(os.path.join(d, "testlib.py"), "w", encoding="utf-8") as f:
        f.write(testlib)
    for m in ("program", "grade", "testlib"):
        sys.modules.pop(m, None)
    vecchio = os.getcwd()
    os.chdir(d)
    sys.path.insert(0, d)
    res = []
    try:
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                g = importlib.import_module("grade")
        except SyntaxError as e:
            return json.dumps({**_err_b(e, d), "out": out.getvalue()})
        except BaseException as e:
            return json.dumps({**_err_b(e, d), "out": out.getvalue()})
        tl = sys.modules["testlib"]
        for nome in tests:
            fn = getattr(g, nome, None)
            out = io.StringIO()
            r = {"test": nome}
            try:
                with contextlib.redirect_stdout(out):
                    v = fn()
                r.update(ok=bool(v), punti=v if isinstance(v, (int, float)) else 0)
            except tl.NotImplemented:
                r.update(ok=False, punti=0, why="la funzione restituisce None: non è ancora implementata (manca il return?)")
            except AssertionError as e:
                r.update(ok=False, punti=0, why=str(e).strip() or "il controllo del test non è passato")
            except BaseException as e:
                r.update(ok=False, punti=0, **_err_b(e, d))
            r["out"] = out.getvalue()[-3000:]
            res.append(r)
    finally:
        os.chdir(vecchio)
        if d in sys.path:
            sys.path.remove(d)
    return json.dumps({"results": res})
