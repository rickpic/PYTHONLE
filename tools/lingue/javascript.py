# PYTHONLE — gli esercizi di Javale (JavaScript). I quattro tipi sono gli stessi degli altri siti:
#   Programma: si scrive tutto, si legge con prompt() e si stampa con console.log(); negli esercizi sul DOM si scrive lo script di una pagina già pronta.
#   Funzione: si scrive la funzione; un console.log(chiamata) la mette alla prova.
#   Che cosa stampa, Quiz: l'output giusto e le risposte calcolate non sono scritti a mano, li ricava il build eseguendo il codice.
# Il build esegue ogni soluzione in Node con js-motore.js (lo stesso motore del sito) e quelle sul DOM in Chrome senza finestra.
import html as _html, http.server, json, os, re, shutil, subprocess, tempfile, threading

from .core import Raccolta, rng, token, scrivi, ROOT

CAPITOLI = {"1": "Variabili e input", "2": "Operatori e Math", "3": "Decisioni", "4": "Stringhe", "5": "Cicli", "6": "Funzioni e scope",
            "7": "Array", "8": "Callback, map, filter, reduce", "9": "Oggetti e classi", "10": "Date, closure, timer ed errori",
            "11": "DOM ed eventi", "12": "Promise, async e fetch", "13": "Sfide extra"}

NOMI = ["Anna", "Luca", "Marta", "Paolo", "Sara", "Diego", "Elisa", "Omar", "Giulia", "Teo", "Nina", "Marco", "Bianca", "Ivan"]
PAROLE = ["javascript", "montagna", "biblioteca", "zaino", "bicicletta", "finestra", "ombrello", "tastiera", "girasole", "lampada", "farfalla", "orologio", "semaforo", "pianeta", "quaderno", "radar", "anna", "kayak", "osso", "sole"]
FRASI = ["il gatto dorme sul divano", "oggi piove ancora a Roma", "la pizza arriva tra poco", "domani parto per il mare", "ho finito tutti gli esercizi", "il treno delle nove è in ritardo", "Marta studia JavaScript ogni sera", "una frase breve", "tre parole sole", "ciao", "programmare è come cucinare bene"]
PRODOTTI = [("biglietto", 12.5), ("caffè", 1.2), ("panino", 4.5), ("libro", 18.9), ("maglietta", 15), ("quaderno", 2.75), ("zaino", 39.9), ("pizza", 7.5)]
CONV = [("chilometri", "metri", 1000), ("metri", "centimetri", 100), ("ore", "minuti", 60), ("minuti", "secondi", 60), ("giorni", "ore", 24), ("settimane", "giorni", 7), ("chilogrammi", "grammi", 1000), ("litri", "millilitri", 1000), ("anni", "mesi", 12), ("euro", "centesimi", 100)]


def J(_modello, **k):
    """Riempie «nome» in un pezzo di codice (le graffe e ${} di JavaScript restano libere)."""
    return re.sub(r"«(\w+)»", lambda m: str(k[m[1]]), _modello)


def js(x):
    return json.dumps(x, ensure_ascii=False)


def C(x):
    return f"<code>{_html.escape(str(x), quote=False)}</code>"


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


class RaccoltaJs(Raccolta):
    def FN(self, id, title, ch, diff, text, ref, sig, chiamate, n_vis=3, prima=""):
        """Funzione: ogni test stampa il risultato di una chiamata (prima = codice di preparazione del test)."""
        ts = [{"driver": prima + f"console.log({c});", "stdin": [], "show": c} for c in chiamate]
        self._nuovo(dict(kind="code", fmt="funzione", id=id, title=title, ch=ch, diff=diff, text=f"<p>{text}</p>", ref=ref.strip() + "\n", sig=sig, tests=ts[:n_vis], hidden=ts[n_vis:]))

    def DOM(self, id, title, ch, diff, text, pagina, ref, vis, nas):
        """Script per una pagina già pronta: ogni test è un requisito, controllato in un iframe nuovo."""
        vis = [dict(t, show=t["desc"], want="sì") for t in vis]
        vis[0]["files"] = {"index.html": pagina}
        self._nuovo(dict(kind="code", fmt="programma", id=id, title=title, ch=ch, diff=diff, text=f"<p>{text}</p>", ref=ref.strip() + "\n", dom=pagina, tests=vis, hidden=nas))

    def QC(self, id, ch, diff, domanda, snippet, altre):
        """Quiz calcolato: la risposta giusta è ciò che stampa lo snippet (la ricava il build); altre = risposte sbagliate candidate."""
        snippet = snippet.strip("\n")
        if (domanda, snippet) in self.visti:
            return False
        self.visti.add((domanda, snippet))
        self._nuovo(dict(kind="quiz", fmt="quiz", id=id, title="Quanto vale?", ch=ch, diff=diff, text=domanda, snippet=snippet, _altre=[str(x) for x in altre], explain="", options=[], answer=0))
        return True


def casi(r, gen, n=9):
    return [gen(r, i) for i in range(n)]


# ================================================================== programmi (prompt → console.log)
def programmi(R):
    def P(id, title, ch, diff, text, ref, gen, n=9, vis=3, esatto=False):
        r = rng("js-p-" + id)
        R.P("p" + str(ch) + "-" + id, title, ch, diff, f"<p>{text}</p>", ref, casi(r, gen, n), n_vis=vis, esatto=esatto)

    # ---- 1. variabili e input
    for sal in ["Ciao", "Buongiorno", "Benvenuto", "Salve", "Bentornato"]:
        P(f"saluto-{slug(sal)}", f"{sal}!", 1, "facile", f"Chiedi un nome con {C('prompt()')} e stampa «{sal}, nome!».",
          f'const nome = prompt("Come ti chiami?");\nconsole.log(`{sal}, ${{nome}}!`);', lambda r, i: [NOMI[(i * 3 + len(sal)) % len(NOMI)]])
    for fr, t in [("anni", "{n} ha {x} anni"), ("gatti", "{n} ha {x} gatti"), ("punti", "{n} ha fatto {x} punti"), ("libri", "{n} ha letto {x} libri")]:
        P(f"frase-{fr}", f"Una frase con i {fr}", 1, "facile", f"Leggi un nome e un numero, in quest'ordine, e stampa una frase come «{t.format(n='Anna', x=3)}».",
          'const nome = prompt("Nome:");\nconst x = prompt("Quanti?");\nconsole.log(`' + t.format(n="${nome}", x="${x}") + '`);', lambda r, i: [r.choice(NOMI), r.randint(1, 60)])
    for s, op, nome in [("somma", "+", "La somma"), ("diff", "-", "La differenza"), ("prod", "*", "Il prodotto")]:
        P(f"op-{s}", f"{nome} di due numeri", 1, "facile", f"Leggi due numeri e stampa {nome.lower()}. {C('prompt()')} dà sempre una stringa: convertila con {C('Number()')}.",
          f'const a = Number(prompt("Primo:"));\nconst b = Number(prompt("Secondo:"));\nconsole.log(a {op} b);', lambda r, i: [r.randint(-20, 90), r.randint(1, 50)])
    P("media2", "La media di due numeri", 1, "facile", "Leggi due numeri e stampa la loro media.", 'const a = Number(prompt("Primo:"));\nconst b = Number(prompt("Secondo:"));\nconsole.log((a + b) / 2);', lambda r, i: [r.randint(0, 30), r.randint(0, 30)])
    for da, a, f in CONV:
        P(f"conv-{slug(da)}", f"Da {da} a {a}", 1, "facile", f"Leggi una quantità in {da} e stampa quanti {a} sono. Scrivi il fattore {f} in una {C('const')}.",
          f'const FATTORE = {f};\nconst x = Number(prompt("Quanti {da}?"));\nconsole.log(x * FATTORE);', lambda r, i: [r.randint(1, 40)])
    for nome, pr in PRODOTTI:
        P(f"tot-{slug(nome)}", f"Il conto: {nome}", 1, "facile", f"Un {nome} costa {pr} euro. Leggi quanti ne compri e stampa il totale con due decimali ({C('toFixed(2)')}).",
          f'const PREZZO = {pr};\nconst quanti = Number(prompt("Quanti?"));\nconsole.log((PREZZO * quanti).toFixed(2));', lambda r, i: [r.randint(1, 12)])
    for anno in [2030, 2035, 2040, 2050]:
        P(f"eta-{anno}", f"Quanti anni nel {anno}", 1, "facile", f"Leggi l'anno di nascita e stampa quanti anni compi nel {anno}.", f'const nato = Number(prompt("Anno di nascita:"));\nconsole.log({anno} - nato);', lambda r, i: [r.randint(1950, 2015)])
    for t in ["{a}, {b} ({c})", "{c}: {a} {b}", "{b} {a} di {c}", "{a}-{b}-{c}"]:
        P(f"tre-{ord(t[3]) + len(t)}-{t.index('a')}", "Tre valori in una riga", 1, "facile", f"Leggi tre parole a, b e c, in quest'ordine, e stampa esattamente {C(t)} con i valori al loro posto.",
          'const a = prompt("a:");\nconst b = prompt("b:");\nconst c = prompt("c:");\nconsole.log(`' + t.replace("{", "${") + '`);', lambda r, i: [r.choice(NOMI), r.choice(PAROLE), r.choice(PAROLE)], esatto=True)
    P("nan", "È un numero?", 1, "medio", f"Leggi una parola: se {C('Number(parola)')} è {C('NaN')} stampa «non è un numero», altrimenti stampa il suo doppio.",
      'const x = Number(prompt("Scrivi:"));\nconsole.log(Number.isNaN(x) ? "non è un numero" : x * 2);', lambda r, i: [r.choice(["ciao", "12a", "tre"]) if i % 2 else r.randint(1, 80)])
    P("concat-trappola", "Concatenare o sommare", 1, "medio", "Leggi due numeri e stampa su due righe: prima i due valori attaccati come testo, poi la loro somma.",
      'const a = prompt("a:");\nconst b = prompt("b:");\nconsole.log(a + b);\nconsole.log(Number(a) + Number(b));', lambda r, i: [r.randint(1, 50), r.randint(1, 50)])
    for fig, f, txt in [("rettangolo", "a * b", "l'area di un rettangolo (base e altezza)"), ("triangolo", "a * b / 2", "l'area di un triangolo (base e altezza)"), ("perimetro", "2 * (a + b)", "il perimetro di un rettangolo (base e altezza)")]:
        P(f"geo-{fig}", f"Geometria: {fig}", 1, "medio", f"Leggi due numeri e stampa {txt}.", f'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconsole.log({f});', lambda r, i: [r.randint(1, 30), r.randint(1, 30)])
    for fig, f, txt in [("cerchio", "Math.PI * r * r", "l'area"), ("circonferenza", "2 * Math.PI * r", "la circonferenza")]:
        P(f"geo-{fig}", f"Il cerchio: {txt}", 1, "medio", f"Leggi il raggio di un cerchio e stampa {txt} con due decimali.", f'const r = Number(prompt("Raggio:"));\nconsole.log(({f}).toFixed(2));', lambda r, i: [r.randint(1, 25)])

    # ---- 2. operatori e Math
    for id, tit, u, g, f in [("min", "Da minuti a ore e minuti", "minuti", "{a} h {b} min", 60), ("sec", "Da secondi a minuti e secondi", "secondi", "{a} min {b} s", 60), ("ore", "Da ore a giorni e ore", "ore", "{a} g {b} h", 24), ("cm", "Da centimetri a metri e centimetri", "centimetri", "{a} m {b} cm", 100), ("gg", "Da giorni a settimane e giorni", "giorni", "{a} sett {b} g", 7)]:
        P(f"divmod-{id}", tit, 2, "facile", f"Leggi una quantità di {u} e stampala nella forma {C(g.format(a=1, b=5))}. Servono {C('Math.floor')} e {C('%')}.",
          f'const x = Number(prompt("Quanti {u}?"));\nconsole.log(`${{Math.floor(x / {f})}} ' + g.split("{a} ")[1].split(" {b}")[0] + f' ${{x % {f}}} ' + g.split("{b} ")[1] + '`);', lambda r, i: [r.randint(0, 500)])
    for f in ["round", "floor", "ceil", "trunc"]:
        P(f"math-{f}", f"Math.{f}", 2, "facile", f"Leggi un numero con la virgola e stampa {C(f'Math.{f}')} del numero.", f'const x = Number(prompt("Numero:"));\nconsole.log(Math.{f}(x));', lambda r, i: [round(r.uniform(-20, 40), 2)])
    P("potenza", "La potenza", 2, "facile", f"Leggi base ed esponente e stampa la potenza con {C('**')}.", 'const b = Number(prompt("Base:"));\nconst e = Number(prompt("Esponente:"));\nconsole.log(b ** e);', lambda r, i: [r.randint(1, 9), r.randint(0, 5)])
    P("radice", "La radice", 2, "facile", "Leggi un numero e stampa la radice quadrata con tre decimali.", 'const x = Number(prompt("Numero:"));\nconsole.log(Math.sqrt(x).toFixed(3));', lambda r, i: [r.randint(0, 900)])
    P("ipotenusa", "L'ipotenusa", 2, "medio", "Leggi i due cateti di un triangolo rettangolo e stampa l'ipotenusa con due decimali.", 'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconsole.log(Math.sqrt(a * a + b * b).toFixed(2));', lambda r, i: [r.randint(1, 30), r.randint(1, 30)])
    P("distanza", "La distanza fra due numeri", 2, "facile", f"Leggi due numeri e stampa la loro distanza con {C('Math.abs')}.", 'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconsole.log(Math.abs(a - b));', lambda r, i: [r.randint(-30, 30), r.randint(-30, 30)])
    for f, t in [("max", "il più grande"), ("min", "il più piccolo")]:
        P(f"tre-{f}", f"{t.capitalize()} fra tre", 2, "facile", f"Leggi tre numeri e stampa {t} con {C('Math.' + f)}.", f'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconst c = Number(prompt("c:"));\nconsole.log(Math.{f}(a, b, c));', lambda r, i: [r.randint(-9, 60) for _ in range(3)])
    for sc in [10, 15, 20, 25, 30, 50]:
        P(f"sconto-{sc}", f"Lo sconto del {sc}%", 2, "facile", f"Leggi un prezzo e stampa il prezzo con lo sconto del {sc}%, con due decimali.", f'const p = Number(prompt("Prezzo:"));\nconsole.log((p * (100 - {sc}) / 100).toFixed(2));', lambda r, i: [r.randint(5, 300)])
    for iva in [4, 10, 22]:
        P(f"iva-{iva}", f"L'IVA al {iva}%", 2, "facile", f"Leggi un prezzo senza IVA e stampa su due righe l'IVA al {iva}% e il totale, con due decimali.", f'const p = Number(prompt("Prezzo:"));\nconst iva = p * {iva} / 100;\nconsole.log(iva.toFixed(2));\nconsole.log((p + iva).toFixed(2));', lambda r, i: [r.randint(3, 400)])
    for tasso in [2, 3, 5]:
        P(f"interesse-{tasso}", f"L'interesse al {tasso}%", 2, "medio", f"Leggi capitale e anni. Con l'interesse composto del {tasso}% annuo il capitale diventa {C(f'c * (1 + {tasso} / 100) ** anni')}: stampalo con due decimali.", f'const c = Number(prompt("Capitale:"));\nconst anni = Number(prompt("Anni:"));\nconsole.log((c * (1 + {tasso} / 100) ** anni).toFixed(2));', lambda r, i: [r.randint(100, 5000), r.randint(1, 20)])
    P("bmi", "L'indice di massa corporea", 2, "medio", "Leggi peso in kg e altezza in metri e stampa peso / altezza² con un decimale.", 'const p = Number(prompt("Peso:"));\nconst h = Number(prompt("Altezza:"));\nconsole.log((p / h ** 2).toFixed(1));', lambda r, i: [r.randint(45, 110), round(r.uniform(1.5, 2), 2)])
    P("c2f", "Da Celsius a Fahrenheit", 2, "facile", "Leggi i gradi Celsius e stampa i gradi Fahrenheit: c × 9 / 5 + 32.", 'const c = Number(prompt("Celsius:"));\nconsole.log(c * 9 / 5 + 32);', lambda r, i: [r.randint(-20, 45)])
    P("f2c", "Da Fahrenheit a Celsius", 2, "facile", "Leggi i gradi Fahrenheit e stampa i Celsius con un decimale.", 'const f = Number(prompt("Fahrenheit:"));\nconsole.log(((f - 32) * 5 / 9).toFixed(1));', lambda r, i: [r.randint(-10, 110)])
    for lati, nome in [(6, "dado"), (20, "dado da venti"), (2, "moneta"), (100, "percentuale")]:
        P(f"casuale-{lati}", f"Il numero casuale: {nome}", 2, "medio", f"{C('Math.random()')} dà un numero fra 0 e 1. Per poterlo controllare, qui lo leggi con {C('prompt()')}: trasformalo in un intero da 1 a {lati}, come fa il video.", f'const r = Number(prompt("Valore casuale:"));\nconsole.log(Math.floor(r * {lati}) + 1);', lambda r, i: [round(r.random(), 4)])
    P("cifre", "Decine e unità", 2, "medio", "Leggi un intero di due cifre e stampa decine e unità su due righe.", 'const n = Number(prompt("Numero:"));\nconsole.log(Math.floor(n / 10));\nconsole.log(n % 10);', lambda r, i: [r.randint(10, 99)])
    P("arrotonda-dec", "Arrotondare ai decimi", 2, "medio", "Leggi un numero e stampalo arrotondato a un decimale, usando Math.round e non toFixed.", 'const x = Number(prompt("Numero:"));\nconsole.log(Math.round(x * 10) / 10);', lambda r, i: [round(r.uniform(0, 50), 3)])
    for p in [2, 5, 10, 100]:
        P(f"multiplo-su-{p}", f"Il multiplo di {p} precedente", 2, "medio", f"Leggi un intero positivo e stampa il più grande multiplo di {p} che non lo supera.", f'const n = Number(prompt("Numero:"));\nconsole.log(n - n % {p});', lambda r, i: [r.randint(1, 900)])

    # ---- 3. decisioni
    for s, nome in [(18, "maggiorenne"), (14, "può guidare il motorino"), (65, "pensionato"), (6, "va a scuola")]:
        P(f"soglia-{s}", f"A {s} anni: {nome}", 3, "facile", f"Leggi l'età e stampa «sì» se è almeno {s}, altrimenti «no».", f'const eta = Number(prompt("Età:"));\nconsole.log(eta >= {s} ? "sì" : "no");', lambda r, i: [s + r.randint(-5, 5) + (0 if i else 0)])
    P("pari", "Pari o dispari", 3, "facile", "Leggi un intero e stampa «pari» o «dispari».", 'const n = Number(prompt("Numero:"));\nif (n % 2 === 0) {\n    console.log("pari");\n} else {\n    console.log("dispari");\n}', lambda r, i: [r.randint(-50, 50)])
    P("segno", "Positivo, negativo o zero", 3, "facile", "Leggi un numero e stampa «positivo», «negativo» o «zero».", 'const n = Number(prompt("Numero:"));\nif (n > 0) console.log("positivo");\nelse if (n < 0) console.log("negativo");\nelse console.log("zero");', lambda r, i: [0 if i == 2 else r.randint(-9, 9) or 1])
    for a, b, c, d in [(18, 24, 27, 30), (6, 7, 8, 9), (50, 60, 75, 90)]:
        P(f"giudizio-{a}", f"Il giudizio (da {a} a {d})", 3, "medio", f"Leggi un voto. Da {d} in su «ottimo», da {c} «buono», da {b} «discreto», da {a} «sufficiente», sotto «insufficiente».",
          f'const v = Number(prompt("Voto:"));\nif (v >= {d}) console.log("ottimo");\nelse if (v >= {c}) console.log("buono");\nelse if (v >= {b}) console.log("discreto");\nelse if (v >= {a}) console.log("sufficiente");\nelse console.log("insufficiente");', lambda r, i: [r.choice([a - 1, a, b, c, d, b + 1, d + 1, 0])])
    P("bisestile", "L'anno bisestile", 3, "medio", "Leggi un anno: è bisestile se è divisibile per 4 ma non per 100, oppure per 400. Stampa «bisestile» o «normale».", 'const a = Number(prompt("Anno:"));\nconst b = (a % 4 === 0 && a % 100 !== 0) || a % 400 === 0;\nconsole.log(b ? "bisestile" : "normale");', lambda r, i: [r.choice([1900, 2000, 2024, 2023, 2100, 1996, 2025, 2400])])
    P("triangolo", "Che triangolo è", 3, "medio", "Leggi tre lati e stampa «equilatero», «isoscele» o «scaleno».", 'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconst c = Number(prompt("c:"));\nif (a === b && b === c) console.log("equilatero");\nelse if (a === b || b === c || a === c) console.log("isoscele");\nelse console.log("scaleno");', lambda r, i: [[3, 3, 3], [3, 3, 5], [3, 4, 5], [5, 2, 5], [7, 8, 9], [2, 4, 4]][i % 6])
    P("triangolo-esiste", "Il triangolo esiste?", 3, "difficile", "Leggi tre lati: formano un triangolo se ognuno è minore della somma degli altri due. Stampa «sì» o «no».", 'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconst c = Number(prompt("c:"));\nconsole.log(a < b + c && b < a + c && c < a + b ? "sì" : "no");', lambda r, i: [r.randint(1, 12) for _ in range(3)])
    for nome, tab in [("giorno", [("lun", "lunedì"), ("mar", "martedì"), ("mer", "mercoledì"), ("gio", "giovedì"), ("ven", "venerdì")]), ("colore", [("r", "rosso"), ("g", "verde"), ("b", "blu"), ("y", "giallo")]), ("taglia", [("s", "piccola"), ("m", "media"), ("l", "grande")]), ("linguaggio", [("js", "JavaScript"), ("py", "Python"), ("c", "C")])]:
        casi_sw = "\n".join(f'    case "{k}":\n        console.log("{v}");\n        break;' for k, v in tab)
        P(f"switch-{nome}", f"switch: {nome}", 3, "medio", f"Leggi una sigla e con {C('switch')} stampa il nome ({', '.join(k + ' = ' + v for k, v in tab)}). Con altre sigle stampa «sconosciuto».", f'const s = prompt("Sigla:");\nswitch (s) {{\n{casi_sw}\n    default:\n        console.log("sconosciuto");\n}}', lambda r, i: [tab[i % len(tab)][0] if i % 5 != 4 else "zz"], n=8)
    P("calc", "La calcolatrice con switch", 3, "medio", "Leggi due numeri e un operatore (+ - * /), in quest'ordine, e stampa il risultato. Se si divide per 0 stampa «impossibile», se l'operatore è sconosciuto «operatore?».", 'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconst op = prompt("Operatore:");\nswitch (op) {\n    case "+": console.log(a + b); break;\n    case "-": console.log(a - b); break;\n    case "*": console.log(a * b); break;\n    case "/": console.log(b === 0 ? "impossibile" : a / b); break;\n    default: console.log("operatore?");\n}', lambda r, i: [r.randint(1, 20), 0 if i == 3 else r.randint(1, 9), "+-*//%"[i % 6]], n=12)
    for a, b, t in [(10, 20, "fra 10 e 20"), (0, 100, "fra 0 e 100"), (18, 30, "fra 18 e 30"), (-5, 5, "fra -5 e 5")]:
        P(f"inter-{slug(t)}", f"Dentro l'intervallo {t}", 3, "facile", f"Leggi un numero e stampa «dentro» se è {t} (estremi compresi), altrimenti «fuori».", f'const n = Number(prompt("Numero:"));\nconsole.log(n >= {a} && n <= {b} ? "dentro" : "fuori");', lambda r, i: [r.choice([a, b, a - 1, b + 1, (a + b) // 2, b + 30])])
    for prezzo, gratis in [(50, 5), (30, 4), (100, 8)]:
        P(f"spedizione-{prezzo}", f"La spedizione gratis da {prezzo} euro", 3, "medio", f"Leggi il totale del carrello: da {prezzo} euro la spedizione è gratis, altrimenti costa {gratis} euro. Stampa il totale da pagare.", f'const t = Number(prompt("Totale:"));\nconsole.log(t >= {prezzo} ? t : t + {gratis});', lambda r, i: [r.choice([prezzo, prezzo - 1, prezzo + 8, 3, prezzo * 2])])
    P("divisibili", "Divisibile per entrambi", 3, "medio", "Leggi tre interi n, a e b: stampa «entrambi», «solo a», «solo b» o «nessuno» a seconda dei divisori di n.", 'const n = Number(prompt("n:"));\nconst a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconst da = n % a === 0, db = n % b === 0;\nconsole.log(da && db ? "entrambi" : da ? "solo a" : db ? "solo b" : "nessuno");', lambda r, i: [[12, 3, 4], [12, 5, 4], [12, 3, 5], [12, 5, 7], [30, 2, 3], [31, 2, 3], [20, 4, 3]][i % 7], n=7)
    P("password-semplice", "La password giusta", 3, "facile", f"Leggi una password: se è esattamente {C('segreto')} stampa «accesso», altrimenti «negato». Usa {C('===')}.", 'const p = prompt("Password:");\nconsole.log(p === "segreto" ? "accesso" : "negato");', lambda r, i: [r.choice(["segreto", "Segreto", "1234", "segreto "])])
    P("nullish", "Il nome predefinito", 3, "medio", f"Leggi un nome: se è una stringa vuota stampa «Ciao, ospite», altrimenti «Ciao, nome». Bastano {C('||')} e un template.", 'const nome = prompt("Nome:");\nconsole.log(`Ciao, ${nome || "ospite"}`);', lambda r, i: ["" if i % 3 == 1 else r.choice(NOMI)])
    P("biglietto", "Il biglietto", 3, "difficile", "Leggi età e giorno (lun…dom). Il biglietto costa 10 euro; sotto i 12 anni o da 65 in su 5 euro; di domenica (dom) 2 euro in più per tutti. Stampa il prezzo.", 'const eta = Number(prompt("Età:"));\nconst g = prompt("Giorno:");\nlet p = eta < 12 || eta >= 65 ? 5 : 10;\nif (g === "dom") p += 2;\nconsole.log(p);', lambda r, i: [r.choice([5, 11, 12, 40, 64, 65, 80]), r.choice(["lun", "dom", "sab"])], n=10)

    # ---- 4. stringhe
    M = [("upper", "tutta maiuscola", "s.toUpperCase()"), ("lower", "tutta minuscola", "s.toLowerCase()"), ("len", "la lunghezza", "s.length"), ("primo", "il primo carattere", "s.charAt(0)"), ("ultimo", "l'ultimo carattere", "s.at(-1)"), ("trim", "senza spazi ai lati", "s.trim()")]
    for id, t, e in M:
        P(f"s-{id}", f"Stringhe: {t}", 4, "facile", f"Leggi una frase e stampa {t}.", f'const s = prompt("Frase:");\nconsole.log({e});', (lambda r, i: [("   " if id == "trim" and i % 2 else "") + r.choice(FRASI) + ("  " if id == "trim" else "")]) if id != "trim" else (lambda r, i: ["  " + r.choice(FRASI)]), n=7)
    P("capitale", "Maiuscola solo la prima", 4, "facile", "Leggi una parola e stampala con la prima lettera maiuscola e le altre minuscole.", 'const s = prompt("Parola:");\nconsole.log(s.charAt(0).toUpperCase() + s.slice(1).toLowerCase());', lambda r, i: [r.choice(["mARTA", "roma", "JAVASCRIPT", "ciao", "pAoLo"])], n=6)
    for n in [2, 3, 4, 5]:
        P(f"inizio-{n}", f"I primi {n} caratteri", 4, "facile", f"Leggi una parola e stampa i primi {n} caratteri con {C('slice')}.", f'const s = prompt("Parola:");\nconsole.log(s.slice(0, {n}));', lambda r, i: [r.choice(PAROLE)], n=7)
        P(f"fine-{n}", f"Gli ultimi {n} caratteri", 4, "facile", f"Leggi una parola e stampa gli ultimi {n} caratteri, con un indice negativo.", f'const s = prompt("Parola:");\nconsole.log(s.slice(-{n}));', lambda r, i: [r.choice(PAROLE)], n=7)
    P("togli-ai-lati", "Senza primo e ultimo", 4, "facile", "Leggi una parola e stampala senza il primo e l'ultimo carattere.", 'const s = prompt("Parola:");\nconsole.log(s.slice(1, -1));', lambda r, i: [r.choice(PAROLE)], n=7)
    P("email", "Nome e dominio", 4, "medio", "Leggi un indirizzo e-mail e stampa su due righe la parte prima e quella dopo la chiocciola, usando indexOf e slice.", 'const m = prompt("E-mail:");\nconst k = m.indexOf("@");\nconsole.log(m.slice(0, k));\nconsole.log(m.slice(k + 1));', lambda r, i: [f"{r.choice(NOMI).lower()}.{r.randint(1, 99)}@{r.choice(['mail.it', 'posta.com', 'scuola.edu'])}"])
    for parola in ["il", "a", "tre", "Roma"]:
        P(f"contiene-{slug(parola)}", f"Contiene «{parola}»?", 4, "facile", f"Leggi una frase e stampa «sì» se contiene {C(parola)}, altrimenti «no».", f'const s = prompt("Frase:");\nconsole.log(s.includes("{parola}") ? "sì" : "no");', lambda r, i: [FRASI[(i * 2 + len(parola)) % len(FRASI)]], n=8)
    for a, b in [(" ", "-"), (" ", "_"), ("a", "4"), ("o", "0"), ("e", "3")]:
        P(f"sostituisci-{slug(a) or 'spazio'}-{slug(b) or 'x'}-{ord(b)}", f"Sostituire «{a}» con «{b}»", 4, "facile", f"Leggi una frase e stampala con ogni «{a}» sostituito da «{b}», usando {C('replaceAll')}.", f'const s = prompt("Frase:");\nconsole.log(s.replaceAll("{a}", "{b}"));', lambda r, i: [r.choice(FRASI)], n=7)
    P("n-parole", "Quante parole", 4, "medio", "Leggi una frase con le parole separate da uno spazio e stampa quante parole ha.", 'const s = prompt("Frase:");\nconsole.log(s.split(" ").length);', lambda r, i: [r.choice(FRASI)], n=7)
    P("prima-parola", "La prima e l'ultima parola", 4, "medio", "Leggi una frase e stampa su due righe la prima e l'ultima parola.", 'const p = prompt("Frase:").split(" ");\nconsole.log(p[0]);\nconsole.log(p[p.length - 1]);', lambda r, i: [r.choice(FRASI)], n=7)
    P("iniziali", "Le iniziali", 4, "medio", "Leggi nome e cognome, separati da uno spazio, e stampa le iniziali in maiuscolo: M.R.", 'const [n, c] = prompt("Nome e cognome:").split(" ");\nconsole.log(`${n[0].toUpperCase()}.${c[0].toUpperCase()}.`);', lambda r, i: [f"{r.choice(NOMI).lower()} {r.choice(['rossi', 'bianchi', 'verdi', 'neri'])}"])
    P("palindroma", "Palindroma?", 4, "medio", "Leggi una parola e stampa «sì» se si legge uguale al contrario, altrimenti «no».", 'const s = prompt("Parola:");\nconsole.log(s === s.split("").reverse().join("") ? "sì" : "no");', lambda r, i: [PAROLE[-1 - i % 6]])
    for lung, car in [(5, "0"), (8, "*"), (3, "0"), (6, "-")]:
        P(f"pad-{lung}-{ord(car)}", f"Riempire fino a {lung} caratteri con «{car}»", 4, "facile", f"Leggi un valore e stampalo a {lung} caratteri, riempiendo a sinistra con {C(car)} ({C('padStart')}).", f'const s = prompt("Valore:");\nconsole.log(s.padStart({lung}, "{car}"));', lambda r, i: [r.randint(1, 9999)], n=7, esatto=True)
    for c in ["*", "=", "#", "ab"]:
        P(f"ripeti-{ord(c[0])}", f"Ripetere «{c}»", 4, "facile", f"Leggi un numero n e stampa {C(c)} ripetuto n volte con {C('repeat')}.", f'const n = Number(prompt("Quante volte?"));\nconsole.log("{c}".repeat(n));', lambda r, i: [r.randint(1, 12)], n=6, esatto=True)
    P("oscura", "Il numero di carta", 4, "difficile", "Leggi un codice e stampalo con tutti i caratteri sostituiti da * tranne gli ultimi 4.", 'const s = prompt("Codice:");\nconsole.log(s.slice(-4).padStart(s.length, "*"));', lambda r, i: ["".join(str(r.randint(0, 9)) for _ in range(r.randint(6, 16)))], esatto=True)
    P("slug", "Dal titolo all'indirizzo", 4, "difficile", "Leggi un titolo: togli gli spazi ai lati, mettilo in minuscolo e sostituisci gli spazi con trattini, con i metodi in catena.", 'const t = prompt("Titolo:");\nconsole.log(t.trim().toLowerCase().replaceAll(" ", "-"));', lambda r, i: ["  " + r.choice(FRASI).title() + " "], n=7)
    P("vocali-conta", "Contare le vocali", 4, "difficile", "Leggi una frase e stampa quante vocali contiene (a, e, i, o, u, minuscole o maiuscole).", 'const s = prompt("Frase:").toLowerCase();\nlet n = 0;\nfor (const c of s) {\n    if ("aeiou".includes(c)) n++;\n}\nconsole.log(n);', lambda r, i: [r.choice(FRASI)], n=8)

    # ---- 5. cicli
    P("conta-n", "Da 1 a n", 5, "facile", "Leggi n e stampa i numeri da 1 a n, uno per riga.", 'const n = Number(prompt("n:"));\nfor (let i = 1; i <= n; i++) {\n    console.log(i);\n}', lambda r, i: [r.randint(1, 15)], esatto=True)
    P("conto-rovescia", "Il conto alla rovescia", 5, "facile", "Leggi n, stampa i numeri da n a 1 e poi «Via!».", 'let n = Number(prompt("n:"));\nwhile (n > 0) {\n    console.log(n);\n    n--;\n}\nconsole.log("Via!");', lambda r, i: [r.randint(1, 12)], esatto=True)
    for p in [2, 3, 5, 10]:
        P(f"passo-{p}", f"Di {p} in {p}", 5, "facile", f"Leggi n e stampa i multipli di {p} da {p} fino a n, uno per riga. Se non ce ne sono, stampa «nessuno».", f'const n = Number(prompt("n:"));\nif (n < {p}) console.log("nessuno");\nfor (let i = {p}; i <= n; i += {p}) {{\n    console.log(i);\n}}', lambda r, i: [r.randint(0, 40)])
    for id, t, ini, op in [("somma", "La somma da 1 a n", 0, "+"), ("prod", "Il fattoriale di n", 1, "*")]:
        P(f"acc-{id}", t, 5, "facile", f"Leggi n e stampa {t.lower()}, con un ciclo.", f'const n = Number(prompt("n:"));\nlet r = {ini};\nfor (let i = 1; i <= n; i++) {{\n    r {op}= i;\n}}\nconsole.log(r);', lambda r, i: [r.randint(1, 12)])
    for b in [2, 3, 5, 7, 8, 9]:
        P(f"tabellina-{b}", f"La tabellina del {b}", 5, "facile", f"Leggi n e stampa la tabellina del {b} fino a n, nella forma {C(f'{b} x 2 = {b * 2}')}.", f'const n = Number(prompt("Fino a:"));\nfor (let i = 1; i <= n; i++) {{\n    console.log(`{b} x ${{i}} = ${{{b} * i}}`);\n}}', lambda r, i: [r.randint(1, 12)], n=6)
    P("somma-finche", "Somma fino allo zero", 5, "medio", "Leggi numeri finché non arriva 0, poi stampa la somma.", 'let tot = 0;\nlet x = Number(prompt("Numero:"));\nwhile (x !== 0) {\n    tot += x;\n    x = Number(prompt("Numero:"));\n}\nconsole.log(tot);', lambda r, i: [r.randint(1, 30) for _ in range(i % 5)] + [0])
    P("media-finche", "La media fino allo zero", 5, "medio", "Leggi numeri finché non arriva 0 e stampa la media con due decimali, o «niente» se il primo è già 0.", 'let tot = 0, n = 0;\nlet x = Number(prompt("Numero:"));\nwhile (x !== 0) {\n    tot += x;\n    n++;\n    x = Number(prompt("Numero:"));\n}\nconsole.log(n ? (tot / n).toFixed(2) : "niente");', lambda r, i: [r.randint(1, 30) for _ in range(i % 5)] + [0])
    P("indovina", "Indovina il numero", 5, "medio", "Il numero segreto è 42. Leggi tentativi finché non è giusto: per ognuno stampa «più alto» o «più basso»; alla fine «indovinato in n tentativi».", 'let n = 0;\nwhile (true) {\n    const t = Number(prompt("Tentativo:"));\n    n++;\n    if (t === 42) break;\n    console.log(t < 42 ? "più alto" : "più basso");\n}\nconsole.log(`indovinato in ${n} tentativi`);', lambda r, i: [r.randint(1, 100) for _ in range(i % 4) if True] + [42])
    P("primo", "Numero primo?", 5, "medio", "Leggi un intero maggiore di 1 e stampa «primo» o «composto».", 'const n = Number(prompt("n:"));\nlet primo = true;\nfor (let d = 2; d * d <= n; d++) {\n    if (n % d === 0) {\n        primo = false;\n        break;\n    }\n}\nconsole.log(primo ? "primo" : "composto");', lambda r, i: [r.choice([2, 3, 4, 17, 21, 25, 29, 91, 97, 100])])
    P("fibo", "Fibonacci", 5, "medio", "Leggi n e stampa i primi n numeri di Fibonacci (1 1 2 3 5…) su una riga, separati da uno spazio.", 'const n = Number(prompt("n:"));\nlet a = 1, b = 1, r = [];\nfor (let i = 0; i < n; i++) {\n    r.push(a);\n    [a, b] = [b, a + b];\n}\nconsole.log(r.join(" "));', lambda r, i: [r.randint(1, 15)])
    P("mcd", "Il massimo comune divisore", 5, "medio", "Leggi due interi positivi e stampa il massimo comune divisore, con l'algoritmo di Euclide.", 'let a = Number(prompt("a:"));\nlet b = Number(prompt("b:"));\nwhile (b !== 0) {\n    [a, b] = [b, a % b];\n}\nconsole.log(a);', lambda r, i: [r.randint(2, 200), r.randint(2, 200)])
    P("somma-cifre", "La somma delle cifre", 5, "medio", "Leggi un intero positivo e stampa la somma delle sue cifre.", 'let n = Number(prompt("n:"));\nlet s = 0;\nwhile (n > 0) {\n    s += n % 10;\n    n = Math.floor(n / 10);\n}\nconsole.log(s);', lambda r, i: [r.randint(1, 99999)])
    P("rovescia-n", "Il numero al contrario", 5, "medio", "Leggi un intero positivo e stampalo con le cifre al contrario, senza usare le stringhe.", 'let n = Number(prompt("n:"));\nlet r = 0;\nwhile (n > 0) {\n    r = r * 10 + n % 10;\n    n = Math.floor(n / 10);\n}\nconsole.log(r);', lambda r, i: [r.randint(11, 99999) * 10 + r.randint(1, 9)])
    for c, nome in [("*", "stelle"), ("#", "cancelletti"), ("+", "più")]:
        P(f"quadrato-{slug(nome)}", f"Il quadrato di {nome}", 5, "medio", f"Leggi n e stampa un quadrato n × n di {C(c)}.", f'const n = Number(prompt("n:"));\nfor (let i = 0; i < n; i++) {{\n    console.log("{c}".repeat(n));\n}}', lambda r, i: [r.randint(1, 7)], n=6, esatto=True)
        P(f"scala-{slug(nome)}", f"La scala di {nome}", 5, "medio", f"Leggi n e stampa una scala: la prima riga ha un {C(c)}, l'ultima n.", f'const n = Number(prompt("n:"));\nfor (let i = 1; i <= n; i++) {{\n    console.log("{c}".repeat(i));\n}}', lambda r, i: [r.randint(1, 8)], n=6, esatto=True)
        P(f"albero-{slug(nome)}", f"L'albero di {nome}", 5, "difficile", f"Leggi n e stampa un albero di n righe centrato: la riga i ha 2i - 1 volte {C(c)}, con gli spazi a sinistra.", f'const n = Number(prompt("n:"));\nfor (let i = 1; i <= n; i++) {{\n    console.log(" ".repeat(n - i) + "{c}".repeat(2 * i - 1));\n}}', lambda r, i: [r.randint(1, 7)], n=6, esatto=True)
    P("fizzbuzz", "FizzBuzz", 5, "medio", "Leggi n e stampa i numeri da 1 a n: al posto dei multipli di 3 «Fizz», di 5 «Buzz», di entrambi «FizzBuzz».", 'const n = Number(prompt("n:"));\nfor (let i = 1; i <= n; i++) {\n    if (i % 15 === 0) console.log("FizzBuzz");\n    else if (i % 3 === 0) console.log("Fizz");\n    else if (i % 5 === 0) console.log("Buzz");\n    else console.log(i);\n}', lambda r, i: [r.randint(5, 20)], n=6)
    P("max-riga", "Il massimo fino allo zero", 5, "medio", "Leggi numeri positivi finché non arriva 0, poi stampa il più grande.", 'let max = 0;\nlet x = Number(prompt("Numero:"));\nwhile (x !== 0) {\n    if (x > max) max = x;\n    x = Number(prompt("Numero:"));\n}\nconsole.log(max);', lambda r, i: [r.randint(1, 90) for _ in range(i % 5 + 1)] + [0])
    P("divisori", "I divisori", 5, "medio", "Leggi un intero positivo e stampa tutti i suoi divisori su una riga, separati da uno spazio.", 'const n = Number(prompt("n:"));\nconst d = [];\nfor (let i = 1; i <= n; i++) {\n    if (n % i === 0) d.push(i);\n}\nconsole.log(d.join(" "));', lambda r, i: [r.randint(2, 120)])
    P("collatz", "La congettura di Collatz", 5, "difficile", "Leggi n: se è pari dividilo per 2, se è dispari fai 3n + 1. Stampa quanti passi servono per arrivare a 1.", 'let n = Number(prompt("n:"));\nlet p = 0;\nwhile (n !== 1) {\n    n = n % 2 === 0 ? n / 2 : 3 * n + 1;\n    p++;\n}\nconsole.log(p);', lambda r, i: [r.randint(1, 60)])

    # ---- 7. array (i dati arrivano come una riga di numeri)
    LEGGI = 'const a = prompt("Numeri:").split(" ").map(Number);\n'
    riga = lambda r, lo=-9, hi=60, k=None: " ".join(str(r.randint(lo, hi)) for _ in range(k or r.randint(1, 9)))
    INTRO = f"Leggi una riga di numeri separati da spazi (con {C('split')} e {C('map(Number)')}) e "
    for id, t, e, d in [("somma", "La somma", "a.reduce((s, x) => s + x, 0)", "facile"), ("max", "Il massimo", "Math.max(...a)", "facile"), ("min", "Il minimo", "Math.min(...a)", "facile"), ("n", "Quanti sono", "a.length", "facile"), ("primo", "Il primo", "a[0]", "facile"), ("ultimo", "L'ultimo", "a[a.length - 1]", "facile"), ("media", "La media", "(a.reduce((s, x) => s + x, 0) / a.length).toFixed(2)", "medio"), ("ampiezza", "L'ampiezza", "Math.max(...a) - Math.min(...a)", "medio")]:
        P(f"a-{id}", f"Array: {t.lower()}", 7, d, INTRO + f"stampa {t.lower()}{' con due decimali' if id == 'media' else ''}.", LEGGI + f"console.log({e});", lambda r, i: [riga(r)])
    for id, t, e in [("rev", "al contrario", 'a.reverse().join(" ")'), ("cresc", "in ordine crescente", 'a.sort((x, y) => x - y).join(" ")'), ("decr", "in ordine decrescente", 'a.sort((x, y) => y - x).join(" ")'), ("senza-primo", "senza il primo", 'a.slice(1).join(" ")'), ("senza-ultimo", "senza l'ultimo", 'a.slice(0, -1).join(" ")'), ("primi3", "solo i primi tre", 'a.slice(0, 3).join(" ")'), ("ultimi2", "solo gli ultimi due", 'a.slice(-2).join(" ")')]:
        P(f"a-{id}", f"Array: {t}", 7, "medio", INTRO + f"stampali {t}, separati da spazi.", LEGGI + f"console.log({e});", lambda r, i: [riga(r, k=r.randint(4, 9))])
    for id, t, pre in [("pari", "pari", "x % 2 === 0"), ("dispari", "dispari", "x % 2 !== 0"), ("positivi", "positivi", "x > 0"), ("negativi", "negativi", "x < 0"), ("multipli3", "multipli di 3", "x % 3 === 0"), ("grandi", "maggiori di 10", "x > 10")]:
        P(f"conta-{id}", f"Quanti {t}", 7, "medio", INTRO + f"stampa quanti sono {t}, con un ciclo for.", LEGGI + f'let n = 0;\nfor (const x of a) {{\n    if ({pre}) n++;\n}}\nconsole.log(n);', lambda r, i: [riga(r, k=r.randint(4, 10))])
    P("unico", "Senza doppioni", 7, "difficile", INTRO + "stampali senza doppioni, nell'ordine di prima comparsa, separati da spazi.", LEGGI + 'const u = [];\nfor (const x of a) {\n    if (!u.includes(x)) u.push(x);\n}\nconsole.log(u.join(" "));', lambda r, i: [riga(r, 1, 6, r.randint(4, 12))])
    P("secondo", "Il secondo più grande", 7, "difficile", "Leggi una riga di almeno due numeri diversi e stampa il secondo valore più grande.", LEGGI + 'const u = [...new Set(a)].sort((x, y) => y - x);\nconsole.log(u[1]);', lambda r, i: [" ".join(str(x) for x in r.sample(range(-20, 60), r.randint(2, 9)))])
    P("posizione", "Dove si trova", 7, "medio", "Leggi una riga di numeri e poi un numero: stampa la sua posizione (da 0) con indexOf, o -1 se manca.", LEGGI + 'const x = Number(prompt("Cerca:"));\nconsole.log(a.indexOf(x));', lambda r, i: [riga(r, 1, 9, 6), r.randint(1, 12)])
    P("somma-coppie", "Le somme a coppie", 7, "difficile", "Leggi una riga di numeri e stampa, separate da spazi, le somme di ogni elemento con il successivo.", LEGGI + 'const r = [];\nfor (let i = 0; i < a.length - 1; i++) {\n    r.push(a[i] + a[i + 1]);\n}\nconsole.log(r.join(" "));', lambda r, i: [riga(r, k=r.randint(2, 8))])
    P("dadi", "Il lancio dei dadi", 7, "medio", "Leggi una riga di valori fra 0 e 1, uno per dado: trasformali in facce da 1 a 6, stampale separate da spazi e poi, su un'altra riga, il totale.", 'const r = prompt("Valori:").split(" ").map(Number);\nconst f = r.map(x => Math.floor(x * 6) + 1);\nconsole.log(f.join(" "));\nconsole.log(f.reduce((s, x) => s + x, 0));', lambda r, i: [" ".join(str(round(r.random(), 3)) for _ in range(r.randint(1, 6)))])
    P("stack", "La pila", 7, "difficile", "Leggi comandi finché non arriva «fine»: «push x» aggiunge x in cima, «pop» toglie la cima. Alla fine stampa la pila dal basso verso l'alto, separata da spazi, o «vuota».", 'const p = [];\nlet c = prompt("Comando:");\nwhile (c !== "fine") {\n    if (c === "pop") p.pop();\n    else p.push(c.split(" ")[1]);\n    c = prompt("Comando:");\n}\nconsole.log(p.length ? p.join(" ") : "vuota");', lambda r, i: [("pop" if r.random() < .3 else f"push {r.randint(1, 9)}") for _ in range(i % 7)] + ["fine"])
    P("password-gen", "La password dai dati", 7, "difficile", "Leggi una riga di valori fra 0 e 1 e una stringa di caratteri permessi: per ogni valore scegli il carattere in posizione Math.floor(x × lunghezza) e stampa la password.", 'const v = prompt("Valori:").split(" ").map(Number);\nconst c = prompt("Caratteri:");\nlet p = "";\nfor (const x of v) {\n    p += c[Math.floor(x * c.length)];\n}\nconsole.log(p);', lambda r, i: [" ".join(str(round(r.random(), 3)) for _ in range(r.randint(4, 10))), r.choice(["abcdef", "0123456789", "XYZ123!?", "abcxyzABCXYZ"])])
    for k in [2, 3]:
        P(f"ruota-{k}", f"Ruotare di {k}", 7, "difficile", f"Leggi una riga di numeri e stampali spostando i primi {k} in fondo.", LEGGI + f'console.log([...a.slice({k}), ...a.slice(0, {k})].join(" "));', lambda r, i: [riga(r, k=r.randint(4, 9))])
    P("unisci", "Unire due liste", 7, "medio", "Leggi due righe di numeri e stampa tutti i valori su una riga, in ordine crescente, usando lo spread.", 'const a = prompt("Prima:").split(" ").map(Number);\nconst b = prompt("Seconda:").split(" ").map(Number);\nconsole.log([...a, ...b].sort((x, y) => x - y).join(" "));', lambda r, i: [riga(r, k=3), riga(r, k=3)])

    # ---- 8. callback e metodi (programmi)
    for id, t, e in [("doppi", "i doppi", "a.map(x => x * 2)"), ("quadrati", "i quadrati", "a.map(x => x * x)"), ("piu1", "ogni numero più 1", "a.map(x => x + 1)"), ("meta", "le metà", "a.map(x => x / 2)")]:
        P(f"map-{id}", f"map: {t}", 8, "facile", f"Leggi una riga di numeri e stampa {t}, separati da spazi, con {C('map')}.", LEGGI + f'console.log({e}.join(" "));', lambda r, i: [riga(r)])
    for id, t, pre in [("pari", "i pari", "x % 2 === 0"), ("dispari", "i dispari", "x % 2 !== 0"), ("positivi", "i positivi", "x > 0"), ("sopra20", "quelli sopra 20", "x > 20")]:
        P(f"filter-{id}", f"filter: {t}", 8, "facile", f"Leggi una riga di numeri e stampa {t}, separati da spazi, con {C('filter')}. Se non ne resta nessuno, stampa «nessuno».", LEGGI + f'const r = a.filter(x => {pre});\nconsole.log(r.length ? r.join(" ") : "nessuno");', lambda r, i: [riga(r, k=r.randint(2, 8))])
    for id, t, e, ini in [("somma", "la somma", "s + x", 0), ("prodotto", "il prodotto", "s * x", 1), ("somma-pos", "la somma dei soli positivi", "x > 0 ? s + x : s", 0), ("conta-pari", "quanti pari ci sono", "x % 2 === 0 ? s + 1 : s", 0)]:
        P(f"reduce-{id}", f"reduce: {t}", 8, "medio", f"Leggi una riga di numeri e stampa {t} con {C('reduce')}.", LEGGI + f"console.log(a.reduce((s, x) => {e}, {ini}));", lambda r, i: [riga(r, -5, 12, r.randint(1, 6))])
    P("catena", "filter, map e reduce insieme", 8, "medio", "Leggi una riga di numeri: tieni i pari, raddoppiali e stampa la somma.", LEGGI + "console.log(a.filter(x => x % 2 === 0).map(x => x * 2).reduce((s, x) => s + x, 0));", lambda r, i: [riga(r, k=r.randint(2, 9))])
    for id, t, e in [("some", "almeno un negativo", "a.some(x => x < 0)"), ("every", "tutti positivi", "a.every(x => x > 0)")]:
        P(f"test-{id}", f"{id}: {t}", 8, "medio", f"Leggi una riga di numeri e stampa «sì» se ci sono {t}, altrimenti «no», con {C(id)}.", LEGGI + f'console.log({e} ? "sì" : "no");', lambda r, i: [riga(r, -2 if i % 2 else 1, 20, r.randint(2, 6))])
    P("find", "Il primo sopra la soglia", 8, "medio", "Leggi una riga di numeri e una soglia: stampa il primo valore maggiore della soglia con find, o «nessuno».", LEGGI + 'const s = Number(prompt("Soglia:"));\nconsole.log(a.find(x => x > s) ?? "nessuno");', lambda r, i: [riga(r, 1, 40, 6), r.randint(10, 45)])
    P("parole-lunghe", "Le parole lunghe", 8, "medio", "Leggi una frase e un numero n: stampa le parole con almeno n lettere, separate da una virgola e uno spazio.", 'const p = prompt("Frase:").split(" ");\nconst n = Number(prompt("n:"));\nconsole.log(p.filter(w => w.length >= n).join(", "));', lambda r, i: [r.choice(FRASI[:8]), r.randint(2, 4)])
    P("lunghezze", "Le lunghezze delle parole", 8, "medio", "Leggi una frase e stampa la lunghezza di ogni parola, separata da spazi.", 'const p = prompt("Frase:").split(" ");\nconsole.log(p.map(w => w.length).join(" "));', lambda r, i: [r.choice(FRASI)])
    P("maiuscole-parole", "Ogni parola con la maiuscola", 8, "medio", "Leggi una frase e stampala con ogni parola che inizia con la maiuscola.", 'const p = prompt("Frase:").split(" ");\nconsole.log(p.map(w => w[0].toUpperCase() + w.slice(1)).join(" "));', lambda r, i: [r.choice(FRASI)])
    P("frequenze", "La lettera più usata", 8, "difficile", "Leggi una parola e stampa la lettera che compare più volte; a parità, quella che compare per prima.", 'const f = {};\nconst s = prompt("Parola:");\nfor (const c of s) f[c] = (f[c] || 0) + 1;\nlet m = s[0];\nfor (const c of s) {\n    if (f[c] > f[m]) m = c;\n}\nconsole.log(m);', lambda r, i: [r.choice(PAROLE)])

    # ---- 9. oggetti e classi (programmi)
    for id, ff, t in [("persona", ("nome", "eta"), "`${p.nome} ha ${p.eta} anni`"), ("libro", ("titolo", "pagine"), "`${p.titolo}: ${p.pagine} pagine`"), ("auto", ("marca", "anno"), "`${p.marca} del ${p.anno}`"), ("citta", ("nome", "abitanti"), "`${p.nome} ha ${p.abitanti} abitanti`")]:
        P(f"oggetto-{id}", f"Un oggetto: {id}", 9, "facile", f"Leggi {ff[0]} e {ff[1]}, salvali in un oggetto {C('p')} con quelle chiavi e stampa una frase come {C(t.strip('`').replace('${p.', '{').replace('}', '}'))}.", f'const p = {{\n    {ff[0]}: prompt("{ff[0]}:"),\n    {ff[1]}: Number(prompt("{ff[1]}:")),\n}};\nconsole.log({t});', lambda r, i: [r.choice(NOMI), r.randint(1, 2000)], n=6)
    for id, tit, att, met, usa, gen in [
        ("conto", "Il conto in banca", "saldo", "versa(x) { this.saldo += x; } preleva(x) { if (x <= this.saldo) this.saldo -= x; }", 'c.versa(Number(prompt("Versamento:")));\nc.preleva(Number(prompt("Prelievo:")));\nconsole.log(c.saldo);', lambda r, i: [r.randint(10, 100), r.randint(1, 200)]),
        ("rettangolo", "La classe Rettangolo", "lati", "get area() { return this.b * this.h; }", '', None),
    ]:
        if gen:
            P(f"classe-{id}", tit, 9, "medio", f"Scrivi una classe {C('Conto')} che parte da 50 euro, con i metodi {C('versa(x)')} e {C('preleva(x)')} (che preleva solo se ci sono abbastanza soldi). Leggi un versamento e un prelievo e stampa il saldo.", 'class Conto {\n    constructor() {\n        this.saldo = 50;\n    }\n    versa(x) {\n        this.saldo += x;\n    }\n    preleva(x) {\n        if (x <= this.saldo) this.saldo -= x;\n    }\n}\nconst c = new Conto();\n' + usa, gen)
    for id, classe, ff, get, tit in [("rett", "Rettangolo", ("b", "h"), "this.b * this.h", "area"), ("triang", "Triangolo", ("b", "h"), "this.b * this.h / 2", "area"), ("viaggio", "Viaggio", ("km", "ore"), "this.km / this.ore", "velocita"), ("carrello", "Riga", ("prezzo", "quanti"), "this.prezzo * this.quanti", "totale")]:
        P(f"getter-{id}", f"Il getter {tit} di {classe}", 9, "medio", f"Scrivi una classe {C(classe)} con il costruttore {C(f'({ff[0]}, {ff[1]})')} e il getter {C(tit)}. Leggi i due numeri, crea l'oggetto e stampa {C('oggetto.' + tit)}.", f'class {classe} {{\n    constructor({ff[0]}, {ff[1]}) {{\n        this.{ff[0]} = {ff[0]};\n        this.{ff[1]} = {ff[1]};\n    }}\n    get {tit}() {{\n        return {get};\n    }}\n}}\nconst o = new {classe}(Number(prompt("{ff[0]}:")), Number(prompt("{ff[1]}:")));\nconsole.log(o.{tit});', lambda r, i: [r.randint(1, 40), r.randint(1, 10)], n=6)
    for base, fig, verso, v2 in [("Animale", "Cane", "bau", "corre"), ("Animale", "Gatto", "miao", "dorme"), ("Veicolo", "Moto", "brum", "sfreccia"), ("Strumento", "Chitarra", "dlen", "suona")]:
        P(f"eredita-{slug(fig)}", f"Ereditarietà: {fig}", 9, "medio", f"Scrivi la classe {C(base)} con il costruttore {C('(nome)')} e il metodo {C('verso()')} che restituisce «...», e la sottoclasse {C(fig)} che risponde «{verso}». Leggi un nome e stampa {C('nome: ' + verso)}.", f'class {base} {{\n    constructor(nome) {{\n        this.nome = nome;\n    }}\n    verso() {{\n        return "...";\n    }}\n}}\nclass {fig} extends {base} {{\n    verso() {{\n        return "{verso}";\n    }}\n}}\nconst x = new {fig}(prompt("Nome:"));\nconsole.log(`${{x.nome}}: ${{x.verso()}}`);', lambda r, i: [r.choice(NOMI)], n=5)
    for classe, chiave, inc in [("Biglietto", "venduti", 1), ("Studente", "iscritti", 1), ("Ordine", "totale", 1)]:
        P(f"static-{slug(classe)}", f"static: {classe}.{chiave}", 9, "medio", f"Scrivi una classe {C(classe)} con il campo {C('static ' + chiave + ' = 0')} che aumenta a ogni {C('new')}. Leggi n, crea n oggetti e stampa {C(classe + '.' + chiave)}.", f'class {classe} {{\n    static {chiave} = 0;\n    constructor() {{\n        {classe}.{chiave}++;\n    }}\n}}\nconst n = Number(prompt("n:"));\nfor (let i = 0; i < n; i++) new {classe}();\nconsole.log({classe}.{chiave});', lambda r, i: [r.randint(0, 20)], n=6)
    P("conta-parole-obj", "Quante volte ogni parola", 9, "difficile", "Leggi una frase e stampa, una per riga e in ordine di prima comparsa, ogni parola con quante volte compare: «parola: n».", 'const c = {};\nfor (const w of prompt("Frase:").split(" ")) {\n    c[w] = (c[w] || 0) + 1;\n}\nfor (const k in c) {\n    console.log(`${k}: ${c[k]}`);\n}', lambda r, i: [" ".join(r.choice(["sole", "mare", "vento", "luna"]) for _ in range(r.randint(1, 7)))])
    P("rubrica", "La rubrica", 9, "difficile", "Leggi coppie nome e voto, una per riga e separate da uno spazio, finché non arriva «fine». Stampa il nome con il voto più alto (a parità, il primo).", 'const l = [];\nlet r = prompt("Riga:");\nwhile (r !== "fine") {\n    const [nome, voto] = r.split(" ");\n    l.push({ nome, voto: Number(voto) });\n    r = prompt("Riga:");\n}\nlet m = l[0];\nfor (const x of l) {\n    if (x.voto > m.voto) m = x;\n}\nconsole.log(m.nome);', lambda r, i: [f"{n} {r.randint(1, 10)}" for n in r.sample(NOMI, r.randint(1, 5))] + ["fine"])

    # ---- 10. date, closure, errori (programmi)
    P("mese", "Il nome del mese", 10, "medio", f"Leggi una data nella forma anno-mese-giorno (numeri), crea un {C('Date')} e stampa il numero del mese da 1 a 12. Attenzione: {C('getMonth()')} parte da 0.", 'const [a, m, g] = prompt("Data:").split("-").map(Number);\nconst d = new Date(a, m - 1, g);\nconsole.log(d.getMonth() + 1);', lambda r, i: [f"{r.randint(2000, 2030)}-{r.randint(1, 12)}-{r.randint(1, 28)}"])
    GG = ["domenica", "lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato"]
    P("giorno-sett", "Che giorno è", 10, "medio", f"Leggi anno, mese (da 1) e giorno, uno per volta, e stampa il giorno della settimana in italiano. {C('getDay()')} dà 0 per domenica.", f'const GIORNI = {js(GG)};\nconst a = Number(prompt("Anno:"));\nconst m = Number(prompt("Mese:"));\nconst g = Number(prompt("Giorno:"));\nconsole.log(GIORNI[new Date(a, m - 1, g).getDay()]);', lambda r, i: [r.randint(1990, 2030), r.randint(1, 12), r.randint(1, 28)])
    P("giorni-tra", "I giorni fra due date", 10, "difficile", "Leggi due date in forma anno-mese-giorno (la seconda è successiva) e stampa quanti giorni ci sono fra le due.", 'const f = s => { const [a, m, g] = s.split("-").map(Number); return Date.UTC(a, m - 1, g); };\nconst x = f(prompt("Prima:"));\nconst y = f(prompt("Seconda:"));\nconsole.log((y - x) / 86400000);', lambda r, i: [f"2025-{r.randint(1, 6)}-{r.randint(1, 28)}", f"2025-{r.randint(7, 12)}-{r.randint(1, 28)}"])
    P("orologio", "L'orologio digitale", 10, "medio", f"Leggi ore, minuti e secondi e stampa l'ora come {C('08:05:09')}, con {C('padStart')}.", 'const f = x => prompt(x).padStart(2, "0");\nconst h = f("Ore:");\nconst m = f("Minuti:");\nconst s = f("Secondi:");\nconsole.log(`${h}:${m}:${s}`);', lambda r, i: [r.randint(0, 23), r.randint(0, 59), r.randint(0, 59)], esatto=True)
    P("cronometro", "Il cronometro", 10, "medio", f"Leggi dei millisecondi e stampali come {C('mm:ss.cc')} (centesimi), come fa il cronometro del video.", 'const t = Number(prompt("Millisecondi:"));\nconst d = x => String(x).padStart(2, "0");\nconst m = Math.floor(t / 60000);\nconst s = Math.floor(t / 1000) % 60;\nconst c = Math.floor(t / 10) % 100;\nconsole.log(`${d(m)}:${d(s)}.${d(c)}`);', lambda r, i: [r.randint(0, 900000)], esatto=True)
    P("try-numero", "Errore se non è un numero", 10, "medio", f"Leggi un valore. Scrivi un {C('try')} che con {C('throw')} lancia un errore «non è un numero» se la conversione dà NaN, altrimenti stampa il quadrato. Nel {C('catch')} stampa {C('e.message')}.", 'try {\n    const x = Number(prompt("Valore:"));\n    if (Number.isNaN(x)) throw new Error("non è un numero");\n    console.log(x * x);\n} catch (e) {\n    console.log(e.message);\n}', lambda r, i: ["abc" if i % 3 == 1 else r.randint(1, 30)])
    P("try-finally", "try, catch e finally", 10, "medio", f"Leggi un divisore. Se è 0 lancia un errore «divisione per zero», altrimenti stampa 100 diviso il numero. Stampa l'eventuale messaggio di errore e, in ogni caso, «fine» con {C('finally')}.", 'try {\n    const d = Number(prompt("Divisore:"));\n    if (d === 0) throw new Error("divisione per zero");\n    console.log(100 / d);\n} catch (e) {\n    console.log(e.message);\n} finally {\n    console.log("fine");\n}', lambda r, i: [0 if i % 3 == 1 else r.randint(1, 20)])
    P("json-errore", "JSON sbagliato", 10, "difficile", f"Leggi una riga e prova a interpretarla con {C('JSON.parse')}: stampa la chiave {C('nome')} dell'oggetto oppure «JSON non valido».", 'try {\n    console.log(JSON.parse(prompt("JSON:")).nome);\n} catch (e) {\n    console.log("JSON non valido");\n}', lambda r, i: ["{nome: x" if i % 3 == 1 else json.dumps({"nome": r.choice(NOMI), "n": i})])
    for ini, passo, nome in [(0, 1, "uno"), (10, 5, "cinque"), (100, -1, "alla rovescia")]:
        P(f"closure-{slug(nome)}", f"La closure: il contatore {nome}", 10, "medio", f"Scrivi una funzione {C('crea()')} che restituisce un contatore: una funzione che parte da {ini} e a ogni chiamata cambia di {passo} e restituisce il valore, tenendo lo stato in una closure. Leggi n, chiama il contatore n volte e stampa l'ultimo valore.", f'function crea() {{\n    let c = {ini};\n    return () => {{\n        c += {passo};\n        return c;\n    }};\n}}\nconst conta = crea();\nconst n = Number(prompt("n:"));\nlet v;\nfor (let i = 0; i < n; i++) v = conta();\nconsole.log(v);', lambda r, i: [r.randint(1, 20)], n=6)
    for ms, testo in [(1000, "dopo"), (500, "ecco"), (2000, "pronto")]:
        P(f"timeout-{ms}", f"setTimeout: {ms} ms", 10, "facile", f"Leggi un nome e stampalo subito. Con {C('setTimeout')} stampa «{testo}» dopo {ms} ms.", f'console.log(prompt("Nome:"));\nsetTimeout(() => console.log("{testo}"), {ms});', lambda r, i: [r.choice(NOMI)], n=5)
    P("interval", "setInterval fino a n", 10, "medio", f"Leggi n. Con {C('setInterval')} stampa 1, 2, 3… un numero al secondo; dopo n fermati con {C('clearInterval')}.", 'const n = Number(prompt("n:"));\nlet i = 0;\nconst id = setInterval(() => {\n    i++;\n    console.log(i);\n    if (i === n) clearInterval(id);\n}, 1000);', lambda r, i: [r.randint(1, 9)], n=6)
    P("ordine-oggetti", "Ordinare per età", 10, "medio", "Leggi coppie «nome età» finché non arriva «fine» e stampa i nomi dal più giovane al più vecchio, uno per riga.", 'const l = [];\nlet r = prompt("Riga:");\nwhile (r !== "fine") {\n    const [nome, eta] = r.split(" ");\n    l.push({ nome, eta: Number(eta) });\n    r = prompt("Riga:");\n}\nl.sort((a, b) => a.eta - b.eta);\nfor (const p of l) console.log(p.nome);', lambda r, i: [f"{n} {a}" for n, a in zip(r.sample(NOMI, 2 + i % 4), r.sample(range(10, 90), 2 + i % 4))] + ["fine"])
    P("destruttura", "La destrutturazione", 10, "facile", "Leggi una riga con nome, cognome ed età separati da spazi. Con la destrutturazione stampa «cognome nome (età)».", 'const [nome, cognome, eta] = prompt("Dati:").split(" ");\nconsole.log(`${cognome} ${nome} (${eta})`);', lambda r, i: [f"{r.choice(NOMI)} {r.choice(['Rossi', 'Bianchi', 'Verdi'])} {r.randint(10, 90)}"])
    P("scambia", "Scambiare due valori", 10, "facile", "Leggi due valori a e b, scambiali con la destrutturazione e stampa a e poi b, su due righe.", 'let a = prompt("a:");\nlet b = prompt("b:");\n[a, b] = [b, a];\nconsole.log(a);\nconsole.log(b);', lambda r, i: [r.choice(NOMI), r.randint(1, 50)])


# ================================================================== funzioni
def funzioni(R):
    def F(id, title, ch, diff, text, ref, sig, chiamate, n_vis=3, prima=""):
        R.FN(f"f{ch}-{id}", title, ch, diff, text, ref, sig, chiamate, n_vis, prima)

    def num_chiamate(nome, r, k=8, n=1, lo=-20, hi=80):
        return [f"{nome}({', '.join(str(r.randint(lo, hi)) for _ in range(n))})" for _ in range(k)]

    r = rng("js-f")
    for nome, t, e in [("doppio", "il doppio", "x * 2"), ("triplo", "il triplo", "x * 3"), ("quadrato", "il quadrato", "x * x"), ("cubo", "il cubo", "x ** 3"), ("meta", "la metà", "x / 2"), ("opposto", "l'opposto", "-x"), ("successivo", "il successivo", "x + 1")]:
        F(nome, f"{nome}(x)", 6, "facile", f"Scrivi la funzione {C(nome + '(x)')} che restituisce {t} di x.", f"function {nome}(x) {{\n    return {e};\n}}", f"{nome}(x)", num_chiamate(nome, r, lo=1))
    for nome, t, e in [("somma", "la somma", "a + b"), ("differenza", "la differenza", "a - b"), ("prodotto", "il prodotto", "a * b"), ("media", "la media", "(a + b) / 2"), ("massimo", "il maggiore", "a > b ? a : b"), ("minimo", "il minore", "a < b ? a : b"), ("resto", "il resto di a diviso b", "a % b"), ("potenza", "a elevato a b", "a ** b")]:
        F(nome, f"{nome}(a, b)", 6, "facile", f"Scrivi la funzione {C(nome + '(a, b)')} che restituisce {t}.", f"function {nome}(a, b) {{\n    return {e};\n}}", f"{nome}(a, b)", [f"{nome}({r.randint(1, 9)}, {r.randint(1, 5)})" for _ in range(8)])
    for nome, t, e in [("celsius", "da Fahrenheit a Celsius", "(f - 32) * 5 / 9"), ("kmh", "da metri al secondo a km/h", "f * 3.6"), ("iva22", "il prezzo più l'IVA al 22%", "f * 1.22"), ("mancia", "la mancia del 15%", "f * 0.15")]:
        F(nome, f"{nome}(x)", 6, "facile", f"Scrivi la funzione {C(nome + '(x)')}: {t}, arrotondata a due decimali e restituita come numero ({C('Math.round(v * 100) / 100')}).", f"function {nome}(f) {{\n    return Math.round(({e}) * 100) / 100;\n}}", f"{nome}(x)", num_chiamate(nome, r, lo=0, hi=120))
    PRED = [("ePari", "è pari", "n % 2 === 0"), ("eDispari", "è dispari", "n % 2 !== 0"), ("ePositivo", "è positivo", "n > 0"), ("eMultiplo3", "è multiplo di 3", "n % 3 === 0"), ("eDiDueCifre", "ha due cifre", "n >= 10 && n <= 99")]
    for nome, t, e in PRED:
        F(nome, f"{nome}(n)", 3, "facile", f"Scrivi la funzione {C(nome + '(n)')} che restituisce {C('true')} se n {t}.", f"function {nome}(n) {{\n    return {e};\n}}", f"{nome}(n)", num_chiamate(nome, r, lo=-30, hi=120))
    F("segno", "segno(n)", 3, "facile", f"Scrivi {C('segno(n)')} che restituisce 1 se n è positivo, -1 se negativo, 0 se è zero.", "function segno(n) {\n    if (n > 0) return 1;\n    if (n < 0) return -1;\n    return 0;\n}", "segno(n)", ["segno(5)", "segno(-3)", "segno(0)", "segno(100)", "segno(-1)"])
    F("voto", "giudizio(v)", 3, "medio", f"Scrivi {C('giudizio(v)')}: da 9 «ottimo», da 6 «sufficiente», altrimenti «insufficiente».", 'function giudizio(v) {\n    if (v >= 9) return "ottimo";\n    if (v >= 6) return "sufficiente";\n    return "insufficiente";\n}', "giudizio(v)", [f"giudizio({v})" for v in [10, 9, 8, 6, 5, 0, 7]])
    F("bisestile", "bisestile(a)", 3, "medio", f"Scrivi {C('bisestile(a)')} che restituisce true se l'anno è bisestile.", "function bisestile(a) {\n    return (a % 4 === 0 && a % 100 !== 0) || a % 400 === 0;\n}", "bisestile(a)", [f"bisestile({a})" for a in [2024, 1900, 2000, 2023, 2100, 1996, 2025]])
    F("giorno-nome", "nomeGiorno(n)", 3, "medio", f"Scrivi {C('nomeGiorno(n)')} con uno {C('switch')}: 1 è «lunedì»… 7 è «domenica», altri numeri danno «boh».", 'function nomeGiorno(n) {\n    switch (n) {\n        case 1: return "lunedì";\n        case 2: return "martedì";\n        case 3: return "mercoledì";\n        case 4: return "giovedì";\n        case 5: return "venerdì";\n        case 6: return "sabato";\n        case 7: return "domenica";\n        default: return "boh";\n    }\n}', "nomeGiorno(n)", [f"nomeGiorno({n})" for n in [1, 7, 3, 9, 5, 0, 2, 4, 6]])
    F("predefinito", "saluta(nome)", 6, "facile", f"Scrivi {C('saluta(nome)')} che restituisce «Ciao, nome!». Il parametro ha il valore predefinito «ospite».", 'function saluta(nome = "ospite") {\n    return `Ciao, ${nome}!`;\n}', "saluta(nome)", ['saluta("Anna")', "saluta()", 'saluta("Teo")', 'saluta("")', 'saluta("Marta")'])
    F("eta-di", "maggiorenne(anno, oggi)", 6, "medio", f"Scrivi {C('maggiorenne(anno, oggi)')} con un parametro {C('oggi')} predefinito a 2026: true se chi è nato in {C('anno')} ha almeno 18 anni.", "function maggiorenne(anno, oggi = 2026) {\n    return oggi - anno >= 18;\n}", "maggiorenne(anno, oggi)", ["maggiorenne(2000)", "maggiorenne(2015)", "maggiorenne(2015, 2040)", "maggiorenne(2008)", "maggiorenne(2009)", "maggiorenne(1990, 2000)"])
    F("fattoriale", "fattoriale(n)", 6, "medio", f"Scrivi {C('fattoriale(n)')} con un ciclo o in modo ricorsivo.", "function fattoriale(n) {\n    return n <= 1 ? 1 : n * fattoriale(n - 1);\n}", "fattoriale(n)", [f"fattoriale({n})" for n in [0, 1, 5, 3, 7, 10, 12]])
    F("fibonacci", "fibonacci(n)", 6, "medio", f"Scrivi {C('fibonacci(n)')}: fibonacci(1) e fibonacci(2) valgono 1, gli altri sono la somma dei due precedenti.", "function fibonacci(n) {\n    let a = 1, b = 1;\n    for (let i = 2; i < n; i++) [a, b] = [b, a + b];\n    return b;\n}", "fibonacci(n)", [f"fibonacci({n})" for n in [1, 2, 6, 10, 15, 20, 30]])
    F("mcd", "mcd(a, b)", 6, "medio", f"Scrivi {C('mcd(a, b)')}: il massimo comune divisore.", "function mcd(a, b) {\n    return b === 0 ? a : mcd(b, a % b);\n}", "mcd(a, b)", [f"mcd({a}, {b})" for a, b in [(12, 18), (7, 3), (100, 75), (81, 27), (17, 5), (64, 48)]])
    F("primo", "ePrimo(n)", 6, "medio", f"Scrivi {C('ePrimo(n)')} che restituisce true se n è primo.", "function ePrimo(n) {\n    if (n < 2) return false;\n    for (let d = 2; d * d <= n; d++) {\n        if (n % d === 0) return false;\n    }\n    return true;\n}", "ePrimo(n)", [f"ePrimo({n})" for n in [2, 1, 9, 17, 25, 97, 100, 0]])
    F("scope", "contaChiamate()", 6, "difficile", f"Scrivi {C('crea()')} che restituisce una funzione: a ogni chiamata restituisce quante volte è stata chiamata. Lo stato sta in una closure.", "function crea() {\n    let n = 0;\n    return () => ++n;\n}", "crea()", ["(() => { const c = crea(); return c(); })()", "(() => { const c = crea(); c(); return c(); })()", "(() => { const c = crea(), d = crea(); c(); c(); d(); return c() + d(); })()", "(() => { const c = crea(); c(); c(); c(); return c(); })()"])
    # stringhe
    for nome, t, e, args in [("maiuscolo", "la stringa in maiuscolo", "s.toUpperCase()", PAROLE), ("primaLettera", "il primo carattere", "s[0]", PAROLE), ("ultimaLettera", "l'ultimo carattere", "s[s.length - 1]", PAROLE), ("contrario", "la stringa al contrario", '[...s].reverse().join("")', PAROLE), ("lunghezza", "quanti caratteri ha", "s.length", PAROLE), ("inGrassetto", "la stringa fra due asterischi", "`*${s}*`", PAROLE), ("senzaSpazi", "la stringa senza alcuno spazio", 's.replaceAll(" ", "")', FRASI), ("nParole", "quante parole ha", 's.split(" ").length', FRASI)]:
        F(f"s-{nome}", f"{nome}(s)", 4, "facile", f"Scrivi {C(nome + '(s)')} che restituisce {t}.", f"function {nome}(s) {{\n    return {e};\n}}", f"{nome}(s)", [f"{nome}({js(x)})" for x in r.sample(args, 7)])
    for nome, t, ref in [("capitalizza", "con la prima maiuscola e le altre minuscole", "return s[0].toUpperCase() + s.slice(1).toLowerCase();"), ("palindroma", "true se si legge uguale al contrario", 'return s === [...s].reverse().join("");'), ("contaVocali", "il numero di vocali", 'return [...s.toLowerCase()].filter(c => "aeiou".includes(c)).length;'), ("senzaVocali", "la stringa senza vocali", 'return s.replace(/[aeiou]/gi, "");'), ("iniziali", "le iniziali delle parole in maiuscolo, attaccate", 'return s.split(" ").map(w => w[0].toUpperCase()).join("");')]:
        F(f"s-{nome}", f"{nome}(s)", 4, "medio", f"Scrivi {C(nome + '(s)')} che restituisce {t}.", f"function {nome}(s) {{\n    {ref}\n}}", f"{nome}(s)", [f"{nome}({js(x)})" for x in r.sample(FRASI[:8] if nome in ("iniziali",) else PAROLE, 7)])
    F("s-tronca", "tronca(s, n)", 4, "medio", f"Scrivi {C('tronca(s, n)')}: se s supera n caratteri restituisce i primi n più «...», altrimenti s.", 'function tronca(s, n) {\n    return s.length > n ? s.slice(0, n) + "..." : s;\n}', "tronca(s, n)", [f"tronca({js(x)}, {r.randint(3, 12)})" for x in r.sample(PAROLE, 8)])
    F("s-conta", "conta(s, c)", 4, "medio", f"Scrivi {C('conta(s, c)')}: quante volte il carattere c compare in s.", "function conta(s, c) {\n    return s.split(c).length - 1;\n}", "conta(s, c)", [f'conta({js(x)}, "a")' for x in r.sample(PAROLE, 7)])
    F("s-email", "emailValida(s)", 4, "difficile", f"Scrivi {C('emailValida(s)')}: true se s contiene una sola chiocciola, non all'inizio, con almeno un punto dopo.", 'function emailValida(s) {\n    const k = s.indexOf("@");\n    return k > 0 && k === s.lastIndexOf("@") && s.indexOf(".", k) > k;\n}', "emailValida(s)", [f"emailValida({js(x)})" for x in ["a@b.it", "@b.it", "a@b", "a@@b.it", "marta@posta.com", "x.y@z", "semplice", "a.b@c.d"]])
    # array
    A = lambda r, lo=-9, hi=30, k=None: "[" + ", ".join(str(r.randint(lo, hi)) for _ in range(k or r.randint(2, 7))) + "]"
    for nome, t, ref in [("sommaArray", "la somma", "return a.reduce((s, x) => s + x, 0);"), ("massimoArray", "il massimo", "return Math.max(...a);"), ("minimoArray", "il minimo", "return Math.min(...a);"), ("mediaArray", "la media", "return a.reduce((s, x) => s + x, 0) / a.length;"), ("primoElemento", "il primo elemento", "return a[0];"), ("ultimoElemento", "l'ultimo elemento", "return a[a.length - 1];"), ("quantiPari", "quanti valori sono pari", "return a.filter(x => x % 2 === 0).length;"), ("ampiezza", "la differenza fra massimo e minimo", "return Math.max(...a) - Math.min(...a);")]:
        F(f"a-{nome}", f"{nome}(a)", 7, "facile", f"Scrivi {C(nome + '(a)')}: riceve un array di numeri e restituisce {t}.", f"function {nome}(a) {{\n    {ref}\n}}", f"{nome}(a)", [f"{nome}({A(r)})" for _ in range(8)])
    for nome, t, ref in [("alContrario", "un nuovo array al contrario, senza modificare a", "return [...a].reverse();"), ("ordinato", "un nuovo array in ordine crescente", "return [...a].sort((x, y) => x - y);"), ("senzaDoppioni", "un nuovo array senza doppioni", "return [...new Set(a)];"), ("primiDue", "un array con i primi due elementi", "return a.slice(0, 2);"), ("conAggiunta", "un nuovo array con uno 0 in fondo", "return [...a, 0];"), ("senzaPrimo", "un nuovo array senza il primo elemento", "return a.slice(1);")]:
        F(f"a-{nome}", f"{nome}(a)", 7, "medio", f"Scrivi {C(nome + '(a)')} che restituisce {t}.", f"function {nome}(a) {{\n    {ref}\n}}", f"{nome}(a)", [f"{nome}({A(r, 1, 9)})" for _ in range(8)])
    F("a-rest", "sommaTutti(...n)", 7, "medio", f"Scrivi {C('sommaTutti')} con un parametro rest: riceve quanti numeri vuoi e restituisce la somma.", "function sommaTutti(...n) {\n    return n.reduce((s, x) => s + x, 0);\n}", "sommaTutti(...n)", ["sommaTutti(1, 2)", "sommaTutti(5)", "sommaTutti()", "sommaTutti(1, 2, 3, 4, 5)", "sommaTutti(-1, 1, 10)"])
    F("a-unisci", "unisci(a, b)", 7, "facile", f"Scrivi {C('unisci(a, b)')} che con lo spread restituisce un nuovo array con tutti gli elementi di a e poi di b.", "function unisci(a, b) {\n    return [...a, ...b];\n}", "unisci(a, b)", [f"unisci({A(r, 1, 9, 2)}, {A(r, 1, 9, 3)})" for _ in range(6)])
    F("a-contiene", "contiene(a, x)", 7, "facile", f"Scrivi {C('contiene(a, x)')}: true se x è nell'array.", "function contiene(a, x) {\n    return a.includes(x);\n}", "contiene(a, x)", [f"contiene({A(r, 1, 6, 4)}, {r.randint(1, 8)})" for _ in range(8)])
    F("a-mescola", "mescola(a, r)", 7, "difficile", f"Scrivi {C('scambia(a, i, j)')} che scambia due posizioni dell'array con la destrutturazione e restituisce l'array stesso: è il passo base dell'algoritmo di Fisher-Yates.", "function scambia(a, i, j) {\n    [a[i], a[j]] = [a[j], a[i]];\n    return a;\n}", "scambia(a, i, j)", [f"scambia({A(r, 1, 9, 4)}, {r.randint(0, 1)}, {r.randint(2, 3)})" for _ in range(6)])
    F("a-piatto", "appiattisci(m)", 7, "difficile", f"Scrivi {C('appiattisci(m)')}: riceve un array di array e restituisce un unico array.", "function appiattisci(m) {\n    return m.flat();\n}", "appiattisci(m)", ["appiattisci([[1, 2], [3]])", "appiattisci([[], [1]])", "appiattisci([[5], [6], [7, 8]])", "appiattisci([[9, 9]])"])
    # callback
    for nome, t, ref in [("doppi", "ogni numero raddoppiato", "a.map(x => x * 2)"), ("soloPari", "solo i pari", "a.filter(x => x % 2 === 0)"), ("soloPositivi", "solo i positivi", "a.filter(x => x > 0)"), ("comeTesto", "ogni numero come stringa fra parentesi quadre", "a.map(x => `[${x}]`)"), ("sommaQuadrati", "la somma dei quadrati", "a.reduce((s, x) => s + x * x, 0)"), ("tuttiPositivi", "true se sono tutti positivi", "a.every(x => x > 0)"), ("unNegativo", "true se c'è almeno un negativo", "a.some(x => x < 0)"), ("primoPari", "il primo pari (undefined se manca)", "a.find(x => x % 2 === 0)"), ("indiceMassimo", "la posizione del massimo", "a.indexOf(Math.max(...a))")]:
        F(f"cb-{nome}", f"{nome}(a)", 8, "facile" if len(ref) < 30 else "medio", f"Scrivi {C(nome + '(a)')} con i metodi degli array: riceve un array di numeri e restituisce {t}.", f"const {nome} = a => {ref};", f"{nome}(a)", [f"{nome}({A(r)})" for _ in range(8)])
    F("cb-applica", "applica(f, x)", 8, "facile", f"Scrivi {C('applica(f, x)')} che chiama la callback f con x e restituisce il risultato.", "function applica(f, x) {\n    return f(x);\n}", "applica(f, x)", ["applica(x => x + 1, 4)", "applica(x => x * x, 5)", 'applica(s => s.length, "ciao")', "applica(Math.sqrt, 81)", "applica(x => !x, true)"])
    F("cb-due-volte", "dueVolte(f, x)", 8, "medio", f"Scrivi {C('dueVolte(f, x)')} che applica f due volte: f(f(x)).", "const dueVolte = (f, x) => f(f(x));", "dueVolte(f, x)", ["dueVolte(x => x + 1, 4)", "dueVolte(x => x * x, 3)", 'dueVolte(s => s + "!", "ciao")', "dueVolte(x => x / 2, 40)"])
    F("cb-mio-map", "mioMap(a, f)", 8, "difficile", f"Scrivi {C('mioMap(a, f)')}: fa quello che fa {C('a.map(f)')}, ma con un ciclo.", "function mioMap(a, f) {\n    const r = [];\n    for (const x of a) r.push(f(x));\n    return r;\n}", "mioMap(a, f)", ["mioMap([1, 2], x => x * 2)", "mioMap([], x => x)", "mioMap([3], x => x + 1)", 'mioMap(["a", "b"], s => s + s)'])
    F("cb-mio-filter", "mioFilter(a, f)", 8, "difficile", f"Scrivi {C('mioFilter(a, f)')}: fa quello che fa {C('a.filter(f)')}, ma con un ciclo.", "function mioFilter(a, f) {\n    const r = [];\n    for (const x of a) {\n        if (f(x)) r.push(x);\n    }\n    return r;\n}", "mioFilter(a, f)", ["mioFilter([1, 2, 3], x => x > 1)", "mioFilter([], x => x)", "mioFilter([4, 5], x => x % 2)", 'mioFilter(["a", ""], s => s)'])
    F("cb-mio-reduce", "mioReduce(a, f, ini)", 8, "boss", f"Scrivi {C('mioReduce(a, f, ini)')}: fa quello che fa {C('a.reduce(f, ini)')}, ma con un ciclo.", "function mioReduce(a, f, ini) {\n    let t = ini;\n    for (const x of a) t = f(t, x);\n    return t;\n}", "mioReduce(a, f, ini)", ["mioReduce([1, 2, 3], (s, x) => s + x, 0)", "mioReduce([], (s, x) => s + x, 7)", "mioReduce([2, 3], (s, x) => s * x, 1)", 'mioReduce(["a", "b"], (s, x) => s + x, "")'])
    # oggetti
    OB = '[{ nome: "Anna", eta: 30 }, { nome: "Teo", eta: 17 }, { nome: "Ivan", eta: 45 }]'
    for nome, t, ref, ch2 in [("descrivi", "la frase «nome (eta)»", "return `${p.nome} (${p.eta})`;", ['descrivi({ nome: "Anna", eta: 30 })', 'descrivi({ nome: "Teo", eta: 17 })', 'descrivi({ nome: "Ivan", eta: 5 })']), ("compleanno", "un nuovo oggetto con l'età aumentata di 1", "return { ...p, eta: p.eta + 1 };", ['compleanno({ nome: "Anna", eta: 30 })', 'compleanno({ nome: "Teo", eta: 17 })', 'compleanno({ nome: "Ivan", eta: 5 })']), ("chiavi", "quante chiavi ha l'oggetto", "return Object.keys(p).length;", ["chiavi({ a: 1 })", "chiavi({})", "chiavi({ a: 1, b: 2, c: 3 })"]), ("haNome", "true se ha la chiave nome", 'return "nome" in p;', ['haNome({ nome: "x" })', "haNome({})", "haNome({ a: 1 })", 'haNome({ a: 1, nome: "" })'])]:
        F(f"o-{nome}", f"{nome}(p)", 9, "facile", f"Scrivi {C(nome + '(p)')}: riceve un oggetto e restituisce {t}.", f"function {nome}(p) {{\n    {ref}\n}}", f"{nome}(p)", ch2, n_vis=2)
    for nome, t, ref in [("nomi", "l'array dei nomi", "l.map(p => p.nome)"), ("maggiorenni", "l'array delle persone con almeno 18 anni", "l.filter(p => p.eta >= 18)"), ("etaMedia", "l'età media", "l.reduce((s, p) => s + p.eta, 0) / l.length"), ("piuGiovane", "il nome del più giovane", "[...l].sort((a, b) => a.eta - b.eta)[0].nome"), ("cerca", "l'età di Teo", 'l.find(p => p.nome === "Teo").eta')]:
        F(f"o-{nome}", f"{nome}(l)", 9, "medio", f"Scrivi {C(nome + '(l)')}: riceve un array di oggetti con {C('nome')} ed {C('eta')} e restituisce {t}.", f"const {nome} = l => {ref};", f"{nome}(l)", [f"{nome}({OB})", f'{nome}([{{ nome: "Teo", eta: 20 }}, {{ nome: "Nina", eta: 8 }}])', f'{nome}([{{ nome: "Teo", eta: 70 }}, {{ nome: "Ada", eta: 40 }}, {{ nome: "Bo", eta: 18 }}])'], n_vis=2)
    F("o-conta", "contaLettere(s)", 9, "difficile", f"Scrivi {C('contaLettere(s)')}: restituisce un oggetto con quante volte compare ogni carattere.", "function contaLettere(s) {\n    const f = {};\n    for (const c of s) f[c] = (f[c] || 0) + 1;\n    return f;\n}", "contaLettere(s)", ['contaLettere("anna")', 'contaLettere("a")', 'contaLettere("aab")', 'contaLettere("osso")'])
    F("o-classe-punto", "class Punto", 9, "medio", f"Scrivi la classe {C('Punto')} con il costruttore {C('(x, y)')} e il metodo {C('distanza()')} che restituisce la distanza dall'origine.", "class Punto {\n    constructor(x, y) {\n        this.x = x;\n        this.y = y;\n    }\n    distanza() {\n        return Math.hypot(this.x, this.y);\n    }\n}", "class Punto", ["new Punto(3, 4).distanza()", "new Punto(0, 0).distanza()", "new Punto(6, 8).distanza()", "new Punto(5, 12).distanza()"])
    F("o-classe-pila", "class Pila", 9, "difficile", f"Scrivi la classe {C('Pila')} con i metodi {C('metti(x)')}, che restituisce la pila stessa per poterli concatenare, {C('togli()')} e il getter {C('quanti')}.", "class Pila {\n    #v = [];\n    metti(x) {\n        this.#v.push(x);\n        return this;\n    }\n    togli() {\n        return this.#v.pop();\n    }\n    get quanti() {\n        return this.#v.length;\n    }\n}", "class Pila", ["new Pila().metti(1).metti(2).togli()", "new Pila().metti(1).metti(2).quanti", "new Pila().quanti", "new Pila().metti(5).togli()"])
    F("o-classe-ered", "Quadrato extends Rettangolo", 9, "difficile", f"Scrivi {C('Rettangolo')} con {C('(b, h)')} e il metodo {C('area()')}, e {C('Quadrato extends Rettangolo')} con {C('(l)')}, che chiama {C('super')}.", "class Rettangolo {\n    constructor(b, h) {\n        this.b = b;\n        this.h = h;\n    }\n    area() {\n        return this.b * this.h;\n    }\n}\nclass Quadrato extends Rettangolo {\n    constructor(l) {\n        super(l, l);\n    }\n}", "class Quadrato", ["new Quadrato(3).area()", "new Rettangolo(2, 5).area()", "new Quadrato(7).area()", "new Quadrato(2) instanceof Rettangolo"])
    F("o-setter", "class Temperatura", 9, "difficile", f"Scrivi la classe {C('Temperatura')} con il costruttore {C('(c)')}, il getter {C('f')} che restituisce i Fahrenheit e il setter {C('f')} che aggiorna {C('c')}.", "class Temperatura {\n    constructor(c) {\n        this.c = c;\n    }\n    get f() {\n        return this.c * 9 / 5 + 32;\n    }\n    set f(v) {\n        this.c = (v - 32) * 5 / 9;\n    }\n}", "class Temperatura", ["new Temperatura(0).f", "new Temperatura(100).f", "(() => { const t = new Temperatura(0); t.f = 212; return t.c; })()", "(() => { const t = new Temperatura(0); t.f = 32; return t.f; })()"])
    # date, errori, ordinamenti
    F("d-sortnum", "ordinaNumeri(a)", 10, "facile", f"Scrivi {C('ordinaNumeri(a)')}: restituisce un nuovo array in ordine crescente. Attenzione: {C('sort()')} senza argomenti confronta come testo.", "const ordinaNumeri = a => [...a].sort((x, y) => x - y);", "ordinaNumeri(a)", ["ordinaNumeri([10, 9, 1])", "ordinaNumeri([100, 20, 3])", "ordinaNumeri([5, -1, 0])", "ordinaNumeri([7])"])
    F("d-sortparole", "perLunghezza(a)", 10, "medio", f"Scrivi {C('perLunghezza(a)')}: nuovo array di parole dalla più corta alla più lunga.", "const perLunghezza = a => [...a].sort((x, y) => x.length - y.length);", "perLunghezza(a)", ['perLunghezza(["ciao", "a", "mare"])', 'perLunghezza(["xxx", "yy"])', 'perLunghezza(["zaino", "re", "sole"])'])
    F("d-alfa", "alfabetico(a)", 10, "medio", f"Scrivi {C('alfabetico(a)')}: nuovo array di parole in ordine alfabetico con {C('localeCompare')}.", "const alfabetico = a => [...a].sort((x, y) => x.localeCompare(y));", "alfabetico(a)", ['alfabetico(["pera", "mela", "uva"])', 'alfabetico(["b", "a"])', 'alfabetico(["zeta", "alfa", "eta"])'])
    F("d-anno", "annoDi(d)", 10, "facile", f"Scrivi {C('annoDi(d)')}: riceve un {C('Date')} e restituisce l'anno.", "const annoDi = d => d.getFullYear();", "annoDi(d)", ["annoDi(new Date(2020, 0, 1))", "annoDi(new Date(1999, 11, 31))", "annoDi(new Date(2030, 5, 15))"])
    F("d-mese", "meseDi(d)", 10, "facile", f"Scrivi {C('meseDi(d)')}: riceve un {C('Date')} e restituisce il mese da 1 a 12.", "const meseDi = d => d.getMonth() + 1;", "meseDi(d)", ["meseDi(new Date(2020, 0, 1))", "meseDi(new Date(1999, 11, 31))", "meseDi(new Date(2030, 5, 15))"])
    F("d-weekend", "fineSettimana(d)", 10, "medio", f"Scrivi {C('fineSettimana(d)')}: true se la data è sabato o domenica.", "const fineSettimana = d => d.getDay() === 0 || d.getDay() === 6;", "fineSettimana(d)", ["fineSettimana(new Date(2025, 0, 4))", "fineSettimana(new Date(2025, 0, 6))", "fineSettimana(new Date(2025, 0, 5))", "fineSettimana(new Date(2025, 0, 8))"])
    F("e-sicuro", "dividi(a, b)", 10, "medio", f"Scrivi {C('dividi(a, b)')}: se b è 0 lancia {C('new Error(\"divisione per zero\")')}, altrimenti restituisce a / b.", 'function dividi(a, b) {\n    if (b === 0) throw new Error("divisione per zero");\n    return a / b;\n}', "dividi(a, b)", ["dividi(8, 2)", "dividi(9, 3)", '(() => { try { return dividi(1, 0); } catch (e) { return e.message; } })()', "dividi(0, 5)"])
    F("e-json", "leggiJson(s)", 10, "medio", f"Scrivi {C('leggiJson(s)')}: restituisce l'oggetto in s, o {C('null')} se il JSON non è valido.", "function leggiJson(s) {\n    try {\n        return JSON.parse(s);\n    } catch (e) {\n        return null;\n    }\n}", "leggiJson(s)", ["leggiJson('{\"a\":1}')", 'leggiJson("{a")', "leggiJson('[1,2]')", 'leggiJson("")'])
    F("c-moltiplica", "moltiplicatore(k)", 10, "medio", f"Scrivi {C('moltiplicatore(k)')} che restituisce una funzione: moltiplica il suo argomento per k.", "const moltiplicatore = k => x => x * k;", "moltiplicatore(k)", ["moltiplicatore(2)(5)", "moltiplicatore(10)(3)", "moltiplicatore(0)(9)", "moltiplicatore(-1)(4)"])
    F("c-memo", "unaVolta(f)", 10, "boss", f"Scrivi {C('unaVolta(f)')}: restituisce una funzione che esegue f solo alla prima chiamata; poi restituisce sempre il primo risultato.", "function unaVolta(f) {\n    let fatto = false, r;\n    return (...a) => {\n        if (!fatto) {\n            fatto = true;\n            r = f(...a);\n        }\n        return r;\n    };\n}", "unaVolta(f)", ["(() => { const g = unaVolta(x => x + 1); g(1); return g(100); })()", "(() => { let n = 0; const g = unaVolta(() => ++n); g(); g(); return n; })()", "unaVolta(() => 7)()"])
    # asincrono
    F("as-attendi", "attendi(ms, v)", 12, "medio", f"Scrivi {C('attendi(ms, v)')}: restituisce una Promise che si risolve dopo ms millisecondi con il valore v.", 'function attendi(ms, v) {\n    return new Promise(res => setTimeout(() => res(v), ms));\n}', "attendi(ms, v)", ['await_(attendi(10, "fatto"))', "await_(attendi(500, 7))"], n_vis=1, prima="const await_ = p => { p.then(v => console.log(v)); return 'in corso'; };\n")
    F("as-json-str", "comeTesto(o)", 12, "facile", f"Scrivi {C('comeTesto(o)')}: restituisce l'oggetto come testo JSON.", "const comeTesto = o => JSON.stringify(o);", "comeTesto(o)", ['comeTesto({ a: 1 })', "comeTesto([1, 2])", 'comeTesto({ n: "x", b: true })', "comeTesto({})"])
    F("as-json-par", "campo(s, k)", 12, "facile", f"Scrivi {C('campo(s, k)')}: riceve un testo JSON e restituisce il valore della chiave k.", "const campo = (s, k) => JSON.parse(s)[k];", "campo(s, k)", ["campo('{\"a\":1}', 'a')", "campo('{\"n\":\"x\"}', 'n')", "campo('{\"b\":[1,2]}', 'b')", "campo('{\"c\":2}', 'z')"])


# ================================================================== che cosa stampa
def output(R, varianti=13):
    def O(id, ch, diff, title, gen, explain, n=varianti):
        r = rng("js-o-" + id)
        fatti = 0
        for i in range(n * 4):
            prima = len(R.tutti)
            R.O(f"o{ch}-{id}-{i}", title, ch, diff, gen(r).strip("\n"), explain)
            fatti += len(R.tutti) > prima
            if fatti >= n:
                break
    ri = lambda r, a=1, b=20: r.randint(a, b)
    O("let", 1, "facile", "let e riassegnazioni", lambda r: J('let x = «a»;\nlet y = x;\nx = x + «b»;\nconsole.log(x);\nconsole.log(y);', a=ri(r), b=ri(r)), f"{C('y = x')} copia il valore del momento: con i numeri, cambiare x dopo non cambia y.")
    O("concat", 1, "facile", "Testo più numero", lambda r: J('const a = "«a»";\nconst b = «b»;\nconsole.log(a + b);\nconsole.log(Number(a) + b);\nconsole.log(a * b);', a=ri(r), b=ri(r)), f"Con {C('+')}, se uno dei due è una stringa si attacca. Gli altri operatori, come {C('*')}, convertono a numero.")
    O("typeof", 1, "facile", "typeof", lambda r: J('console.log(typeof «a»);\nconsole.log(typeof "«a»");\nconsole.log(typeof («a» > «b»));\nconsole.log(typeof Number("«a»"));', a=ri(r), b=ri(r)), f"{C('typeof')} restituisce il tipo come stringa; {C('Number()')} dà sempre un numero.")
    O("template", 1, "facile", "Template literal", lambda r: J('const n = «a»;\nconsole.log(`${n} + 1 = ${n + 1}`);\nconsole.log(`${n}${n}`);', a=ri(r)), f"Dentro {C('${ }')} si calcola un'espressione; il resto è testo.")
    O("divisione", 2, "facile", "Divisione e resto", lambda r: J('const a = «a», b = «b»;\nconsole.log(a / b);\nconsole.log(Math.floor(a / b));\nconsole.log(a % b);', a=ri(r, 5, 60), b=r.choice([2, 4, 5, 8])), f"In JavaScript {C('/')} non tronca: per la parte intera serve {C('Math.floor')}.")
    O("precedenza", 2, "facile", "Precedenza", lambda r: J('const a = «a», b = «b», c = «c»;\nconsole.log(a + b * c);\nconsole.log((a + b) * c);\nconsole.log(a - b - c);\nconsole.log(2 ** «d» * c);', a=ri(r), b=ri(r, 1, 9), c=ri(r, 1, 9), d=ri(r, 1, 4)), f"{C('**')} viene prima di {C('*')} e {C('/')}, che vengono prima di {C('+')} e {C('-')}.")
    O("incremento", 2, "medio", "++ prima e dopo", lambda r: J('let x = «a»;\nconst y = x++;\nconst z = ++x;\nconsole.log(x, y, z);', a=ri(r, 0, 9)), f"{C('x++')} vale x prima dell'incremento, {C('++x')} dopo.")
    O("composte", 2, "facile", "Assegnazioni composte", lambda r: J('let x = «a»;\nx += «b»;\nx *= «c»;\nx -= «d»;\nx %= «e»;\nconsole.log(x);', a=ri(r, 1, 9), b=ri(r, 1, 9), c=ri(r, 2, 4), d=ri(r, 1, 9), e=ri(r, 3, 9)), f"{C('x += 3')} è {C('x = x + 3')}, e così via.")
    O("math", 2, "medio", "Arrotondare", lambda r: J('const x = «a»;\nconsole.log(Math.round(x));\nconsole.log(Math.floor(x));\nconsole.log(Math.ceil(x));\nconsole.log(Math.trunc(x));', a=round(r.uniform(-9, 9) + 0.01, 2)), f"Con i negativi {C('floor')} va verso il basso, {C('trunc')} toglie i decimali.")
    O("tofixed", 2, "medio", "toFixed dà una stringa", lambda r: J('const x = «a»;\nconst s = x.toFixed(1);\nconsole.log(s);\nconsole.log(typeof s);\nconsole.log(s + 1);\nconsole.log(Number(s) + 1);', a=round(r.uniform(1, 9), 2)), f"{C('toFixed')} restituisce una stringa: {C('+ 1')} attacca, non somma.")
    O("if", 3, "facile", "Quale ramo?", lambda r: J('const x = «a»;\nif (x > 10) {\n    console.log("grande");\n} else if (x > 5) {\n    console.log("medio");\n} else {\n    console.log("piccolo");\n}\nif (x % 2 === 0) {\n    console.log("pari");\n}', a=ri(r, 0, 20)), "In una catena si esegue solo il primo ramo vero; il secondo if è separato.")
    O("uguale", 3, "medio", "== e ===", lambda r: J('const a = «a»;\nconst b = "«a»";\nconsole.log(a == b);\nconsole.log(a === b);\nconsole.log(a !== b);\nconsole.log(a === Number(b));', a=ri(r)), f"{C('==')} converte il tipo, {C('===')} no.")
    O("falsy", 3, "medio", "Vero o falso?", lambda r: "const v = %s;\nif (v) {\n    console.log(\"vero\");\n} else {\n    console.log(\"falso\");\n}\nconsole.log(!v);\nconsole.log(!!v);" % r.choice(['0', '""', '"0"', '[]', 'null', '{}', 'NaN', '" "', '-1', 'undefined']), f"Falsy sono solo {C('false')}, {C('0')}, {C('\"\"')}, {C('null')}, {C('undefined')} e {C('NaN')}.", n=10)
    O("logici", 3, "medio", "|| e && restituiscono un operando", lambda r: "const a = %s, b = %s;\nconsole.log(a || b);\nconsole.log(a && b);\nconsole.log(a ?? b);" % (r.choice(['0', '""', '5', 'null', '"x"']), r.choice(['7', '"ok"', '0', 'null'])), f"{C('||')} dà il primo valore vero, {C('&&')} il primo falso, {C('??')} salta solo null e undefined.")
    O("ternario", 3, "facile", "Il ternario", lambda r: J('const n = «a»;\nconst t = n >= 18 ? "adulto" : n >= 13 ? "ragazzo" : "bambino";\nconsole.log(t);', a=ri(r, 5, 30)), "I ternari si leggono da sinistra: il primo vero decide.")
    O("switch", 3, "medio", "switch senza break", lambda r: J('const k = «a»;\nswitch (k) {\n    case 1:\n        console.log("uno");«b»\n    case 2:\n        console.log("due");\n    case 3:\n        console.log("tre");\n        break;\n    default:\n        console.log("altro");\n}', a=ri(r, 1, 4), b="\n        break;" if r.random() < .5 else ""), f"Senza {C('break')} si prosegue nei casi successivi.")
    O("switch-tipo", 3, "difficile", "switch usa ===", lambda r: J('const k = "«a»";\nswitch (k) {\n    case «a»:\n        console.log("numero");\n        break;\n    case "«a»":\n        console.log("stringa");\n        break;\n    default:\n        console.log("altro");\n}', a=ri(r)), f"{C('switch')} confronta con {C('===')}: il tipo conta.")
    O("str-metodi", 4, "facile", "Metodi delle stringhe", lambda r: J('const s = «a»;\nconsole.log(s.length);\nconsole.log(s.toUpperCase());\nconsole.log(s.charAt(1));\nconsole.log(s.indexOf("a"));', a=js(r.choice(PAROLE))), f"{C('indexOf')} dà la prima posizione, da 0, o -1 se manca.")
    O("slice", 4, "medio", "slice", lambda r: J('const s = «a»;\nconsole.log(s.slice(«b»));\nconsole.log(s.slice(0, «b»));\nconsole.log(s.slice(-«c»));\nconsole.log(s.slice(1, -1));', a=js(r.choice(PAROLE)), b=ri(r, 1, 3), c=ri(r, 1, 3)), "La fine è esclusa; un indice negativo conta dal fondo.")
    O("immutabile", 4, "medio", "Le stringhe non cambiano", lambda r: J('let s = «a»;\ns.toUpperCase();\nconsole.log(s);\ns = s.toUpperCase();\nconsole.log(s);\nconsole.log(s[0] + s[«b»].toLowerCase());', a=js(r.choice(PAROLE[:15])), b=ri(r, 1, 3)), "Ogni metodo restituisce una stringa nuova: se non la salvi, si perde.")
    O("catena", 4, "medio", "Metodi in catena", lambda r: J('const s = "  «a»  ";\nconsole.log(s.trim().toUpperCase().slice(0, 3));\nconsole.log(s.length);\nconsole.log(s.trim().length);', a=r.choice(PAROLE)), "La catena si legge da sinistra; ogni metodo lavora sul risultato del precedente.")
    O("split", 4, "medio", "split e join", lambda r: J('const p = «a».split(" ");\nconsole.log(p.length);\nconsole.log(p[0]);\nconsole.log(p.join("-"));', a=js(r.choice(FRASI))), f"{C('split')} crea un array, {C('join')} lo riattacca.")
    O("for", 5, "facile", "Un ciclo for", lambda r: J('for (let i = «a»; i < «b»; i += «c») {\n    console.log(i);\n}', a=ri(r, 0, 5), b=ri(r, 8, 20), c=ri(r, 2, 4)), "La condizione si controlla prima di ogni giro, il passo si esegue alla fine.")
    O("while", 5, "facile", "Un ciclo while", lambda r: J('let n = «a»;\nlet c = 0;\nwhile (n > 1) {\n    n = Math.floor(n / 2);\n    c++;\n}\nconsole.log(n, c);', a=ri(r, 2, 200)), "Il ciclo continua finché la condizione è vera.")
    O("dowhile", 5, "medio", "do...while", lambda r: J('let i = «a»;\ndo {\n    console.log(i);\n    i++;\n} while (i < «b»);', a=ri(r, 3, 9), b=ri(r, 1, 7)), f"{C('do...while')} controlla dopo: il corpo si esegue almeno una volta.")
    O("break", 5, "medio", "break e continue", lambda r: J('for (let i = 1; i <= 10; i++) {\n    if (i % «a» === 0) continue;\n    if (i > «b») break;\n    console.log(i);\n}', a=ri(r, 2, 4), b=ri(r, 3, 8)), f"{C('continue')} salta al giro dopo, {C('break')} esce.")
    O("annidati", 5, "medio", "Cicli annidati", lambda r: J('let c = 0;\nfor (let i = 0; i < «a»; i++) {\n    for (let j = i; j < «b»; j++) {\n        c++;\n    }\n}\nconsole.log(c);', a=ri(r, 2, 4), b=ri(r, 3, 5)), "Il ciclo interno riparte da capo a ogni giro di quello esterno, qui da i.")
    O("forof", 5, "facile", "for...of su una stringa", lambda r: J('let r = "";\nfor (const c of «a») {\n    r = c + r;\n}\nconsole.log(r);', a=js(r.choice(PAROLE))), f"{C('for...of')} scorre i caratteri; mettendo c davanti si ottiene la stringa al contrario.")
    O("return", 6, "facile", "return e stampa", lambda r: J('function f(x) {\n    console.log(x);\n    return x * «a»;\n    console.log("mai");\n}\nconst y = f(«b»);\nconsole.log(y);', a=ri(r, 2, 5), b=ri(r)), f"Dopo {C('return')} la funzione finisce: il resto non si esegue.")
    O("undefined", 6, "facile", "Senza return", lambda r: J('function f(x) {\n    x * «a»;\n}\nconsole.log(f(«b»));\nconst g = x => x * «a»;\nconsole.log(g(«b»));', a=ri(r, 2, 5), b=ri(r)), f"Senza {C('return')} si ottiene {C('undefined')}; una freccia senza graffe restituisce da sola.")
    O("default", 6, "medio", "Parametri predefiniti", lambda r: J('function f(a, b = «x») {\n    return a + b;\n}\nconsole.log(f(1));\nconsole.log(f(1, «y»));\nconsole.log(f(1, undefined));\nconsole.log(f(1, null));', x=ri(r), y=ri(r)), f"Il predefinito scatta solo con {C('undefined')}; {C('null')} è un valore, e {C('1 + null')} fa 1.")
    O("scope", 6, "medio", "Scope", lambda r: J('let x = «a»;\nfunction f() {\n    let x = «b»;\n    x++;\n    return x;\n}\nconsole.log(f());\nconsole.log(x);\n{\n    let x = «c»;\n    console.log(x);\n}\nconsole.log(x);', a=ri(r), b=ri(r), c=ri(r)), f"Un {C('let')} interno nasconde quello esterno solo dentro il suo blocco.")
    O("globale", 6, "medio", "Cambiare una variabile esterna", lambda r: J('let n = «a»;\nfunction f() {\n    n += «b»;\n}\nf();\nf();\nconsole.log(n);', a=ri(r), b=ri(r, 1, 9)), "Senza una dichiarazione interna, la funzione lavora sulla variabile esterna.")
    O("hoisting", 6, "difficile", "Chiamare prima di dichiarare", lambda r: J('console.log(f(«a»));\nfunction f(x) {\n    return x + «b»;\n}\ntry {\n    console.log(g(«a»));\n} catch (e) {\n    console.log(e.name);\n}\nconst g = x => x;', a=ri(r), b=ri(r)), f"Le dichiarazioni {C('function')} si possono usare prima; una {C('const')} no ({C('ReferenceError')}).", n=8)
    O("ricorsione", 6, "difficile", "Ricorsione", lambda r: J('function f(n) {\n    if (n <= 0) return «a»;\n    return n + f(n - «b»);\n}\nconsole.log(f(«c»));', a=ri(r, 0, 3), b=ri(r, 1, 2), c=ri(r, 3, 9)), "Ogni chiamata aspetta il risultato della successiva: il conto si chiude dal caso base.")
    O("arr-base", 7, "facile", "Indici e length", lambda r: J('const a = [«a», «b», «c»];\nconsole.log(a[0]);\nconsole.log(a[a.length - 1]);\nconsole.log(a[«d»]);\nconsole.log(a.length);', a=ri(r), b=ri(r), c=ri(r), d=r.choice([1, 3, 5])), f"Fuori dai limiti non c'è un errore: si ottiene {C('undefined')}.")
    O("arr-push", 7, "facile", "push, pop, shift, unshift", lambda r: J('const a = [«a», «b»];\na.push(«c»);\na.unshift(«d»);\nconst x = a.pop();\nconst y = a.shift();\nconsole.log(a, x, y);', a=ri(r), b=ri(r), c=ri(r), d=ri(r)), f"{C('push')}/{C('pop')} lavorano in fondo, {C('unshift')}/{C('shift')} all'inizio.")
    O("arr-rif", 7, "medio", "Riferimenti", lambda r: J('const a = [«a», «b»];\nconst b = a;\nconst c = [...a];\nb.push(«c»);\nconsole.log(a.length, b.length, c.length);\nconsole.log(a === b, a === c);', a=ri(r), b=ri(r), c=ri(r)), "b è lo stesso array di a, c è una copia.")
    O("arr-sort", 7, "medio", "sort() confronta come testo", lambda r: J('const a = [«a», «b», «c», «d»];\nconsole.log([...a].sort());\nconsole.log([...a].sort((x, y) => x - y));', a=ri(r, 1, 9), b=ri(r, 10, 30), c=ri(r, 100, 300), d=ri(r, 2, 9)), f"Senza funzione di confronto, {C('sort')} ordina come testo: 100 viene prima di 9.")
    O("arr-splice", 7, "difficile", "slice o splice", lambda r: J('const a = [1, 2, 3, 4, 5, 6];\nconst s = a.slice(«b», «c»);\nconst t = a.splice(«b», «d»);\nconsole.log(s);\nconsole.log(t);\nconsole.log(a);', b=ri(r, 0, 2), c=ri(r, 3, 5), d=ri(r, 1, 2)), f"{C('slice')} non cambia l'array e il secondo numero è la fine; {C('splice')} lo cambia e il secondo numero è quanti togliere.")
    O("spread", 7, "facile", "Spread", lambda r: J('const a = [«a», «b»];\nconst b = [«c», ...a, «d»];\nconsole.log(b);\nconsole.log(Math.max(...b));', a=ri(r), b=ri(r), c=ri(r), d=ri(r)), "Lo spread inserisce gli elementi uno per uno.")
    O("rest", 7, "medio", "Rest", lambda r: J('function f(p, ...r) {\n    return r.length + p;\n}\nconsole.log(f(«a»));\nconsole.log(f(«a», «b», «c»));', a=ri(r), b=ri(r), c=ri(r)), "Il parametro rest raccoglie gli argomenti che restano; se non ce ne sono, è un array vuoto.")
    O("map", 8, "facile", "map", lambda r: J('const a = [«a», «b», «c»];\nconst d = a.map(x => x * «k»);\nconsole.log(d);\nconsole.log(a);', a=ri(r), b=ri(r), c=ri(r), k=ri(r, 2, 4)), f"{C('map')} crea un array nuovo e non cambia l'originale.")
    O("filter", 8, "facile", "filter", lambda r: J('const a = [«a», «b», «c», «d»];\nconsole.log(a.filter(x => x > «k»));\nconsole.log(a.filter(x => x % 2 === 0).length);', a=ri(r), b=ri(r), c=ri(r), d=ri(r), k=ri(r, 5, 15)), f"{C('filter')} tiene chi ha la condizione vera.")
    O("reduce", 8, "medio", "reduce", lambda r: J('const a = [«a», «b», «c»];\nconsole.log(a.reduce((s, x) => s + x, «k»));\nconsole.log(a.reduce((m, x) => x > m ? x : m, 0));', a=ri(r), b=ri(r), c=ri(r), k=ri(r, 0, 5)), "Il primo argomento accumula, il secondo valore di reduce è il punto di partenza.")
    O("foreach", 8, "medio", "forEach restituisce undefined", lambda r: J('const a = [«a», «b»];\nconst r = a.forEach((x, i) => console.log(i, x));\nconsole.log(r);', a=ri(r), b=ri(r)), f"{C('forEach')} chiama la funzione con valore e indice, ma non restituisce nulla.")
    O("catena-arr", 8, "medio", "Tre metodi in fila", lambda r: J('const r = [«a», «b», «c», «d», «e»]\n    .filter(x => x % 2 === «p»)\n    .map(x => x + «k»)\n    .reduce((s, x) => s + x, 0);\nconsole.log(r);', a=ri(r), b=ri(r), c=ri(r), d=ri(r), e=ri(r), p=r.randint(0, 1), k=ri(r, 1, 5)), "Si filtra, si trasforma, poi si riduce a un valore.")
    O("callback", 8, "medio", "Callback", lambda r: J('function fai(f, x) {\n    return f(x) + «a»;\n}\nconst doppio = n => n * 2;\nconsole.log(fai(doppio, «b»));\nconsole.log(fai(n => n - «c», «b»));', a=ri(r), b=ri(r), c=ri(r)), "Si passa la funzione, non il suo risultato.")
    O("find", 8, "medio", "find, some, every", lambda r: J('const a = [«a», «b», «c»];\nconsole.log(a.find(x => x > «k»));\nconsole.log(a.findIndex(x => x > «k»));\nconsole.log(a.some(x => x > «k»), a.every(x => x > «k»));', a=ri(r), b=ri(r), c=ri(r), k=ri(r, 3, 19)), f"Se non trova nulla, {C('find')} dà {C('undefined')} e {C('findIndex')} dà -1.")
    O("obj", 9, "facile", "Proprietà", lambda r: J('const p = { nome: «a», eta: «b» };\np.eta++;\np.citta = "Roma";\nconst k = "nome";\nconsole.log(p[k], p.eta, p.citta);\nconsole.log(Object.keys(p).length);\nconsole.log(p.boh);', a=js(r.choice(NOMI)), b=ri(r)), f"Una chiave in una variabile si legge con le quadre; una chiave che manca dà {C('undefined')}.")
    O("obj-rif", 9, "medio", "Oggetti e riferimenti", lambda r: J('const a = { n: «a» };\nconst b = a;\nconst c = { ...a };\nb.n = «b»;\nconsole.log(a.n, b.n, c.n);\nconsole.log(a === b, a === c);', a=ri(r), b=ri(r)), "b è lo stesso oggetto di a; lo spread crea una copia.")
    O("this", 9, "medio", "this", lambda r: J('const c = {\n    n: «a»,\n    piu() {\n        this.n += «b»;\n        return this;\n    },\n};\nconsole.log(c.piu().piu().n);', a=ri(r), b=ri(r, 1, 9)), f"Dentro un metodo, {C('this')} è l'oggetto; restituendolo si concatenano le chiamate.")
    O("classe", 9, "medio", "Una classe", lambda r: J('class A {\n    static n = 0;\n    constructor(x) {\n        this.x = x;\n        A.n++;\n    }\n    doppio() {\n        return this.x * 2;\n    }\n}\nconst a = new A(«a»);\nconst b = new A(«b»);\nconsole.log(a.doppio(), b.x, A.n);', a=ri(r), b=ri(r)), f"{C('static')} è uno solo, della classe; {C('this.x')} è di ogni oggetto.")
    O("eredita", 9, "difficile", "extends e super", lambda r: J('class A {\n    constructor(x) {\n        this.x = x;\n    }\n    f() {\n        return this.x + 1;\n    }\n}\nclass B extends A {\n    constructor(x) {\n        super(x * «a»);\n    }\n    f() {\n        return super.f() * «b»;\n    }\n}\nconsole.log(new B(«c»).f());\nconsole.log(new B(1) instanceof A);', a=ri(r, 2, 4), b=ri(r, 2, 4), c=ri(r, 1, 9)), f"{C('super(...)')} chiama il costruttore del padre, {C('super.f()')} il suo metodo.")
    O("getter", 9, "medio", "get e set", lambda r: J('class T {\n    #v = «a»;\n    get v() {\n        return this.#v;\n    }\n    set v(x) {\n        if (x > 0) this.#v = x;\n    }\n}\nconst t = new T();\nt.v = «b»;\nconsole.log(t.v);\nt.v = -1;\nconsole.log(t.v);', a=ri(r), b=ri(r)), "Il setter controlla il valore: se non passa, resta quello di prima.")
    O("destr", 10, "facile", "Destrutturazione", lambda r: J('const [a, b = «d», ...c] = [«x», undefined, «y», «z»];\nconsole.log(a, b, c);\nconst { n, m = «d», ...resto } = { n: «x», k: «y», j: «z» };\nconsole.log(n, m, resto);', d=ri(r), x=ri(r), y=ri(r), z=ri(r)), f"Il predefinito scatta con {C('undefined')}; il rest raccoglie il resto.")
    O("scambio", 10, "facile", "Lo scambio", lambda r: J('let a = «x», b = «y»;\n[a, b] = [b, a + b];\nconsole.log(a, b);', x=ri(r), y=ri(r)), "A destra si calcola tutto prima di assegnare.")
    O("data", 10, "medio", "I mesi partono da 0", lambda r: J('const d = new Date(«a», «m», «g»);\nconsole.log(d.getFullYear());\nconsole.log(d.getMonth());\nconsole.log(d.getDate());\nconsole.log(d.getDay());', a=ri(r, 2000, 2030), m=ri(r, 0, 11), g=ri(r, 1, 28)), f"{C('getMonth')} va da 0 a 11, {C('getDay')} da 0 (domenica) a 6, {C('getDate')} è il giorno del mese.")
    O("closure", 10, "medio", "Closure", lambda r: J('function crea(k) {\n    let n = «a»;\n    return () => {\n        n += k;\n        return n;\n    };\n}\nconst f = crea(«b»);\nconst g = crea(«c»);\nf();\nconsole.log(f(), g());', a=ri(r, 0, 9), b=ri(r, 1, 9), c=ri(r, 1, 9)), "Ogni chiamata a crea ha la sua variabile n.")
    O("timer", 10, "medio", "setTimeout e ordine", lambda r: J('console.log("a");\nsetTimeout(() => console.log("b"), «x»);\nsetTimeout(() => console.log("c"), «y»);\nconsole.log("d");', x=r.choice([0, 100, 500, 1000]), y=r.choice([10, 200, 700, 1500])), "Prima tutto il codice normale, poi i timer, dal più breve.")
    O("let-var", 10, "difficile", "let e var nei timer", lambda r: J('for («k» i = 0; i < «n»; i++) {\n    setTimeout(() => console.log(i), 0);\n}', k=r.choice(["let", "var"]), n=ri(r, 1, 4)), f"Con {C('let')} ogni giro ha la sua i; con {C('var')} ce n'è una sola, che alla fine vale n.")
    O("try", 10, "medio", "try, catch, finally", lambda r: J('function f(x) {\n    try {\n        if (x > «a») throw new Error("troppo");\n        console.log("ok");\n        return 1;\n    } catch (e) {\n        console.log(e.message);\n        return 2;\n    } finally {\n        console.log("fine");\n    }\n}\nconsole.log(f(«b»));', a=ri(r, 3, 9), b=ri(r, 1, 12)), f"{C('finally')} si esegue sempre, anche dopo un {C('return')}.")
    O("errore-nome", 10, "difficile", "Che errore è?", lambda r: "try {\n    %s\n} catch (e) {\n    console.log(e.name);\n}" % r.choice(['const a = 1;\n    a = 2;', 'console.log(nonEsiste);', 'null.x;', 'const f = 5;\n    f();', 'new Array(-1);', 'JSON.parse("{");', 'undefined.length;']), f"{C('TypeError')}: valore sbagliato; {C('ReferenceError')}: nome che non esiste; {C('RangeError')}: fuori dai limiti; {C('SyntaxError')}: testo da analizzare sbagliato.", n=6)
    # 11: DOM non si stampa, ma la logica sulle stringhe di HTML sì
    O("html-str", 11, "facile", "Costruire HTML come testo", lambda r: J('const l = [«a»];\nconst html = l.map(x => `<li>${x}</li>`).join("");\nconsole.log(`<ul>${html}</ul>`);\nconsole.log(l.length);', a=", ".join(js(x) for x in r.sample(NOMI, r.randint(1, 3)))), f"{C('map')} e {C('join')} sono il modo più comune di costruire una lista.")
    O("classlist-sim", 11, "medio", "Un toggle a mano", lambda r: J('const classi = new Set(["a"]);\nconst toggle = c => classi.has(c) ? classi.delete(c) : classi.add(c);\ntoggle("b");\ntoggle("a");«x»\nconsole.log([...classi].join(" ") || "nessuna");', x='\ntoggle("c");' if r.random() < .5 else ""), f"Funziona come {C('classList.toggle')}: se la classe c'è la toglie, se manca la aggiunge.", n=2)
    O("evento-ordine", 11, "medio", "I gestori si chiamano dopo", lambda r: J('const gestori = [];\nconst su = f => gestori.push(f);\nsu(() => console.log("«a»"));\nconsole.log("registrato");\nsu(() => console.log("«b»"));\ngestori.forEach(f => f());', a=r.choice(NOMI), b=r.choice(PAROLE)), f"Come con {C('addEventListener')}: registrare una funzione non la esegue.")
    O("nodelist-sim", 11, "medio", "Spread su un elenco", lambda r: J('const elenco = new Set([«a»]);\nconsole.log(typeof elenco.map);\nconsole.log([...elenco].map(x => x * 2));\nconsole.log(elenco.size);', a=", ".join(str(x) for x in r.sample(range(1, 30), r.randint(1, 4)))), f"Come una NodeList, un Set non ha {C('map')}: si converte prima con lo spread.")
    O("keys", 11, "facile", "Quale tasto?", lambda r: J('const e = { key: "«k»" };\nswitch (e.key) {\n    case "ArrowUp": console.log("su"); break;\n    case "ArrowDown": console.log("giù"); break;\n    case "Enter": console.log("invio"); break;\n    default: console.log("altro: " + e.key);\n}', k=r.choice(["ArrowUp", "ArrowDown", "Enter", "a", "Escape", "b", "Tab"])), f"{C('e.key')} contiene il nome del tasto.", n=7)
    O("promise", 12, "medio", "Promise e timer", lambda r: J('console.log("«a»");\nsetTimeout(() => console.log("«b»"), «t»);\nPromise.resolve().then(() => console.log("«c»"));\nconsole.log("«d»");', a=r.choice("abc"), b=r.choice("def"), c=r.choice("ghi"), d=r.choice("lmn"), t=r.choice([0, 10, 100])), "Prima il codice normale, poi le promesse già pronte, infine i timer.", n=9)
    O("then", 12, "medio", "Catena di then", lambda r: J('Promise.resolve(«a»)\n    .then(x => x + «b»)\n    .then(x => {\n        console.log(x);\n        return x * 2;\n    })\n    .then(x => console.log(x));', a=ri(r), b=ri(r)), f"Ogni {C('then')} riceve ciò che ha restituito il precedente.")
    O("catch", 12, "medio", "catch e finally", lambda r: J('Promise.«k»(«a»)\n    .then(x => {\n        console.log("then", x);\n        return x + 1;\n    })\n    .catch(e => {\n        console.log("catch", e);\n        return 0;\n    })\n    .then(x => console.log("dopo", x))\n    .finally(() => console.log("fine"));', k=r.choice(["resolve", "reject"]), a=ri(r)), f"{C('catch')} salta i then dopo un rifiuto, e la catena riparte con ciò che restituisce.")
    O("await", 12, "medio", "async e await", lambda r: J('async function f() {\n    console.log("«a»");\n    const x = await Promise.resolve(«n»);\n    console.log(x);\n    return x + 1;\n}\nf().then(v => console.log(v));\nconsole.log("«b»");', a=r.choice("abc"), b=r.choice("xyz"), n=ri(r)), f"Il corpo parte subito, ma dopo {C('await')} si ferma: nel frattempo prosegue il resto.")
    O("async-ret", 12, "difficile", "Una funzione async restituisce una Promise", lambda r: J('async function f() {\n    return «n»;\n}\nconst x = f();\nconsole.log(x instanceof Promise);\nx.then(v => console.log(v + «k»));', n=ri(r), k=ri(r)), f"Anche con {C('return 5')}, chi chiama riceve una Promise.")
    O("await-attesa", 12, "difficile", "Due attese", lambda r: J('const dorme = (ms, v) => new Promise(r => setTimeout(() => r(v), ms));\nasync function f() {\n    const a = await dorme(«x», "a");\n    console.log(a);\n    const b = await dorme(«y», "b");\n    console.log(b);\n}\nf();\nsetTimeout(() => console.log("t"), «z»);', x=r.choice([100, 200, 300]), y=r.choice([100, 200, 300]), z=r.choice([50, 150, 250, 350, 450, 650])), f"Gli {C('await')} sono in sequenza: i tempi si sommano.")
    O("all", 12, "difficile", "Promise.all", lambda r: J('const dorme = (ms, v) => new Promise(r => setTimeout(() => r(v), ms));\nPromise.all([dorme(«x», "a"), dorme(«y», "b")]).then(v => console.log(v));\nPromise.race([dorme(«x», "a"), dorme(«y», "b")]).then(v => console.log(v));', x=r.choice([100, 300]), y=r.choice([50, 200, 400])), f"{C('all')} aspetta tutte e mantiene l'ordine; {C('race')} dà la prima che finisce.", n=6)
    O("json", 12, "facile", "JSON", lambda r: J('const o = { n: «a», l: [1, 2] };\nconst s = JSON.stringify(o);\nconsole.log(s);\nconsole.log(typeof s);\nconsole.log(JSON.parse(s).l.length);', a=ri(r)), f"{C('stringify')} dà un testo, {C('parse')} ricrea l'oggetto.")
    # 13: sfide extra
    O("x-trappole", 13, "boss", "Trappole del linguaggio", lambda r: "console.log(%s);" % r.choice(['0.1 + 0.2 === 0.3', 'typeof null', 'NaN === NaN', '[] == false', '"b" + "a" + +"a" + "a"', 'null == undefined', 'null === undefined', '[1, 2, 3].length = 0', '"10" - 1', '"10" + 1', '1 + 2 + "3"', '"1" + 2 + 3', 'typeof []', 'Array.isArray([])', '[10, 9, 8].sort()', 'parseInt("12px")', 'Number("12px")', 'Math.max()', 'Math.min()', '!!"false"', '+true', '[3] * [4]']), "JavaScript converte i tipi da solo: queste regole non sono intuitive, ed è il motivo per cui si usa ===.", n=20)


# ================================================================== quiz
BANCA = [
    (1, "facile", "Che cosa restituisce sempre prompt()?", ["Una stringa (o null)", "Un numero", "Un booleano", "Un array"], "Una stringa (o null)", "Per fare i conti serve convertire con Number()."),
    (1, "facile", "Quale dichiarazione impedisce di riassegnare la variabile?", ["const", "let", "var", "static"], "const", "let si può riassegnare; const no. Il contenuto di un oggetto const però può cambiare."),
    (1, "facile", "Che cosa stampa console.log?", ["Il valore nel terminale o nella console", "Una pagina", "Un avviso a schermo", "Niente, restituisce il valore"], "Il valore nel terminale o nella console", "alert mostra un avviso, console.log scrive nella console."),
    (1, "facile", "Come si scrive un template literal?", ["Fra apici inversi `...`", "Fra virgolette doppie", "Fra virgolette semplici", "Fra parentesi quadre"], "Fra apici inversi `...`", "Solo gli apici inversi accettano ${...}."),
    (1, "medio", "Quale parola è meglio non usare più nel codice nuovo?", ["var", "let", "const", "function"], "var", "var ha visibilità di funzione e crea confusione: si preferiscono let e const."),
    (1, "medio", "Come si controlla se x è NaN?", ["Number.isNaN(x)", "x === NaN", "x == NaN", "typeof x === 'NaN'"], "Number.isNaN(x)", "NaN non è uguale nemmeno a sé stesso."),
    (2, "facile", "Quale operatore calcola il resto?", ["%", "/", "**", "//"], "%", "// in JavaScript inizia un commento."),
    (2, "facile", "Quale operatore calcola la potenza?", ["**", "^", "^^", "pow"], "**", "^ è lo XOR bit a bit, non la potenza."),
    (2, "medio", "Come si ottiene un intero casuale da 1 a 6?", ["Math.floor(Math.random() * 6) + 1", "Math.random(1, 6)", "Math.round(Math.random() * 6)", "Math.floor(Math.random() * 7)"], "Math.floor(Math.random() * 6) + 1", "random dà un valore da 0 a meno di 1: si scala, si tronca e si sposta."),
    (2, "medio", "Che tipo restituisce toFixed(2)?", ["string", "number", "float", "boolean"], "string", "Per tornare a un numero serve Number()."),
    (3, "facile", "Qual è la differenza fra == e ===?", ["=== confronta anche il tipo", "== è più severo", "Nessuna", "=== vale solo per i numeri"], "=== confronta anche il tipo", "Usa sempre === e !==."),
    (3, "medio", "Quale valore è truthy?", ['"0"', "0", '""', "null"], '"0"', "Una stringa non vuota è vera, anche se contiene 0."),
    (3, "medio", "Che confronto usa switch?", ["Stretto, come ===", "Largo, come ==", "Solo fra numeri", "Solo fra stringhe"], "Stretto, come ===", "Per questo case 1 non scatta con la stringa \"1\"."),
    (3, "medio", "Quando scatta il valore di destra con ?? ", ["Solo se a sinistra c'è null o undefined", "Con ogni valore falsy", "Sempre", "Solo con false"], "Solo se a sinistra c'è null o undefined", "|| scatta anche con 0 e stringa vuota."),
    (3, "facile", "Quale proprietà dice se una checkbox è spuntata?", ["checked", "selected", "value", "active"], "checked", "È un booleano: true se è spuntata."),
    (4, "facile", "Che cosa fa s.trim()?", ["Toglie gli spazi all'inizio e alla fine", "Toglie tutti gli spazi", "Taglia a metà", "Mette in minuscolo"], "Toglie gli spazi all'inizio e alla fine", "Per togliere tutti gli spazi: replaceAll."),
    (4, "medio", "Che cosa succede con s[0] = 'x' su una stringa?", ["Niente: le stringhe non si modificano", "Cambia il primo carattere", "Dà sempre un errore", "Cancella la stringa"], "Niente: le stringhe non si modificano", "Le stringhe sono immutabili: si crea sempre una stringa nuova."),
    (4, "facile", "Quale metodo divide una stringa in un array?", ["split", "slice", "join", "cut"], "split", "join fa l'operazione inversa."),
    (5, "facile", "Quale ciclo esegue il corpo almeno una volta?", ["do...while", "while", "for", "for...of"], "do...while", "La condizione si controlla alla fine."),
    (5, "medio", "for...of su un array scorre…", ["i valori", "gli indici", "le chiavi come stringhe", "solo i numeri"], "i valori", "for...in scorre le chiavi."),
    (5, "facile", "Che cosa fa continue?", ["Passa al giro successivo", "Esce dal ciclo", "Termina il programma", "Ripete lo stesso giro"], "Passa al giro successivo", "break esce dal ciclo."),
    (6, "facile", "Che cosa restituisce una funzione senza return?", ["undefined", "null", "0", "Dà errore"], "undefined", "Senza return si ottiene undefined."),
    (6, "medio", "Che cos'è l'hoisting delle dichiarazioni function?", ["Si possono chiamare prima della riga in cui sono scritte", "Vengono eseguite per prime", "Diventano globali", "Si possono riscrivere"], "Si possono chiamare prima della riga in cui sono scritte", "Non vale per le const con funzioni freccia."),
    (6, "medio", "Dove è visibile un let dichiarato in un if?", ["Solo dentro quel blocco", "In tutta la funzione", "In tutto il file", "Ovunque"], "Solo dentro quel blocco", "let e const hanno visibilità di blocco."),
    (7, "facile", "Quale metodo aggiunge in fondo a un array?", ["push", "pop", "shift", "unshift"], "push", "unshift aggiunge all'inizio."),
    (7, "medio", "Che cosa fa const b = a se a è un array?", ["b indica lo stesso array", "Copia l'array", "Dà errore", "Svuota a"], "b indica lo stesso array", "Per copiare: [...a]."),
    (7, "medio", "Differenza fra spread e rest?", ["Spread apre un array, rest raccoglie in un array", "Sono sinonimi", "Rest vale solo per gli oggetti", "Spread cancella"], "Spread apre un array, rest raccoglie in un array", "Stessa scrittura ..., ruoli opposti."),
    (7, "difficile", "Quale metodo modifica l'array originale?", ["splice", "slice", "map", "concat"], "splice", "slice, map e concat creano un array nuovo."),
    (8, "facile", "Che cos'è una callback?", ["Una funzione passata a un'altra funzione", "Una funzione che chiama sé stessa", "Un errore", "Una variabile globale"], "Una funzione passata a un'altra funzione", "Sarà l'altra funzione a chiamarla."),
    (8, "facile", "Che cosa restituisce forEach?", ["undefined", "Un array nuovo", "Il primo elemento", "Il numero di elementi"], "undefined", "Per un array nuovo usa map."),
    (8, "medio", "Che cosa restituisce filter se nessuno passa il test?", ["Un array vuoto", "undefined", "null", "false"], "Un array vuoto", "find invece darebbe undefined."),
    (8, "medio", "Cosa succede con [].reduce((s, x) => s + x) senza valore iniziale?", ["Dà un TypeError", "Restituisce 0", "Restituisce undefined", "Restituisce []"], "Dà un TypeError", "Per questo si passa sempre il valore iniziale."),
    (8, "medio", "Quando una freccia restituisce senza return?", ["Quando non ha le graffe", "Sempre", "Mai", "Solo con un parametro"], "Quando non ha le graffe", "Con le graffe serve return."),
    (9, "facile", "Come si legge una chiave contenuta in una variabile k?", ["p[k]", "p.k", "p->k", "p(k)"], "p[k]", "p.k cerca la chiave di nome «k»."),
    (9, "medio", "Che cosa vale this in una funzione freccia?", ["Il this del codice intorno", "L'oggetto che la chiama", "Sempre null", "La funzione stessa"], "Il this del codice intorno", "Per questo non si usano come metodi."),
    (9, "medio", "Quando va chiamato super() in un costruttore?", ["Prima di usare this", "Alla fine", "Mai", "Solo se ci sono parametri"], "Prima di usare this", "Altrimenti si ottiene un errore."),
    (9, "medio", "A chi appartiene un membro static?", ["Alla classe", "A ogni oggetto", "Alla pagina", "Al file"], "Alla classe", "Si legge con NomeClasse.campo."),
    (9, "difficile", "Che cosa indica #v in una classe?", ["Un campo privato", "Un commento", "Una costante", "Un campo statico"], "Un campo privato", "Fuori dalla classe non è accessibile."),
    (10, "medio", "Quale mese indica new Date(2025, 1, 1)?", ["Febbraio", "Gennaio", "Dicembre", "Marzo"], "Febbraio", "I mesi partono da 0."),
    (10, "medio", "Che cos'è una closure?", ["Una funzione che ricorda le variabili di dove è nata", "Una funzione chiusa", "Un blocco try", "Un modulo"], "Una funzione che ricorda le variabili di dove è nata", "Serve per lo stato privato."),
    (10, "medio", "Quando parte setTimeout(f, 0)?", ["Dopo la fine del codice normale", "Subito, prima della riga dopo", "Mai", "Dopo un secondo"], "Dopo la fine del codice normale", "Il tempo è il minimo, non una garanzia."),
    (10, "facile", "Quando si esegue finally?", ["Sempre", "Solo se c'è un errore", "Solo se non c'è un errore", "Solo con return"], "Sempre", "Serve per chiudere e fare pulizia."),
    (10, "facile", "Come si lancia un errore?", ['throw new Error("x")', 'raise Error("x")', 'error("x")', 'catch Error("x")'], 'throw new Error("x")', "catch lo riceve in e, con e.message."),
    (10, "medio", "Con quali parole si usa un modulo ES6?", ["import ed export", "require e use", "include e extern", "load e save"], "import ed export", "export rende visibile, import prende da un altro file."),
    (10, "difficile", "Perché sort(() => Math.random() - 0.5) è una cattiva idea per mescolare?", ["Il risultato non è uniforme", "È un errore di sintassi", "Svuota l'array", "Funziona solo con i numeri"], "Il risultato non è uniforme", "Si usa Fisher-Yates."),
    (11, "facile", "Che cos'è il DOM?", ["La pagina vista come albero di oggetti", "Un linguaggio", "Un server", "Un foglio di stile"], "La pagina vista come albero di oggetti", "JavaScript lo legge e lo modifica."),
    (11, "facile", "Quale metodo trova il primo elemento con un selettore CSS?", ["querySelector", "getElementById", "selectFirst", "findElement"], "querySelector", "querySelectorAll li trova tutti."),
    (11, "medio", "Che cosa restituisce querySelectorAll?", ["Una NodeList", "Un array", "Il primo elemento", "Una stringa"], "Una NodeList", "Ha forEach; per map serve [...lista]."),
    (11, "medio", "Perché textContent è più sicuro di innerHTML con testo dell'utente?", ["Non interpreta il testo come HTML", "È più veloce", "Non cambia la pagina", "Funziona solo su div"], "Non interpreta il testo come HTML", "Con innerHTML l'utente potrebbe inserire codice."),
    (11, "facile", "Quale metodo aggiunge un gestore di eventi?", ["addEventListener", "onEvent", "listen", "attachClick"], "addEventListener", "Si possono aggiungere più gestori allo stesso evento."),
    (11, "medio", "Che cosa fa classList.toggle('x')?", ["Aggiunge la classe se manca, la toglie se c'è", "La aggiunge sempre", "La toglie sempre", "Cambia il testo"], "Aggiunge la classe se manca, la toglie se c'è", "Comodo per mostrare e nascondere."),
    (11, "medio", "Che cosa contiene e.target?", ["L'elemento su cui è avvenuto l'evento", "Il tasto premuto", "La pagina", "La funzione gestore"], "L'elemento su cui è avvenuto l'evento", "e.key è il tasto."),
    (11, "medio", "Quale evento scatta a ogni carattere scritto in un campo?", ["input", "change", "click", "submit"], "input", "change scatta quando il campo perde il fuoco."),
    (11, "medio", "Come si crea un elemento nuovo?", ['document.createElement("li")', 'new Element("li")', 'document.add("li")', '"<li>".create()'], 'document.createElement("li")', "Poi va inserito con append."),
    (11, "difficile", "Che cosa fa e.preventDefault()?", ["Blocca il comportamento predefinito del browser", "Ferma il programma", "Toglie il gestore", "Ricarica la pagina"], "Blocca il comportamento predefinito del browser", "Per esempio l'invio di un form."),
    (11, "medio", "Quale proprietà porta all'elemento padre?", ["parentElement", "father", "upperNode", "topElement"], "parentElement", "children e nextElementSibling navigano nelle altre direzioni."),
    (12, "facile", "In quali stati può essere una Promise?", ["In attesa, risolta o rifiutata", "Vera o falsa", "Aperta o chiusa", "Pronta o ferma"], "In attesa, risolta o rifiutata", "then e catch reagiscono a risolta e rifiutata."),
    (12, "medio", "Dove si può usare await?", ["In una funzione async", "Ovunque", "Solo in un try", "Solo con fetch"], "In una funzione async", "Nei moduli anche al primo livello."),
    (12, "medio", "Che cosa restituisce una funzione async?", ["Sempre una Promise", "Il valore", "undefined", "Un array"], "Sempre una Promise", "Il valore si ottiene con await o then."),
    (12, "medio", "Quando fetch rifiuta la Promise?", ["Quando manca la rete", "A ogni errore 404", "A ogni errore 500", "Mai"], "Quando manca la rete", "I 404 arrivano normalmente: controlla r.ok."),
    (12, "facile", "Che cosa fa JSON.parse?", ["Da testo JSON a oggetto", "Da oggetto a testo", "Scarica un file", "Controlla un'e-mail"], "Da testo JSON a oggetto", "JSON.stringify fa il contrario."),
    (12, "medio", "Che cos'è il callback hell?", ["Troppe callback una dentro l'altra", "Un errore del browser", "Un ciclo infinito", "Una libreria"], "Troppe callback una dentro l'altra", "Promise e async/await rendono il codice lineare."),
    (12, "difficile", "Che cosa fa Promise.all se una fallisce?", ["Rifiuta subito", "Ignora quella che fallisce", "Aspetta e restituisce le altre", "Riprova"], "Rifiuta subito", "Promise.allSettled aspetta tutte."),
]


def quiz(R, varianti=15):
    for i, (ch, diff, q, opts, ans, exp) in enumerate(BANCA):
        R.Q(f"q{ch}-b{i}", "Domanda", ch, diff, q, opts, ans, exp)

    def Q(id, ch, diff, testo, gen, altre=(), n=varianti):
        r = rng("js-q-" + id)
        fatti = 0
        for i in range(n * 5):
            fatti += R.QC(f"q{ch}-{id}-{i}", ch, diff, testo, gen(r), altre)
            if fatti >= n:
                break
    ri = lambda r, a=1, b=20: r.randint(a, b)
    V = "Che cosa stampa?"
    Q("arit", 2, "facile", V, lambda r: J("console.log(«a» + «b» * «c»);", a=ri(r), b=ri(r, 2, 9), c=ri(r, 2, 9)))
    Q("resto", 2, "facile", V, lambda r: J("console.log(«a» % «b»);", a=ri(r, 5, 60), b=ri(r, 2, 9)))
    Q("div", 2, "facile", V, lambda r: J("console.log(Math.floor(«a» / «b»));", a=ri(r, 5, 90), b=ri(r, 2, 9)))
    Q("arr", 2, "medio", V, lambda r: J("console.log(Math.«f»(«a»));", f=r.choice(["round", "floor", "ceil", "trunc"]), a=round(r.uniform(-9, 9) + .01, 1)))
    Q("pot", 2, "medio", V, lambda r: J("console.log(«a» ** «b» - «c»);", a=ri(r, 2, 5), b=ri(r, 2, 3), c=ri(r, 1, 9)))
    Q("tipi1", 1, "facile", V, lambda r: J('console.log("«a»" + «b»);', a=ri(r), b=ri(r)), [])
    Q("tipi2", 1, "medio", V, lambda r: J('console.log("«a»" «o» «b»);', a=ri(r, 5, 40), o=r.choice("-*/"), b=r.choice([1, 2, 5])), [])
    Q("tipi3", 1, "medio", V, lambda r: "console.log(typeof %s);" % r.choice(['5', '"5"', 'true', 'undefined', 'null', '[]', '{}', 'NaN', '(() => 1)', 'Number("5")', 'String(5)']), ["number", "string", "object", "boolean", "undefined", "function"], n=11)
    Q("conv", 1, "medio", V, lambda r: "console.log(Number(%s));" % r.choice(['"12"', '""', '"abc"', 'true', 'false', 'null', 'undefined', '"3.5"', '" 7 "']), ["NaN", "0", "1", "undefined", "null"], n=9)
    Q("ug", 3, "facile", V, lambda r: J('console.log(«a» «o» "«b»");', a=(x := ri(r, 1, 9)), o=r.choice(["==", "===", "!=", "!=="]), b=r.choice([x, x + 1])), ["true", "false", "undefined"], n=8)
    Q("log", 3, "medio", V, lambda r: "console.log(%s %s %s);" % (r.choice(['0', '5', 'undefined', '"a"', 'null']), r.choice(["||", "&&", "??"]), r.choice(['7', '"b"', '0'])), ["null", "true", "false", "undefined", "0", "7"])
    Q("tern", 3, "facile", V, lambda r: J('console.log(«a» > «b» ? "sì" : "no");', a=ri(r), b=ri(r)), ["sì", "no", "true", "false"], n=4)
    Q("len", 4, "facile", V, lambda r: J("console.log(«a».length);", a=js(r.choice(PAROLE))))
    Q("ind", 4, "medio", V, lambda r: J('console.log(«a».indexOf("«c»"));', a=js(r.choice(PAROLE)), c=r.choice("aeo")), ["-1"])
    Q("sl", 4, "medio", V, lambda r: J("console.log(«a».slice(«b», «c»));", a=js(r.choice(PAROLE)), b=ri(r, 0, 2), c=ri(r, 3, 5)), ["jav", "ava", "ont", "lam", "sol", "zai"])
    Q("cic", 5, "medio", "Che cosa stampa alla fine?", lambda r: J("let s = 0;\nfor (let i = «a»; i < «b»; i += «c») {\n    s += i;\n}\nconsole.log(s);", a=ri(r, 0, 3), b=ri(r, 5, 15), c=ri(r, 1, 3)))
    Q("wh", 5, "medio", "Quante volte gira? Che cosa stampa?", lambda r: J("let n = «a», c = 0;\nwhile (n > 0) {\n    n -= «b»;\n    c++;\n}\nconsole.log(c);", a=ri(r, 5, 40), b=ri(r, 2, 7)))
    Q("fn", 6, "facile", V, lambda r: J("function f(x, y = «a») {\n    return x * y;\n}\nconsole.log(f(«b»));", a=ri(r, 2, 6), b=ri(r, 2, 9)))
    Q("sc", 6, "medio", V, lambda r: J("let x = «a»;\nfunction f() {\n    let x = «b»;\n    return x + 1;\n}\nf();\nconsole.log(x);", a=ri(r), b=ri(r)))
    Q("arrl", 7, "facile", V, lambda r: J("const a = [«x», «y», «z»];\nconsole.log(a[«i»]);", x=ri(r), y=ri(r), z=ri(r), i=r.choice([0, 1, 2, 3])), ["undefined"])
    Q("arrm", 7, "medio", V, lambda r: J("const a = [«x», «y»];\na.«m»(«z»);\nconsole.log(a.length);", x=ri(r), y=ri(r), z=ri(r), m=r.choice(["push", "unshift"])), ["2", "3", "4"], n=4)
    Q("arrp", 7, "medio", V, lambda r: J("const a = [«x», «y», «z»];\nconsole.log(a.«m»());", x=ri(r), y=ri(r), z=ri(r), m=r.choice(["pop", "shift"])))
    Q("mapq", 8, "facile", V, lambda r: J("console.log([«x», «y», «z»].map(n => n * «k»)[«i»]);", x=ri(r), y=ri(r), z=ri(r), k=ri(r, 2, 5), i=ri(r, 0, 2)))
    Q("filq", 8, "medio", V, lambda r: J("console.log([«x», «y», «z», «w»].filter(n => n > «k»).length);", x=ri(r), y=ri(r), z=ri(r), w=ri(r), k=ri(r, 5, 15)), ["0", "1", "2", "3", "4"])
    Q("redq", 8, "medio", V, lambda r: J("console.log([«x», «y», «z»].reduce((s, n) => s + n, «k»));", x=ri(r), y=ri(r), z=ri(r), k=ri(r, 0, 9)))
    Q("objq", 9, "facile", V, lambda r: J('const p = { a: «x», b: «y» };\nconsole.log(p.«k»);', x=ri(r), y=ri(r), k=r.choice(["a", "b", "c"])), ["undefined"])
    Q("cla", 9, "medio", V, lambda r: J("class A {\n    constructor(x) {\n        this.x = x;\n    }\n    f() {\n        return this.x + «a»;\n    }\n}\nconsole.log(new A(«b»).f());", a=ri(r), b=ri(r)))
    Q("sup", 9, "difficile", V, lambda r: J("class A {\n    f() {\n        return «a»;\n    }\n}\nclass B extends A {\n    f() {\n        return super.f() + «b»;\n    }\n}\nconsole.log(new B().f());", a=ri(r), b=ri(r)))
    Q("des", 10, "facile", V, lambda r: J("const [a, , b] = [«x», «y», «z»];\nconsole.log(a + b);", x=ri(r), y=ri(r), z=ri(r)))
    Q("sor", 10, "medio", V, lambda r: J("const a = [«x», «y», «z»].sort();\nconsole.log(a[0]);", x=ri(r, 2, 9), y=ri(r, 10, 40), z=ri(r, 100, 500)))
    Q("dat", 10, "medio", V, lambda r: J("console.log(new Date(«a», «m», 15).getMonth());", a=ri(r, 2000, 2030), m=ri(r, 0, 11)))
    Q("clo", 10, "medio", V, lambda r: J("const f = (() => {\n    let n = «a»;\n    return () => ++n;\n})();\nf();\nconsole.log(f());", a=ri(r, 0, 20)))
    Q("tim", 10, "medio", "Che cosa stampa per prima cosa?", lambda r: J('setTimeout(() => console.log("«a»"), «t»);\nconsole.log("«b»");', a=r.choice(NOMI), b=r.choice(PAROLE), t=r.choice([0, 100])), ["Anna", "zaino", "undefined"], n=8)
    Q("htm", 11, "facile", V, lambda r: J('const v = [«a»];\nconsole.log(v.map(x => `<li>${x}</li>`).join(""));', a=", ".join(js(x) for x in r.sample(NOMI, 2))), ["<li>Anna</li>", "<ul></ul>", "undefined"], n=8)
    Q("key", 11, "medio", V, lambda r: J('const e = { key: "«k»" };\nconsole.log(e.key === "Enter" ? "invia" : e.key.startsWith("Arrow") ? "muovi" : "altro");', k=r.choice(["Enter", "ArrowUp", "ArrowLeft", "x", "Tab"])), ["invia", "muovi", "altro"], n=5)
    Q("pro", 12, "medio", V, lambda r: J("Promise.resolve(«a»).then(x => x * «b»).then(x => console.log(x + 1));", a=ri(r), b=ri(r, 2, 5)))
    Q("jso", 12, "facile", V, lambda r: J('console.log(JSON.parse(\'{"a":«x»,"b":«y»}\').«k»);', x=ri(r), y=ri(r), k=r.choice(["a", "b"])))
    Q("jsl", 12, "medio", V, lambda r: J('console.log(JSON.stringify({ a: «x» }).length);', x=ri(r, 1, 999)))
    Q("max", 13, "boss", V, lambda r: J("const a = [«w», «x», «y», «z»];\nconsole.log(a.filter(n => n % 2).map(n => n * n).reduce((s, n) => s + n, «k») % «m»);", w=ri(r), x=ri(r), y=ri(r), z=ri(r), k=ri(r, 0, 9), m=ri(r, 5, 12)))
    Q("trp", 13, "boss", V, lambda r: "console.log(%s);" % r.choice(['0.1 + 0.2', '[] + {}', '1 < 2 < 3', '3 > 2 > 1', '"2" > "12"', '2 > "12"', 'typeof NaN', '[1, 2] + [3]', '+"3" + +"4"', '"5" * "2"', 'parseInt("101", 2)', '(0.1 * 3).toFixed(1)', 'Math.round(-0.5)', '1 / 0', 'null + 1', 'undefined + 1']), ["NaN", "true", "false", "Infinity", "object"], n=16)


# ================================================================== DOM (pagine già pronte, script da scrivere)
def pagina(titolo, corpo):
    return f"<!DOCTYPE html>\n<html lang=\"it\">\n<head>\n  <meta charset=\"utf-8\">\n  <title>{_html.escape(titolo)}</title>\n  <style>.acceso {{ color: crimson; font-weight: 700; }} .nascosto {{ display: none; }}</style>\n</head>\n<body>\n{corpo}\n</body>\n</html>\n"


def T(desc, expr, val=None, azione=None):
    return {"desc": desc, "js": expr, **({"val": val} if val else {}), **({"azione": azione} if azione else {})}


def dom(R):
    def D(id, title, diff, text, corpo, ref, vis, nas=()):
        R.DOM(f"d11-{id}", title, 11, diff, text, pagina(title, corpo), ref, list(vis), list(nas))

    TEMI = [("titolo", "Le mie vacanze", "Si parte!"), ("notizia", "Ultime notizie", "Tutto bene"), ("menu", "Il menu di oggi", "Pasta al forno"), ("meteo", "Il meteo", "Sole e vento"), ("gara", "La gara", "Si comincia"), ("corso", "Il mio corso", "Lezione 1")]
    for k, tit, nuovo in TEMI:
        corpo = f'  <h1 id="{k}">{tit}</h1>'
        D(f"testo-{k}", f"Cambiare il testo: {tit}", "facile", f"La pagina ha un {C('h1')} con id {C(k)}. Cambia il suo testo in «{nuovo}».", corpo,
          f'document.getElementById("{k}").textContent = {js(nuovo)};', [T(f"il titolo dice «{nuovo}»", f"txt('#{k}') === {js(nuovo)}", f"txt('#{k}')")], [T("c'è ancora un solo h1", "n('h1') === 1", "n('h1')")])
    for col, rgb in [("red", "rgb(255, 0, 0)"), ("blue", "rgb(0, 0, 255)"), ("green", "rgb(0, 128, 0)"), ("orange", "rgb(255, 165, 0)")]:
        D(f"stile-{col}", f"Lo stile: {col}", "facile", f"Colora di {C(col)} il paragrafo con id {C('p')}, usando {C('style')}.", '  <p id="p">Un paragrafo</p>', f'document.getElementById("p").style.color = "{col}";', [T(f"il paragrafo è {col}", f"stile('#p', 'color') === {js(rgb)}", "stile('#p', 'color')")])
    for k, ini, passo, seg in [("piu", 0, 1, "+1"), ("cinque", 0, 5, "+5"), ("meno", 10, -1, "-1"), ("dieci", 100, 10, "+10"), ("giu", 50, -5, "-5")]:
        corpo = f'  <p id="conta">{ini}</p>\n  <button id="b">{seg}</button>'
        D(f"contatore-{k}", f"Il contatore {seg}", "facile", f"A ogni clic sul bottone {C('#b')}, il numero in {C('#conta')} cambia di {seg}. Parte da {ini}.", corpo,
          f'let n = {ini};\ndocument.getElementById("b").addEventListener("click", () => {{\n    n += {passo};\n    document.getElementById("conta").textContent = n;\n}});',
          [T(f"un clic: {ini + passo}", f"txt('#conta') === '{ini + passo}'", "txt('#conta')", "clic('#b')"), T(f"tre clic: {ini + 3 * passo}", f"txt('#conta') === '{ini + 3 * passo}'", "txt('#conta')", "(clic('#b'), clic('#b'), clic('#b'))")], [T("senza clic resta com'è", f"txt('#conta') === '{ini}'", "txt('#conta')")])
    corpo = '  <p id="conta">0</p>\n  <button id="meno">-</button>\n  <button id="zero">reset</button>\n  <button id="piu">+</button>'
    D("contatore-tre", "Il contatore del video", "medio", f"Il contatore ha tre bottoni: {C('#piu')}, {C('#meno')} e {C('#zero')}, che riporta a 0. Il numero sta in {C('#conta')}.", corpo,
      'let n = 0;\nconst c = document.getElementById("conta");\ndocument.getElementById("piu").onclick = () => { c.textContent = ++n; };\ndocument.getElementById("meno").onclick = () => { c.textContent = --n; };\ndocument.getElementById("zero").onclick = () => { n = 0; c.textContent = n; };',
      [T("+ + - fa 1", "txt('#conta') === '1'", "txt('#conta')", "(clic('#piu'), clic('#piu'), clic('#meno'))"), T("- fa -1", "txt('#conta') === '-1'", "txt('#conta')", "clic('#meno')")], [T("reset riporta a 0", "txt('#conta') === '0'", "txt('#conta')", "(clic('#piu'), clic('#zero'))")])
    for k, testo in [("luce", "La luce"), ("avviso", "Un avviso"), ("nota", "Una nota"), ("voce", "Una voce"), ("riga", "Una riga")]:
        corpo = f'  <p id="{k}">{testo}</p>\n  <button id="t">Cambia</button>'
        D(f"toggle-{k}", f"classList.toggle: {k}", "facile", f"A ogni clic su {C('#t')}, attiva o togli la classe {C('acceso')} su {C('#' + k)}.", corpo, f'document.getElementById("t").addEventListener("click", () => {{\n    document.getElementById("{k}").classList.toggle("acceso");\n}});',
          [T("un clic accende", f"classe('#{k}', 'acceso')", None, "clic('#t')"), T("due clic spengono", f"!classe('#{k}', 'acceso')", None, "(clic('#t'), clic('#t'))")], [T("all'inizio è spento", f"!classe('#{k}', 'acceso')")])
    for k, testo in [("segreto", "Il segreto"), ("dettagli", "I dettagli"), ("foto", "La foto"), ("soluzione", "La soluzione")]:
        corpo = f'  <button id="mostra">Mostra o nascondi</button>\n  <div id="{k}">{testo}</div>'
        D(f"nascondi-{k}", f"Nascondere: {k}", "facile", f"A ogni clic su {C('#mostra')}, nascondi o mostra {C('#' + k)} cambiando {C('style.display')} fra {C('none')} e il valore vuoto.", corpo,
          f'const x = document.getElementById("{k}");\ndocument.getElementById("mostra").addEventListener("click", () => {{\n    x.style.display = x.style.display === "none" ? "" : "none";\n}});',
          [T("un clic nasconde", f"stile('#{k}', 'display') === 'none'", f"stile('#{k}', 'display')", "clic('#mostra')"), T("due clic mostrano", f"stile('#{k}', 'display') !== 'none'", f"stile('#{k}', 'display')", "(clic('#mostra'), clic('#mostra'))")])
    for k, voci in [("spesa", ["pane", "latte", "uova"]), ("film", ["Alien", "Up", "Her"]), ("citta", ["Roma", "Bari", "Pisa"]), ("colori", ["rosso", "blu", "oro"])]:
        corpo = f'  <input id="nuovo">\n  <button id="ag">Aggiungi</button>\n  <ul id="lista"></ul>'
        D(f"lista-{k}", f"Aggiungere alla lista: {k}", "medio", f"Al clic su {C('#ag')}, crea un {C('li')} con il testo di {C('#nuovo')}, aggiungilo a {C('#lista')} e svuota il campo.", corpo,
          'document.getElementById("ag").addEventListener("click", () => {\n    const c = document.getElementById("nuovo");\n    const li = document.createElement("li");\n    li.textContent = c.value;\n    document.getElementById("lista").append(li);\n    c.value = "";\n});',
          [T(f"«{voci[0]}» entra nella lista", f"txt('#lista li') === {js(voci[0])}", "txt('#lista li')", f"(scrivi('#nuovo', {js(voci[0])}), clic('#ag'))"), T("il campo si svuota", "val('#nuovo') === ''", "val('#nuovo')", f"(scrivi('#nuovo', {js(voci[1])}), clic('#ag'))")],
          [T("due voci in ordine", f"qa('#lista li').map(e => e.textContent).join() === {js(voci[0] + ',' + voci[2])}", None, f"(scrivi('#nuovo', {js(voci[0])}), clic('#ag'), scrivi('#nuovo', {js(voci[2])}), clic('#ag'))")])
    for k, ft in [("eco", "x"), ("maiuscolo", "x.toUpperCase()"), ("conta", "x.length"), ("contrario", '[...x].reverse().join("")')]:
        corpo = '  <input id="c">\n  <p id="u"></p>'
        D(f"input-{k}", f"Mentre scrivi: {k}", "medio", f"A ogni carattere scritto in {C('#c')} (evento {C('input')}), metti in {C('#u')} il risultato di {C(ft)}, dove x è il contenuto del campo.", corpo,
          f'document.getElementById("c").addEventListener("input", e => {{\n    const x = e.target.value;\n    document.getElementById("u").textContent = {ft};\n}});',
          [T("con «ciao»", "txt('#u') === (x => " + ft + ")('ciao').toString()", "txt('#u')", "scrivi('#c', 'ciao')"), T("con «mare»", "txt('#u') === (x => " + ft + ")('mare').toString()", "txt('#u')", "scrivi('#c', 'mare')")])
    for k, tasto, m in [("invio", "Enter", "invio"), ("esc", "Escape", "esci"), ("su", "ArrowUp", "su"), ("giu", "ArrowDown", "giù")]:
        corpo = '  <p id="u">nulla</p>'
        D(f"tasto-{k}", f"Il tasto {tasto}", "medio", f"Quando si preme {C(tasto)} (evento {C('keydown')} su {C('document')}), scrivi «{m}» in {C('#u')}. Con gli altri tasti non cambia nulla.", corpo, f'document.addEventListener("keydown", e => {{\n    if (e.key === "{tasto}") document.getElementById("u").textContent = "{m}";\n}});',
          [T(f"premendo {tasto}", f"txt('#u') === '{m}'", "txt('#u')", f"tasto('{tasto}')")], [T("un altro tasto non conta", "txt('#u') === 'nulla'", "txt('#u')", "tasto('x')")])
    for k, a, b in [("giallo", "sopra", "fuori"), ("zona", "dentro", "via"), ("carta", "su", "giù")]:
        corpo = f'  <div id="z">Passa qui</div>\n  <p id="u">-</p>'
        D(f"mouse-{k}", f"Il mouse: {a} e {b}", "medio", f"Quando il mouse entra in {C('#z')} ({C('mouseover')}) scrivi «{a}» in {C('#u')}, quando esce ({C('mouseout')}) «{b}».", corpo,
          f'const z = document.getElementById("z"), u = document.getElementById("u");\nz.addEventListener("mouseover", () => {{ u.textContent = "{a}"; }});\nz.addEventListener("mouseout", () => {{ u.textContent = "{b}"; }});',
          [T("entrando", f"txt('#u') === '{a}'", "txt('#u')", "passa('#z')"), T("uscendo", f"txt('#u') === '{b}'", "txt('#u')", "(passa('#z'), esci('#z'))")])
    for k, voci, sel in [("tutti", ["uno", "due", "tre"], "li"), ("molti", ["a", "b", "c", "d", "e"], "li"), ("due", ["x", "y"], "li")]:
        corpo = "  <ul>\n" + "".join(f"    <li>{v}</li>\n" for v in voci) + "  </ul>\n  <p id=\"u\"></p>"
        D(f"nodelist-{k}", f"NodeList: {len(voci)} voci", "medio", f"Con {C('querySelectorAll')} scrivi in {C('#u')} quante {C('li')} ci sono e aggiungi la classe {C('acceso')} a tutte con {C('forEach')}.", corpo, 'const v = document.querySelectorAll("li");\ndocument.getElementById("u").textContent = v.length;\nv.forEach(e => e.classList.add("acceso"));', [T(f"il conteggio è {len(voci)}", f"txt('#u') === '{len(voci)}'", "txt('#u')"), T("tutte hanno la classe", "qa('li').every(e => e.classList.contains('acceso'))")])
    corpo = '  <ul>\n    <li>3</li>\n    <li>10</li>\n    <li>7</li>\n  </ul>\n  <p id="u"></p>'
    D("somma-li", "La somma delle voci", "medio", f"Le {C('li')} contengono numeri: metti la somma in {C('#u')}. Per usare {C('reduce')} converti la NodeList con lo spread.", corpo, 'const v = [...document.querySelectorAll("li")];\ndocument.getElementById("u").textContent = v.reduce((s, e) => s + Number(e.textContent), 0);', [T("la somma è 20", "txt('#u') === '20'", "txt('#u')")])
    for k, voci in [("primo", 0), ("ultimo", 2)]:
        corpo = '  <ul id="l">\n    <li>uno</li>\n    <li>due</li>\n    <li>tre</li>\n  </ul>'
        prop = "firstElementChild" if voci == 0 else "lastElementChild"
        D(f"naviga-{k}", f"Navigare: il {k} figlio", "medio", f"Partendo da {C('#l')}, con {C(prop)} aggiungi la classe {C('acceso')} al {k} figlio.", corpo, f'document.getElementById("l").{prop}.classList.add("acceso");', [T(f"il {k} ha la classe", f"qa('#l li')[{voci}].classList.contains('acceso')"), T("gli altri no", "qa('#l .acceso').length === 1", "qa('#l .acceso').length")])
    corpo = '  <ul id="l">\n    <li>uno</li>\n    <li id="due">due</li>\n    <li>tre</li>\n  </ul>'
    D("naviga-fratello", "Navigare: il fratello dopo", "medio", f"Partendo da {C('#due')}, aggiungi {C('acceso')} all'elemento successivo con {C('nextElementSibling')}.", corpo, 'document.getElementById("due").nextElementSibling.classList.add("acceso");', [T("«tre» ha la classe", "qa('li')[2].classList.contains('acceso')")])
    D("naviga-padre", "Navigare: il padre", "medio", f"Partendo da {C('#due')}, aggiungi {C('acceso')} al genitore con {C('parentElement')}.", corpo, 'document.getElementById("due").parentElement.classList.add("acceso");', [T("la lista ha la classe", "classe('#l', 'acceso')")])
    for k, tag, testo, dove in [("titolo", "h1", "Benvenuti", "#a"), ("par", "p", "Un testo nuovo", "#a"), ("bottone", "button", "Premi", "#a"), ("voce", "li", "Nuova voce", "#a")]:
        D(f"crea-{k}", f"Creare un elemento: {tag}", "facile", f"Con {C('createElement')} crea un {C(tag)} con il testo «{testo}» e aggiungilo a {C(dove)}.", '  <div id="a"></div>', f'const e = document.createElement("{tag}");\ne.textContent = {js(testo)};\ndocument.getElementById("a").append(e);', [T(f"c'è il {tag}", f"has('#a {tag}')"), T("con il testo giusto", f"txt('#a {tag}') === {js(testo)}", f"txt('#a {tag}')")])
    corpo = '  <ul id="l">\n    <li>uno</li>\n    <li>due</li>\n  </ul>\n  <button id="b">Togli</button>'
    D("rimuovi", "Togliere un elemento", "medio", f"Al clic su {C('#b')}, togli l'ultima voce della lista con {C('remove()')}, se ce n'è ancora una.", corpo, 'document.getElementById("b").addEventListener("click", () => {\n    const u = document.getElementById("l").lastElementChild;\n    if (u) u.remove();\n});', [T("un clic toglie «due»", "n('li') === 1 && txt('li') === 'uno'", "n('li')", "clic('#b')")], [T("tre clic non danno errori", "n('li') === 0", "n('li')", "(clic('#b'), clic('#b'), clic('#b'))")])
    corpo = '  <ul id="l">\n    <li>uno</li>\n    <li>due</li>\n    <li>tre</li>\n  </ul>\n  <p id="u">-</p>'
    D("delega", "Un gestore per tutta la lista", "difficile", f"Con un solo {C('addEventListener')} su {C('#l')}, al clic su una voce scrivi il suo testo in {C('#u')}, usando {C('e.target')}.", corpo, 'document.getElementById("l").addEventListener("click", e => {\n    document.getElementById("u").textContent = e.target.textContent;\n});', [T("clic sulla seconda voce", "txt('#u') === 'due'", "txt('#u')", "qa('li')[1].click()"), T("clic sulla terza", "txt('#u') === 'tre'", "txt('#u')", "qa('li')[2].click()")])
    for k, si, no in [("newsletter", "iscritto", "non iscritto"), ("privacy", "accettato", "rifiutato"), ("tema", "scuro", "chiaro")]:
        corpo = '  <input type="checkbox" id="c">\n  <button id="b">Conferma</button>\n  <p id="u"></p>'
        D(f"checked-{k}", f"La checkbox: {k}", "facile", f"Al clic su {C('#b')}, in {C('#u')} scrivi «{si}» se {C('#c')} è spuntata, altrimenti «{no}». Usa {C('checked')}.", corpo, f'document.getElementById("b").addEventListener("click", () => {{\n    const c = document.getElementById("c");\n    document.getElementById("u").textContent = c.checked ? "{si}" : "{no}";\n}});', [T("spuntata", f"txt('#u') === '{si}'", "txt('#u')", "(spunta('#c', true), clic('#b'))"), T("non spuntata", f"txt('#u') === '{no}'", "txt('#u')", "clic('#b')")])
    corpo = '  <button id="sasso">sasso</button>\n  <button id="carta">carta</button>\n  <button id="forbici">forbici</button>\n  <p id="u"></p>'
    for pc, tit in [("sasso", "contro sasso"), ("carta", "contro carta"), ("forbici", "contro forbici")]:
        D(f"morra-{pc}", f"Sasso, carta, forbici: {tit}", "difficile", f"Il computer gioca sempre «{pc}». Al clic su uno dei tre bottoni, in {C('#u')} scrivi «vinci», «perdi» o «pari».", corpo,
          f'const vince = {{ sasso: "forbici", carta: "sasso", forbici: "carta" }};\nfor (const m of ["sasso", "carta", "forbici"]) {{\n    document.getElementById(m).addEventListener("click", () => {{\n        const u = document.getElementById("u");\n        u.textContent = m === "{pc}" ? "pari" : vince[m] === "{pc}" ? "vinci" : "perdi";\n    }});\n}}',
          [T(f"«{m}» dà «{ris}»", f"txt('#u') === '{ris}'", "txt('#u')", f"clic('#{m}')") for m, ris in [(pc, "pari"), ({"sasso": "carta", "carta": "forbici", "forbici": "sasso"}[pc], "vinci"), ({"sasso": "forbici", "carta": "sasso", "forbici": "carta"}[pc], "perdi")]])
    corpo = '  <img id="f" src="a.jpg" alt="foto">\n  <button id="prec">Prima</button>\n  <button id="succ">Dopo</button>'
    D("galleria", "La galleria", "difficile", f"Le immagini sono {C('[\"a.jpg\", \"b.jpg\", \"c.jpg\"]')}. {C('#succ')} e {C('#prec')} cambiano {C('src')} di {C('#f')}, e dall'ultima si torna alla prima (e viceversa).", corpo,
      'const foto = ["a.jpg", "b.jpg", "c.jpg"];\nlet i = 0;\nconst f = document.getElementById("f");\nconst vai = d => { i = (i + d + foto.length) % foto.length; f.src = foto[i]; };\ndocument.getElementById("succ").onclick = () => vai(1);\ndocument.getElementById("prec").onclick = () => vai(-1);', [T("un clic su Dopo: b.jpg", "attr('#f', 'src') === 'b.jpg'", "attr('#f', 'src')", "clic('#succ')"), T("Prima dall'inizio: c.jpg", "attr('#f', 'src') === 'c.jpg'", "attr('#f', 'src')", "clic('#prec')")], [T("tre clic su Dopo: a.jpg", "attr('#f', 'src') === 'a.jpg'", "attr('#f', 'src')", "(clic('#succ'), clic('#succ'), clic('#succ'))")])
    corpo = '  <p id="u">pronto</p>\n  <button id="b">Via</button>'
    for ms, t in [(1000, "finito"), (3000, "tempo scaduto")]:
        D(f"timer-{ms}", f"Un timer nella pagina: {ms} ms", "medio", f"Al clic su {C('#b')}, dopo {ms} ms scrivi «{t}» in {C('#u')}, con {C('setTimeout')}.", corpo, f'document.getElementById("b").addEventListener("click", () => {{\n    setTimeout(() => {{\n        document.getElementById("u").textContent = "{t}";\n    }}, {ms});\n}});', [T(f"dopo il clic: «{t}»", f"txt('#u') === '{t}'", "txt('#u')", "clic('#b')")], [T("senza clic resta «pronto»", "txt('#u') === 'pronto'", "txt('#u')")])
    corpo = '  <input id="a"> + <input id="b">\n  <button id="ug">=</button>\n  <p id="r"></p>'
    D("calcolatrice", "La calcolatrice", "difficile", f"Al clic su {C('#ug')}, scrivi in {C('#r')} la somma dei numeri in {C('#a')} e {C('#b')}; se uno non è un numero, scrivi «errore».", corpo, 'document.getElementById("ug").addEventListener("click", () => {\n    const a = Number(document.getElementById("a").value);\n    const b = Number(document.getElementById("b").value);\n    document.getElementById("r").textContent = Number.isNaN(a + b) ? "errore" : a + b;\n});', [T("2 + 3 = 5", "txt('#r') === '5'", "txt('#r')", "(scrivi('#a', '2'), scrivi('#b', '3'), clic('#ug'))"), T("con lettere: errore", "txt('#r') === 'errore'", "txt('#r')", "(scrivi('#a', 'x'), scrivi('#b', '3'), clic('#ug'))")])


# ================================================================== promise, fetch (programmi con la rete finta)
def asincrono(R):
    def P(id, title, diff, text, ref, gen, rete=None, n=6, vis=2):
        r = rng("js-a-" + id)
        R.P(f"a12-{id}", title, 12, diff, f"<p>{text}</p>", ref, casi(r, gen, n), n_vis=vis)
        c = R.tutti[-1]
        if rete:
            for t in c["tests"] + c["hidden"]:
                t["rete"] = rete

    for ms, v in [(1000, "pronto"), (500, "fatto"), (2000, "arrivato")]:
        P(f"promise-{ms}", f"La tua Promise: {v}", "medio", f"Leggi un nome. Crea una Promise che dopo {ms} ms si risolve con «{v}, nome» e stampa il valore con {C('then')}.", f'const nome = prompt("Nome:");\nconst p = new Promise(res => {{\n    setTimeout(() => res(`{v}, ${{nome}}`), {ms});\n}});\np.then(v => console.log(v));', lambda r, i: [r.choice(NOMI)])
    P("reject", "Rifiutare una Promise", "medio", f"Leggi un numero. Crea una Promise che si risolve con il numero se è positivo e rifiuta con «negativo» altrimenti. Stampa il risultato con {C('then')} e {C('catch')}.", 'const n = Number(prompt("Numero:"));\nnew Promise((res, rej) => {\n    if (n > 0) res(n);\n    else rej("negativo");\n})\n    .then(v => console.log(v))\n    .catch(e => console.log(e));', lambda r, i: [r.randint(-9, 9) or 1])
    P("async-doppio", "async e await", "medio", f"Scrivi {C('async function doppio(x)')} che restituisce il doppio dopo 100 ms, e {C('async function main()')} che legge un numero, aspetta {C('doppio')} e stampa il risultato.", 'const attendi = ms => new Promise(r => setTimeout(r, ms));\nasync function doppio(x) {\n    await attendi(100);\n    return x * 2;\n}\nasync function main() {\n    const n = Number(prompt("Numero:"));\n    console.log(await doppio(n));\n}\nmain();', lambda r, i: [r.randint(1, 50)])
    P("sequenza", "Passi in fila", "difficile", f"Leggi n. Con un ciclo e {C('await')} stampa i numeri da 1 a n, uno ogni 100 ms, poi «fine».", 'const attendi = ms => new Promise(r => setTimeout(r, ms));\nasync function main() {\n    const n = Number(prompt("n:"));\n    for (let i = 1; i <= n; i++) {\n        await attendi(100);\n        console.log(i);\n    }\n    console.log("fine");\n}\nmain();', lambda r, i: [r.randint(1, 6)])
    P("all", "Promise.all", "difficile", f"Leggi tre numeri su una riga. Crea per ognuno una Promise che lo restituisce raddoppiato e, con {C('Promise.all')}, stampa la somma.", 'const v = prompt("Numeri:").split(" ").map(Number);\nPromise.all(v.map(x => Promise.resolve(x * 2)))\n    .then(r => console.log(r.reduce((s, x) => s + x, 0)));', lambda r, i: [" ".join(str(r.randint(1, 20)) for _ in range(3))])
    P("try-await", "try e catch con await", "difficile", f"Scrivi {C('controlla(x)')} che rifiuta con {C('new Error(\"troppo\")')} se x supera 10, altrimenti si risolve con x. Leggi un numero, aspetta in un {C('try')} e stampa il valore o {C('e.message')}.", 'async function controlla(x) {\n    if (x > 10) throw new Error("troppo");\n    return x;\n}\nasync function main() {\n    try {\n        console.log(await controlla(Number(prompt("Numero:"))));\n    } catch (e) {\n        console.log(e.message);\n    }\n}\nmain();', lambda r, i: [r.randint(1, 20)])
    METEO = {f"/meteo/{c}": {"citta": c, "gradi": g, "cielo": k} for c, g, k in [("roma", 21, "sereno"), ("milano", 14, "nuvoloso"), ("bari", 25, "sereno"), ("torino", 11, "pioggia"), ("napoli", 23, "sereno"), ("pisa", 17, "vento")]}
    CITTA = ["roma", "milano", "bari", "torino", "napoli", "pisa"]
    for campo, frase in [("gradi", "i gradi"), ("cielo", "il cielo")]:
        P(f"fetch-{campo}", f"fetch: {frase}", "medio", f"Leggi una città e con {C('fetch')} chiedi {C('/meteo/città')} (in minuscolo; le città che esistono: {', '.join(CITTA)}). Stampa {frase}, che stanno nella chiave {C(campo)} del JSON.", f'async function main() {{\n    const c = prompt("Città:");\n    const r = await fetch(`/meteo/${{c}}`);\n    const d = await r.json();\n    console.log(d.{campo});\n}}\nmain();', lambda r, i: [CITTA[i % 6]], rete=METEO)
    P("fetch-ok", "fetch: controllare r.ok", "medio", f"Leggi una città e chiedi {C('/meteo/città')}. Se {C('r.ok')} è falso stampa «città sconosciuta», altrimenti «città: gradi».", 'async function main() {\n    const c = prompt("Città:");\n    const r = await fetch(`/meteo/${c}`);\n    if (!r.ok) {\n        console.log("città sconosciuta");\n        return;\n    }\n    const d = await r.json();\n    console.log(`${d.citta}: ${d.gradi}`);\n}\nmain();', lambda r, i: ["atlantide" if i % 3 == 1 else CITTA[i % 6]], rete=METEO, n=8)
    P("fetch-then", "fetch con then", "medio", f"Come prima, ma senza {C('await')}: stampa i gradi con una catena di {C('then')}.", 'fetch(`/meteo/${prompt("Città:")}`)\n    .then(r => r.json())\n    .then(d => console.log(d.gradi));', lambda r, i: [CITTA[i % 6]], rete=METEO)
    P("fetch-media", "fetch: la media di più città", "difficile", f"Leggi una riga di città separate da spazi, chiedile tutte insieme con {C('Promise.all')} e stampa la media dei gradi con un decimale.", 'async function main() {\n    const c = prompt("Città:").split(" ");\n    const r = await Promise.all(c.map(x => fetch(`/meteo/${x}`)));\n    const d = await Promise.all(r.map(x => x.json()));\n    console.log((d.reduce((s, x) => s + x.gradi, 0) / d.length).toFixed(1));\n}\nmain();', lambda r, i: [" ".join(r.sample(CITTA, r.randint(1, 4)))], rete=METEO, n=7)
    P("fetch-consiglio", "L'app del meteo", "boss", f"Leggi una città e chiedi {C('/meteo/città')}. Stampa «prendi il cappotto» sotto i 15 gradi, «ombrello» se il cielo è «pioggia» (ha la precedenza), altrimenti «maglietta». Per le città che non esistono stampa «non trovata».", 'async function main() {\n    const r = await fetch(`/meteo/${prompt("Città:")}`);\n    if (!r.ok) return console.log("non trovata");\n    const d = await r.json();\n    if (d.cielo === "pioggia") console.log("ombrello");\n    else if (d.gradi < 15) console.log("prendi il cappotto");\n    else console.log("maglietta");\n}\nmain();', lambda r, i: ["boh" if i == 6 else CITTA[i % 6]], rete=METEO, n=8)
    UT = {f"/utenti/{i}": {"id": i, "nome": n, "amici": a} for i, n, a in [(1, "Anna", [2, 3]), (2, "Luca", [1]), (3, "Sara", [1, 2]), (4, "Omar", [])]}
    P("fetch-utente", "fetch: il nome dell'utente", "medio", f"Leggi un id e chiedi {C('/utenti/id')} (da 1 a 4). Stampa la chiave {C('nome')}.", 'fetch(`/utenti/${prompt("Id:")}`)\n    .then(r => r.json())\n    .then(u => console.log(u.nome));', lambda r, i: [i % 4 + 1], rete=UT)
    P("fetch-amici", "Una richiesta dopo l'altra", "boss", f"Leggi un id e chiedi {C('/utenti/id')}: il JSON ha l'array {C('amici')} con gli id. Chiedi anche loro e stampa i nomi separati da una virgola e uno spazio, o «nessun amico».", 'async function utente(id) {\n    return (await fetch(`/utenti/${id}`)).json();\n}\nasync function main() {\n    const u = await utente(prompt("Id:"));\n    const a = await Promise.all(u.amici.map(utente));\n    console.log(a.length ? a.map(x => x.nome).join(", ") : "nessun amico");\n}\nmain();', lambda r, i: [i % 4 + 1], rete=UT, n=4)


# ================================================================== sfide extra
def extra(R):
    def P(id, title, diff, text, ref, gen, n=9, vis=3):
        r = rng("js-x-" + id)
        R.P(f"x13-{id}", title, 13, diff, f"<p>{text}</p>", ref, casi(r, gen, n), n_vis=vis)
    P("banca", "La banca", "boss", "Il saldo parte da 100. Leggi comandi finché non arriva «fine»: «v x» versa, «p x» preleva (se non bastano i soldi stampa «fondi insufficienti»). Alla fine stampa il saldo.", 'let s = 100;\nlet c = prompt("Comando:");\nwhile (c !== "fine") {\n    const [t, v] = c.split(" ");\n    const x = Number(v);\n    if (t === "v") s += x;\n    else if (x <= s) s -= x;\n    else console.log("fondi insufficienti");\n    c = prompt("Comando:");\n}\nconsole.log(s);', lambda r, i: [f"{r.choice('vp')} {r.randint(1, 150)}" for _ in range(i % 6 + 1)] + ["fine"])
    P("morra", "Sasso, carta, forbici: la partita", "boss", "Leggi due mosse per riga, separate da uno spazio, finché non arriva «fine». Conta i punti di chi gioca a sinistra e a destra e stampa «sinistra», «destra» o «pareggio».", 'const v = { sasso: "forbici", carta: "sasso", forbici: "carta" };\nlet a = 0, b = 0;\nlet r = prompt("Mosse:");\nwhile (r !== "fine") {\n    const [x, y] = r.split(" ");\n    if (v[x] === y) a++;\n    else if (v[y] === x) b++;\n    r = prompt("Mosse:");\n}\nconsole.log(a > b ? "sinistra" : b > a ? "destra" : "pareggio");', lambda r, i: [f"{r.choice(['sasso', 'carta', 'forbici'])} {r.choice(['sasso', 'carta', 'forbici'])}" for _ in range(i % 5 + 1)] + ["fine"])
    P("forza-password", "Quanto è forte la password", "boss", "Leggi una password: un punto se ha almeno 8 caratteri, uno se ha una maiuscola, uno se ha una cifra, uno se ha un simbolo fra !?#$. Stampa «debole» fino a 1 punto, «media» con 2 o 3, «forte» con 4.", 'const p = prompt("Password:");\nlet n = 0;\nif (p.length >= 8) n++;\nif (/[A-Z]/.test(p)) n++;\nif (/[0-9]/.test(p)) n++;\nif (/[!?#$]/.test(p)) n++;\nconsole.log(n <= 1 ? "debole" : n < 4 ? "media" : "forte");', lambda r, i: [r.choice(["abc", "abcdefgh", "Abcdefgh", "Abcdefg1", "Abcdefg1!", "A1!", "password", "CIAO1234", "x?"])])
    P("anagramma", "Anagrammi", "boss", "Leggi due parole e stampa «sì» se sono anagrammi, altrimenti «no».", 'const f = s => [...s.toLowerCase()].sort().join("");\nconst a = prompt("Prima:");\nconst b = prompt("Seconda:");\nconsole.log(f(a) === f(b) ? "sì" : "no");', lambda r, i: [("roma", "amor"), ("mela", "lame"), ("ciao", "caio"), ("sole", "mare"), ("Attore", "teatro"), ("uno", "due")][i % 6], n=6)
    P("cesare", "Il cifrario di Cesare", "boss", "Leggi una parola in minuscolo e un numero k: sposta ogni lettera di k posizioni nell'alfabeto inglese, tornando alla a dopo la z.", 'const s = prompt("Parola:");\nconst k = Number(prompt("k:"));\nlet r = "";\nfor (const c of s) {\n    r += String.fromCharCode((c.charCodeAt(0) - 97 + k) % 26 + 97);\n}\nconsole.log(r);', lambda r, i: [r.choice(["ciao", "zaino", "roma", "sole", "mare"]), r.randint(1, 25)])
    P("romani", "I numeri romani", "boss", "Leggi un intero da 1 a 3999 e stampalo in numeri romani.", 'let n = Number(prompt("n:"));\nconst t = [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];\nlet r = "";\nfor (const [v, s] of t) {\n    while (n >= v) {\n        r += s;\n        n -= v;\n    }\n}\nconsole.log(r);', lambda r, i: [r.randint(1, 3999)])
    P("binario", "In binario", "boss", "Leggi un intero positivo e stampalo in base 2, senza usare toString(2).", 'let n = Number(prompt("n:"));\nlet r = "";\nwhile (n > 0) {\n    r = n % 2 + r;\n    n = Math.floor(n / 2);\n}\nconsole.log(r);', lambda r, i: [r.randint(1, 5000)])
    P("parentesi", "Parentesi bilanciate", "boss", "Leggi una riga con parentesi tonde, quadre e graffe e stampa «bilanciate» o «sbagliate».", 'const c = { ")": "(", "]": "[", "}": "{" };\nconst p = [];\nlet ok = true;\nfor (const x of prompt("Riga:")) {\n    if ("([{".includes(x)) p.push(x);\n    else if (x in c && p.pop() !== c[x]) ok = false;\n}\nconsole.log(ok && !p.length ? "bilanciate" : "sbagliate");', lambda r, i: ["()", "([]{})", "(]", "((", "{[()]}", "a(b)c", ")(", "[(])", "{}"][i])
    P("ordina-bolla", "Ordinare senza sort", "boss", "Leggi una riga di numeri e stampali in ordine crescente con un bubble sort, senza usare sort().", 'const a = prompt("Numeri:").split(" ").map(Number);\nfor (let i = 0; i < a.length; i++) {\n    for (let j = 0; j < a.length - 1 - i; j++) {\n        if (a[j] > a[j + 1]) [a[j], a[j + 1]] = [a[j + 1], a[j]];\n    }\n}\nconsole.log(a.join(" "));', lambda r, i: [" ".join(str(r.randint(-20, 60)) for _ in range(r.randint(2, 9)))])
    P("ricerca-bin", "Ricerca binaria", "boss", "Leggi una riga di numeri già ordinati e un numero: stampa la sua posizione con la ricerca binaria, o -1.", 'const a = prompt("Numeri:").split(" ").map(Number);\nconst x = Number(prompt("Cerca:"));\nlet lo = 0, hi = a.length - 1, r = -1;\nwhile (lo <= hi) {\n    const m = Math.floor((lo + hi) / 2);\n    if (a[m] === x) {\n        r = m;\n        break;\n    }\n    if (a[m] < x) lo = m + 1;\n    else hi = m - 1;\n}\nconsole.log(r);', lambda r, i: (lambda a: [" ".join(map(str, a)), a[i % len(a)] if i % 3 else 999])(sorted(r.sample(range(1, 200), r.randint(3, 12)))))
    P("primi-setaccio", "Il crivello di Eratostene", "boss", "Leggi n e stampa tutti i primi fino a n, separati da spazi, con il crivello di Eratostene.", 'const n = Number(prompt("n:"));\nconst s = new Array(n + 1).fill(true);\nconst r = [];\nfor (let i = 2; i <= n; i++) {\n    if (s[i]) {\n        r.push(i);\n        for (let j = i * i; j <= n; j += i) s[j] = false;\n    }\n}\nconsole.log(r.join(" "));', lambda r, i: [r.randint(2, 120)])
    P("matrice", "La matrice trasposta", "boss", "Leggi r righe di numeri, finché non arriva «fine»; tutte hanno la stessa lunghezza. Stampa la matrice trasposta, una riga per volta.", 'const m = [];\nlet l = prompt("Riga:");\nwhile (l !== "fine") {\n    m.push(l.split(" "));\n    l = prompt("Riga:");\n}\nfor (let c = 0; c < m[0].length; c++) {\n    console.log(m.map(x => x[c]).join(" "));\n}', lambda r, i: [" ".join(str(r.randint(1, 9)) for _ in range(2 + i % 3)) for _ in range(2)] + ["fine"])
    P("vendite", "Il rapporto delle vendite", "boss", "Leggi righe «prodotto quantità prezzo» finché non arriva «fine». Stampa il totale per prodotto, dal più alto al più basso, nella forma «prodotto: 12.50», e infine «totale: …».", 'const t = {};\nlet r = prompt("Riga:");\nwhile (r !== "fine") {\n    const [p, q, x] = r.split(" ");\n    t[p] = (t[p] || 0) + q * x;\n    r = prompt("Riga:");\n}\nconst o = Object.entries(t).sort((a, b) => b[1] - a[1]);\nfor (const [p, v] of o) console.log(`${p}: ${v.toFixed(2)}`);\nconsole.log(`totale: ${o.reduce((s, [, v]) => s + v, 0).toFixed(2)}`);', lambda r, i: [f"{r.choice(['pane', 'latte', 'uova'])} {r.randint(1, 5)} {r.randint(1, 9)}.{r.choice(['00', '50'])}" for _ in range(i % 5 + 2)] + ["fine"])

    def F(id, title, diff, text, ref, sig, ch2, vis=3, prima=""):
        R.FN(f"x13-f-{id}", title, 13, diff, text, ref, sig, ch2, vis, prima)
    F("debounce", "conta(f)", "boss", f"Scrivi {C('conta(f)')}: restituisce una funzione che chiama f e tiene il numero di chiamate nella proprietà {C('n')} di sé stessa.", "function conta(f) {\n    const g = (...a) => {\n        g.n++;\n        return f(...a);\n    };\n    g.n = 0;\n    return g;\n}", "conta(f)", ["(() => { const g = conta(x => x + 1); g(1); g(2); return g.n; })()", "conta(x => x * 2)(4)", "conta(() => 0).n", "(() => { const g = conta(Math.max); return g(1, 7) + g.n; })()"])
    F("memo", "memo(f)", "boss", f"Scrivi {C('memo(f)')}: restituisce una versione di f, a un argomento, che ricorda i risultati già calcolati.", "function memo(f) {\n    const c = new Map();\n    return x => {\n        if (!c.has(x)) c.set(x, f(x));\n        return c.get(x);\n    };\n}", "memo(f)", ["(() => { let n = 0; const g = memo(x => { n++; return x * 2; }); g(1); g(1); g(2); return n; })()", "memo(x => x + 1)(4)", "(() => { const g = memo(x => x * x); g(3); return g(3); })()"])
    F("componi", "componi(...f)", "boss", f"Scrivi {C('componi(...f)')}: restituisce una funzione che applica le funzioni da sinistra a destra.", "const componi = (...f) => x => f.reduce((v, g) => g(v), x);", "componi(...f)", ["componi(x => x + 1, x => x * 2)(3)", "componi()(5)", 'componi(s => s + "a", s => s + "b")("x")', "componi(Math.sqrt, Math.floor)(50)"])
    F("raggruppa", "raggruppa(l, k)", "boss", f"Scrivi {C('raggruppa(l, k)')}: riceve un array di oggetti e una chiave e restituisce un oggetto: per ogni valore della chiave, l'array degli oggetti con quel valore.", "function raggruppa(l, k) {\n    const r = {};\n    for (const x of l) (r[x[k]] ||= []).push(x);\n    return r;\n}", "raggruppa(l, k)", ['raggruppa([{ a: 1 }, { a: 2 }, { a: 1 }], "a")["1"].length', 'Object.keys(raggruppa([{ c: "x" }, { c: "y" }], "c"))', 'raggruppa([], "a")', 'raggruppa([{ t: "q", v: 7 }], "t").q[0].v'])
    F("profondo", "copiaProfonda(o)", "boss", f"Scrivi {C('copiaProfonda(o)')}: copia ricorsivamente oggetti e array, in modo che la copia non condivida nulla con l'originale.", 'function copiaProfonda(o) {\n    if (Array.isArray(o)) return o.map(copiaProfonda);\n    if (o && typeof o === "object") {\n        const r = {};\n        for (const k in o) r[k] = copiaProfonda(o[k]);\n        return r;\n    }\n    return o;\n}', "copiaProfonda(o)", ["(() => { const a = { x: [1] }; const b = copiaProfonda(a); b.x.push(2); return a.x.length; })()", "copiaProfonda({ a: { b: 2 } }).a.b", "copiaProfonda([1, [2]])", "copiaProfonda(5)"])
    F("hanoi", "hanoi(n)", "boss", f"Scrivi {C('hanoi(n)')}: quante mosse servono per spostare n dischi nella torre di Hanoi, in modo ricorsivo.", "const hanoi = n => n === 0 ? 0 : 2 * hanoi(n - 1) + 1;", "hanoi(n)", ["hanoi(1)", "hanoi(3)", "hanoi(5)", "hanoi(0)", "hanoi(10)"])
    F("permutazioni", "permutazioni(s)", "boss", f"Scrivi {C('permutazioni(s)')}: restituisce l'array di tutte le permutazioni di una stringa con caratteri diversi, in ordine alfabetico.", 'function permutazioni(s) {\n    if (s.length <= 1) return [s];\n    const r = [];\n    for (let i = 0; i < s.length; i++) {\n        for (const p of permutazioni(s.slice(0, i) + s.slice(i + 1))) r.push(s[i] + p);\n    }\n    return r.sort();\n}', "permutazioni(s)", ['permutazioni("ab")', 'permutazioni("a")', 'permutazioni("abc")', 'permutazioni("cba").length'])


# ================================================================== altre famiglie (per avere gli stessi numeri degli altri siti)
def programmi2(R):
    def P(id, title, ch, diff, text, ref, gen, n=8, vis=3, esatto=False):
        r = rng("js-p2-" + id)
        R.P(f"p{ch}-{id}", title, ch, diff, f"<p>{text}</p>", ref, casi(r, gen, n), n_vis=vis, esatto=esatto)

    # 3. decisioni: tariffe e fasce
    for nome, soglia, a, b in [("cinema", 12, 5, 9), ("museo", 18, 0, 12), ("piscina", 14, 4, 7), ("treno", 26, 15, 30), ("zoo", 10, 8, 16), ("teatro", 25, 10, 22)]:
        P(f"tariffa-{nome}", f"Il biglietto del {nome}", 3, "facile", f"Leggi l'età: sotto i {soglia} anni il biglietto del {nome} costa {a} euro, altrimenti {b}. Stampa il prezzo.", f'const eta = Number(prompt("Età:"));\nconsole.log(eta < {soglia} ? {a} : {b});', lambda r, i: [soglia + r.randint(-6, 6)])
    for nome, f1, f2, l1, l2, l3 in [("temperatura", 10, 25, "freddo", "mite", "caldo"), ("velocità", 30, 90, "lenta", "normale", "veloce"), ("batteria", 20, 80, "scarica", "buona", "piena"), ("altezza", 150, 185, "bassa", "media", "alta"), ("voto", 6, 9, "scarso", "buono", "eccellente"), ("umidità", 30, 70, "secca", "giusta", "umida")]:
        P(f"fascia-{slug(nome)}", f"Le fasce: {nome}", 3, "facile", f"Leggi la {nome}: sotto {f1} stampa «{l1}», sotto {f2} «{l2}», altrimenti «{l3}».", f'const x = Number(prompt("Valore:"));\nif (x < {f1}) console.log("{l1}");\nelse if (x < {f2}) console.log("{l2}");\nelse console.log("{l3}");', lambda r, i: [r.choice([f1 - 1, f1, f2 - 1, f2, f2 + 5, f1 // 2])])
    for a, b, frase in [(3, 5, "3 e 5"), (2, 7, "2 e 7"), (4, 6, "4 e 6"), (5, 7, "5 e 7")]:
        P(f"o-multiplo-{a}-{b}", f"Multiplo di {frase}", 3, "medio", f"Leggi un intero e stampa «sì» se è multiplo di {a} oppure di {b}, altrimenti «no».", f'const n = Number(prompt("n:"));\nconsole.log(n % {a} === 0 || n % {b} === 0 ? "sì" : "no");', lambda r, i: [r.randint(1, 80)])
    P("max3-if", "Il più grande senza Math", 3, "medio", "Leggi tre numeri e stampa il più grande usando solo if.", 'const a = Number(prompt("a:"));\nconst b = Number(prompt("b:"));\nconst c = Number(prompt("c:"));\nlet m = a;\nif (b > m) m = b;\nif (c > m) m = c;\nconsole.log(m);', lambda r, i: [r.randint(-9, 40) for _ in range(3)])

    # 5. cicli sugli input e sui numeri
    PRE = [("pari", "x % 2 === 0"), ("dispari", "x % 2 !== 0"), ("positivi", "x > 0"), ("negativi", "x < 0"), ("multipli di 3", "x % 3 === 0"), ("multipli di 5", "x % 5 === 0"), ("sopra 50", "x > 50"), ("sotto 10", "x < 10")]
    for t, e in PRE:
        P(f"finche-{slug(t)}", f"Fino a fine: quanti {t}", 5, "medio", f"Leggi numeri finché non arriva la parola «fine», poi stampa quanti sono {t}.", f'let n = 0;\nlet r = prompt("Numero:");\nwhile (r !== "fine") {{\n    const x = Number(r);\n    if ({e}) n++;\n    r = prompt("Numero:");\n}}\nconsole.log(n);', lambda r, i: [r.randint(-30, 90) for _ in range(i % 6 + 1)] + ["fine"])
    for k in [2, 3, 5, 7, 11]:
        P(f"somma-mult-{k}", f"La somma dei multipli di {k}", 5, "medio", f"Leggi n e stampa la somma dei multipli di {k} da {k} a n.", f'const n = Number(prompt("n:"));\nlet s = 0;\nfor (let i = {k}; i <= n; i += {k}) s += i;\nconsole.log(s);', lambda r, i: [r.randint(1, 100)])
    for b in [2, 3, 5, 10]:
        P(f"potenze-{b}", f"Le potenze di {b}", 5, "medio", f"Leggi n e stampa le potenze di {b} da {b}^0 a {b}^n, una per riga, senza usare ** né Math.pow.", f'const n = Number(prompt("n:"));\nlet p = 1;\nfor (let i = 0; i <= n; i++) {{\n    console.log(p);\n    p *= {b};\n}}', lambda r, i: [r.randint(0, 8)], n=6)
    P("conta-primi", "Quanti primi", 5, "difficile", "Leggi n e stampa quanti numeri primi ci sono da 2 a n.", 'const n = Number(prompt("n:"));\nlet c = 0;\nfor (let i = 2; i <= n; i++) {\n    let p = true;\n    for (let d = 2; d * d <= i; d++) {\n        if (i % d === 0) {\n            p = false;\n            break;\n        }\n    }\n    if (p) c++;\n}\nconsole.log(c);', lambda r, i: [r.randint(2, 200)])
    P("tavola", "La tavola pitagorica", 5, "difficile", "Leggi n e stampa la tavola pitagorica n × n: ogni riga ha i prodotti separati da uno spazio.", 'const n = Number(prompt("n:"));\nfor (let i = 1; i <= n; i++) {\n    const r = [];\n    for (let j = 1; j <= n; j++) r.push(i * j);\n    console.log(r.join(" "));\n}', lambda r, i: [r.randint(1, 8)], n=6)
    P("acrostico", "Lettera per lettera", 5, "facile", "Leggi una parola e stampa ogni lettera su una riga, con un ciclo for...of.", 'for (const c of prompt("Parola:")) {\n    console.log(c);\n}', lambda r, i: [r.choice(PAROLE)], n=6)

    # 6. programmi con una funzione propria
    FF = [("doppio", "x * 2", "il doppio", 1), ("quadrato", "x * x", "il quadrato", 1), ("cubo", "x ** 3", "il cubo", 1), ("metaDi", "x / 2", "la metà", 1), ("assoluto", "Math.abs(x)", "il valore assoluto", 1), ("radice", "Math.round(Math.sqrt(Math.abs(x)) * 100) / 100", "la radice del valore assoluto, a due decimali", 1), ("piuIva", "Math.round(x * 122) / 100", "il valore più il 22%, a due decimali", 1), ("resto7", "x % 7", "il resto della divisione per 7", 1),
          ("somma", "x + y", "la somma", 2), ("diff", "x - y", "la differenza", 2), ("prod", "x * y", "il prodotto", 2), ("mediaDue", "(x + y) / 2", "la media", 2), ("maggiore", "Math.max(x, y)", "il maggiore", 2), ("minore", "Math.min(x, y)", "il minore", 2), ("ipot", "Math.round(Math.hypot(x, y) * 100) / 100", "l'ipotenusa, a due decimali", 2), ("restoDi", "x % y", "il resto", 2)]
    for nome, e, t, k in FF:
        par = "x" if k == 1 else "x, y"
        leggi = 'const a = Number(prompt("a:"));\n' + ('' if k == 1 else 'const b = Number(prompt("b:"));\n')
        arg = "a" if k == 1 else "a, b"
        P(f"usa-{nome}", f"Una funzione e il suo uso: {nome}", 6, "facile", f"Scrivi {C(f'function {nome}({par})')} che restituisce {t}. Poi leggi {'un numero' if k == 1 else 'due numeri'}, chiama la funzione e stampa il risultato.", f"function {nome}({par}) {{\n    return {e};\n}}\n{leggi}console.log({nome}({arg}));", lambda r, i: [r.randint(1, 60)] if k == 1 else [r.randint(1, 60), r.randint(1, 12)])
    for nome, cond, s, n2 in [("ePari", "x % 2 === 0", "pari", "dispari"), ("eGrande", "x >= 100", "grande", "piccolo"), ("eVoto", "x >= 6", "promosso", "bocciato"), ("eLungo", "x > 9", "lungo", "corto")]:
        P(f"bool-{nome}", f"Una funzione che risponde sì o no: {nome}", 6, "medio", f"Scrivi {C(f'{nome}(x)')} che restituisce true o false e usala per stampare «{s}» o «{n2}» a seconda del numero letto.", f'function {nome}(x) {{\n    return {cond};\n}}\nconsole.log({nome}(Number(prompt("Numero:"))) ? "{s}" : "{n2}");', lambda r, i: [r.randint(0, 12) if nome != "eGrande" else r.randint(50, 150)])
    for c, nome in [("*", "stelle"), ("-", "trattini"), ("=", "uguali")]:
        P(f"linea-{slug(nome)}", f"La funzione linea: {nome}", 6, "medio", f"Scrivi {C('linea(n)')} che restituisce {C(c)} ripetuto n volte. Leggi due numeri e stampa le due linee.", f'const linea = n => "{c}".repeat(n);\nconsole.log(linea(Number(prompt("Prima:"))));\nconsole.log(linea(Number(prompt("Seconda:"))));', lambda r, i: [r.randint(1, 12), r.randint(1, 12)], n=6, esatto=True)
    P("termometro", "Il convertitore con due funzioni", 6, "medio", "Scrivi una funzione da Celsius a Fahrenheit e una inversa. Leggi un numero e un'unità (C o F) e stampa la conversione con un decimale.", 'const aF = c => c * 9 / 5 + 32;\nconst aC = f => (f - 32) * 5 / 9;\nconst x = Number(prompt("Gradi:"));\nconst u = prompt("Unità:");\nconsole.log((u === "C" ? aF(x) : aC(x)).toFixed(1));', lambda r, i: [r.randint(-20, 100), "CF"[i % 2]])

    # 8. callback su parole
    LP = 'const p = prompt("Frase:").split(" ");\n'
    for id, t, e in [("ordina", "le parole in ordine alfabetico", "[...p].sort((a, b) => a.localeCompare(b))"), ("corte", "le parole fino a 3 lettere", "p.filter(w => w.length <= 3)"), ("lunghe", "le parole di almeno 5 lettere", "p.filter(w => w.length >= 5)"), ("maiusc", "le parole in maiuscolo", "p.map(w => w.toUpperCase())"), ("rovesciate", "le parole scritte al contrario", 'p.map(w => [...w].reverse().join(""))'), ("prime", "la prima lettera di ogni parola", "p.map(w => w[0])"), ("percorto", "le parole dalla più corta alla più lunga", "[...p].sort((a, b) => a.length - b.length)")]:
        P(f"pw-{id}", f"Metodi sulle parole: {t}", 8, "medio", f"Leggi una frase e stampa {t}, separate da uno spazio. Se non ne resta nessuna, stampa un trattino.", LP + f'console.log({e}.join(" ") || "-");', lambda r, i: [r.choice(FRASI[:9])])
    for k in [2, 3, 5, 10]:
        P(f"scala-{k}", f"map: moltiplicare per {k}", 8, "facile", f"Leggi una riga di numeri e stampali moltiplicati per {k}, separati da spazi, con {C('map')} e una funzione freccia.", f'console.log(prompt("Numeri:").split(" ").map(Number).map(x => x * {k}).join(" "));', lambda r, i: [" ".join(str(r.randint(1, 30)) for _ in range(r.randint(1, 7)))], n=6)
    P("foreach-num", "forEach con l'indice", 8, "medio", f"Leggi una frase e con {C('forEach')} stampa ogni parola con la sua posizione da 1: «1. parola».", LP + 'p.forEach((w, i) => console.log(`${i + 1}. ${w}`));', lambda r, i: [r.choice(FRASI)])
    P("arrow-sort", "Ordinare per lunghezza e poi per nome", 8, "difficile", "Leggi una frase e stampa le parole dalla più corta alla più lunga; a parità di lunghezza, in ordine alfabetico.", LP + 'p.sort((a, b) => a.length - b.length || a.localeCompare(b));\nconsole.log(p.join(" "));', lambda r, i: [r.choice(FRASI)])

    # 9. classi con due metodi
    for classe, campo, m1, e1, m2, e2, ini, frase in [("Serbatoio", "litri", "riempi", "+", "consuma", "-", 20, "i litri"), ("Salvadanaio", "euro", "metti", "+", "togli", "-", 5, "gli euro"), ("Punteggio", "punti", "premio", "+", "penalita", "-", 0, "i punti"), ("Ascensore", "piano", "sali", "+", "scendi", "-", 3, "il piano"), ("Volume", "livello", "alza", "+", "abbassa", "-", 10, "il livello"), ("Magazzino", "pezzi", "carica", "+", "scarica", "-", 50, "i pezzi")]:
        P(f"classe-{slug(classe)}", f"La classe {classe}", 9, "medio", f"Scrivi la classe {C(classe)}: {C(campo)} parte da {ini}, {C(m1 + '(x)')} aggiunge e {C(m2 + '(x)')} toglie. Leggi due numeri, chiama i due metodi nell'ordine e stampa {frase}.", f'class {classe} {{\n    constructor() {{\n        this.{campo} = {ini};\n    }}\n    {m1}(x) {{\n        this.{campo} += x;\n    }}\n    {m2}(x) {{\n        this.{campo} -= x;\n    }}\n}}\nconst o = new {classe}();\no.{m1}(Number(prompt("Aggiungi:")));\no.{m2}(Number(prompt("Togli:")));\nconsole.log(o.{campo});', lambda r, i: [r.randint(1, 30), r.randint(1, 30)], n=6)
    for chiave, t in [("nome", "il nome"), ("voto", "il voto")]:
        P(f"lista-oggetti-{chiave}", f"Un array di oggetti: {t}", 9, "medio", f"Leggi righe «nome voto» finché non arriva «fine», salvale come oggetti e stampa {t} di ognuno, uno per riga.", f'const l = [];\nlet r = prompt("Riga:");\nwhile (r !== "fine") {{\n    const [nome, voto] = r.split(" ");\n    l.push({{ nome, voto: Number(voto) }});\n    r = prompt("Riga:");\n}}\nl.forEach(x => console.log(x.{chiave}));', lambda r, i: [f"{n} {r.randint(1, 10)}" for n in r.sample(NOMI, i % 4 + 1)] + ["fine"], n=6)
    P("this-metodo", "Un oggetto con un metodo", 9, "facile", f"Leggi un nome. Crea un oggetto con la proprietà {C('nome')} e il metodo {C('saluta()')}, che con {C('this')} restituisce «Ciao, sono nome». Stampa il risultato.", 'const p = {\n    nome: prompt("Nome:"),\n    saluta() {\n        return `Ciao, sono ${this.nome}`;\n    },\n};\nconsole.log(p.saluta());', lambda r, i: [r.choice(NOMI)], n=6)
    P("media-classe", "La media della classe", 9, "difficile", "Leggi righe «nome voto» finché non arriva «fine». Stampa la media con un decimale e poi i nomi di chi è sopra la media, separati da uno spazio (o «nessuno»).", 'const l = [];\nlet r = prompt("Riga:");\nwhile (r !== "fine") {\n    const [nome, voto] = r.split(" ");\n    l.push({ nome, voto: Number(voto) });\n    r = prompt("Riga:");\n}\nconst m = l.reduce((s, x) => s + x.voto, 0) / l.length;\nconsole.log(m.toFixed(1));\nconsole.log(l.filter(x => x.voto > m).map(x => x.nome).join(" ") || "nessuno");', lambda r, i: [f"{n} {r.randint(1, 10)}" for n in r.sample(NOMI, i % 4 + 1)] + ["fine"])

    # 10. date, ordinamenti ed errori
    for k in [7, 30, 100]:
        P(f"dopo-{k}", f"Fra {k} giorni", 10, "difficile", f"Leggi anno, mese (da 1) e giorno. Con {C('setDate')} stampa la data {k} giorni dopo come anno-mese-giorno, con il mese da 1.", f'const a = Number(prompt("Anno:"));\nconst m = Number(prompt("Mese:"));\nconst g = Number(prompt("Giorno:"));\nconst d = new Date(a, m - 1, g);\nd.setDate(d.getDate() + {k});\nconsole.log(`${{d.getFullYear()}}-${{d.getMonth() + 1}}-${{d.getDate()}}`);', lambda r, i: [r.randint(2000, 2030), r.randint(1, 12), r.randint(1, 28)])
    P("mischia", "Fisher-Yates", 10, "difficile", "Leggi una riga di parole e una riga con tanti valori fra 0 e 1, uno per parola. Mescola con Fisher-Yates: da i = ultimo a 1, j = Math.floor(r[i] × (i + 1)), scambia a[i] e a[j]. Stampa le parole.", 'const a = prompt("Parole:").split(" ");\nconst r = prompt("Valori:").split(" ").map(Number);\nfor (let i = a.length - 1; i > 0; i--) {\n    const j = Math.floor(r[i] * (i + 1));\n    [a[i], a[j]] = [a[j], a[i]];\n}\nconsole.log(a.join(" "));', lambda r, i: [" ".join(r.sample(PAROLE, 5)), " ".join(str(round(r.random(), 3)) for _ in range(5))])
    for campo, t in [("eta", "dall'età più alta"), ("nome", "in ordine alfabetico")]:
        P(f"sort-{campo}", f"Ordinare oggetti: {t}", 10, "medio", f"Leggi righe «nome età» finché non arriva «fine» e stampa i nomi {t}.", f'const l = [];\nlet r = prompt("Riga:");\nwhile (r !== "fine") {{\n    const [nome, eta] = r.split(" ");\n    l.push({{ nome, eta: Number(eta) }});\n    r = prompt("Riga:");\n}}\nl.sort((a, b) => {"b.eta - a.eta" if campo == "eta" else "a.nome.localeCompare(b.nome)"});\nl.forEach(p => console.log(p.nome));', lambda r, i: [f"{n} {a}" for n, a in zip(r.sample(NOMI, 2 + i % 4), r.sample(range(10, 90), 2 + i % 4))] + ["fine"], n=6)
    for nome, cond, msg in [("eta", "x < 0", "età negativa"), ("voto", "x < 1 || x > 10", "voto fuori scala"), ("quantita", "x <= 0", "quantità non valida")]:
        P(f"valida-{nome}", f"Lanciare un errore: {nome}", 10, "medio", f"Leggi un numero. Se vale {C(cond)} lancia un errore «{msg}», altrimenti stampa «ok». Nel {C('catch')} stampa il messaggio.", f'try {{\n    const x = Number(prompt("Valore:"));\n    if ({cond}) throw new Error("{msg}");\n    console.log("ok");\n}} catch (e) {{\n    console.log(e.message);\n}}', lambda r, i: [r.randint(-5, 15)])


def funzioni2(R):
    def F(id, title, ch, diff, text, ref, sig, chiamate, n_vis=3, prima=""):
        R.FN(f"f{ch}-{id}", title, ch, diff, text, ref, sig, chiamate, n_vis, prima)
    r = rng("js-f2")
    nums = lambda nome, k=7, n=1, lo=1, hi=60: [f"{nome}({', '.join(str(r.randint(lo, hi)) for _ in range(n))})" for _ in range(k)]
    A = lambda lo=-9, hi=30, k=None: "[" + ", ".join(str(r.randint(lo, hi)) for _ in range(k or r.randint(2, 7))) + "]"
    # 1
    for nome, e, t in [("areaQuadrato", "l * l", "l'area di un quadrato di lato l"), ("perimetroQuadrato", "4 * l", "il perimetro di un quadrato di lato l"), ("comeTesto", "String(l)", "il numero convertito in stringa"), ("tipoDi", "typeof l", "il tipo di l, con typeof"), ("conEuro", "`${l} euro`", "il testo «l euro»")]:
        F(nome, f"{nome}(l)", 1, "facile", f"Scrivi {C(nome + '(l)')} che restituisce {t}.", f"function {nome}(l) {{\n    return {e};\n}}", f"{nome}(l)", nums(nome, 5) if nome != "tipoDi" else ['tipoDi(5)', 'tipoDi("a")', "tipoDi(true)", "tipoDi(null)", "tipoDi(undefined)"])
    F("aNumero", "aNumero(s)", 1, "facile", f"Scrivi {C('aNumero(s)')}: converte la stringa in numero, o restituisce 0 se non è un numero.", "function aNumero(s) {\n    const n = Number(s);\n    return Number.isNaN(n) ? 0 : n;\n}", "aNumero(s)", ['aNumero("12")', 'aNumero("x")', 'aNumero("3.5")', 'aNumero("abc")', 'aNumero("7")'])
    F("presenta", "presenta(nome, eta)", 1, "facile", f"Scrivi {C('presenta(nome, eta)')}: con un template restituisce «nome ha eta anni».", "const presenta = (nome, eta) => `${nome} ha ${eta} anni`;", "presenta(nome, eta)", [f'presenta({js(n)}, {r.randint(5, 80)})' for n in r.sample(NOMI, 5)])
    # 2
    for k in [2, 3, 5, 7, 10, 25, 100]:
        F(f"piu{k}", f"piu{k}(x)", 2, "facile", f"Scrivi {C(f'piu{k}(x)')} che restituisce x più {k}.", f"const piu{k} = x => x + {k};", f"piu{k}(x)", nums(f"piu{k}", 5))
        F(f"per{k}", f"per{k}(x)", 2, "facile", f"Scrivi {C(f'per{k}(x)')} che restituisce x moltiplicato per {k}.", f"const per{k} = x => x * {k};", f"per{k}(x)", nums(f"per{k}", 5))
    for da, a, f in CONV:
        nome = "in" + a.capitalize()
        F(f"conv-{slug(da)}", f"Da {da} a {a}", 2, "facile", f"Scrivi {C(nome + '(x)')}: riceve {da} e restituisce {a}.", f"const {nome} = x => x * {f};", f"{nome}(x)", nums(nome, 5, hi=30))
    for sc in [10, 20, 30, 50]:
        nome = f"sconto{sc}"
        F(nome, f"{nome}(p)", 2, "facile", f"Scrivi {C(nome + '(p)')}: il prezzo con lo sconto del {sc}%, arrotondato a due decimali.", f"const {nome} = p => Math.round(p * {100 - sc}) / 100;", f"{nome}(p)", [f"{nome}({round(r.uniform(1, 200), 2)})" for _ in range(6)])
    for nome, e, t, n in [("parteIntera", "Math.trunc(x)", "la parte intera", 1), ("arrotonda2", "Math.round(x * 100) / 100", "x arrotondato a due decimali", 1), ("areaCerchio", "Math.round(Math.PI * x * x * 100) / 100", "l'area del cerchio di raggio x, a due decimali", 1), ("distanza", "Math.abs(x - y)", "la distanza fra x e y", 2), ("ipotenusa", "Math.hypot(x, y)", "l'ipotenusa", 2), ("quoziente", "Math.floor(x / y)", "il quoziente intero", 2), ("maxTre", "Math.max(x, y, z)", "il maggiore dei tre", 3), ("mediaTre", "(x + y + z) / 3", "la media dei tre", 3)]:
        par = ", ".join("xyz"[:n])
        ch2 = [f"{nome}({round(r.uniform(-9, 40), 3)})" for _ in range(6)] if nome in ("parteIntera", "arrotonda2") else nums(nome, 6, n, 1, 40)
        F(nome, f"{nome}({par})", 2, "medio" if n > 1 else "facile", f"Scrivi {C(f'{nome}({par})')} che restituisce {t}.", f"const {nome} = ({par}) => {e};", f"{nome}({par})", ch2)
    # 3
    for s in [6, 10, 18, 21, 50, 100]:
        nome = f"almeno{s}"
        F(nome, f"{nome}(n)", 3, "facile", f"Scrivi {C(nome + '(n)')}: true se n è almeno {s}.", f"const {nome} = n => n >= {s};", f"{nome}(n)", [f"{nome}({x})" for x in [s, s - 1, s + 1, 0, s * 2]])
    for a, b in [(1, 10), (0, 100), (18, 65), (-5, 5), (10, 20)]:
        nome = f"tra{abs(a)}e{b}" if a >= 0 else f"traMeno{abs(a)}e{b}"
        F(nome, f"{nome}(n)", 3, "facile", f"Scrivi {C(nome + '(n)')}: true se n è fra {a} e {b}, estremi compresi.", f"const {nome} = n => n >= {a} && n <= {b};", f"{nome}(n)", [f"{nome}({x})" for x in [a, b, a - 1, b + 1, (a + b) // 2]])
    F("ternario", "paroPari(n)", 3, "facile", f"Scrivi {C('tipo(n)')} con un ternario: «pari» o «dispari».", 'const tipo = n => n % 2 === 0 ? "pari" : "dispari";', "tipo(n)", nums("tipo", 6))
    F("predef", "oDefault(x, d)", 3, "medio", f"Scrivi {C('oDefault(x, d)')}: restituisce x, oppure d se x è null o undefined. Usa {C('??')}.", "const oDefault = (x, d) => x ?? d;", "oDefault(x, d)", ["oDefault(1, 2)", "oDefault(null, 2)", "oDefault(undefined, 3)", "oDefault(0, 5)", 'oDefault(false, "a")'])
    F("stagione", "stagione(m)", 3, "medio", f"Scrivi {C('stagione(m)')}: per il mese da 1 a 12 dà «inverno» (12, 1, 2), «primavera» (3-5), «estate» (6-8), «autunno» (9-11).", 'function stagione(m) {\n    if (m === 12 || m <= 2) return "inverno";\n    if (m <= 5) return "primavera";\n    if (m <= 8) return "estate";\n    return "autunno";\n}', "stagione(m)", [f"stagione({m})" for m in [1, 3, 7, 10, 12, 5, 8, 11]])
    # 4
    for pre in ["Sig. ", "Dott. ", "Ing. ", "Prof. ", "Avv. ", "#"]:
        nome = "con" + slug(pre).capitalize() if slug(pre) else "conCancelletto"
        F(nome, f"{nome}(s)", 4, "facile", f"Scrivi {C(nome + '(s)')} che restituisce s preceduta da «{pre}».", f"const {nome} = s => {js(pre)} + s;", f"{nome}(s)", [f"{nome}({js(x)})" for x in r.sample(NOMI, 5)])
    for k in [2, 3, 4]:
        F(f"primi{k}", f"primi{k}(s)", 4, "facile", f"Scrivi {C(f'primi{k}(s)')}: i primi {k} caratteri.", f"const primi{k} = s => s.slice(0, {k});", f"primi{k}(s)", [f"primi{k}({js(x)})" for x in r.sample(PAROLE, 5)])
        F(f"ultimi{k}", f"ultimi{k}(s)", 4, "facile", f"Scrivi {C(f'ultimi{k}(s)')}: gli ultimi {k} caratteri.", f"const ultimi{k} = s => s.slice(-{k});", f"ultimi{k}(s)", [f"ultimi{k}({js(x)})" for x in r.sample(PAROLE, 5)])
    for nome, e, t in [("iniziaConA", 's.startsWith("a")', "true se inizia con a"), ("finisceConA", 's.endsWith("a")', "true se finisce con a"), ("haSpazi", 's.includes(" ")', "true se contiene uno spazio"), ("primaParola", 's.split(" ")[0]', "la prima parola"), ("ultimaParola", 's.split(" ").at(-1)', "l'ultima parola"), ("conTrattini", 's.replaceAll(" ", "-")', "la frase con i trattini al posto degli spazi")]:
        F(nome, f"{nome}(s)", 4, "medio", f"Scrivi {C(nome + '(s)')} che restituisce {t}.", f"const {nome} = s => {e};", f"{nome}(s)", [f"{nome}({js(x)})" for x in (["anna", "mare", "ape", "casa", "sole", "alba", "roma"] if "ConA" in nome else r.sample(FRASI + PAROLE[:5], 7))])
    # 5
    LOOP = [("sommaFinoA", "n", "la somma da 1 a n", "let s = 0;\n    for (let i = 1; i <= n; i++) s += i;\n    return s;"), ("sommaPari", "n", "la somma dei pari da 2 a n", "let s = 0;\n    for (let i = 2; i <= n; i += 2) s += i;\n    return s;"), ("contaDivisori", "n", "quanti divisori ha n", "let c = 0;\n    for (let i = 1; i <= n; i++) {\n        if (n % i === 0) c++;\n    }\n    return c;"), ("sommaCifre", "n", "la somma delle cifre di n", "let s = 0;\n    while (n > 0) {\n        s += n % 10;\n        n = Math.floor(n / 10);\n    }\n    return s;"), ("quanteCifre", "n", "quante cifre ha n (positivo)", "let c = 0;\n    while (n > 0) {\n        c++;\n        n = Math.floor(n / 10);\n    }\n    return c;"), ("potenzaDi2", "n", "2 elevato a n, con un ciclo", "let p = 1;\n    for (let i = 0; i < n; i++) p *= 2;\n    return p;"), ("rovesciaNumero", "n", "n con le cifre al contrario", "let r = 0;\n    while (n > 0) {\n        r = r * 10 + n % 10;\n        n = Math.floor(n / 10);\n    }\n    return r;"), ("passiCollatz", "n", "i passi di Collatz per arrivare a 1", "let p = 0;\n    while (n !== 1) {\n        n = n % 2 === 0 ? n / 2 : 3 * n + 1;\n        p++;\n    }\n    return p;"), ("elencoFinoA", "n", "la stringa con i numeri da 1 a n, separati da uno spazio", 'let s = "";\n    for (let i = 1; i <= n; i++) s += (i > 1 ? " " : "") + i;\n    return s;'), ("perfetto", "n", "true se n è uguale alla somma dei suoi divisori minori di n", "let s = 0;\n    for (let i = 1; i < n; i++) {\n        if (n % i === 0) s += i;\n    }\n    return s === n;")]
    for nome, p, t, c in LOOP:
        arg = [6, 28, 12, 7, 496, 10, 15] if nome == "perfetto" else [5, 42, 900, 12345, 7, 88] if nome == "quanteCifre" else [r.randint(1, 20) if nome in ("potenzaDi2", "sommaFinoA", "sommaPari", "elencoFinoA") else r.randint(1, 900) for _ in range(7)]
        F(nome, f"{nome}({p})", 5, "medio", f"Scrivi {C(f'{nome}({p})')} con un ciclo: restituisce {t}.", f"function {nome}({p}) {{\n    {c}\n}}", f"{nome}({p})", [f"{nome}({x})" for x in arg])
    for k in [2, 3, 5, 7]:
        nome = f"multipliDi{k}"
        F(nome, f"{nome}(n)", 5, "medio", f"Scrivi {C(nome + '(n)')}: quanti multipli di {k} ci sono da 1 a n. Usa un ciclo.", f"function {nome}(n) {{\n    let c = 0;\n    for (let i = 1; i <= n; i++) {{\n        if (i % {k} === 0) c++;\n    }}\n    return c;\n}}", f"{nome}(n)", nums(nome, 6, hi=100))
    # 7
    for nome, t, ref in [("aggiungi", "un nuovo array con x in fondo", "[...a, x]"), ("togli", "un nuovo array senza i valori uguali a x", "a.filter(v => v !== x)"), ("conta", "quante volte compare x", "a.filter(v => v === x).length"), ("dove", "la posizione di x, o -1", "a.indexOf(x)"), ("davanti", "un nuovo array con x all'inizio", "[x, ...a]")]:
        F(f"a-{nome}", f"{nome}(a, x)", 7, "medio", f"Scrivi {C(nome + '(a, x)')} che restituisce {t}.", f"const {nome} = (a, x) => {ref};", f"{nome}(a, x)", [f"{nome}({A(1, 5, 5)}, {r.randint(1, 6)})" for _ in range(7)])
    F("a-riempi", "riempi(n, x)", 7, "facile", f"Scrivi {C('riempi(n, x)')}: un array con n volte x. Prova {C('new Array(n).fill(x)')}.", "const riempi = (n, x) => new Array(n).fill(x);", "riempi(n, x)", ["riempi(3, 0)", "riempi(1, 9)", 'riempi(2, "a")', "riempi(0, 1)"])
    F("a-intervallo", "intervallo(a, b)", 7, "medio", f"Scrivi {C('intervallo(a, b)')}: l'array dei numeri da a a b compresi.", "function intervallo(a, b) {\n    const r = [];\n    for (let i = a; i <= b; i++) r.push(i);\n    return r;\n}", "intervallo(a, b)", ["intervallo(1, 3)", "intervallo(5, 5)", "intervallo(-2, 2)", "intervallo(3, 1)", "intervallo(0, 6)"])
    for k in [1, 2, 3]:
        F(f"a-pos{k}", f"elemento{k}(a)", 7, "facile", f"Scrivi {C(f'elemento{k}(a)')}: l'elemento in posizione {k}; {C('undefined')} se non c'è.", f"const elemento{k} = a => a[{k}];", f"elemento{k}(a)", [f"elemento{k}({A(1, 40, x)})" for x in [4, 5, 1, 6]])
    F("a-coppie", "coppie(a, b)", 7, "difficile", f"Scrivi {C('coppie(a, b)')}: per ogni posizione la coppia [a[i], b[i]], fino al più corto dei due array.", "function coppie(a, b) {\n    const r = [];\n    for (let i = 0; i < Math.min(a.length, b.length); i++) r.push([a[i], b[i]]);\n    return r;\n}", "coppie(a, b)", ["coppie([1, 2], [3, 4])", 'coppie([1], ["a", "b"])', "coppie([], [1])", "coppie([5, 6, 7], [8, 9])"])
    F("a-maxdue", "dueMaggiori(a)", 7, "difficile", f"Scrivi {C('dueMaggiori(a)')}: un array con i due valori più grandi, dal più grande, senza modificare a.", "const dueMaggiori = a => [...a].sort((x, y) => y - x).slice(0, 2);", "dueMaggiori(a)", [f"dueMaggiori({A(1, 40, 5)})" for _ in range(6)])
    # 8
    for k in [2, 3, 5, 10]:
        F(f"cb-molt{k}", f"molt{k}(a)", 8, "facile", f"Scrivi {C(f'molt{k}(a)')} con {C('map')}: ogni numero per {k}.", f"const molt{k} = a => a.map(x => x * {k});", f"molt{k}(a)", [f"molt{k}({A()})" for _ in range(5)])
        F(f"cb-sopra{k}", f"sopra{k}(a)", 8, "facile", f"Scrivi {C(f'sopra{k}(a)')} con {C('filter')}: i numeri maggiori di {k}.", f"const sopra{k} = a => a.filter(x => x > {k});", f"sopra{k}(a)", [f"sopra{k}({A()})" for _ in range(5)])
    PAR = lambda: "[" + ", ".join(js(x) for x in r.sample(PAROLE, r.randint(2, 5))) + "]"
    for nome, t, e in [("lunghezze", "le lunghezze", "a.map(w => w.length)"), ("inMaiuscolo", "le parole in maiuscolo", "a.map(w => w.toUpperCase())"), ("corte", "le parole fino a 5 lettere", "a.filter(w => w.length <= 5)"), ("lungaTotale", "il totale delle lettere", "a.reduce((s, w) => s + w.length, 0)"), ("piuLunga", "la parola più lunga (a parità, la prima)", 'a.reduce((m, w) => w.length > m.length ? w : m, "")'), ("unite", "le parole unite da una virgola", 'a.join(",")')]:
        F(f"cb-{nome}", f"{nome}(a)", 8, "medio", f"Scrivi {C(nome + '(a)')}: riceve un array di parole e restituisce {t}.", f"const {nome} = a => {e};", f"{nome}(a)", [f"{nome}({PAR()})" for _ in range(6)])
    # 9
    for classe, a, b, g, e in [("Rettangolo", "b", "h", "perimetro", "2 * (this.b + this.h)"), ("Prodotto", "prezzo", "quanti", "totale", "this.prezzo * this.quanti"), ("Voto", "scritto", "orale", "media", "(this.scritto + this.orale) / 2"), ("Auto", "km", "litri", "consumo", "this.km / this.litri"), ("Ora", "h", "m", "minuti", "this.h * 60 + this.m")]:
        F(f"o-g-{slug(classe)}", f"class {classe}", 9, "medio", f"Scrivi la classe {C(classe)} con il costruttore {C(f'({a}, {b})')} e il metodo {C(g + '()')}: {C(e.replace('this.', ''))}.", f"class {classe} {{\n    constructor({a}, {b}) {{\n        this.{a} = {a};\n        this.{b} = {b};\n    }}\n    {g}() {{\n        return {e};\n    }}\n}}", f"class {classe}", [f"new {classe}({r.randint(1, 40)}, {r.randint(1, 10)}).{g}()" for _ in range(6)])
    for nome, t, e in [("valori", "l'array dei valori", "Object.values(o)"), ("nomiChiavi", "l'array delle chiavi", "Object.keys(o)"), ("sommaValori", "la somma dei valori numerici", "Object.values(o).reduce((s, x) => s + x, 0)"), ("copia", "una copia, con in più la chiave nuovo a true", "({ ...o, nuovo: true })")]:
        F(f"o-{nome}", f"{nome}(o)", 9, "medio", f"Scrivi {C(nome + '(o)')}: riceve un oggetto e restituisce {t}.", f"const {nome} = o => {e};", f"{nome}(o)", [f"{nome}({{ a: {r.randint(1, 9)}, b: {r.randint(1, 9)} }})", f"{nome}({{ x: {r.randint(1, 9)} }})", f"{nome}({{ p: 1, q: 2, r: {r.randint(3, 9)} }})", f"{nome}({{ y: {r.randint(10, 90)} }})"], n_vis=2)
    # 10
    F("d-mese-giorni", "giorniDelMese(a, m)", 10, "difficile", f"Scrivi {C('giorniDelMese(a, m)')}, con m da 1 a 12: quanti giorni ha il mese. Il giorno 0 del mese dopo è l'ultimo di questo.", "const giorniDelMese = (a, m) => new Date(a, m, 0).getDate();", "giorniDelMese(a, m)", ["giorniDelMese(2024, 2)", "giorniDelMese(2023, 2)", "giorniDelMese(2025, 1)", "giorniDelMese(2025, 4)", "giorniDelMese(2025, 12)"])
    F("d-decr", "decrescente(a)", 10, "facile", f"Scrivi {C('decrescente(a)')}: nuovo array in ordine decrescente.", "const decrescente = a => [...a].sort((x, y) => y - x);", "decrescente(a)", [f"decrescente({A()})" for _ in range(5)])
    F("d-per-chiave", "perChiave(l, k)", 10, "difficile", f"Scrivi {C('perChiave(l, k)')}: nuovo array di oggetti ordinato in modo crescente secondo la chiave numerica k.", "const perChiave = (l, k) => [...l].sort((a, b) => a[k] - b[k]);", "perChiave(l, k)", ['perChiave([{ n: 2 }, { n: 1 }], "n")', 'perChiave([{ e: 9, x: 0 }, { e: 3, x: 1 }], "e")', 'perChiave([{ a: 5 }], "a")'])
    F("d-destr", "nomeDi({ nome })", 10, "facile", f"Scrivi {C('nomeDi')} con la destrutturazione nei parametri: riceve un oggetto e restituisce la chiave {C('nome')}, o «anonimo» se manca.", 'const nomeDi = ({ nome = "anonimo" }) => nome;', "nomeDi(o)", ['nomeDi({ nome: "Ada" })', "nomeDi({})", 'nomeDi({ nome: "Teo", eta: 1 })', "nomeDi({ eta: 2 })"])
    F("c-accumula", "accumula()", 10, "medio", f"Scrivi {C('accumula()')}: restituisce una funzione che somma ogni argomento ricevuto a un totale privato e restituisce il totale.", "function accumula() {\n    let t = 0;\n    return x => (t += x);\n}", "accumula()", ["(() => { const f = accumula(); f(2); return f(3); })()", "accumula()(7)", "(() => { const f = accumula(), g = accumula(); f(5); return g(1); })()", "(() => { const f = accumula(); f(1); f(1); return f(1); })()"])
    F("e-positivo", "radiceSicura(x)", 10, "medio", f"Scrivi {C('radiceSicura(x)')}: la radice di x; se x è negativo lancia un {C('RangeError')} con il messaggio «negativo».", 'function radiceSicura(x) {\n    if (x < 0) throw new RangeError("negativo");\n    return Math.sqrt(x);\n}', "radiceSicura(x)", ["radiceSicura(9)", "radiceSicura(0)", '(() => { try { return radiceSicura(-1); } catch (e) { return e.name + " " + e.message; } })()', "radiceSicura(144)"])
    # 11: costruire HTML come testo
    for nome, t, ref, ch2 in [("voceLista", "il testo in un li", "s => `<li>${s}</li>`", ['voceLista("a")', 'voceLista("pane")', 'voceLista("")']), ("lista", "un ul con un li per ogni elemento", 'a => `<ul>${a.map(x => `<li>${x}</li>`).join("")}</ul>`', ['lista(["a"])', 'lista(["a", "b"])', "lista([])"]), ("link", "un link con indirizzo e testo", '(u, t) => `<a href="${u}">${t}</a>`', ['link("a.html", "A")', 'link("/x", "vai")', 'link("#", "su")']), ("classi", "le classi unite da spazi, senza quelle vuote", 'a => a.filter(x => x).join(" ")', ['classi(["a", "", "b"])', 'classi(["x"])', 'classi(["", "y", "", "z"])']), ("selettoreId", "il selettore CSS per un id", 's => `#${s}`', ['selettoreId("menu")', 'selettoreId("a")', 'selettoreId("b1")']), ("scappa", "il testo con &lt; e &gt; sostituiti da &amp;lt; e &amp;gt;", 's => s.replaceAll("<", "&lt;").replaceAll(">", "&gt;")', ['scappa("<b>")', 'scappa("a")', 'scappa("1 < 2")'])]:
        F(f"h-{nome}", f"{nome}(...)", 11, "medio", f"Scrivi {C(nome)} (come negli esempi) che restituisce {t}.", f"const {nome} = {ref};", f"{nome}(...)", ch2, n_vis=2)
    F("h-tasto", "direzione(k)", 11, "facile", f"Scrivi {C('direzione(k)')}: riceve {C('e.key')} e dà «su», «giù», «sinistra», «destra» per i tasti freccia, altrimenti {C('null')}.", 'const direzione = k => ({ ArrowUp: "su", ArrowDown: "giù", ArrowLeft: "sinistra", ArrowRight: "destra" })[k] ?? null;', "direzione(k)", ['direzione("ArrowUp")', 'direzione("ArrowLeft")', 'direzione("a")', 'direzione("ArrowDown")', 'direzione("ArrowRight")'])
    F("h-giro", "prossimo(i, n)", 11, "medio", f"Scrivi {C('prossimo(i, n)')}: l'indice dopo i in una galleria di n immagini, che dopo l'ultima torna a 0.", "const prossimo = (i, n) => (i + 1) % n;", "prossimo(i, n)", ["prossimo(0, 3)", "prossimo(2, 3)", "prossimo(4, 5)", "prossimo(1, 5)"])
    # 12
    AW = "const stampa = p => { p.then(v => console.log(v), e => console.log('rifiutata:', e)); return 'attesa'; };\n"
    for nome, t, ref, ch2 in [("subito", "una Promise già risolta con x", "x => Promise.resolve(x)", ["subito(3)", 'subito("a")']), ("rifiuta", "una Promise già rifiutata con x", "x => Promise.reject(x)", ["rifiuta(1)", 'rifiuta("no")']), ("dopo", "una Promise che dopo ms millisecondi si risolve con v", "(ms, v) => new Promise(r => setTimeout(() => r(v), ms))", ['dopo(100, "a")', "dopo(5, 7)"]), ("sommaAsync", "con async, la somma di due Promise", "async (a, b) => (await a) + (await b)", ["sommaAsync(Promise.resolve(1), Promise.resolve(2))", "sommaAsync(Promise.resolve(5), 7)"]), ("tutti", "con Promise.all, l'array dei risultati raddoppiati", "a => Promise.all(a).then(v => v.map(x => x * 2))", ["tutti([Promise.resolve(1), 2])", "tutti([3])"]), ("protetta", "il risultato di p, oppure «errore» se viene rifiutata", 'p => p.catch(() => "errore")', ['protetta(Promise.resolve("ok"))', "protetta(Promise.reject(1))"])]:
        R._nuovo(dict(kind="code", fmt="funzione", id=f"f12-{nome}", title=f"{nome}(...)", ch=12, diff="medio", text=f"<p>Scrivi {C(nome)} (come negli esempi): restituisce {t}. I test stampano il valore con {C('then')}.</p>", ref=f"const {nome} = {ref};\n", sig=f"{nome}(...)",
                      tests=[{"driver": AW + f"stampa({ch2[0]});", "stdin": [], "show": ch2[0]}], hidden=[{"driver": AW + f"stampa({ch2[1]});", "stdin": [], "show": ch2[1]}]))


# ================================================================== dalla guida di MDN: collezioni, iteratori, espressioni regolari, eventi
def mdn(R):
    def F(id, title, ch, diff, text, ref, sig, chiamate, n_vis=3, prima=""):
        R.FN(f"mdn{ch}-{id}", title, ch, diff, text, ref, sig, chiamate, n_vis, prima)

    def P(id, title, ch, diff, text, ref, casi, vis=3):
        R.P(f"mdnp{ch}-{id}", title, ch, diff, f"<p>{text}</p>", ref, casi, n_vis=vis)

    def D(id, title, diff, text, corpo, ref, vis, nas=()):
        R.DOM(f"mdnd11-{id}", title, 11, diff, text, pagina(title, corpo), ref, list(vis), list(nas))

    def O(id, ch, diff, title, sn, exp):
        R.O(f"mdno{ch}-{id}", title, ch, diff, sn, exp)

    # ---- Map, Set
    F("map-conta", "contaParole(s)", 9, "medio", f"Scrivi {C('contaParole(s)')} con una {C('Map')}: restituisce un array di coppie [parola, volte], nell'ordine di comparsa. Con {C('[...m]')} una Map diventa un array.", 'function contaParole(s) {\n    const m = new Map();\n    for (const p of s.split(" ")) m.set(p, (m.get(p) ?? 0) + 1);\n    return [...m];\n}', "contaParole(s)", ['contaParole("a b a")', 'contaParole("x")', 'contaParole("sole mare sole sole")'])
    F("map-chiave", "chiaveOggetto()", 9, "medio", f"Scrivi {C('quanti(l)')}: l è un array di oggetti, anche ripetuti. Con una {C('Map')} che usa gli oggetti come chiavi (un oggetto normale non può) restituisci quanti oggetti diversi ci sono.", "function quanti(l) {\n    const m = new Map();\n    for (const o of l) m.set(o, true);\n    return m.size;\n}", "quanti(l)", ["(() => { const a = {}, b = {}; return quanti([a, b, a]); })()", "quanti([])", "quanti([{}, {}])"])
    for nome, t, ref in [("intersezione", "gli elementi comuni", "a.filter(x => s.has(x))"), ("differenza", "gli elementi di a che non stanno in b", "a.filter(x => !s.has(x))")]:
        F(f"set-{nome}", f"{nome}(a, b)", 7, "medio", f"Scrivi {C(nome + '(a, b)')}: {t}, con un {C('Set')} per controllare in fretta.", f"function {nome}(a, b) {{\n    const s = new Set(b);\n    return {ref};\n}}", f"{nome}(a, b)", [f"{nome}([1, 2, 3], [2, 3, 4])", f"{nome}([], [1])", f"{nome}([5, 6], [])", f"{nome}([1, 1], [1])"])
    F("set-unici", "senzaDoppi(a)", 7, "facile", f"Scrivi {C('senzaDoppi(a)')} in una riga, con {C('Set')} e lo spread.", "const senzaDoppi = a => [...new Set(a)];", "senzaDoppi(a)", ["senzaDoppi([1, 1, 2])", "senzaDoppi([])", 'senzaDoppi(["a", "a"])'])
    # ---- oggetti
    F("entries", "raddoppiaValori(o)", 9, "medio", f"Scrivi {C('raddoppiaValori(o)')} con {C('Object.entries')} e {C('Object.fromEntries')}: un nuovo oggetto con ogni valore raddoppiato.", "const raddoppiaValori = o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, v * 2]));", "raddoppiaValori(o)", ["raddoppiaValori({ a: 1, b: 2 })", "raddoppiaValori({})", "raddoppiaValori({ x: 5 })"])
    F("opzionale", "citta(u)", 9, "facile", f"Scrivi {C('citta(u)')}: la chiave {C('indirizzo.citta')} dell'utente, o «ignota» se manca qualcosa. Usa {C('?.')} e {C('??')}.", 'const citta = u => u?.indirizzo?.citta ?? "ignota";', "citta(u)", ['citta({ indirizzo: { citta: "Roma" } })', "citta({})", "citta(null)", 'citta({ indirizzo: {} })'])
    F("freeze", "bloccato(o)", 9, "medio", f"Scrivi {C('prova(o)')}: blocca l'oggetto con {C('Object.freeze')}, prova ad assegnare {C('o.x = 9')} e restituisci {C('o.x')}. In modo non stretto l'assegnazione viene ignorata.", "function prova(o) {\n    Object.freeze(o);\n    o.x = 9;\n    return o.x;\n}", "prova(o)", ["prova({ x: 1 })", "prova({ x: 5 })", "prova({})"])
    F("clone", "copiaProfonda(o)", 9, "medio", f"Scrivi {C('modifica(o)')}: crea una copia con {C('structuredClone')}, aggiungi 1 all'array {C('l')} della copia e restituisci la lunghezza di {C('o.l')} e della copia, in un array. Lo spread copierebbe un solo livello.", "function modifica(o) {\n    const c = structuredClone(o);\n    c.l.push(1);\n    return [o.l.length, c.l.length];\n}", "modifica(o)", ["modifica({ l: [] })", "modifica({ l: [1, 2] })"], n_vis=1)
    F("groupby", "perIniziale(a)", 8, "medio", f"Scrivi {C('perIniziale(a)')} con {C('Object.groupBy')}: un oggetto che raccoglie le parole per prima lettera. Restituisci il risultato con le chiavi {C('Object.entries')}.", "const perIniziale = a => Object.entries(Object.groupBy(a, w => w[0]));", "perIniziale(a)", ['perIniziale(["ape", "bue", "ago"])', "perIniziale([])", 'perIniziale(["x"])'])
    # ---- array moderni
    for nome, t, ref, args in [("ultimo", "l'ultimo elemento, con at(-1)", "a.at(-1)", ["[1, 2]", "[]", "[9]"]), ("ordinati", "una copia ordinata con toSorted, senza toccare a", "a.toSorted((x, y) => x - y)", ["[3, 1, 2]", "[]", "[5, 5, 1]"]), ("aRovescio", "una copia al contrario con toReversed", "a.toReversed()", ["[1, 2, 3]", "[]", "[7]"]), ("tutteLeParole", "tutte le parole delle frasi, con flatMap", 'a.flatMap(s => s.split(" "))', ['["a b", "c"]', "[]", '["uno"]']), ("piatto", "l'array completamente appiattito, con flat(Infinity)", "a.flat(Infinity)", ["[1, [2, [3]]]", "[]", "[[], [4]]"])]:
        F(f"arr-{nome}", f"{nome}(a)", 7, "facile", f"Scrivi {C(nome + '(a)')}: {t}.", f"const {nome} = a => {ref};", f"{nome}(a)", [f"{nome}({x})" for x in args])
    F("from", "indici(n)", 7, "facile", f"Scrivi {C('quadrati(n)')} con {C('Array.from({ length: n }, …)')}: l'array dei quadrati da 0 a n − 1.", "const quadrati = n => Array.from({ length: n }, (_, i) => i * i);", "quadrati(n)", ["quadrati(3)", "quadrati(0)", "quadrati(5)"])
    # ---- funzioni e this
    F("bind", "legato()", 9, "medio", f"L'oggetto {C('c')} ha il metodo {C('valore()')}, che usa {C('this.n')}. Scrivi {C('slegato(c)')}: restituisce una funzione che funziona anche staccata dall'oggetto, con {C('bind')}.", "const slegato = c => c.valore.bind(c);", "slegato(c)", ["slegato({ n: 4, valore() { return this.n; } })()", "slegato({ n: 0, valore() { return this.n + 1; } })()"], n_vis=1)
    F("call", "usa(f, o)", 9, "medio", f"Scrivi {C('usa(f, o, x)')}: chiama f con {C('this')} uguale a o e con l'argomento x, usando {C('call')}.", "const usa = (f, o, x) => f.call(o, x);", "usa(f, o, x)", ["usa(function (x) { return this.a + x; }, { a: 1 }, 2)", "usa(function (x) { return this.a * x; }, { a: 5 }, 2)"], n_vis=1)
    F("errore", "class ErroreVoto", 10, "medio", f"Scrivi {C('class ErroreVoto extends Error')} con il costruttore {C('(v)')}, che chiama {C('super')} con il messaggio «voto v» e imposta {C('this.name')}. Poi {C('controlla(v)')} la lancia se v supera 10, altrimenti restituisce v.", 'class ErroreVoto extends Error {\n    constructor(v) {\n        super(`voto ${v}`);\n        this.name = "ErroreVoto";\n    }\n}\nfunction controlla(v) {\n    if (v > 10) throw new ErroreVoto(v);\n    return v;\n}', "controlla(v)", ["controlla(5)", "(() => { try { controlla(11); } catch (e) { return e.name + ': ' + e.message; } })()", "(() => { try { controlla(99); } catch (e) { return e instanceof Error; } })()"])
    F("etichetta", "cercaCoppia(m, x)", 5, "difficile", f"Scrivi {C('cerca(m, x)')}: la riga e la colonna, in un array, della prima comparsa di x nella matrice, oppure {C('null')}. Usa un'etichetta {C('fuori:')} e {C('break fuori')} per uscire da due cicli.", "function cerca(m, x) {\n    let r = null;\n    fuori:\n    for (let i = 0; i < m.length; i++) {\n        for (let j = 0; j < m[i].length; j++) {\n            if (m[i][j] === x) {\n                r = [i, j];\n                break fuori;\n            }\n        }\n    }\n    return r;\n}", "cerca(m, x)", ["cerca([[1, 2], [3, 4]], 3)", "cerca([[1]], 9)", "cerca([[5, 5]], 5)"])
    # ---- iteratori e generatori
    F("gen", "function* pari(n)", 8, "medio", f"Scrivi il generatore {C('function* pari(n)')}: produce i pari da 0 a n. Con lo spread diventa un array.", "function* pari(n) {\n    for (let i = 0; i <= n; i += 2) yield i;\n}", "function* pari(n)", ["[...pari(6)]", "[...pari(0)]", "[...pari(3)]"])
    F("gen-fib", "function* fib()", 8, "difficile", f"Scrivi il generatore infinito {C('function* fib()')} e {C('primi(n)')}, che ne prende i primi n valori in un array chiamando {C('next()')}.", "function* fib() {\n    let [a, b] = [1, 1];\n    while (true) {\n        yield a;\n        [a, b] = [b, a + b];\n    }\n}\nfunction primi(n) {\n    const g = fib(), r = [];\n    for (let i = 0; i < n; i++) r.push(g.next().value);\n    return r;\n}", "primi(n)", ["primi(5)", "primi(0)", "primi(8)"])
    F("iterabile", "class Intervallo", 9, "difficile", f"Scrivi {C('class Intervallo')} con {C('(a, b)')} e un metodo {C('*[Symbol.iterator]()')}: così si può usare in {C('for...of')} e con lo spread.", "class Intervallo {\n    constructor(a, b) {\n        this.a = a;\n        this.b = b;\n    }\n    *[Symbol.iterator]() {\n        for (let i = this.a; i <= this.b; i++) yield i;\n    }\n}", "class Intervallo", ["[...new Intervallo(1, 3)]", "[...new Intervallo(5, 4)]", "Math.max(...new Intervallo(2, 9))"])
    # ---- espressioni regolari
    for nome, re_, t, args in [("eCap", "/^\\d{5}$/", "ha esattamente cinque cifre", ['"00185"', '"123"', '"abcde"', '"123456"']), ("haCifra", "/\\d/", "contiene almeno una cifra", ['"a1"', '"ab"', '""']), ("eTarga", "/^[A-Z]{2}\\d{3}[A-Z]{2}$/", "è una targa come AB123CD", ['"AB123CD"', '"ab123cd"', '"A123CD"'])]:
        F(f"re-{nome}", f"{nome}(s)", 4, "medio", f"Scrivi {C(nome + '(s)')} con un'espressione regolare e {C('test')}: true se s {t}.", f"const {nome} = s => {re_}.test(s);", f"{nome}(s)", [f"{nome}({x})" for x in args])
    F("re-num", "numeri(s)", 4, "medio", f"Scrivi {C('numeri(s)')} con {C('match')} e il flag {C('g')}: l'array dei numeri nel testo, come numeri. Se non ce ne sono, un array vuoto ({C('match')} darebbe null).", "const numeri = s => (s.match(/\\d+/g) ?? []).map(Number);", "numeri(s)", ['numeri("ho 3 gatti e 12 pesci")', 'numeri("niente")', 'numeri("7")'])
    F("re-spazi", "pulisci(s)", 4, "facile", f"Scrivi {C('pulisci(s)')}: ogni sequenza di spazi diventa uno spazio solo, con {C('replace')} e {C('/ +/g')}.", 'const pulisci = s => s.replace(/ +/g, " ");', "pulisci(s)", ['pulisci("a  b   c")', 'pulisci("ok")', 'pulisci("  x")'])
    F("re-data", "dataIt(s)", 4, "difficile", f"Scrivi {C('dataIt(s)')} con i gruppi {C('(...)')} e {C('$1')}: trasforma ogni {C('2025-03-09')} nel testo in {C('09/03/2025')}.", 'const dataIt = s => s.replace(/(\\d{4})-(\\d{2})-(\\d{2})/g, "$3/$2/$1");', "dataIt(s)", ['dataIt("il 2025-03-09")', 'dataIt("niente")', 'dataIt("2000-01-01 e 2001-12-31")'])
    F("re-nomi", "dividi(s)", 4, "difficile", f"Scrivi {C('dividi(s)')} con i gruppi con il nome {C('(?<ore>…)')}: legge {C('08:30')} e restituisce i minuti totali, leggendo {C('groups')}.", "function dividi(s) {\n    const { ore, min } = s.match(/(?<ore>\\d+):(?<min>\\d+)/).groups;\n    return Number(ore) * 60 + Number(min);\n}", "dividi(s)", ['dividi("08:30")', 'dividi("00:05")', 'dividi("12:00")'])
    # ---- asincrono
    P("allsettled", "Promise.allSettled", 12, "difficile", f"Leggi una riga di numeri. Per ognuno crea una Promise che rifiuta se è negativo. Con {C('Promise.allSettled')} stampa quante sono andate bene e quante no.", 'const v = prompt("Numeri:").split(" ").map(Number);\nconst p = v.map(x => x < 0 ? Promise.reject(x) : Promise.resolve(x));\nPromise.allSettled(p).then(r => {\n    const ok = r.filter(x => x.status === "fulfilled").length;\n    console.log(ok, r.length - ok);\n});', [["1 -2 3"], ["-1"], ["4 5"], ["-1 -2 0 7"]])
    P("any", "Promise.any", 12, "difficile", f"Leggi una riga di numeri. Crea per ognuno una Promise che dopo x millisecondi si risolve con x, ma rifiuta subito se x è pari. Con {C('Promise.any')} stampa la prima che riesce; se falliscono tutte, nel {C('catch')} stampa «nessuna».", 'const v = prompt("Numeri:").split(" ").map(Number);\nconst p = v.map(x => new Promise((res, rej) => {\n    if (x % 2 === 0) rej(x);\n    else setTimeout(() => res(x), x);\n}));\nPromise.any(p)\n    .then(x => console.log(x))\n    .catch(() => console.log("nessuna"));', [["30 9 5"], ["2 4"], ["7"], ["100 3 1"]])
    # ---- DOM ed eventi
    D("dataset", "Gli attributi data-", "medio", f"Ogni bottone ha un attributo {C('data-prezzo')}. Al clic su un bottone, scrivi in {C('#u')} il valore, letto con {C('dataset')}.", '  <button data-prezzo="5">Pane</button>\n  <button data-prezzo="9">Vino</button>\n  <p id="u">-</p>', 'document.querySelectorAll("button").forEach(b => {\n    b.addEventListener("click", () => {\n        document.getElementById("u").textContent = b.dataset.prezzo;\n    });\n});', [T("primo bottone", "txt('#u') === '5'", "txt('#u')", "qa('button')[0].click()"), T("secondo bottone", "txt('#u') === '9'", "txt('#u')", "qa('button')[1].click()")])
    D("submit", "Fermare l'invio di un form", "medio", f"Al {C('submit')} del form, blocca il comportamento predefinito con {C('preventDefault')} e scrivi in {C('#u')} il contenuto di {C('#n')}.", '  <form id="f">\n    <input id="n">\n    <button>Invia</button>\n  </form>\n  <p id="u">-</p>', 'document.getElementById("f").addEventListener("submit", e => {\n    e.preventDefault();\n    document.getElementById("u").textContent = document.getElementById("n").value;\n});', [T("con «Ada»", "txt('#u') === 'Ada'", "txt('#u')", "(scrivi('#n', 'Ada'), clic('button'))"), T("con «Bo»", "txt('#u') === 'Bo'", "txt('#u')", "(scrivi('#n', 'Bo'), clic('button'))")])
    D("closest", "closest e la delega", "difficile", f"Ogni riga {C('li')} contiene un bottone {C('Elimina')}. Con un solo gestore su {C('#l')}: se il clic viene da un {C('button')} ({C('matches')}), togli la {C('li')} più vicina con {C('closest')}.", '  <ul id="l">\n    <li>a <button>Elimina</button></li>\n    <li>b <button>Elimina</button></li>\n  </ul>', 'document.getElementById("l").addEventListener("click", e => {\n    if (e.target.matches("button")) e.target.closest("li").remove();\n});', [T("toglie la riga giusta", "n('li') === 1 && txt('li').startsWith('b')", "n('li')", "qa('button')[0].click()"), T("un clic sul testo non fa niente", "n('li') === 2", "n('li')", "qa('li')[0].click()")])
    D("stop", "Fermare la propagazione", "difficile", f"Un clic su {C('#d')} aggiunge «D» a {C('#u')}, un clic su {C('#b')}, che sta dentro, aggiunge «B» e si ferma lì con {C('stopPropagation')}.", '  <div id="d">Fuori <button id="b">Dentro</button></div>\n  <p id="u"></p>', 'const u = document.getElementById("u");\ndocument.getElementById("d").addEventListener("click", () => { u.textContent += "D"; });\ndocument.getElementById("b").addEventListener("click", e => {\n    e.stopPropagation();\n    u.textContent += "B";\n});', [T("clic sul bottone: solo B", "txt('#u') === 'B'", "txt('#u')", "clic('#b')"), T("clic fuori: D", "txt('#u') === 'D'", "txt('#u')", "clic('#d')")])
    D("attr", "setAttribute", "facile", f"Imposta su {C('#a')} l'attributo {C('href')} a {C('pagina.html')}, e {C('aria-label')} a «Vai». Poi aggiungi un attributo {C('data-ok')} con valore 1.", '  <a id="a">Link</a>', 'const a = document.getElementById("a");\na.setAttribute("href", "pagina.html");\na.setAttribute("aria-label", "Vai");\na.setAttribute("data-ok", "1");', [T("href è giusto", "attr('#a', 'href') === 'pagina.html'", "attr('#a', 'href')"), T("aria-label è giusto", "attr('#a', 'aria-label') === 'Vai'", "attr('#a', 'aria-label')")], [T("data-ok c'è", "q('#a').dataset.ok === '1'")])
    D("adiacente", "insertAdjacentHTML", "medio", f"Con {C('insertAdjacentHTML')} aggiungi in fondo a {C('#l')} una voce {C('<li>nuova</li>')}, senza toccare le altre.", '  <ul id="l">\n    <li>uno</li>\n  </ul>', 'document.getElementById("l").insertAdjacentHTML("beforeend", "<li>nuova</li>");', [T("due voci", "n('li') === 2", "n('li')"), T("l'ultima è quella nuova", "qa('li')[1].textContent === 'nuova'", "qa('li')[1].textContent")])
    D("template", "Clonare un template", "difficile", f"La pagina ha un {C('template#t')} con un {C('li')}. Per ognuna delle parole {C('[\"a\", \"b\"]')}, clona il contenuto con {C('cloneNode(true)')}, scrivi la parola nella {C('li')} e aggiungila a {C('#l')}.", '  <template id="t"><li></li></template>\n  <ul id="l"></ul>', 'const t = document.getElementById("t");\nfor (const p of ["a", "b"]) {\n    const c = t.content.cloneNode(true);\n    c.querySelector("li").textContent = p;\n    document.getElementById("l").append(c);\n}', [T("due voci nella lista", "n('#l li') === 2", "n('#l li')"), T("nell'ordine giusto", "qa('#l li').map(e => e.textContent).join() === 'a,b'")])
    D("focus", "Portare il fuoco", "medio", f"Al clic su {C('#b')}, porta il fuoco sul campo {C('#c')} con {C('focus()')} e scrivi «pronto» in {C('#u')}.", '  <input id="c">\n  <button id="b">Scrivi</button>\n  <p id="u"></p>', 'document.getElementById("b").addEventListener("click", () => {\n    document.getElementById("c").focus();\n    document.getElementById("u").textContent = "pronto";\n});', [T("il testo cambia", "txt('#u') === 'pronto'", "txt('#u')", "clic('#b')")])
    D("delega-bolla", "L'evento risale", "medio", f"Con un solo gestore su {C('#t')}, conta in {C('#u')} i clic ricevuti da uno qualsiasi dei suoi bottoni. Non serve un gestore per ogni bottone: gli eventi risalgono l'albero.", '  <div id="t">\n    <button>a</button>\n    <button>b</button>\n  </div>\n  <p id="u">0</p>', 'let n = 0;\ndocument.getElementById("t").addEventListener("click", () => {\n    document.getElementById("u").textContent = ++n;\n});', [T("due clic su bottoni diversi", "txt('#u') === '2'", "txt('#u')", "(qa('button')[0].click(), qa('button')[1].click())"), T("senza clic", "txt('#u') === '0'", "txt('#u')")])

    # ---- che cosa stampa
    r = rng("js-mdn-o")
    for i in range(4):
        a, b = r.randint(1, 9), r.randint(10, 30)
        O(f"map{i}", 9, "medio", "Map e Set", f'const m = new Map([["a", {a}]]);\nm.set("b", {b}).set("a", {a + 1});\nconsole.log(m.size, m.get("a"), m.has("c"));\nconst s = new Set([{a}, {a}, {b}]);\ns.add({a});\nconsole.log(s.size, [...s]);', "Set e Map tengono l'ordine di inserimento; una chiave ripetuta sostituisce il valore senza spostarsi.")
    for id, ch, d, title, sn, exp in [
        ("opt", 9, "facile", "?. e ??", 'const u = { a: { b: 0 } };\nconsole.log(u.a?.b ?? "x");\nconsole.log(u.c?.b ?? "x");\nconsole.log(u.a.b || "x");\nconsole.log(u.f?.());', "?? scatta solo con null e undefined, || con ogni valore falsy. ?.() non chiama se la funzione manca."),
        ("assegna", 3, "medio", "||=, &&= e ??=", 'let a = 0, b = 0, c = null;\na ||= 1;\nb ??= 2;\nc ??= 3;\nlet d = 5;\nd &&= 6;\nconsole.log(a, b, c, d);', "Assegnano solo se serve: ??= solo se il valore è null o undefined."),
        ("spread-obj", 9, "medio", "Spread sugli oggetti", 'const a = { x: 1, y: { z: 2 } };\nconst b = { ...a, x: 9 };\nb.y.z = 5;\nconsole.log(a.x, a.y.z, b.x);', "Lo spread copia un livello: y è lo stesso oggetto. Le chiavi successive vincono."),
        ("keys", 9, "medio", "L'ordine delle chiavi", 'const o = { b: 1, 2: "x", a: 3, 1: "y" };\nconsole.log(Object.keys(o));\nconsole.log(JSON.stringify(o));', "Le chiavi numeriche vengono prima, in ordine crescente; le altre nell'ordine di inserimento."),
        ("gen", 8, "medio", "next()", 'function* g() {\n    const x = yield 1;\n    console.log("x", x);\n    yield 2;\n}\nconst i = g();\nconsole.log(i.next());\nconsole.log(i.next(7));\nconsole.log(i.next());', "next restituisce { value, done }; il suo argomento diventa il valore di yield."),
        ("gen2", 8, "facile", "Un generatore si consuma", 'function* g() {\n    yield 1;\n    yield 2;\n}\nconst i = g();\nconsole.log([...i]);\nconsole.log([...i]);', "Dopo averlo percorso, un generatore è finito."),
        ("regex", 4, "medio", "Il flag g e lastIndex", 'const r = /a/g;\nconsole.log(r.test("aa"), r.lastIndex);\nconsole.log(r.test("aa"), r.lastIndex);\nconsole.log(r.test("aa"), r.lastIndex);', "Con g, test ricorda dove è arrivato: lo stesso oggetto può dare risultati diversi."),
        ("regex2", 4, "facile", "replace", 'console.log("banana".replace("a", "o"));\nconsole.log("banana".replace(/a/g, "o"));\nconsole.log("banana".replaceAll("a", "o"));', "replace con una stringa cambia solo la prima comparsa."),
        ("this", 9, "difficile", "Perdere this", 'const o = {\n    n: 1,\n    f() { return typeof this; },\n    g: () => typeof this.n,\n};\nconst h = o.f;\nconsole.log(o.f());\nconsole.log(o.g());\nconsole.log(o.f.call(5));\nconsole.log(typeof h);', "Il this di una funzione dipende da come viene chiamata; le frecce non ne hanno uno proprio."),
        ("number", 2, "medio", "Number e parseInt", 'console.log(Number("12px"), parseInt("12px"), parseFloat("1.5m"));\nconsole.log(Number.isInteger(5.0), (0.1 + 0.2).toFixed(2));\nconsole.log(2 ** 53 === 2 ** 53 + 1);', "parseInt si ferma al primo carattere non valido; oltre 2^53 gli interi perdono precisione."),
        ("bigint", 2, "difficile", "BigInt", 'console.log(2n ** 64n);\nconsole.log(typeof 1n);\nconsole.log(5n / 2n);', "BigInt non ha limiti, ma è sempre intero: 5n / 2n tronca."),
        ("cattura", 11, "medio", "Eventi: prima dentro, poi fuori", 'const ordine = [];\nconst su = n => ordine.push(n);\nconst percorso = ["bottone", "div", "body"];\npercorso.forEach(su);\nconsole.log(ordine.join(" > "));\nconsole.log(ordine.at(-1));', "Un evento colpisce prima il bersaglio, poi risale i genitori (bubbling)."),
        ("settled", 12, "medio", "allSettled", 'Promise.allSettled([Promise.resolve(1), Promise.reject(2)])\n    .then(r => console.log(r.map(x => x.status)));', "allSettled aspetta tutte e non rifiuta mai."),
        ("any", 12, "medio", "any e race", 'Promise.any([Promise.reject(1), Promise.resolve(2)]).then(console.log);\nPromise.race([Promise.reject(1), Promise.resolve(2)]).catch(e => console.log("race", e));', "any prende la prima che riesce, race la prima che finisce, anche se fallisce."),
        ("microtask", 12, "difficile", "L'ordine del ciclo degli eventi", 'setTimeout(() => console.log("t"), 0);\nqueueMicrotask(() => console.log("m"));\nPromise.resolve().then(() => console.log("p"));\nconsole.log("s");', "Prima il codice normale, poi tutte le microtask nell'ordine in cui sono entrate, poi i timer."),
        ("label", 5, "medio", "break con l'etichetta", 'let c = 0;\nfuori:\nfor (let i = 0; i < 3; i++) {\n    for (let j = 0; j < 3; j++) {\n        if (j === 1) continue fuori;\n        if (i === 2) break fuori;\n        c++;\n    }\n}\nconsole.log(c);', "L'etichetta dice a quale ciclo si riferiscono break e continue."),
    ]:
        O(id, ch, d, title, sn, exp)

    # ---- nozioni
    for i, (ch, d, q, opts, ans, exp) in enumerate([
        (7, "medio", "Quando Map invece di un oggetto?", ["Chiavi di qualsiasi tipo e molte aggiunte e tolte", "Sempre", "Mai", "Solo con i numeri"], "Chiavi di qualsiasi tipo e molte aggiunte e tolte", "Map conosce la sua size e non ha chiavi ereditate."),
        (7, "medio", "Che cosa ha di speciale WeakMap?", ["Non impedisce di liberare gli oggetti usati come chiavi", "È più veloce", "Si può scorrere", "Accetta le stringhe come chiavi"], "Non impedisce di liberare gli oggetti usati come chiavi", "Per questo non si può scorrere."),
        (7, "facile", "Quale metodo non modifica l'array?", ["toSorted", "sort", "reverse", "splice"], "toSorted", "toSorted, toReversed e with sono le versioni che creano una copia."),
        (9, "medio", "Che cosa blocca Object.freeze?", ["Solo il primo livello", "Tutto, in profondità", "Solo le chiavi numeriche", "Niente"], "Solo il primo livello", "Gli oggetti interni restano modificabili."),
        (9, "medio", "Che cosa non può copiare structuredClone?", ["Le funzioni", "Le date", "Le Map", "Gli array"], "Le funzioni", "Dà un errore; le date e le Map invece le copia bene."),
        (9, "medio", "Quali oggetti si possono scorrere con for...of?", ["Quelli con Symbol.iterator", "Tutti", "Solo gli array", "Solo le stringhe"], "Quelli con Symbol.iterator", "Un oggetto normale non è iterabile: usa Object.entries."),
        (9, "medio", "Che differenza c'è fra call e apply?", ["apply riceve gli argomenti in un array", "Nessuna", "call non imposta this", "apply crea una funzione nuova"], "apply riceve gli argomenti in un array", "bind invece restituisce una funzione nuova."),
        (4, "facile", "Che cosa significa il flag i in /abc/i?", ["Ignora maiuscole e minuscole", "Tutte le comparsa", "Multilinea", "Unicode"], "Ignora maiuscole e minuscole", "g cerca tutte le comparse, m cambia ^ e $, u attiva Unicode."),
        (4, "medio", "Che cosa restituisce s.match(/x/g) se non trova niente?", ["null", "[]", "undefined", "false"], "null", "Per questo si scrive spesso (… ?? [])."),
        (4, "medio", "Che cosa dà matchAll?", ["Un iteratore con tutte le corrispondenze e i gruppi", "Un booleano", "Una stringa", "La prima corrispondenza"], "Un iteratore con tutte le corrispondenze e i gruppi", "La regex deve avere il flag g."),
        (11, "facile", "Che cos'è il bubbling?", ["L'evento risale dal bersaglio verso i genitori", "L'evento scende verso i figli", "Un'animazione", "Un errore"], "L'evento risale dal bersaglio verso i genitori", "Si può fermare con stopPropagation."),
        (11, "medio", "Che differenza c'è fra e.target e e.currentTarget?", ["target è dove è nato l'evento, currentTarget ha il gestore", "Nessuna", "target è il documento", "currentTarget è il genitore"], "target è dove è nato l'evento, currentTarget ha il gestore", "Sono diversi quando l'evento risale."),
        (11, "medio", "Perché defer su un tag script?", ["Esegue lo script dopo aver costruito la pagina, senza bloccarla", "Lo rende più piccolo", "Lo esegue due volte", "Lo nasconde"], "Esegue lo script dopo aver costruito la pagina, senza bloccarla", "Così trova già gli elementi."),
        (11, "medio", "Che limite ha localStorage?", ["Salva solo stringhe, nel browser di chi visita", "Si cancella alla chiusura", "Accetta solo numeri", "Si condivide fra i siti"], "Salva solo stringhe, nel browser di chi visita", "Gli oggetti passano da JSON.stringify."),
        (11, "difficile", "Che pericolo ha innerHTML con testo dell'utente?", ["Può eseguire codice (XSS)", "Rallenta i timer", "Cancella i cookie", "Blocca il CSS"], "Può eseguire codice (XSS)", "Usa textContent."),
        (12, "medio", "Differenza fra Promise.all e allSettled?", ["all rifiuta al primo errore, allSettled aspetta tutte", "Nessuna", "allSettled è più veloce", "all aspetta sempre tutte"], "all rifiuta al primo errore, allSettled aspetta tutte", "any prende la prima che riesce."),
        (12, "medio", "Quale coda ha la precedenza sui timer?", ["Le microtask", "Gli eventi", "Il rendering", "Nessuna"], "Le microtask", "then e queueMicrotask girano prima di setTimeout."),
        (10, "medio", "Perché un modulo ES ha uno scope suo?", ["Le sue variabili non diventano globali", "È più lento", "Non può importare", "Ha un solo export"], "Le sue variabili non diventano globali", "Si condivide solo ciò che si esporta."),
        (10, "medio", "Quale metodo formatta date e numeri per una lingua?", ["Intl", "Math", "JSON", "Reflect"], "Intl", "Per esempio new Intl.NumberFormat(\"it-IT\")."),
    ]):
        R.Q(f"mdnq{ch}-{i}", "Domanda", ch, d, q, opts, ans, exp)


def tutti():
    R = RaccoltaJs("js", CAPITOLI)
    programmi(R)
    programmi2(R)
    dom(R)
    asincrono(R)
    extra(R)
    funzioni(R)
    funzioni2(R)
    output(R, varianti=6)
    quiz(R, varianti=7)
    mdn(R)
    return R


# ================================================================== verifica e scrittura
def _node(lavori):
    d = tempfile.mkdtemp(prefix="javale-")
    a, b = os.path.join(d, "lavori.json"), os.path.join(d, "risultati.json")
    with open(a, "w") as fh:
        json.dump(lavori, fh, ensure_ascii=False)
    p = subprocess.run(["node", os.path.join(os.path.dirname(__file__), "verifica_js.cjs"), a, b], capture_output=True, text=True, timeout=900)
    assert p.returncode == 0, p.stderr[-1500:]
    with open(b) as fh:
        return json.load(fh)


def _chrome():
    from .html import _chrome as c
    return c()


def _verifica_dom(cod):
    """Ogni test sul DOM in un iframe vero, con Chrome senza finestra: con la soluzione deve passare, con lo script vuoto no (almeno uno)."""
    motore = open(os.path.join(ROOT, "js-motore.js")).read()
    tag = "<script>" + motore + "</script>"
    lavori = []
    for c in cod:
        for k, t in enumerate(c["tests"] + c["hidden"]):
            lavori.append({"id": f"{c['id']}#{k}#r", "pag": c["dom"], "src": c["ref"], "test": {x: t[x] for x in ("js", "val", "azione") if x in t}})
            lavori.append({"id": f"{c['id']}#{k}#v", "pag": c["dom"], "src": "", "test": {x: t[x] for x in ("js", "val", "azione") if x in t}})
    page = "<!DOCTYPE html><html><head><meta charset='utf-8'></head><body><pre id='out'></pre><script>" + motore + "\nconst TAG = " + json.dumps(tag).replace("</", "<\\/") + ";\nconst L = " + json.dumps(lavori, ensure_ascii=False).replace("</", "<\\/") + """;
const uno = x => new Promise(res => { const f = document.createElement('iframe'); f.setAttribute('sandbox', 'allow-scripts allow-forms');
  const via = r => { clearTimeout(tm); removeEventListener('message', a); f.remove(); res(r); };
  const a = e => { if (e.source === f.contentWindow && e.data && e.data.pyl && e.data.fine) via(e.data); };
  const tm = setTimeout(() => via({ error: 'tempo scaduto' }), 15000);
  addEventListener('message', a); f.srcdoc = pylSrcdoc(x.pag, x.src, x.test, TAG); document.body.appendChild(f); });
(async () => { const out = {}; for (let i = 0; i < L.length; i += 12) { const g = L.slice(i, i + 12); const rs = await Promise.all(g.map(uno)); g.forEach((x, k) => { out[x.id] = { ok: rs[k].ok, got: rs[k].got, error: rs[k].error }; }); }
  await fetch('/risultati', { method: 'POST', body: JSON.stringify(out) }); })();
</script></body></html>"""
    # Chrome senza finestra apre la pagina da un piccolo server locale e rimanda qui i risultati
    arrivati, fatto = {}, threading.Event()

    class Gestore(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            dati = page.encode() if self.path == "/" else b""
            self.send_response(200 if dati else 404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(dati)))
            self.end_headers()
            self.wfile.write(dati)

        def do_POST(self):
            arrivati.update(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            self.send_response(204)
            self.end_headers()
            fatto.set()

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Gestore)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    profilo = tempfile.mkdtemp(prefix="javale-chrome-")
    p = subprocess.Popen([_chrome(), "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={profilo}", "--window-size=1280,900", f"http://127.0.0.1:{srv.server_port}/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        assert fatto.wait(400), "Chrome non ha prodotto i risultati"
    finally:
        p.terminate()
        p.wait(10)
        srv.shutdown()
        shutil.rmtree(profilo, ignore_errors=True)
    return arrivati


def costruisci_js(R, cartella):
    lavori = []
    for c in R.tutti:
        if c["kind"] == "code" and not c.get("dom"):
            for k, t in enumerate(c["tests"] + c["hidden"]):
                lavori.append({"id": f"{c['id']}#{k}", "src": c["ref"] + "\n;" + t.get("driver", ""), "stdin": t["stdin"], **({"rete": t["rete"]} if "rete" in t else {})})
        elif c["kind"] == "output" or (c["kind"] == "quiz" and "_altre" in c):
            lavori.append({"id": c["id"], "src": c["snippet"]})
    print(f"  {len(lavori)} esecuzioni in Node…")
    ris = {x["id"]: x for x in _node(lavori)}
    errori, scarti = [], set()
    for c in R.tutti:
        if c["kind"] == "code" and not c.get("dom"):
            c["starter"] = "// scrivi qui tutto il programma\n" if c["fmt"] == "programma" else "// scrivi qui la funzione\n"
            if c["fmt"] == "programma":
                c["sig"] = "programma"
            ogni = c["tests"] + c["hidden"]
            for k, t in enumerate(ogni):
                x = ris[f"{c['id']}#{k}"]
                if x["error"]:
                    errori.append((c["id"], x["error"], t.get("stdin"), t.get("driver")))
                    continue
                t["expected"] = x["out"].rstrip("\n")
                if not t["expected"].strip():
                    errori.append((c["id"], "non stampa niente", t.get("stdin"), t.get("driver")))
                if c["fmt"] == "funzione":
                    t["want"] = t["expected"]
                else:
                    t["show"] = "input: " + (" · ".join(t["stdin"]) if t["stdin"] else "(nessuno)")
                    t["want"] = t["expected"]
            if len(ogni) > 1 and len({t.get("expected") for t in ogni}) < 2:
                errori.append((c["id"], "tutti i test danno lo stesso risultato", None, None))
            c["par"] = token(c["ref"], "js")
        elif c["kind"] == "output":
            x = ris[c["id"]]
            if x["error"] and x["etype"] != "Build":
                errori.append((c["id"], x["error"], c["snippet"], None))
            c["answer"] = x["out"].rstrip("\n")
            if not c["answer"].strip():
                errori.append((c["id"], "non stampa niente", c["snippet"], None))
        elif c["kind"] == "quiz" and "_altre" in c:
            x = ris[c["id"]]
            ans = x["out"].rstrip("\n")
            if c["text"].startswith("Che cosa stampa per prima"):
                ans = ans.split("\n")[0]
            if x["error"] or not ans or "\n" in ans:
                errori.append((c["id"], x["error"] or "output vuoto o su più righe", c["snippet"], ans))
                continue
            r = rng(c["id"])
            altre = [a for a in c.pop("_altre") if a != ans]
            if re.fullmatch(r"-?\d+(\.\d+)?", ans):
                v = float(ans)
                intero = v == int(v)
                dd = [1, -1, 2, -2, 3, 10, -3, 5]
                r.shuffle(dd)
                altre += [str(int(v) + d) if intero else str(round(v + d * 0.5, 2)) for d in dd]
            else:
                altre += ["undefined", "NaN", "null", "true", "false", ans + ans, ans[:-1] or "0", "errore"]
            r2 = list(dict.fromkeys(a for a in altre if a != ans))[:3]
            opts = [ans] + r2
            r.shuffle(opts)
            c.update(options=opts, answer=opts.index(ans), explain=f"Eseguendo il codice si ottiene {C(ans)}.")
    # DOM in Chrome
    cod = [c for c in R.tutti if c.get("dom")]
    print(f"  {sum(len(c['tests']) + len(c['hidden']) for c in cod)} requisiti sul DOM in Chrome…")
    rd = _verifica_dom(cod)
    for c in cod:
        c["starter"] = "// scrivi qui lo script: la pagina è già pronta in index.html\n"
        c["sig"] = "programma"
        c["par"] = token(c["ref"], "js")
        vuota_ok = []
        for k, t in enumerate(c["tests"] + c["hidden"]):
            a, b = rd[f"{c['id']}#{k}#r"], rd[f"{c['id']}#{k}#v"]
            if a.get("error") or not a.get("ok"):
                errori.append((c["id"], "la soluzione non passa: " + t["desc"], a.get("got"), a.get("error")))
            vuota_ok.append(bool(b.get("ok")))
        if all(vuota_ok):
            errori.append((c["id"], "passa anche con lo script vuoto", None, None))
    for e in errori[:30]:
        print("  ✗", e)
    assert not errori, f"{len(errori)} esercizi non validi"
    scrivi(R, R.tutti, cartella)
