# PYTHONLE — misura una soluzione: token, caratteri e "stile" (analisi dell'AST).
# Lo stesso file gira nel browser (Pyodide) e in tools/gen.py, così il "par" delle sfide
# è calcolato esattamente come il punteggio del giocatore.
import ast, io, tokenize

# Token che non contano: commenti, a capo e indentazione (lo stile di scrittura non si paga)
SKIP = {tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT,
        tokenize.DEDENT, tokenize.ENDMARKER, tokenize.ENCODING}

# Nomi vietati in ogni sfida: renderebbero inutile il conteggio dei token
FORBIDDEN = {"eval", "exec", "compile", "__import__"}

# Costrutti premiati: ogni tipo conta una volta sola, così ripeterlo non serve a nulla
FEATURES = {
    "comp":      ("Comprehension (list/set/dict)", 2),
    "genexp":    ("Espressione generatrice", 2),
    "lambda":    ("Lambda", 2),
    "hof":       ("Funzioni di ordine superiore (map, filter, reduce, key=…)", 2),
    "stdlib":    ("itertools / functools / collections / operator / heapq / bisect", 2),
    "recursion": ("Ricorsione", 2),
    "yield":     ("Generatore con yield", 2),
    "walrus":    ("Walrus :=", 2),
    "match":     ("match / case", 2),
    "nested":    ("Comprehension annidata o a più for", 1),
    "unpack":    ("Unpacking con * / **", 1),
    "ifexp":     ("Espressione condizionale (a if c else b)", 1),
    "slice":     ("Slicing con passo o negativo", 1),
    "idioms":    ("Builtin idiomatiche (zip, enumerate, any, all)", 1),
    "decorator": ("Decoratori (@cache…)", 1),
}
PENALTIES = {
    "rangelen":  ("Anti-pattern range(len(…))", -2),
    "global":    ("Variabili global / nonlocal", -1),
}
STDLIB = {"itertools", "functools", "collections", "operator", "heapq", "bisect"}
HOF = {"map", "filter", "reduce", "starmap", "accumulate", "partial"}
KEYED = {"sorted", "min", "max", "groupby", "sort", "nlargest", "nsmallest"}
IDIOMS = {"zip", "enumerate", "any", "all"}


def count_tokens(src):
    return sum(1 for t in tokenize.generate_tokens(io.StringIO(src).readline) if t.type not in SKIP)


def count_chars(src):
    # caratteri visibili, senza spazi e commenti
    out = []
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        if t.type not in SKIP:
            out.append("".join(t.string.split()))
    return sum(map(len, out))


def _name(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def analyze(src):
    """Restituisce token, caratteri, costrutti trovati, punti stile e nomi vietati usati."""
    tree = ast.parse(src)
    found, banned = set(), set()
    funcs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    for node in ast.walk(tree):
        if isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp)):
            found.add("comp")
        if isinstance(node, ast.GeneratorExp):
            found.add("genexp")
        if isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            inner = any(isinstance(c, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp))
                        for g in node.generators for c in ast.walk(g.iter))
            if len(node.generators) > 1 or inner or any(
                    isinstance(c, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp))
                    for c in ast.walk(node.elt if hasattr(node, "elt") else node.value) if c is not node):
                found.add("nested")
        if isinstance(node, ast.Lambda):
            found.add("lambda")
        if isinstance(node, ast.NamedExpr):
            found.add("walrus")
        if isinstance(node, ast.Match):
            found.add("match")
        if isinstance(node, (ast.Yield, ast.YieldFrom)):
            found.add("yield")
        if isinstance(node, ast.IfExp):
            found.add("ifexp")
        if isinstance(node, (ast.Starred,)) or (isinstance(node, ast.Dict) and None in node.keys):
            found.add("unpack")
        if isinstance(node, ast.Slice) and (node.step is not None or any(
                isinstance(b, ast.UnaryOp) and isinstance(b.op, ast.USub) for b in (node.lower, node.upper))):
            found.add("slice")
        if isinstance(node, (ast.Global, ast.Nonlocal)):
            found.add("global")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [node.module] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]
            if any((m or "").split(".")[0] in STDLIB for m in mods):
                found.add("stdlib")
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.decorator_list:
            found.add("decorator")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN:
            banned.add(node.id)
        if isinstance(node, ast.Call):
            n = _name(node.func)
            if n in HOF or (n in KEYED and any(k.arg == "key" for k in node.keywords)):
                found.add("hof")
            if n in IDIOMS:
                found.add("idioms")
            if n == "range" and len(node.args) == 1 and isinstance(node.args[0], ast.Call) \
                    and _name(node.args[0].func) == "len":
                found.add("rangelen")
    # Ricorsione: una funzione che chiama sé stessa, anche passando per altre funzioni (ricorsione mutua)
    nomi = {f.name for f in funcs}
    chiama = {f.name: set() for f in funcs}
    for f in funcs:
        chiama[f.name] |= {_name(c.func) for c in ast.walk(f) if isinstance(c, ast.Call)} & nomi
    for f in nomi:
        visti, da_fare = set(), list(chiama[f])
        while da_fare:
            g = da_fare.pop()
            if g == f:
                found.add("recursion")
                break
            if g not in visti:
                visti.add(g)
                da_fare.extend(chiama[g])
    items = [(k, *FEATURES[k]) for k in FEATURES if k in found] + \
            [(k, *PENALTIES[k]) for k in PENALTIES if k in found]
    return {
        "tokens": count_tokens(src),
        "chars": count_chars(src),
        "features": [{"key": k, "label": l, "pts": p} for k, l, p in items],
        "style": sum(p for _, _, p in items),
        "banned": sorted(banned),
    }
