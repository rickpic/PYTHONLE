# PYTHONLE — costruisce la sezione "Impara": spiegazioni per chi non ha mai programmato, per ogni linguaggio.
# I testi sono in tools/spiegazioni/<lingua>.md (scritti da zero, seguendo l'ordine dei libri e del corso).
# Ogni esempio di codice viene ESEGUITO qui (python3, clang, clang++, node) e il suo output vero finisce nella pagina:
# se un esempio non compila o va in errore senza che sia voluto, la costruzione si ferma.
# Uso:  python3 tools/spiegazioni.py [py] [c] [cpp] [html] [js]
#
# Formato dei file .md:
#   # 2 | Titolo del capitolo          capitolo (numero come negli esercizi | titolo)
#   ## Titolo dell'argomento           un argomento (una pagina)
#   testo con `codice`, **grassetto**, *corsivo*, liste con "- "
#   ```py   /  ```c  /  ```cpp  /  ```js  /  ```html  /  ```css     esempio eseguito, con l'output sotto
#   ```py input=3,7                    input() / scanf / cin riceve queste righe (separate da virgole)
#   ```py errore                       l'esempio DEVE andare in errore: si mostra il messaggio
#   ```py nonesegue                    solo da leggere (frammenti incompleti)
#   > immagina: …   > attenzione: …   > ricorda: …     riquadri colorati
import html, json, os, re, subprocess, sys, tempfile

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(QUI, "tools", "spiegazioni")
DEST = {"py": "spiegazioni.js", "c": "lingue/c/spiegazioni.js", "cpp": "lingue/cpp/spiegazioni.js",
        "html": "lingue/html/spiegazioni.js", "js": "lingue/js/spiegazioni.js"}
ESEGUIBILI = {"py", "c", "cpp", "js"}


def esegui(lang, code, righe_input):
    """Esegue un esempio e restituisce (ok, output). ok=False se il programma va in errore."""
    stdin = "".join(r + "\n" for r in righe_input)
    with tempfile.TemporaryDirectory() as d:
        if lang == "py":
            # come nel terminale: quello che l'utente scrive compare dopo la domanda
            eco = ("import builtins as _b\n_in = _b.input\n"
                   "def _input(p=''):\n    v = _in(p)\n    print(v)\n    return v\n_b.input = _input\n") if righe_input else ""
            f = os.path.join(d, "esempio.py"); open(f, "w").write(eco + code)
            p = subprocess.run([sys.executable, "-I", f], input=stdin, capture_output=True, text=True, timeout=20, cwd=d)
            err = p.stderr.strip().splitlines()
            return p.returncode == 0, p.stdout + ("\n".join(e for e in err if not e.startswith(("Traceback", "  "))) if p.returncode else "")
        if lang == "js":
            f = os.path.join(d, "esempio.js"); open(f, "w").write(code)
            p = subprocess.run(["node", f], input=stdin, capture_output=True, text=True, timeout=20, cwd=d)
            err = [e for e in p.stderr.strip().splitlines() if re.match(r"^\w*Error", e)]
            return p.returncode == 0, p.stdout + ("\n".join(err[:1]) if p.returncode else "")
        sys.path.insert(0, QUI)
        from nativo import _libcxx  # con i soli Command Line Tools la libreria del C++ sta nell'SDK
        ext, cc = ("c", ["clang", "-std=c17"]) if lang == "c" else ("cpp", ["clang++", "-std=c++17", *_libcxx()])
        f = os.path.join(d, "esempio." + ext); open(f, "w").write(code)
        exe = os.path.join(d, "esempio")
        c = subprocess.run(cc + ["-w", f, "-o", exe, "-lm"], capture_output=True, text=True, timeout=60)
        if c.returncode:
            msg = [l.split("error: ", 1)[1] for l in c.stderr.splitlines() if "error: " in l]
            return False, "errore di compilazione: " + (msg[0] if msg else c.stderr.strip()[:200])
        p = subprocess.run([exe], input=stdin, capture_output=True, text=True, timeout=20, cwd=d)
        return p.returncode == 0, p.stdout


def inline(t):
    t = html.escape(t, quote=False)
    pezzi = []  # il codice tra apici inversi resta com'è: niente grassetto o corsivo al suo interno
    t = re.sub(r"`([^`]+)`", lambda m: (pezzi.append(f"<code>{m.group(1)}</code>"), f"\x00{len(pezzi) - 1}\x00")[1], t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", t)
    return re.sub(r"\x00(\d+)\x00", lambda m: pezzi[int(m.group(1))], t)


def costruisci(lang):
    testo = open(os.path.join(SRC, lang + ".md"), encoding="utf-8").read()
    capitoli, cap, arg = [], None, None
    righe = testo.split("\n")
    i, problemi, esempi = 0, [], 0
    par = []

    def chiudi_par():
        if par and arg is not None:
            blocco = " ".join(x.strip() for x in par)
            arg["h"] += f"<p>{inline(blocco)}</p>"
        par.clear()

    while i < len(righe):
        r = righe[i]
        if r.startswith("# "):
            chiudi_par()
            n, tit = [x.strip() for x in r[2:].split("|", 1)]
            cap = {"ch": int(n), "titolo": tit, "argomenti": []}; capitoli.append(cap); arg = None
        elif r.startswith("## "):
            chiudi_par()
            tit = r[3:].strip()
            # marcatori in fondo al titolo: !video = non spiegato nel video, !libro = preso dai libri
            tag = re.findall(r"!(video|libro)", tit)
            tit = re.sub(r"\s*!(video|libro)", "", tit).strip()
            m = re.search(r"\s*\{#([\w-]+)\}$", tit)  # "## Titolo {#chiave}": id fisso, usato dai riquadri degli esercizi
            ident = f"{lang}-{m.group(1)}" if m else f"{lang}-{cap['ch']}-{len(cap['argomenti']) + 1}"
            arg = {"id": ident, "titolo": tit[:m.start()] if m else tit, "h": "", "tag": tag}
            cap["argomenti"].append(arg)
        elif r.startswith("```"):
            chiudi_par()
            info = r[3:].strip().split()
            l, opz = info[0], info[1:]
            j = i + 1; code = []
            while not righe[j].startswith("```"):
                code.append(righe[j]); j += 1
            src = "\n".join(code) + "\n"
            inp = next((o.split("=", 1)[1].split(",") for o in opz if o.startswith("input=")), [])
            blocco = f'<pre class="icode" data-lang="{l}">{html.escape(src.rstrip())}</pre>'
            if l in ESEGUIBILI and "nonesegue" not in opz:
                ok, out = esegui(l, src, inp)
                esempi += 1
                atteso_errore = "errore" in opz
                if ok == atteso_errore:
                    problemi.append(f"{arg['titolo']}: {'doveva andare in errore' if atteso_errore else out.strip()[-300:]}\n{src}")
                if inp:
                    blocco += f'<div class="iin"><span>scrivi</span>{" · ".join(html.escape(x) for x in inp)}</div>'
                blocco += f'<div class="iout{" err" if atteso_errore else ""}"><span>{"errore" if atteso_errore else "output"}</span><pre>{html.escape(out.rstrip()) or "(niente)"}</pre></div>'
            elif l == "html" or l == "css":
                blocco += f'<div class="iprev" data-k="{l}"></div>'
            arg["h"] += f'<div class="iex">{blocco}</div>'
            i = j
        elif r.startswith("> "):
            chiudi_par()
            m = re.match(r"> (\w+):\s*(.*)", r)
            tipo, corpo = (m.group(1).lower(), m.group(2)) if m else ("ricorda", r[2:])
            # il riquadro può continuare sulle righe seguenti che iniziano con ">"
            while i + 1 < len(righe) and righe[i + 1].startswith(">") and not re.match(r"> \w+:", righe[i + 1]):
                i += 1; corpo += " " + righe[i][1:].strip()
            etichetta = {"immagina": "Immagina", "attenzione": "Attenzione", "ricorda": "Da ricordare", "prova": "Prova tu", "libri": "📖 Nei libri"}.get(tipo, tipo.capitalize())
            arg["h"] += f'<div class="ibox {tipo}"><b>{etichetta}</b> {inline(corpo)}</div>'
        elif r.startswith("- "):
            chiudi_par()
            voci = []
            while i < len(righe) and righe[i].startswith("- "):
                voci.append(righe[i][2:]); i += 1
            arg["h"] += "<ul>" + "".join(f"<li>{inline(v)}</li>" for v in voci) + "</ul>"
            continue
        elif r.strip() == "":
            chiudi_par()
        else:
            par.append(r)
        i += 1
    chiudi_par()
    if problemi:
        print(f"\n[{lang}] {len(problemi)} esempi con problemi:")
        for p in problemi:
            print(" -", p.replace("\n", "\n   "))
        sys.exit(1)
    out = ("// Generato da tools/spiegazioni.py — non modificare a mano (i testi sono in tools/spiegazioni/)\n"
           f"const SPIEGAZIONI = {json.dumps(capitoli, ensure_ascii=False, separators=(',', ':'))};\n")
    open(os.path.join(QUI, DEST[lang]), "w", encoding="utf-8").write(out)
    n = sum(len(c["argomenti"]) for c in capitoli)
    print(f"[{lang}] {len(capitoli)} capitoli, {n} argomenti, {esempi} esempi eseguiti e verificati → {DEST[lang]}")


if __name__ == "__main__":
    for lang in sys.argv[1:] or [l for l in DEST if os.path.exists(os.path.join(SRC, l + ".md"))]:
        costruisci(lang)
