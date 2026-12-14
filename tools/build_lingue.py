# PYTHONLE — costruisce gli esercizi di Chillle (C), Cplusle (C++), Htmle (HTML e CSS) e Javale (JavaScript) in lingue/<lingua>/challenges.js.
# Uso:  python3 tools/build_lingue.py [c] [cpp] [html] [js]
import os, sys, time

sys.path.insert(0, os.path.dirname(__file__))
from lingue.core import Raccolta, costruisci, ROOT  # noqa: E402
from lingue.codice import CAPITOLI_C, CAPITOLI_CPP  # noqa: E402
from lingue import programmi_c, programmi_c2, funzioni_c, output_c, quiz_c, libri_c, libri_cpp  # noqa: E402


def c_cpp(L):
    R = Raccolta(L, CAPITOLI_C if L == "c" else CAPITOLI_CPP)
    programmi_c.tutti(R, L)
    programmi_c2.tutti(R, L)
    funzioni_c.tutti(R, L)
    output_c.tutti(R, L)
    quiz_c.tutti(R, L)
    (libri_c if L == "c" else libri_cpp).tutti(R)
    return R


if __name__ == "__main__":
    quali = sys.argv[1:] or ["c", "cpp", "html", "js"]
    for L in quali:
        t0 = time.time()
        if L in ("c", "cpp"):
            R = c_cpp(L)
            print(f"{L}: {len(R.tutti)} esercizi definiti, verifico…")
            costruisci(R, os.path.join(ROOT, "lingue", L))
        elif L == "js":
            # JavaScript: si verifica con lo stesso motore del sito, in Node e (per il DOM) in Chrome
            from lingue import javascript as J
            R = J.tutti()
            print(f"{L}: {len(R.tutti)} esercizi definiti, verifico…")
            J.costruisci_js(R, os.path.join(ROOT, "lingue", L))
        else:
            # HTML: si verifica in Chrome senza finestra (stessi test che usa il sito)
            from lingue import html as H
            R = H.tutti()
            print(f"{L}: {len(R.tutti)} esercizi definiti, verifico in Chrome…")
            H.costruisci_html(R, os.path.join(ROOT, "lingue", L))
        print(f"{L}: fatto in {time.time() - t0:.0f} s")
