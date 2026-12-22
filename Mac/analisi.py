# PYTHONLE — controlli "che senso ha?" come Pylance: deduce il tipo delle variabili dove è sicuro
# e segnala mentre scrivi le operazioni impossibili (attributi inesistenti, str + int, len(5), …)
# e gli errori di logica tipici (return al primo giro, while che non cambia, parametri sovrascritti, …).
# Regola d'oro: se il tipo non è certo non si segnala niente, così non ci sono falsi allarmi.
import ast, builtins, difflib, io
from collections import defaultdict

BT = {"int": int, "float": float, "str": str, "bool": bool, "list": list, "dict": dict, "set": set, "tuple": tuple,
      "NoneType": type(None), "range": range, "file": io.TextIOWrapper}
NUM = {"int", "float", "bool"}
SEQ = {"str", "list", "tuple"}
NON_ITER = NUM | {"NoneType"}
SYM = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.FloorDiv: "//", ast.Mod: "%", ast.Pow: "**",
       ast.BitOr: "|", ast.BitAnd: "&", ast.BitXor: "^", ast.LShift: "<<", ast.RShift: ">>", ast.MatMult: "@"}
CMP = {ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">="}


def nome(t):
    if t is None:
        return "?"
    if t == "NoneType":
        return "None"
    return t.split(":", 1)[1] if ":" in t else t


def _w(s):
    return set(s.split())


# tipo restituito dai metodi dei tipi predefiniti (None = non si sa)
METODI = {
    "str": {**dict.fromkeys(_w("capitalize casefold center expandtabs format format_map join ljust lower lstrip replace rjust "
                                "rstrip strip swapcase title translate upper zfill removeprefix removesuffix"), "str"),
            **dict.fromkeys(_w("split rsplit splitlines"), "list"),
            **dict.fromkeys(_w("count find index rfind rindex"), "int"),
            **dict.fromkeys(_w("startswith endswith isalnum isalpha isascii isdecimal isdigit isidentifier islower "
                                "isnumeric isprintable isspace istitle isupper"), "bool"),
            **dict.fromkeys(_w("partition rpartition"), "tuple"), "encode": None},
    "list": {**dict.fromkeys(_w("append extend insert remove sort reverse clear"), "NoneType"), "copy": "list",
             "count": "int", "index": "int"},
    "dict": {**dict.fromkeys(_w("update clear"), "NoneType"), "copy": "dict"},
    "set": {**dict.fromkeys(_w("add remove discard update clear intersection_update difference_update "
                                "symmetric_difference_update"), "NoneType"),
            **dict.fromkeys(_w("union intersection difference symmetric_difference copy"), "set"),
            **dict.fromkeys(_w("issubset issuperset isdisjoint"), "bool")},
    "tuple": {"count": "int", "index": "int"},
    "file": {"read": "str", "readline": "str", "readlines": "list", "write": "int", "close": "NoneType"},
    "int": {"bit_length": "int"}, "float": {"is_integer": "bool"},
}
# metodi che modificano l'oggetto e restituiscono None
MUTANO = {"list": "append extend insert remove sort reverse clear", "dict": "update clear",
          "set": "add remove discard update clear"}
# metodi delle stringhe che restituiscono una stringa nuova (le stringhe non cambiano)
STR_NUOVA = _w("capitalize casefold lower upper strip lstrip rstrip replace title swapcase zfill center ljust rjust "
               "removeprefix removesuffix")
# numero di argomenti dei metodi più usati: (minimo, massimo)
ARGS_METODI = {
    ("list", "append"): (1, 1), ("list", "extend"): (1, 1), ("list", "insert"): (2, 2), ("list", "remove"): (1, 1),
    ("list", "pop"): (0, 1), ("list", "index"): (1, 3), ("list", "count"): (1, 1), ("list", "sort"): (0, 0),
    ("list", "reverse"): (0, 0), ("list", "clear"): (0, 0), ("list", "copy"): (0, 0),
    ("set", "add"): (1, 1), ("set", "remove"): (1, 1), ("set", "discard"): (1, 1), ("set", "pop"): (0, 0),
    ("dict", "get"): (1, 2), ("dict", "pop"): (1, 2), ("dict", "keys"): (0, 0), ("dict", "values"): (0, 0),
    ("dict", "items"): (0, 0), ("dict", "setdefault"): (1, 2),
    ("str", "upper"): (0, 0), ("str", "lower"): (0, 0), ("str", "strip"): (0, 1), ("str", "split"): (0, 2),
    ("str", "join"): (1, 1), ("str", "replace"): (2, 3), ("str", "count"): (1, 3), ("str", "find"): (1, 3),
    ("str", "startswith"): (1, 3), ("str", "endswith"): (1, 3), ("str", "isdigit"): (0, 0), ("str", "isalpha"): (0, 0),
}
# tipo restituito dalle funzioni predefinite
RET = {"int": "int", "float": "float", "str": "str", "bool": "bool", "list": "list", "dict": "dict", "set": "set",
       "tuple": "tuple", "len": "int", "input": "str", "sorted": "list", "range": "range", "open": "file",
       "print": "NoneType", "ord": "int", "chr": "str", "repr": "str", "format": "str", "hex": "str", "bin": "str",
       "oct": "str", "isinstance": "bool", "issubclass": "bool", "any": "bool", "all": "bool", "callable": "bool",
       "hash": "int", "id": "int", "divmod": "tuple", "frozenset": None}
# numero di argomenti posizionali delle funzioni predefinite
ARGS_BUILTIN = {"len": (1, 1), "abs": (1, 1), "ord": (1, 1), "chr": (1, 1), "input": (0, 1), "range": (1, 3),
                "round": (1, 2), "int": (0, 2), "float": (0, 1), "bool": (0, 1), "list": (0, 1), "set": (0, 1),
                "tuple": (0, 1), "sorted": (1, 1), "reversed": (1, 1), "enumerate": (1, 2), "isinstance": (2, 2),
                "divmod": (2, 2), "pow": (2, 3), "sum": (1, 2), "str": (0, 3)}
# suggerimenti per gli attributi sbagliati più comuni
CONSIGLI = {
    ("list", "add"): "per aggiungere a una lista si usa append()",
    ("list", "push"): "per aggiungere a una lista si usa append()",
    ("set", "append"): "per aggiungere a un insieme si usa add()",
    ("dict", "append"): "per aggiungere una coppia si scrive d[chiave] = valore",
    ("dict", "add"): "per aggiungere una coppia si scrive d[chiave] = valore",
    ("str", "append"): "le stringhe non si modificano: crea una stringa nuova con s = s + altro",
    ("tuple", "append"): "le tuple non si modificano: usa una lista, oppure crea una tupla nuova",
    ("dict", "has_key"): "si scrive chiave in d",
    ("str", "reverse"): "per rovesciare una stringa si usa s[::-1]",
    ("str", "sort"): "per ordinare i caratteri si usa sorted(s)",
    ("tuple", "sort"): "per ordinare una tupla si usa sorted(t)",
    ("dict", "sort"): "i dizionari non si ordinano: usa sorted(d) o sorted(d.items())",
    ("set", "sort"): "gli insiemi non hanno ordine: usa sorted(s)",
    ("str", "contains"): "si scrive sotto in s",
    ("list", "contains"): "si scrive x in lista",
}
for _t in ("str", "list", "tuple", "dict", "set"):
    for _a in ("length", "len", "size", "lenght"):
        CONSIGLI[(_t, _a)] = "la lunghezza si ottiene con len(...)"
NONE_TIP = "il valore è None: viene da una funzione senza return, oppure da un metodo come sort() o append(), che restituiscono None"
NESTED = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
COMPS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def _nodes(nodes):
    """I nodi di un ambito, senza entrare in funzioni, classi, lambda e comprehension annidate."""
    todo = list(nodes)
    while todo:
        n = todo.pop()
        yield n
        if not isinstance(n, NESTED):
            todo.extend(ast.iter_child_nodes(n))


def _names(t):
    return [x.id for x in ast.walk(t) if isinstance(x, ast.Name)]


def _stub(f):
    """Funzione ancora da scrivere: solo pass, ..., docstring o raise NotImplementedError."""
    for s in f.body:
        if isinstance(s, ast.Pass) or isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant):
            continue
        if isinstance(s, ast.Raise):
            continue
        return False
    return True


def _returns(f):
    return [n for n in _nodes(f.body) if isinstance(n, ast.Return)]


def elem(t):
    """Il tipo degli elementi che si ottengono scorrendo un valore di tipo t con for."""
    return {"str": "str", "range": "int", "file": "str"}.get(t)


class Scope:
    def __init__(self, an, parent, local=None):
        self.an, self.parent, self.vars = an, parent, dict(local or {})

    def lookup(self, name):
        s = self
        while s is not None:
            if name in s.vars:
                return s.vars[name]
            s = s.parent
        if hasattr(builtins, name):
            return "B:" + name
        return None

    def child(self, local):
        return Scope(self.an, self, local)

    # ------------------------------------------------ deduzione del tipo di un'espressione
    def T(self, e):
        an = self.an
        if isinstance(e, ast.Constant):
            v = e.value
            return None if v is ... else {bool: "bool", int: "int", float: "float", str: "str", type(None): "NoneType"}.get(type(v))
        if isinstance(e, ast.JoinedStr):
            return "str"
        if isinstance(e, (ast.List, ast.ListComp)):
            return "list"
        if isinstance(e, ast.Tuple):
            return "tuple"
        if isinstance(e, (ast.Set, ast.SetComp)):
            return "set"
        if isinstance(e, (ast.Dict, ast.DictComp)):
            return "dict"
        if isinstance(e, ast.Name):
            return self.lookup(e.id)
        if isinstance(e, ast.BinOp):
            r = binop(self.T(e.left), type(e.op), self.T(e.right))
            return None if r == "ERR" else r
        if isinstance(e, ast.UnaryOp):
            t = self.T(e.operand)
            if isinstance(e.op, ast.Not):
                return "bool"
            if t in NUM:
                return "float" if t == "float" else "int"
            return None
        if isinstance(e, ast.BoolOp):
            ts = {self.T(v) for v in e.values}
            return ts.pop() if len(ts) == 1 else None
        if isinstance(e, ast.Compare):
            return "bool"
        if isinstance(e, ast.IfExp):
            a, b = self.T(e.body), self.T(e.orelse)
            return a if a == b else None
        if isinstance(e, ast.Subscript):
            t = self.T(e.value)
            if t == "str":
                return "str"
            if t in ("list", "tuple", "range") and isinstance(e.slice, ast.Slice):
                return t
            return None
        if isinstance(e, ast.Attribute):
            t = self.T(e.value)
            if t and t.startswith("C:"):
                return an.attr_type(t[2:], e.attr)
            return None
        if isinstance(e, ast.Call):
            return self.call_type(e)
        return None

    def call_type(self, c):
        f = c.func
        if isinstance(f, ast.Name):
            t = self.lookup(f.id)
            if t is None:
                return None
            if t.startswith("K:"):
                return "C:" + t[2:]
            if t.startswith("F:"):
                return self.an.fret.get(t[2:])
            if t.startswith("B:"):
                b = t[2:]
                if b == "abs" and c.args:
                    a = self.T(c.args[0])
                    return a if a in ("int", "float") else None
                if b == "round" and c.args:
                    return "int" if len(c.args) == 1 else ("float" if self.T(c.args[0]) == "float" else None)
                return RET.get(b)
            return None
        if isinstance(f, ast.Attribute):
            t = self.T(f.value)
            if t in METODI:
                return METODI[t].get(f.attr)
            if t and t.startswith("C:"):
                m = self.an.method(t[2:], f.attr)
                return self.an.fret.get(id(m)) if m else None
        return None

    # ------------------------------------------------ tipo di un nome legato più volte nello stesso ambito
    def bind_type(self, kind, x, name):
        if kind == "val":
            if isinstance(x, ast.BinOp) and binop(self.T(x.left), type(x.op), self.T(x.right)) == "ERR":
                return "SKIP"  # operazione sbagliata: viene segnalata, ma non deve cancellare il tipo della variabile
            return self.T(x)
        if kind == "ann":
            if isinstance(x, ast.Name) and x.id in BT:
                return x.id
            if isinstance(x, ast.Subscript) and isinstance(x.value, ast.Name) and x.value.id in BT:
                return x.value.id
            if isinstance(x, ast.Constant) and x.value is None:
                return "NoneType"
            return None
        if kind == "aug":
            cur = self.vars.get(name)
            r = binop(cur, type(x.op), self.T(x.value))
            return "SKIP" if r == "ERR" else cur if r == cur else None
        if kind == "iter":
            if isinstance(x, (ast.List, ast.Tuple, ast.Set)) and x.elts:
                ts = {self.T(v) for v in x.elts}
                return ts.pop() if len(ts) == 1 else None
            return elem(self.T(x))
        if kind == "with":
            return "file" if self.T(x) == "file" else None
        if kind == "func":
            return "F:" + x
        if kind == "class":
            return "K:" + x
        return None


def binop(a, op, b):
    """Tipo del risultato di a op b, "ERR" se l'operazione è impossibile, None se non si sa."""
    if a is None or b is None or ":" in a or ":" in b:
        return None
    if a in NUM and b in NUM:
        if op is ast.MatMult:
            return "ERR"
        if op is ast.Div or "float" in (a, b):
            return "float" if op not in (ast.BitOr, ast.BitAnd, ast.BitXor, ast.LShift, ast.RShift) else ("ERR" if "float" in (a, b) else "int")
        if op in (ast.BitOr, ast.BitAnd, ast.BitXor) and a == b == "bool":
            return "bool"
        return "int"
    if op is ast.Add:
        return a if a == b and a in SEQ else "ERR"
    if op is ast.Mult:
        if a in SEQ and b in ("int", "bool"):
            return a
        if b in SEQ and a in ("int", "bool"):
            return b
        return "ERR"
    if op is ast.Mod:
        return "str" if a == "str" else "ERR"
    if a == b == "set" and op in (ast.Sub, ast.BitOr, ast.BitAnd, ast.BitXor):
        return "set"
    if a == b == "dict" and op is ast.BitOr:
        return "dict"
    return "ERR"


class Analisi:
    def __init__(self, tree, fn=None, ret=True):
        self.tree, self.fn, self.ret, self.out = tree, fn, ret, []
        self.classes = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)}
        self.stored = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and not isinstance(n.ctx, ast.Load)}
        self.fret = {}  # nome (o id del nodo per i metodi) -> tipo restituito
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                r = self.ret_type(n)
                self.fret[id(n)] = r
        for n in tree.body:
            if isinstance(n, ast.FunctionDef):
                self.fret[n.name] = self.fret[id(n)]
        self.cur_class = []
        self.globals = {x for n in ast.walk(tree) if isinstance(n, (ast.Global, ast.Nonlocal)) for x in n.names}
        self.attr_types = {}

    @staticmethod
    def ret_type(f):
        if isinstance(f, ast.AsyncFunctionDef) or _stub(f):
            return None
        if any(isinstance(n, (ast.Yield, ast.YieldFrom)) for n in _nodes(f.body)):
            return None
        if f.body and isinstance(f.body[-1], ast.Raise):
            return None
        if all(r.value is None or isinstance(r.value, ast.Constant) and r.value.value is None for r in _returns(f)):
            return "NoneType"
        return None

    def add(self, node, sev, msg, **kw):
        end = getattr(node, "end_col_offset", None)
        self.out.append({"line": node.lineno, "col": node.col_offset + 1,
                         "endLine": getattr(node, "end_lineno", None) or node.lineno,
                         "endCol": (end if end is not None else node.col_offset + 1) + 1, "sev": sev, "msg": msg, **kw})

    # ------------------------------------------------ classi dell'utente
    def method(self, cls, name, seen=()):
        c = self.classes.get(cls)
        if c is None or cls in seen:
            return None
        for m in c.body:
            if isinstance(m, ast.FunctionDef) and m.name == name:
                return m
        for b in c.bases:
            if isinstance(b, ast.Name):
                r = self.method(b.id, name, seen + (cls,))
                if r:
                    return r
        return None

    def members(self, cls, seen=()):
        """Gli attributi noti della classe; None se eredita da qualcosa che non conosciamo."""
        c = self.classes.get(cls)
        if c is None or cls in seen:
            return None
        if c.decorator_list and not all(isinstance(d, ast.Name) and d.id == "dataclass" for d in c.decorator_list):
            return None
        names = set(dir(object)) | self.stored
        for m in c.body:
            if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(m.name)
            elif isinstance(m, ast.Assign):
                names.update(_names(ast.Tuple(elts=m.targets)))
            elif isinstance(m, ast.AnnAssign) and isinstance(m.target, ast.Name):
                names.add(m.target.id)
        if "__getattr__" in names - set(dir(object)) or "__slots__" in names:
            return None
        for b in c.bases:
            if isinstance(b, ast.Name) and b.id == "object":
                continue
            if not isinstance(b, ast.Name) or b.id not in self.classes:
                return None
            sub = self.members(b.id, seen + (cls,))
            if sub is None:
                return None
            names |= sub
        return names

    def attr_type(self, cls, attr):
        return self.attr_types.get((cls, attr))

    # ------------------------------------------------ ambiti e tipi delle variabili
    def scope(self, body, parent, params=None):
        binds = defaultdict(list)

        def bind_target(t, value):
            if isinstance(t, ast.Name):
                binds[t.id].append(("val", value))
            elif isinstance(t, (ast.Tuple, ast.List)):
                if isinstance(value, (ast.Tuple, ast.List)) and len(value.elts) == len(t.elts) and \
                        not any(isinstance(x, ast.Starred) for x in t.elts + value.elts):
                    for a, b in zip(t.elts, value.elts):
                        bind_target(a, b)
                else:
                    for n in _names(t):
                        binds[n].append(("?", None))
            elif isinstance(t, ast.Starred):
                for n in _names(t):
                    binds[n].append(("?", None))

        for n in _nodes(body):
            if isinstance(n, ast.Assign):
                for t in n.targets:
                    bind_target(t, n.value)
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
                binds[n.target.id].append(("ann", n.annotation))
            elif isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name):
                binds[n.target.id].append(("aug", n))
            elif isinstance(n, (ast.For, ast.AsyncFor)):
                if isinstance(n.target, ast.Name):
                    binds[n.target.id].append(("iter", n.iter))
                else:
                    for x in _names(n.target):
                        binds[x].append(("?", None))
            elif isinstance(n, ast.withitem) and n.optional_vars is not None:
                if isinstance(n.optional_vars, ast.Name):
                    binds[n.optional_vars.id].append(("with", n.context_expr))
                else:
                    for x in _names(n.optional_vars):
                        binds[x].append(("?", None))
            elif isinstance(n, ast.NamedExpr):
                binds[n.target.id].append(("val", n.value))
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                binds[n.name].append(("func", n.name))
            elif isinstance(n, ast.ClassDef):
                binds[n.name].append(("class", n.name))
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                for a in n.names:
                    binds[(a.asname or a.name).split(".")[0]].append(("?", None))
            elif isinstance(n, (ast.Global, ast.Nonlocal)):
                for x in n.names:
                    binds[x].append(("?", None))
            elif isinstance(n, ast.ExceptHandler) and n.name:
                binds[n.name].append(("?", None))
            elif isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load) and n.id not in binds:
                binds[n.id].append(("?", None))
        params = params or {}
        sc = Scope(self, parent, {k: None for k in set(binds) | set(params)})
        for _ in range(4):
            new = {}
            for k in sc.vars:
                ts = set()
                if k in params:
                    ts.add(params[k])
                for kind, x in binds.get(k, ()):
                    ts.add(sc.bind_type(kind, x, k))
                ts.discard("SKIP")
                new[k] = ts.pop() if len(ts) == 1 else None
            if new == sc.vars:
                break
            sc.vars = new
        return sc

    def run(self):
        mod = self.scope(self.tree.body, None)
        # tipi degli attributi self.x assegnati nei metodi (servono per esempio per self.saldo + "€")
        for c in self.classes.values():
            for m in c.body:
                if isinstance(m, ast.FunctionDef):
                    params, first = self.fparams(m, c)
                    if first and params.get(first, "").startswith("C:"):
                        self.collect_attrs(c.name, m, self.scope(m.body, mod, params), first)
        for n in ast.walk(self.tree):  # assegnati da fuori: il tipo non è più sicuro
            if isinstance(n, ast.Attribute) and not isinstance(n.ctx, ast.Load) and not (isinstance(n.value, ast.Name) and n.value.id == "self"):
                for k in [k for k in self.attr_types if k[1] == n.attr]:
                    self.attr_types[k] = None
        for s in self.tree.body:
            self.visit(s, mod)
        self.target()
        return self.out

    # ------------------------------------------------ visita
    def visit(self, n, sc):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for d in n.decorator_list + n.args.defaults + [d for d in n.args.kw_defaults if d]:
                self.visit(d, sc)
            self.function(n, sc)
            return
        if isinstance(n, ast.ClassDef):
            for b in n.bases:
                self.visit(b, sc)
            csc = self.scope(n.body, sc)
            self.cur_class.append((n, sc))
            for s in n.body:
                if isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    self.visit(s, sc)  # i metodi non vedono le variabili della classe
                else:
                    self.visit(s, csc)
            self.cur_class.pop()
            return
        if isinstance(n, ast.Lambda):
            a = n.args
            self.visit(n.body, sc.child({x.arg: None for x in a.posonlyargs + a.args + a.kwonlyargs}))
            return
        if isinstance(n, COMPS):
            cur = sc
            for g in n.generators:
                self.visit(g.iter, cur)
                loc = {x: None for x in _names(g.target)}
                if isinstance(g.target, ast.Name):
                    loc[g.target.id] = elem(cur.T(g.iter))
                cur = cur.child(loc)
                for c in g.ifs:
                    self.visit(c, cur)
            for part in ("elt", "key", "value"):
                if hasattr(n, part):
                    self.visit(getattr(n, part), cur)
            return
        self.check(n, sc)
        for c in ast.iter_child_nodes(n):
            self.visit(c, sc)

    def fparams(self, f, cls):
        a = f.args
        params = {x.arg: None for x in a.posonlyargs + a.args + a.kwonlyargs}
        for x in a.posonlyargs + a.args + a.kwonlyargs:
            if x.annotation is not None:
                params[x.arg] = Scope(self, None).bind_type("ann", x.annotation, x.arg)
        if a.vararg:
            params[a.vararg.arg] = "tuple"
        if a.kwarg:
            params[a.kwarg.arg] = "dict"
        first = (a.posonlyargs + a.args)[:1]
        first = first[0].arg if first else None
        if cls is not None and first:
            decs = {d.id for d in f.decorator_list if isinstance(d, ast.Name)}
            if "staticmethod" in decs:
                first = None
            else:
                params[first] = ("K:" if "classmethod" in decs else "C:") + cls.name
        return params, first

    def function(self, f, outer):
        cls = None
        if self.cur_class and self.cur_class[-1][0] is not None and any(m is f for m in self.cur_class[-1][0].body):
            cls = self.cur_class[-1][0]
        params, first = self.fparams(f, cls)
        sc = self.scope(f.body, outer, params)
        self.cur_class.append((None, None))
        for s in f.body:
            self.visit(s, sc)
        self.cur_class.pop()
        self.function_checks(f, sc, skip_first=cls is not None)

    def collect_attrs(self, cls, f, sc, me):
        for n in _nodes(f.body):
            if isinstance(n, (ast.Assign, ast.AnnAssign)) and n.value is not None:
                for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                    if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id == me:
                        k, ty = (cls, t.attr), sc.T(n.value)
                        self.attr_types[k] = ty if self.attr_types.get(k, ty) == ty else None

    # ------------------------------------------------ controlli su ogni nodo
    def check(self, n, sc):
        T = sc.T
        if isinstance(n, ast.BinOp):
            a, b = T(n.left), T(n.right)
            if binop(a, type(n.op), b) == "ERR":
                self.op_error(n, SYM[type(n.op)], a, b)
        elif isinstance(n, ast.AugAssign):
            a, b = T(n.target) if not isinstance(n.target, ast.Name) else sc.lookup(n.target.id), T(n.value)
            if binop(a, type(n.op), b) == "ERR":
                self.op_error(n, SYM[type(n.op)] + "=", a, b)
        elif isinstance(n, ast.Compare):
            self.compare(n, sc)
        elif isinstance(n, ast.Subscript):
            self.subscript(n, sc)
        elif isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Load):
            self.attribute(n, sc)
        elif isinstance(n, ast.Call):
            self.call(n, sc)
        elif isinstance(n, (ast.For, ast.AsyncFor)):
            t = T(n.iter)
            if t in NON_ITER:
                self.add(n.iter, "error", f"un valore di tipo «{nome(t)}» non si può scorrere con for"
                         + (": forse volevi range(...)?" if t == "int" else f": {NONE_TIP}" if t == "NoneType" else ""))
            self.first_round(n)
        elif isinstance(n, ast.While):
            self.while_loop(n)
        elif isinstance(n, ast.Expr):
            self.useless(n, sc)
        elif isinstance(n, ast.Assign):
            self.none_assign(n.value, sc, "«" + ", ".join(_names(ast.Tuple(elts=n.targets))) + "» varrà None")
        elif isinstance(n, ast.Return) and n.value is not None:
            if isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Name) and n.value.func.id == "print" and sc.lookup("print") == "B:print":
                self.add(n.value, "warning", "print() stampa e restituisce None, quindi qui restituisci None: forse volevi return senza print?")
            else:
                self.none_assign(n.value, sc, "la funzione restituirà None")
        elif isinstance(n, ast.BoolOp) and isinstance(n.op, ast.Or):
            if isinstance(n.values[0], ast.Compare) and isinstance(n.values[0].ops[0], ast.Eq):
                for v in n.values[1:]:
                    if isinstance(v, ast.Constant) and v.value:
                        x = ast.unparse(n.values[0].left)
                        self.add(n, "warning", f"«or {ast.unparse(v)}» è sempre vero, quindi tutta la condizione è sempre vera: "
                                 f"scrivi {x} == … or {x} == {ast.unparse(v)}, oppure {x} in (…, {ast.unparse(v)})")
                        break

    def op_error(self, n, sym, a, b):
        msg = f"l'operatore «{sym}» non si può usare tra «{nome(a)}» e «{nome(b)}»"
        if "NoneType" in (a, b):
            msg += f": {NONE_TIP}"
        elif "str" in (a, b) and ({a, b} & NUM):
            msg += ": per unire testo e numeri converti il numero con str(…), oppure il testo con int(…) o float(…). Ricorda che input() restituisce sempre una stringa"
        elif a == "list" and sym in ("+", "+=") and b in NUM | {"str"}:
            msg += ": per aggiungere un elemento usa .append(x), oppure lista + [x]"
        self.add(n, "error", msg)

    def compare(self, n, sc):
        left = n.left
        for op, right in zip(n.ops, n.comparators):
            a, b = sc.T(left), sc.T(right)
            known = a and b and ":" not in a and ":" not in b
            if type(op) in CMP and known and binop(a, ast.Sub, b) == "ERR" and not (a == b and a in SEQ | {"set"}):
                self.add(n, "error", f"«{CMP[type(op)]}» non si può usare tra «{nome(a)}» e «{nome(b)}»"
                         + (": converti prima con int(…) o float(…)" if {a, b} & NUM and "str" in (a, b) else ""))
            elif isinstance(op, (ast.Eq, ast.NotEq)) and known and a != b and not ({a, b} <= NUM) and "NoneType" not in (a, b):
                res = "False" if isinstance(op, ast.Eq) else "True"
                tip = ": input() restituisce sempre una stringa, convertila con int(input(…))" if {a, b} & NUM and "str" in (a, b) else ""
                self.add(n, "warning", f"il confronto tra «{nome(a)}» e «{nome(b)}» con «{'==' if res == 'False' else '!='}» è sempre {res}{tip}")
            elif isinstance(op, (ast.In, ast.NotIn)) and b:
                if b in NON_ITER:
                    self.add(n, "error", f"«in» vuole a destra una stringa, una lista, un insieme o un dizionario, non «{nome(b)}»")
                elif b == "str" and a and ":" not in a and a != "str":
                    self.add(n, "error", f"in una stringa si possono cercare solo stringhe, non «{nome(a)}»")
            left = right

    def subscript(self, n, sc):
        t = sc.T(n.value)
        if t is None or ":" in t:
            return
        if t in NUM | {"NoneType", "set", "file"}:
            tip = {"set": ": gli insiemi non hanno un ordine, usa una lista oppure scorrilo con for",
                   "NoneType": f": {NONE_TIP}", "int": ": forse volevi una lista, oppure str(n)[i] per una cifra?"}.get(t, "")
            self.add(n, "error", f"un valore di tipo «{nome(t)}» non si può indicizzare con [ ]{tip}")
            return
        if t in ("str", "tuple") and not isinstance(n.ctx, ast.Load):
            self.add(n, "error", f"{'le stringhe' if t == 'str' else 'le tuple'} non si possono modificare: "
                     + ("costruisci una stringa nuova (per esempio s = s[:i] + x + s[i+1:])" if t == "str" else "usa una lista"))
            return
        if t in ("str", "list", "tuple", "range") and not isinstance(n.slice, ast.Slice):
            i = sc.T(n.slice)
            if i in ("str", "float", "list", "tuple", "NoneType"):
                tip = ": usa // per la divisione intera, oppure int(…)" if i == "float" else ""
                self.add(n.slice, "error", f"gli indici di {'una stringa' if t == 'str' else 'una ' + nome(t)} devono essere interi, non «{nome(i)}»{tip}")
        if t in ("str", "list", "tuple") and isinstance(n.slice, ast.Slice):
            for part in (n.slice.lower, n.slice.upper, n.slice.step):
                if part is not None and sc.T(part) in ("float", "str"):
                    self.add(part, "error", f"gli estremi di una slice devono essere interi, non «{nome(sc.T(part))}»")

    def attribute(self, n, sc):
        t = sc.T(n.value)
        if t is None or n.attr.startswith("__"):
            return
        if t in BT:
            if hasattr(BT[t], n.attr):
                return
            tip = CONSIGLI.get((t, n.attr))
            if not tip:
                m = difflib.get_close_matches(n.attr, [x for x in dir(BT[t]) if not x.startswith("_")], 1, 0.6)
                tip = f"forse volevi «{m[0]}»?" if m else ""
            if t == "NoneType":
                tip = NONE_TIP
            self.add(n, "error", f"«{n.attr}» non è un attributo di «{nome(t)}»" + (f": {tip}" if tip else ""))
        elif t.startswith("C:"):
            mem = self.members(t[2:])
            if mem is not None and n.attr not in mem:
                m = difflib.get_close_matches(n.attr, [x for x in mem if not x.startswith("__")], 1, 0.6)
                self.add(n, "error", f"la classe «{t[2:]}» non ha l'attributo «{n.attr}»" + (f": forse volevi «{m[0]}»?" if m else
                         ": per crearlo assegnalo in __init__ con self." + n.attr + " = …"))

    def call(self, n, sc):
        f, T = n.func, sc.T
        star = any(isinstance(a, ast.Starred) for a in n.args) or any(k.arg is None for k in n.keywords)
        if isinstance(f, ast.Name):
            t = sc.lookup(f.id)
            if t in BT:
                self.add(f, "error", f"«{f.id}» è di tipo «{nome(t)}», non è una funzione: non si può chiamare con ( )"
                         + (f". {NONE_TIP}" if t == "NoneType" else ""))
                return
            if t and t.startswith("B:") and not star:
                self.builtin_call(f.id, n, sc)
        elif isinstance(f, ast.Attribute):
            t = T(f.value)
            if t in BT and not star and (t, f.attr) in ARGS_METODI and not n.keywords:
                lo, hi = ARGS_METODI[(t, f.attr)]
                k = len(n.args)
                if k < lo or k > hi:
                    att = "nessun argomento" if hi == 0 else f"{lo} argoment{'o' if lo == 1 else 'i'}" if lo == hi else f"da {lo} a {hi} argomenti"
                    self.add(n, "error", f"{f.attr}() vuole {att}, qui ne riceve {k}"
                             + (": per aggiungere più elementi usa extend([…])" if f.attr == "append" and k > 1 else "")
                             + (": per ordinare al contrario scrivi sort(reverse=True)" if f.attr == "sort" and k else ""))
            if t == "str" and f.attr == "join" and len(n.args) == 1 and T(n.args[0]) in NON_ITER:
                self.add(n.args[0], "error", f"join() vuole una lista di stringhe, non «{nome(T(n.args[0]))}»")
            if t and t.startswith("C:") and not star:
                m = self.method(t[2:], f.attr)
                if m is not None and not m.decorator_list:
                    self.arg_count(n, m, 1, f"{t[2:]}.{f.attr}")

    def builtin_call(self, name, n, sc):
        k = len(n.args)
        if name in ARGS_BUILTIN:
            lo, hi = ARGS_BUILTIN[name]
            if k < lo or k > hi and not (name == "int" and n.keywords):
                att = f"{lo}" if lo == hi else f"da {lo} a {hi}"
                self.add(n, "error", f"{name}() vuole {att} argoment{'o' if hi == 1 else 'i'}, qui ne riceve {k}"
                         + (": per la lunghezza di più valori chiama len() su ognuno" if name == "len" else ""))
                return
        if not n.args:
            return
        a = sc.T(n.args[0])
        if a is None or ":" in a:
            return
        bad = None
        if name == "len" and a in NON_ITER | {"file"}:
            bad = f"un «{nome(a)}» non ha lunghezza: len() funziona su stringhe, liste, tuple, dizionari e insiemi" + (
                ". Per contare le cifre di un numero usa len(str(n))" if a == "int" else f". {NONE_TIP}" if a == "NoneType" else "")
        elif name == "range":
            for x in n.args:
                tx = sc.T(x)
                if tx in ("float", "str", "list", "NoneType", "tuple"):
                    self.add(x, "error", f"range() vuole numeri interi, non «{nome(tx)}»" + (
                        ": usa // per la divisione intera, oppure int(…)" if tx == "float" else
                        ": converti con int(…)" if tx == "str" else ": forse volevi range(len(…))?" if tx == "list" else ""))
            return
        elif name in ("int", "float") and a in ("list", "dict", "set", "tuple", "NoneType"):
            bad = f"{name}() non può convertire un valore di tipo «{nome(a)}»"
        elif name in ("sum", "sorted", "list", "set", "tuple", "enumerate", "reversed", "min", "max", "any", "all") and k == 1 and a in NON_ITER:
            bad = f"{name}() vuole qualcosa da scorrere (lista, stringa, …), non «{nome(a)}»" + (": forse volevi range(…)?" if a == "int" else "")
        elif name == "sum" and a == "str":
            bad = "sum() non somma stringhe: per unirle usa ''.join(…)"
        elif name == "chr" and a != "int" and a != "bool":
            bad = f"chr() vuole un numero intero, non «{nome(a)}»"
        elif name == "ord" and a != "str":
            bad = f"ord() vuole un carattere (una stringa lunga 1), non «{nome(a)}»"
        elif name in ("round", "abs") and a not in NUM:
            bad = f"{name}() vuole un numero, non «{nome(a)}»"
        if bad:
            self.add(n.args[0], "error", bad)

    def arg_count(self, n, f, skip, label):
        a = f.args
        if a.vararg or a.kwarg:
            return
        pos = (a.posonlyargs + a.args)[skip:]
        names = {p.arg for p in pos}
        k = len(n.args) + len([x for x in n.keywords if x.arg in names])
        lo, hi = len(pos) - len(a.defaults), len(pos)
        if k < lo or k > hi:
            att = f"{lo}" if lo == hi else f"da {lo} a {hi}"
            self.add(n, "error", f"{label}() vuole {att} argoment{'o' if hi == 1 and lo == hi else 'i'}"
                     + (" (senza contare self)" if skip else "") + f", qui ne riceve {k}")

    def none_assign(self, v, sc, effetto):
        """x = lista.sort() e simili: il metodo modifica l'oggetto e restituisce None."""
        if not isinstance(v, ast.Call):
            return
        f = v.func
        if isinstance(f, ast.Attribute):
            t = sc.T(f.value)
            muta = (t in MUTANO and f.attr in MUTANO[t].split()) or (t is None and f.attr in ("sort", "append", "extend", "reverse"))
            if muta:
                alt = " Per avere una copia ordinata usa sorted(…)." if f.attr == "sort" else ""
                self.add(v, "warning", f"{f.attr}() modifica l'oggetto e restituisce None, quindi {effetto}.{alt}")
        elif isinstance(f, ast.Name) and sc.lookup(f.id) == "F:" + f.id and self.fret.get(f.id) == "NoneType":
            self.add(v, "warning", f"{f.id}() non ha un return con un valore, quindi restituisce sempre None e {effetto}")

    def useless(self, n, sc):
        v = n.value
        if isinstance(v, ast.Call):
            f = v.func
            tv = sc.T(f.value) if isinstance(f, ast.Attribute) else None
            if isinstance(f, ast.Attribute) and f.attr in STR_NUOVA and (tv == "str" or tv is None and f.attr in (
                    "upper", "lower", "strip", "replace", "capitalize", "title", "lstrip", "rstrip")):
                msg = f"le stringhe non cambiano: {f.attr}() restituisce una stringa nuova, che qui viene buttata via"
                if isinstance(f.value, (ast.Name, ast.Attribute)):
                    msg += f". Scrivi {ast.unparse(f.value)} = {ast.unparse(v)}"
                self.add(v, "warning", msg)
            elif isinstance(f, ast.Name) and f.id == "sorted" and sc.lookup("sorted") == "B:sorted":
                self.add(v, "warning", "sorted() restituisce una lista nuova, che qui viene buttata via: usa lista.sort() oppure lista = sorted(lista)")
            return
        if isinstance(v, ast.Constant) and (isinstance(v.value, str) or v.value is ...):
            return  # docstring o commento tra virgolette
        if isinstance(v, (ast.Await, ast.Yield, ast.YieldFrom, ast.NamedExpr)):
            return
        tip = ""
        if isinstance(v, ast.Compare) and len(v.ops) == 1 and isinstance(v.ops[0], ast.Eq):
            tip = ": forse volevi «=» (assegnamento) invece di «==» (confronto)?"
        elif isinstance(v, ast.Name):
            tip = f": forse volevi print({v.id}) oppure return {v.id}?"
        elif isinstance(v, ast.Attribute) and self.method_like(v, sc):
            tip = f": mancano le parentesi, scrivi {ast.unparse(v)}()"
        self.add(n, "warning", "questa espressione non fa niente: il risultato viene calcolato e buttato via" + tip)

    def method_like(self, v, sc):
        t = sc.T(v.value)
        if t in BT:
            return callable(getattr(BT[t], v.attr, None))
        if t and t.startswith("C:"):
            return self.method(t[2:], v.attr) is not None
        return False

    def first_round(self, loop):
        """for ... : if c: return A  else: return B  -> il ciclo fa un solo giro."""
        def esce(b):
            return b and isinstance(b[-1], (ast.Return, ast.Raise, ast.Break))
        last = loop.body[-1] if loop.body else None
        if isinstance(last, ast.If) and esce(last.body) and esce(last.orelse) and \
                not any(isinstance(x, ast.Continue) for x in ast.walk(loop)):
            if all(isinstance(b[-1], (ast.Return, ast.Raise)) for b in (last.body, last.orelse)):
                self.add(last, "warning", "il ciclo si ferma sempre al primo giro, perché sia l'if sia l'else escono. "
                         "Di solito uno dei due return va messo dopo il ciclo, quando tutti gli elementi sono stati controllati")

    def while_loop(self, n):
        if isinstance(n.test, ast.Constant):
            return
        if any(isinstance(x, (ast.Await, ast.NamedExpr)) or isinstance(x, ast.Call) and not (
                isinstance(x.func, ast.Name) and x.func.id in ("len", "abs", "int", "float", "str", "min", "max", "sum"))
                for x in ast.walk(n.test)):
            return
        names = {x.id for x in ast.walk(n.test) if isinstance(x, ast.Name)} - {"len", "abs", "int", "float", "str", "min", "max", "sum"}
        if not names or names & self.globals:
            return
        for x in ast.walk(ast.Module(body=n.body, type_ignores=[])):
            if isinstance(x, (ast.Break, ast.Return, ast.Raise, ast.Global, ast.Nonlocal, ast.Yield)):
                return
            if isinstance(x, ast.Name) and not isinstance(x.ctx, ast.Load) and x.id in names:
                return
            # lista.pop(), d.clear() …: l'oggetto cambia anche senza un nuovo assegnamento
            if isinstance(x, ast.Attribute) and isinstance(x.value, ast.Name) and x.value.id in names:
                return
            if isinstance(x, ast.Subscript) and isinstance(x.value, ast.Name) and x.value.id in names and not isinstance(x.ctx, ast.Load):
                return
            if isinstance(x, ast.Call) and any(isinstance(a, ast.Name) and a.id in names for a in x.args):
                return
        self.add(n.test, "warning", f"possibile ciclo infinito: dentro il ciclo nessuna variabile della condizione ({', '.join(sorted(names))}) "
                 "cambia valore. Ti sei dimenticato di aggiornarla (per esempio i += 1)?")

    # ------------------------------------------------ controlli sulle funzioni
    def function_checks(self, f, sc, skip_first):
        if _stub(f):
            return
        a = f.args
        params = (a.posonlyargs + a.args)[1 if skip_first else 0:] + a.kwonlyargs
        body_nodes = list(_nodes(f.body))
        # i nomi usati anche dentro funzioni annidate, lambda e comprehension
        used = {x.id for s in f.body for x in ast.walk(s) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load)}
        dyn = any(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id in ("locals", "vars", "eval", "exec")
                  for x in ast.walk(f))
        for p in params:
            if p.arg not in used and not p.arg.startswith("_") and not dyn:
                self.add(p, "hint", f"il parametro «{p.arg}» non viene mai usato", unnecessary=True)
        # parametro sovrascritto prima di essere letto
        for s in f.body:
            if not isinstance(s, ast.Assign):
                if any(isinstance(x, ast.Name) and x.id in {p.arg for p in params} for x in ast.walk(s)):
                    break
                continue
            hit = [t.id for t in s.targets if isinstance(t, ast.Name) and t.id in {p.arg for p in params}]
            reads = {x.id for x in ast.walk(s.value) if isinstance(x, ast.Name)}
            for h in hit:
                if h not in reads:
                    inp = any(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id == "input" for x in ast.walk(s.value))
                    self.add(s.targets[0], "warning", f"il parametro «{h}» viene sovrascritto prima di essere letto: il valore passato alla funzione va perso"
                             + (". I valori arrivano già dai parametri, qui non serve input()" if inp else ""))
                    params = [p for p in params if p.arg != h]
            if reads & {p.arg for p in params}:
                break
        # ricorsione senza caso base
        selfcalls = [x for x in body_nodes if isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id == f.name]
        if selfcalls and not any(isinstance(x, (ast.If, ast.IfExp, ast.BoolOp, ast.While, ast.For, ast.Try, ast.Match))
                                 for x in body_nodes):
            self.add(selfcalls[0], "warning", f"ricorsione infinita: «{f.name}» si richiama sempre. Manca il caso base, "
                     "cioè un if che restituisce il risultato senza richiamare la funzione")

    def target(self):
        """L'esercizio chiede una funzione precisa: controlla che esista e che restituisca qualcosa."""
        fn = self.fn
        if not fn:
            return
        defs = {n.name: n for n in self.tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        if fn not in defs:
            if self.tree.body:
                d = next((n for n in self.tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))), self.tree.body[0])
                w = len(d.name) if hasattr(d, "name") else 1
                c0 = d.col_offset + (4 if isinstance(d, ast.FunctionDef) else 6 if isinstance(d, ast.ClassDef) else 0)
                self.add(ast.Name(id="", lineno=d.lineno, col_offset=c0, end_lineno=d.lineno, end_col_offset=c0 + w), "info", f"l'esercizio chiede «{fn}», ma non trovo una definizione con questo nome. "
                         "Se usi un nome simile lo riconosco lo stesso nei test")
            return
        f = defs[fn]
        if not isinstance(f, ast.FunctionDef) or _stub(f):
            return
        nm = ast.Name(id=fn, lineno=f.lineno, col_offset=f.col_offset + 4, end_lineno=f.lineno, end_col_offset=f.col_offset + 4 + len(fn))
        if any(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id == "input" for x in _nodes(f.body)):
            self.add(nm, "warning", f"dentro «{fn}» non serve input(): i valori arrivano già dai parametri della funzione")
        if self.ret and self.fret.get(fn) == "NoneType" and not any(isinstance(x, ast.Return) and x.value is not None for x in _nodes(f.body)):
            prints = any(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id == "print" for x in _nodes(f.body))
            self.add(nm, "warning", f"«{fn}» non ha un return con un valore, quindi restituisce sempre None"
                     + (": hai usato print, ma per restituire il risultato serve return" if prints else ""))


def analizza(tree, fn=None, ret=True):
    """ret=False quando l'esercizio chiede di modificare la lista sul posto (lì il return non serve)."""
    return Analisi(tree, fn, ret).run()
