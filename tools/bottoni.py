# PYTHONLE — importa gli esami di laboratorio ORIGINALI del prof. Bottoni (cartella ESMIA/…/Bottoni)
# così come sono: testo di ogni esercizio, scheletro della funzione, grade.py e testlib.py ufficiali, file di dati.
# Scrive bottoni.js. Uso:  python3 tools/bottoni.py ["cartella degli esami"]
import ast, json, os, re, sys

QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
    "~/Desktop/ESMIA/untitled folder/Bottoni/1 - Esami di laboratorio Python (da svolgere, con test automatici)")
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]


def esame(cartella):
    nome = os.path.basename(cartella)
    m = re.match(r"Esame (\w+) (\d{4}) - (.*)", nome)
    mese, anno, argomenti = m.group(1), int(m.group(2)), m.group(3)
    prog = open(os.path.join(cartella, "program.py"), encoding="utf-8").read()
    grade = open(os.path.join(cartella, "grade.py"), encoding="utf-8").read()
    testlib = open(os.path.join(cartella, "testlib.py"), encoding="utf-8").read()
    righe = prog.split("\n")
    tree = ast.parse(prog)
    corpo = tree.body
    test_names = re.findall(r"^def (test_ex(\d+)_\w+)\(", grade, re.M)
    es = []
    for i, n in enumerate(corpo):
        if not (isinstance(n, ast.FunctionDef) and re.fullmatch(r"ex\d+", n.name)):
            continue
        k = int(n.name[2:])
        # il testo: l'ultima stringa prima della def che parla di questo esercizio
        testo = ""
        for p in reversed(corpo[:i]):
            if isinstance(p, ast.Expr) and isinstance(p.value, ast.Constant) and isinstance(p.value.value, str):
                if re.search(rf"Ex\.?\s*{k}\b", p.value.value):
                    testo = p.value.value.strip("\n")
                break
        punti = re.search(r"(\d+)\s*punt", testo)
        # lo scheletro: dalla def fino all'inizio del prossimo elemento del file
        fine = corpo[i + 1].lineno - 1 if i + 1 < len(corpo) else len(righe)
        while fine > n.lineno and corpo[i + 1:] and isinstance(corpo[i + 1], ast.Expr) and False:
            pass
        starter = "\n".join(righe[n.lineno - 1:fine]).rstrip() + "\n"
        # le funzioni di aiuto e gli import messi dal prof prima della def restano nello scheletro
        es.append({"n": k, "nome": n.name, "punti": int(punti.group(1)) if punti else None,
                   "testo": re.sub(r"^Ex\.?\s*\d+\s*:\s*\d+\s*punti\s*\n", "", testo).strip("\n"),
                   "starter": starter, "test": [t for t, kk in test_names if int(kk) == k]})
    # import e codice di contorno del program.py (fuori dalle funzioni ex e dalle docstring), da mettere in cima
    testa = []
    for n in corpo:
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            testa.append(ast.get_source_segment(prog, n))
    files = {}
    for root, dirs, fs in os.walk(cartella):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        if root == cartella:
            continue
        for f in fs:
            if f.startswith("."):
                continue
            p = os.path.join(root, f)
            try:
                files[os.path.relpath(p, cartella)] = open(p, encoding="utf-8").read()
            except UnicodeDecodeError:
                pass
    return {"id": f"b{anno}-{MESI.index(mese) + 1:02d}", "mese": mese, "anno": anno, "argomenti": argomenti,
            "testa": "\n".join(testa), "esercizi": es, "grade": grade, "testlib": testlib, "files": files}


def main():
    esami = [esame(os.path.join(BASE, d)) for d in sorted(os.listdir(BASE)) if d.startswith("Esame")]
    esami.sort(key=lambda e: e["id"])
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from bottoni_quiz import Q
    quiz = [{"kind": "quiz", "fmt": "quiz", "id": f"bq-{i + 1:02d}", "title": f"Quiz d'esame {i + 1}", "ch": 0, "diff": "boss",
             "text": t, "snippet": sn, "options": o, "answer": a, "explain": e, "botq": True} for i, (t, sn, o, a, e) in enumerate(Q)]
    out = ("// Generato da tools/bottoni.py — non modificare a mano\n"
           "// gli esami di laboratorio originali del prof. Bottoni, con i test ufficiali (grade.py, testlib.py)\n"
           f"const BOTTONI = {json.dumps(esami, ensure_ascii=False, separators=(',', ':'))};\n"
           f"const BOTTONI_QUIZ = {json.dumps(quiz, ensure_ascii=False, separators=(',', ':'))};\n")
    print(len(quiz), "domande dei quiz d'esame")
    open(os.path.join(QUI, "bottoni.js"), "w", encoding="utf-8").write(out)
    for e in esami:
        print(e["id"], e["mese"], e["anno"], "·", len(e["esercizi"]), "esercizi:",
              ", ".join(f"{x['nome']}({x['punti']}p, {len(x['test'])} test)" for x in e["esercizi"]), "·", len(e["files"]), "file")


if __name__ == "__main__":
    main()
