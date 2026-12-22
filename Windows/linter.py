# PYTHONLE — segnalazioni mentre scrivi, come in VS Code: errori di sintassi, pyflakes
# (lo stesso motore di Flake8) e alcuni controlli in più tipici di Pylance/Pylint. Messaggi in italiano.
import ast, builtins, difflib, os, re, sys
from analisi import analizza

# pyflakes è incluso nella cartella vendor/ (licenza MIT)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))

FILE = "soluzione.py"
BUILTIN_NAMES = {"list", "dict", "str", "int", "float", "set", "tuple", "sum", "max", "min", "len", "input",
                 "print", "id", "type", "range", "sorted", "open", "map", "filter", "zip", "abs", "round", "any", "all", "bool", "iter", "next"}

# ---------------------------------------------------------------- errori di sintassi
SYNTAX = [
    (r"^invalid syntax\. Maybe you meant '==' or ':=' instead of '='\?$", "sintassi non valida: forse volevi '==' (confronto) invece di '=' (assegnamento)?"),
    (r"^invalid syntax\. Perhaps you forgot a comma\?$", "sintassi non valida: forse manca una virgola?"),
    (r"^invalid syntax$", "sintassi non valida"),
    (r"^expected ':'$", "manca ':' alla fine della riga"),
    (r"^expected an indented block after '(.+)' statement on line (\d+)$", r"dopo l'istruzione '\1' della riga \2 serve un blocco indentato"),
    (r"^expected an indented block after function definition on line (\d+)$", r"dopo la definizione di funzione della riga \1 serve un blocco indentato (anche solo 'pass')"),
    (r"^expected an indented block after class definition on line (\d+)$", r"dopo la definizione di classe della riga \1 serve un blocco indentato"),
    (r"^expected an indented block.*$", "qui serve un blocco indentato"),
    (r"^unexpected indent$", "indentazione inattesa: questa riga è più a destra del dovuto"),
    (r"^unindent does not match any outer indentation level$", "l'indentazione di questa riga non corrisponde a nessun blocco esterno"),
    (r"^unterminated string literal.*$", "stringa non chiusa: manca la virgoletta finale"),
    (r"^unterminated triple-quoted string literal.*$", "stringa tra tripli apici non chiusa"),
    (r"^'(.)' was never closed$", r"la parentesi '\1' non viene mai chiusa"),
    (r"^unmatched '(.)'$", r"'\1' chiude una parentesi che non è mai stata aperta"),
    (r"^closing parenthesis '(.)' does not match opening parenthesis '(.)'.*$", r"la parentesi '\1' non corrisponde a '\2'"),
    (r"^'return' outside function$", "'return' fuori da una funzione"),
    (r"^'break' outside loop$", "'break' fuori da un ciclo"),
    (r"^'continue' not properly in loop$", "'continue' fuori da un ciclo"),
    (r"^cannot assign to (.+) here\. Maybe you meant '==' instead of '='\?$", r"non puoi assegnare a \1: forse volevi '=='?"),
    (r"^cannot assign to (.+)$", r"non puoi assegnare un valore a \1"),
    (r"^invalid decimal literal$", "numero scritto male (un nome non può iniziare con una cifra)"),
    (r"^unexpected EOF while parsing$", "il file finisce mentre manca ancora qualcosa"),
    (r"^Missing parentheses in call to 'print'.*$", "mancano le parentesi: in Python 3 si scrive print(...)"),
    (r"^inconsistent use of tabs and spaces in indentation$", "indentazione che mescola tab e spazi"),
    (r"^positional argument follows keyword argument$", "un argomento posizionale non può venire dopo uno con nome"),
    (r"^non-default argument follows default argument$|^parameter without a default follows parameter with a default$", "un parametro senza valore di default non può venire dopo uno che ce l'ha"),
    (r"^f-string: (.+)$", r"f-string non valida: \1"),
]


def traduci_sintassi(msg):
    for pat, rep in SYNTAX:
        if re.match(pat, msg):
            return re.sub(pat, rep, msg)
    return msg


# ---------------------------------------------------------------- messaggi di pyflakes in italiano
def traduci_flakes(m):
    k, a = type(m).__name__, m.message_args
    T = {
        "UndefinedName": ("error", "il nome {0!r} non è definito"),
        "UndefinedLocal": ("error", "la variabile locale {0!r} viene usata prima di essere assegnata"),
        "UnusedVariable": ("hint", "la variabile {0!r} riceve un valore che non viene mai usato"),
        "UnusedImport": ("hint", "{0!r} è importato ma non viene usato"),
        "UnusedIndirectAssignment": ("hint", "{0!r} è dichiarata ma non viene usata"),
        "RedefinedWhileUnused": ("warning", "{0!r} viene ridefinito (quello della riga {1} non è mai stato usato)"),
        "DuplicateArgument": ("error", "il parametro {0!r} è ripetuto"),
        "MultiValueRepeatedKeyLiteral": ("warning", "la chiave {0!r} è ripetuta nel dizionario: vale solo l'ultima"),
        "ReturnOutsideFunction": ("error", "'return' fuori da una funzione"),
        "YieldOutsideFunction": ("error", "'yield' fuori da una funzione"),
        "ContinueOutsideLoop": ("error", "'continue' fuori da un ciclo"),
        "BreakOutsideLoop": ("error", "'break' fuori da un ciclo"),
        "DefaultExceptNotLast": ("error", "un 'except:' generico deve essere l'ultimo"),
        "TwoStarredExpressions": ("error", "due espressioni con * nello stesso assegnamento"),
        "IfTuple": ("warning", "la condizione è una tupla non vuota, quindi è sempre vera"),
        "AssertTuple": ("warning", "assert su una tupla non vuota: è sempre vero"),
        "IsLiteral": ("warning", "usa '==' per confrontare con un valore letterale, non 'is'"),
        "FStringMissingPlaceholders": ("warning", "f-string senza segnaposto {{…}}: la 'f' è inutile"),
        "RaiseNotImplemented": ("warning", "si solleva NotImplementedError, non NotImplemented"),
        "ImportStarUsed": ("warning", "'from {0} import *' rende impossibile capire da dove vengono i nomi"),
        "StringDotFormatMissingArgument": ("error", "format: manca l'argomento {0}"),
        "StringDotFormatExtraPositionalArguments": ("warning", "format: argomenti posizionali in più"),
        "PercentFormatPositionalCountMismatch": ("error", "formattazione con %: numero di valori sbagliato"),
    }
    if k not in T:
        return "warning", m.message % m.message_args
    sev, txt = T[k]
    args = a if isinstance(a, tuple) else (a,)
    try:
        return sev, txt.format(*args)
    except (IndexError, KeyError):
        return sev, m.message % m.message_args


# ---------------------------------------------------------------- controlli in più (Pylance/Pylint)
def _span(node):
    return dict(line=node.lineno, col=node.col_offset + 1,
                endLine=getattr(node, "end_lineno", node.lineno) or node.lineno,
                endCol=(getattr(node, "end_col_offset", None) or node.col_offset + 1) + 1)


def extra(tree):
    out = []
    add = lambda node, sev, msg, **kw: out.append({**_span(node), "sev": sev, "msg": msg, **kw})
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}

    for node in ast.walk(tree):
        # codice irraggiungibile dopo return/raise/break/continue (VS Code lo mostra sbiadito)
        for field in ("body", "orelse", "finalbody"):
            block = getattr(node, field, None)
            if isinstance(block, list):
                for i, st in enumerate(block[:-1]):
                    if isinstance(st, (ast.Return, ast.Raise, ast.Break, ast.Continue)):
                        first, last = block[i + 1], block[-1]
                        out.append({"line": first.lineno, "col": 1, "endLine": last.end_lineno, "endCol": 999, "sev": "hint",
                                    "msg": "codice irraggiungibile: non viene mai eseguito", "unnecessary": True})
                        break
        # chiamate a funzioni del file con il numero sbagliato di argomenti
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in funcs:
            f = funcs[node.func.id].args
            if not f.vararg and not f.kwarg and not any(isinstance(a, ast.Starred) for a in node.args) and not any(k.arg is None for k in node.keywords):
                pos = f.posonlyargs + f.args
                n = len(node.args) + len([k for k in node.keywords if k.arg in {p.arg for p in pos}])
                lo, hi = len(pos) - len(f.defaults), len(pos)
                if n < lo or n > hi:
                    att = f"{lo}" if lo == hi else f"da {lo} a {hi}"
                    add(node, "error", f"{node.func.id}() vuole {att} argoment{'o' if hi == 1 and lo == hi else 'i'}, qui ne riceve {n}")
                for k in node.keywords:
                    if k.arg and k.arg not in {p.arg for p in pos + f.kwonlyargs}:
                        add(node, "error", f"{node.func.id}() non ha un parametro chiamato {k.arg!r}")
        # metodi senza self
        if isinstance(node, ast.ClassDef):
            for m in node.body:
                if isinstance(m, ast.FunctionDef):
                    static = any(isinstance(d, ast.Name) and d.id in ("staticmethod", "classmethod") for d in m.decorator_list)
                    if not static and not (m.args.posonlyargs or m.args.args or m.args.vararg):
                        add(m, "error", f"il metodo {m.name}() deve avere 'self' come primo parametro")
        # nomi che nascondono le funzioni predefinite
        if isinstance(node, (ast.Assign, ast.For, ast.FunctionDef, ast.arg)):
            targets = [node.arg] if isinstance(node, ast.arg) else [node.name] if isinstance(node, ast.FunctionDef) else \
                [t.id for t in ast.walk(node.target if isinstance(node, ast.For) else ast.Tuple(elts=node.targets)) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store)]
            for t in targets:
                if t in BUILTIN_NAMES:
                    add(node, "warning", f"{t!r} nasconde la funzione predefinita {t}(): da qui in poi non potrai più usarla. Scegli un altro nome")
        # while True senza break né return
        if isinstance(node, ast.While) and isinstance(node.test, ast.Constant) and node.test.value is True:
            def esce(n, top=True):
                if isinstance(n, (ast.Return, ast.Raise)) or (isinstance(n, ast.Break)):
                    return True
                if not top and isinstance(n, (ast.For, ast.While, ast.FunctionDef, ast.Lambda)):
                    return any(isinstance(x, (ast.Return, ast.Raise)) for x in ast.walk(n))
                return any(esce(c, False) for c in ast.iter_child_nodes(n))
            if not esce(node):
                add(node, "warning", "ciclo infinito: 'while True' senza break, return o raise")
        # confronti con None / True / False
        if isinstance(node, ast.Compare):
            for op, right in zip(node.ops, node.comparators):
                if isinstance(op, (ast.Eq, ast.NotEq)) and isinstance(right, ast.Constant) and right.value is None:
                    add(node, "info", "per confrontare con None si usa 'is None' / 'is not None'")
                if isinstance(op, ast.Eq) and isinstance(right, ast.Constant) and isinstance(right.value, bool):
                    add(node, "info", f"'== {right.value}' non serve: basta usare la condizione direttamente")
        # default mutabili
        if isinstance(node, ast.FunctionDef):
            for d in node.args.defaults + node.args.kw_defaults:
                if isinstance(d, (ast.List, ast.Dict, ast.Set)):
                    add(d, "warning", "valore di default mutabile: viene creato una volta sola e condiviso tra le chiamate. Usa None e crealo dentro la funzione")
    return out


def forse(name, tree):
    """«forse volevi …?» per i nomi scritti male (prnit, lenght, Lista, …)."""
    known = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load)}
    known |= {n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    known |= {a.arg for a in ast.walk(tree) if isinstance(a, ast.arg)}
    known |= {b for b in dir(builtins) if not b.startswith("_")}
    m = difflib.get_close_matches(name, sorted(known), 1, 0.6) or [k for k in known if k.lower() == name.lower()]
    if m:
        return f": forse volevi «{m[0]}»?"
    if name in ("true", "false", "none", "null", "nil"):
        return ": in Python si scrive con la maiuscola (True, False, None)"
    return ": va assegnato prima di usarlo, oppure è scritto male"


def lint(src, fn=None, ret=True):
    """Restituisce la lista dei problemi: {line, col, endLine, endCol, sev, msg}.
    fn è il nome della funzione chiesta dall'esercizio (per controllare che esista e restituisca qualcosa)."""
    try:
        tree = ast.parse(src, FILE)
        compile(src, FILE, "exec")
    except SyntaxError as e:
        line = e.lineno or 1
        col = e.offset or 1
        end = e.end_offset if e.end_offset and (e.end_lineno or line) == line and e.end_offset > col else col + 1
        return [{"line": line, "col": col, "endLine": line, "endCol": end, "sev": "error", "msg": traduci_sintassi(e.msg), "syntax": True}]
    probs = []
    try:
        from pyflakes import checker
        for m in checker.Checker(tree, filename=FILE).messages:
            sev, msg = traduci_flakes(m)
            if type(m).__name__ == "UndefinedName":
                msg += forse(m.message_args[0], tree)
            p = {"line": m.lineno, "col": m.col + 1, "endLine": m.lineno, "endCol": m.col + 2, "sev": sev, "msg": msg}
            if sev == "hint":
                p["unnecessary"] = True
            probs.append(p)
    except Exception:
        pass
    try:
        probs += extra(tree)
    except Exception:
        pass
    try:
        probs += analizza(tree, fn, ret)
    except Exception:
        pass
    seen, out = set(), []
    for p in sorted(probs, key=lambda p: (p["line"], p["col"])):
        k = (p["line"], p["msg"])
        if k not in seen:
            seen.add(k)
            out.append(p)
    return out
