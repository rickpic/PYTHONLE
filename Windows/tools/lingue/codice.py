# PYTHONLE — scrivere lo stesso programma in C e in C++.
# La logica (if, for, while, aritmetica) è uguale nei due linguaggi; cambiano lettura e stampa,
# che qui si scrivono una volta sola: leggi("int", "n") e stampa("Somma: {s:d}").
import re

CAPITOLI_C = {"2": "Variabili, tipi e I/O", "3": "Decisioni", "4": "Cicli", "5": "Funzioni", "6": "Array",
              "7": "Stringhe", "8": "Puntatori e memoria", "9": "struct, union, enum", "10": "File",
              "11": "Ricorsione", "12": "Ordinamento e ricerca", "13": "Sfide extra"}
CAPITOLI_CPP = {"2": "Variabili, tipi e I/O", "3": "Decisioni", "4": "Cicli", "5": "Funzioni", "6": "Array, vector e contenitori",
                "7": "Stringhe", "8": "Riferimenti e smart pointer", "9": "struct e classi", "10": "Ereditarietà e file",
                "11": "Ricorsione e template", "12": "Algoritmi, ordinamento e ricerca", "13": "Sfide extra"}


def _lit_c(s):
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("%", "%%")


def _lit_cpp(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


class Codice:
    """Un programma con main. ln() aggiunge righe al corpo (indentazione relativa con spazi)."""

    def __init__(self, L):
        self.L = L
        self.inc = {"stdio.h"} if L == "c" else {"iostream"}
        self.prima = []      # funzioni sopra il main
        self.corpo = []
        self.decimali = False

    def include(self, c=None, cpp=None):
        if self.L == "c" and c:
            self.inc |= set(c.split())
        if self.L == "cpp" and cpp:
            self.inc |= set(cpp.split())
        return self

    def funz(self, testo):
        self.prima.append(testo.strip("\n"))
        return self

    def ln(self, *righe):
        for r in righe:
            self.corpo.extend(r.split("\n"))
        return self

    def leggi(self, tipo, *nomi, ind=""):
        """Dichiara e legge: int, double, parola (una parola), char."""
        L = self.L
        if tipo == "parola":
            for n in nomi:
                if L == "c":
                    self.ln(f"{ind}char {n}[100];", f'{ind}scanf("%99s", {n});')
                else:
                    self.include(cpp="string")
                    self.ln(f"{ind}string {n};", f"{ind}cin >> {n};")
            return self
        if tipo == "riga":
            for n in nomi:
                if L == "c":
                    self.include(c="string.h")
                    self.ln(f"{ind}char {n}[200];", f"{ind}fgets({n}, sizeof {n}, stdin);", f'{ind}{n}[strcspn({n}, "\\n")] = \'\\0\';')
                else:
                    self.include(cpp="string")
                    self.ln(f"{ind}string {n};", f"{ind}getline(cin, {n});")
            return self
        ctype = {"int": "int", "double": "double", "char": "char"}[tipo]
        self.ln(f"{ind}{ctype} {', '.join(nomi)};")
        if L == "c":
            spec = {"int": "%d", "double": "%lf", "char": " %c"}[tipo]
            self.ln(f'{ind}scanf("{" ".join([spec] * len(nomi))}", {", ".join("&" + n for n in nomi)});')
        else:
            self.ln(f"{ind}cin >> {' >> '.join(nomi)};")
        return self

    def leggi_in(self, tipo, dest, ind=""):
        """Legge in una variabile già dichiarata (o un elemento di array)."""
        if self.L == "c":
            spec = {"int": "%d", "double": "%lf"}[tipo]
            self.ln(f'{ind}scanf("{spec}", &{dest});')
        else:
            self.ln(f"{ind}cin >> {dest};")
        return self

    def s(self, tmpl, a_capo=True):
        """Una riga che stampa tmpl: {expr:d} intero, {expr:f} due decimali, {expr:s} stringa, {expr:c} carattere."""
        parti = re.split(r"(\{[^{}]+:[dfsc]\})", tmpl)
        if self.L == "c":
            fmt, args = "", []
            for p in parti:
                m = re.fullmatch(r"\{([^{}]+):([dfsc])\}", p)
                if m:
                    fmt += {"d": "%d", "f": "%.2f", "s": "%s", "c": "%c"}[m.group(2)]
                    args.append(m.group(1))
                else:
                    fmt += _lit_c(p)
            if a_capo:
                fmt += "\\n"
            return f'printf("{fmt}"{"".join(", " + a for a in args)});'
        pezzi, segna = [], False
        for p in parti:
            m = re.fullmatch(r"\{([^{}]+):([dfsc])\}", p)
            if m:
                if m.group(2) == "f":
                    segna = True
                e = m.group(1)
                pezzi.append(f"({e})" if re.search(r"[<>&|?]", e) else e)
            elif p:
                pezzi.append(f'"{_lit_cpp(p)}"')
        if a_capo:
            if pezzi and pezzi[-1].startswith('"'):
                pezzi[-1] = pezzi[-1][:-1] + '\\n"'
            else:
                pezzi.append('"\\n"')
        # il segno /*2f*/ dice a testo() di impostare i due decimali all'inizio del main (anche se la riga
        # è stata costruita con un altro Codice, dentro un if)
        return "cout << " + " << ".join(pezzi) + ";" + (" /*2f*/" if segna else "")

    def stampa(self, tmpl, ind="", a_capo=True):
        self.ln(ind + self.s(tmpl, a_capo))
        return self

    def testo(self):
        L = self.L
        corpo_txt = "\n".join(self.corpo + self.prima)
        if "/*2f*/" in corpo_txt:
            self.decimali = True
        self.corpo = [r.replace(" /*2f*/", "") for r in self.corpo]
        self.prima = [r.replace(" /*2f*/", "") for r in self.prima]
        # le librerie si capiscono da quello che il programma usa
        if re.search(r"\b(sqrt|pow|fabs|round|ceil|floor|hypot)\(", corpo_txt):
            self.include(c="math.h", cpp="cmath")
        if "setw(" in corpo_txt:
            self.include(cpp="iomanip")
        if self.decimali:
            self.include(cpp="iomanip")
        inc = sorted(self.inc, key=lambda x: (x not in ("stdio.h", "iostream"), x))
        out = [f"#include <{h}>" for h in inc]
        if L == "cpp":
            out.append("using namespace std;")
        out.append("")
        for f in self.prima:
            out += [f, ""]
        out.append("int main(void) {" if L == "c" else "int main() {")
        corpo = list(self.corpo)
        if L == "cpp" and self.decimali:
            corpo.insert(0, "cout << fixed << setprecision(2);")
        out += ["    " + r if r.strip() else "" for r in corpo]
        out += ["    return 0;", "}"]
        return "\n".join(out)
