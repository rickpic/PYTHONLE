# PYTHONLE — dagli esercizi "funzione" ricava esercizi "programma" senza def:
# i dati sono in variabili in cima al file (i test le sostituiscono) e il programma stampa il risultato.
# La soluzione di riferimento si ottiene "srotolando" il corpo della funzione: ogni return diventa una print.
import ast, html, re


class NonSiPuo(Exception):
    pass


def _ha_return(nodes):
    for n in nodes:
        for x in ast.walk(n):
            if isinstance(x, ast.Return):
                return True
    return False


def _termina(stmts):
    """True se il blocco finisce sempre con un return (in ogni ramo)."""
    if not stmts:
        return False
    s = stmts[-1]
    if isinstance(s, ast.Return):
        return True
    if isinstance(s, ast.If):
        return _termina(s.body) and _termina(s.orelse)
    return False


def _stampa(val):
    if val is None:
        raise NonSiPuo("return senza valore")
    return ast.Expr(ast.Call(ast.Name("print", ast.Load()), [val], []))


class _Srotola:
    def __init__(self, nomi):
        self.flag_n = 0
        self.nomi = nomi

    def flag(self):
        nome = "trovato" if self.flag_n == 0 else f"trovato{self.flag_n + 1}"
        self.flag_n += 1
        if nome in self.nomi:
            raise NonSiPuo("nome già usato")
        return nome

    def blocco(self, stmts):
        """Riscrive un blocco in cui i return chiudono il programma: dopo un return non si esegue più niente."""
        out = []
        for i, s in enumerate(stmts):
            rest = stmts[i + 1:]
            if isinstance(s, ast.Return):
                out.append(_stampa(s.value))
                return out
            if not _ha_return([s]):
                out.append(s)
                continue
            if isinstance(s, ast.If):
                # if c: ...return...   resto   →   if c: ... else: resto
                if rest and not (_termina(s.body) or _termina(s.orelse)):
                    raise NonSiPuo("return in un ramo che non chiude")
                body = s.body + ([] if _termina(s.body) else rest)
                orelse = s.orelse + ([] if _termina(s.orelse) and s.orelse else rest)
                out.append(ast.If(s.test, self.blocco(body) or [ast.Pass()], self.blocco(orelse)))
                return out
            if isinstance(s, (ast.For, ast.While)):
                if s.orelse:
                    raise NonSiPuo("for ... else")
                if isinstance(s, ast.While) and isinstance(s.test, ast.Constant) and s.test.value is True:
                    # while True: ... return ... → il return diventa print + break, e dopo il ciclo non c'è altro
                    if rest or any(isinstance(x, ast.Break) for b in s.body for x in ast.walk(b)):
                        raise NonSiPuo("codice dopo while True")
                    s.body = self.ciclo(s.body, None)
                    out.append(s)
                    return out
                f = self.flag()
                out.append(ast.parse(f"{f} = False").body[0])
                s.body = self.ciclo(s.body, f)
                out.append(s)
                dopo = self.blocco(rest)
                if dopo:
                    out.append(ast.If(ast.UnaryOp(ast.Not(), ast.Name(f, ast.Load())), dopo, []))
                return out
            raise NonSiPuo(type(s).__name__)
        return out

    def ciclo(self, stmts, flag):
        """Dentro un ciclo: return x → print(x); flag = True; break."""
        out = []
        for s in stmts:
            if isinstance(s, ast.Return):
                out.append(_stampa(s.value))
                if flag:
                    out.append(ast.parse(f"{flag} = True").body[0])
                out.append(ast.Break())
                return out
            if not _ha_return([s]):
                out.append(s)
            elif isinstance(s, ast.If):
                s.body = self.ciclo(s.body, flag)
                s.orelse = self.ciclo(s.orelse, flag)
                out.append(s)
            else:
                raise NonSiPuo("return annidato")
        return out


def _chiamata(code, fn, params):
    """fn(1, [2]) → {"a": "1", "l": "[2]"}; None se il test non è una chiamata semplice."""
    try:
        e = ast.parse(code, mode="eval").body
    except SyntaxError:
        return None
    if not (isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == fn and not e.keywords):
        return None
    if len(e.args) != len(params) or any(isinstance(a, ast.Starred) for a in e.args):
        return None
    try:
        vals = [ast.literal_eval(a) for a in e.args]
    except ValueError:
        return None
    return {p: repr(v) for p, v in zip(params, vals)}


VERBI = [("restituisce", "stampa"), ("restituiscono", "stampano"), ("restituire", "stampare"), ("restituisca", "stampi"),
         ("restituito", "stampato"), ("restituita", "stampata"), ("restituiti", "stampati"), ("restituite", "stampate"),
         ("Restituisce", "Stampa"), ("Restituisci", "Stampa"), ("restituisci", "stampa"), ("restituendo", "stampando")]


def _esempi(t, fn, params):
    """fn(3, 'ab') negli esempi del testo → n = 3, s = 'ab' (i nomi delle variabili)."""
    def sost(m):
        args = html.unescape(m.group(1))
        try:
            e = ast.parse(f"f({args})", mode="eval").body
            vals = [ast.unparse(a) for a in e.args]
            [ast.literal_eval(a) for a in e.args]
        except (SyntaxError, ValueError):
            return m.group(0)
        if len(vals) != len(params) or e.keywords:
            return m.group(0)
        return html.escape(", ".join(f"{p} = {v}" for p, v in zip(params, vals)), quote=False)
    return re.sub(rf"\b{re.escape(fn)}\(((?:[^()<]|\([^()<]*\))*)\)", sost, t)


def _testo(text, fn, params):
    firma = rf"<code>{re.escape(fn)}\([^<]*\)</code>"
    t, n = re.subn(rf"Scrivi (?:la funzione |una funzione )?{firma}(,? che| per| dove| con|:|\.)", r"Scrivi il codice\1", text)
    if n != 1:
        return None
    t = _esempi(t, fn, params)
    for a, b in VERBI:
        t = re.sub(rf"\b{a}\b", b, t)
    if re.search(rf"\b{re.escape(fn)}\b", re.sub(r"<[^>]+>", " ", t)) or re.search(r"\b(solleva|funzione|parametr)", t, re.I):
        return None
    nomi = [f"<code>{p}</code>" for p in params]
    if len(nomi) == 1:
        dove = f"Il dato è nella variabile {nomi[0]}, in cima al file: i test cambiano il suo valore"
    else:
        dove = f"I dati sono nelle variabili {', '.join(nomi[:-1])} e {nomi[-1]}, in cima al file: i test cambiano i loro valori"
    nota = (f"<p class=\"dim\">{dove}, quindi il codice deve funzionare con qualsiasi valore. Niente <code>def</code>: "
            "scrivi le istruzioni una dopo l'altra e mostra il risultato con <code>print()</code>.</p>")
    return t + nota


def _sorgente(ref, f, body):
    """Il corpo della funzione così com'è scritto (commenti compresi), con l'unico return finale trasformato in print.
    None se la funzione ha altri return."""
    rets = [n for n in ast.walk(f) if isinstance(n, ast.Return)]
    if len(rets) != 1 or body[-1] is not rets[0] or rets[0].value is None:
        return None
    lines = ref.splitlines()
    first = body[0].lineno - 1
    # i commenti subito sopra la prima istruzione fanno parte del corpo
    while first > f.lineno and lines[first - 1].strip().startswith("#"):
        first -= 1
    r = rets[0]
    seg = ast.get_source_segment(ref, r.value)
    if seg is None or r.lineno != r.end_lineno:
        return None
    pezzo = lines[first:r.lineno - 1] + [lines[r.lineno - 1][:r.col_offset] + f"print({seg})"]
    ind = min(len(x) - len(x.lstrip()) for x in pezzo if x.strip())
    return "\n".join(x[ind:] for x in pezzo)


def converti(c):
    """Esercizio "programma" ricavato da un esercizio funzione c (già costruito, con i test). None se non si può."""
    tree = ast.parse(c["ref"])
    top = [n for n in tree.body if not isinstance(n, (ast.Import, ast.ImportFrom))]
    if len(top) != 1 or not isinstance(top[0], ast.FunctionDef) or top[0].name != c["fn"] or c.get("inplace"):
        return None
    f = top[0]
    a = f.args
    if a.vararg or a.kwarg or a.kwonlyargs or a.posonlyargs or f.decorator_list:
        return None
    params = [x.arg for x in a.args]
    if not params:
        return None
    body = [s for s in f.body if not (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant))]
    for n in ast.walk(f):
        if isinstance(n, (ast.Global, ast.Nonlocal, ast.Yield, ast.YieldFrom, ast.FunctionDef, ast.Lambda)) and n is not f:
            return None
        if isinstance(n, ast.Name) and n.id == c["fn"]:
            return None  # ricorsiva
    tests = []
    for t in c["tests"] + c["hidden"]:
        if set(t) - {"code", "expected", "show", "want", "files", "cmp"} or "expected" not in t:
            return None
        v = _chiamata(t["code"], c["fn"], params)
        if v is None:
            return None
        tests.append((v, t))
    testo = _testo(c["text"], c["fn"], params)
    if testo is None:
        return None
    nomi = {n.id for n in ast.walk(f) if isinstance(n, ast.Name)}
    sorgente = _sorgente(c["ref"], f, body)  # prima di srotolare: _Srotola modifica l'albero
    try:
        corpo = _Srotola(nomi).blocco(body)
    except NonSiPuo:
        return None
    if _ha_return(corpo):
        return None
    imports = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
    dati = "\n".join(f"{p} = {tests[0][0][p]}" for p in params)
    prog = ast.Module(imports + corpo, [])
    ast.fix_missing_locations(prog)
    testo_corpo = sorgente or ast.unparse(ast.Module(corpo, []))
    ref = (("\n".join(ast.unparse(i) for i in imports) + "\n") if imports else "") + dati + "\n\n" + testo_corpo
    starter = ((("\n".join(ast.unparse(i) for i in imports) + "\n") if imports else "") + "# dati di prova: i test li cambiano\n" + dati
               + "\n\n# scrivi qui sotto il codice e stampa il risultato con print()\n")
    spec = []
    for v, t in tests:
        d = {"stdin": [], "vars": v, "orig": t["expected"]}
        if t.get("files"):
            d["files"] = t["files"]
        spec.append(d)
    n_vis = len(c["tests"])
    return dict(kind="code", fmt="programma", id="p-" + c["id"], title=c["title"], ch=c["ch"], diff=c["diff"], text=testo,
                ref=ref.strip() + "\n", fn=None, starter=starter, tests=spec[:n_vis], hidden=spec[n_vis:], note=None, req=None,
                cmp=next((t.get("cmp") for _, t in tests if t.get("cmp")), None))
