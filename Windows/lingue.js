// PYTHONLE — i linguaggi del sito: Pythonle, Chillle (C), Cplusle (C++), Htmle (HTML e CSS) e Javale (JavaScript).
// Ognuno ha il suo colore: Volt per Python, nero per C, blu per C++, rosso per HTML, arancione per JavaScript (style.css, data-lang).
// Si sceglie dal menu del logo; ognuno ha esercizi, corso video e progressi suoi
// (nel browser i dati degli altri linguaggi sono salvati con il prefisso del linguaggio, quelli di Python come prima).
const LINGUE = {
  py: {
    nome: "Python", brand: "Pythonle", segno: "P", dir: "", file: "soluzione.py", monaco: "python", motore: "pyodide",
    stampa: "print()", leggi: "input()", versione: "Python 3.12", desc: "Bro Code, Horstmann, Deitel e Downey",
    fmt: { programma: "Programma", funzione: "Funzione", output: "Che cosa stampa", quiz: "Quiz" },
  },
  c: {
    nome: "C", brand: "Chillle", segno: "C", dir: "lingue/c/", file: "main.c", monaco: "c", motore: "clang",
    stampa: "printf", leggi: "scanf", versione: "C17 · clang", desc: "Bro Code, K. N. King e CS50",
    fmt: { programma: "Programma", funzione: "Funzione", output: "Che cosa stampa", quiz: "Quiz" },
  },
  cpp: {
    nome: "C++", brand: "Cplusle", segno: "C++", dir: "lingue/cpp/", file: "main.cpp", monaco: "cpp", motore: "clang",
    stampa: "cout", leggi: "cin", versione: "C++17 · clang", desc: "Bro Code e Scott Meyers",
    fmt: { programma: "Programma", funzione: "Funzione", output: "Che cosa stampa", quiz: "Quiz" },
  },
  html: {
    nome: "HTML e CSS", brand: "Htmle", segno: "</>", dir: "lingue/html/", file: "index.html", monaco: "html", motore: "browser",
    stampa: "", leggi: "", versione: "HTML5 · CSS3", desc: "Bro Code, MDN e CS50",
    fmt: { programma: "Pagina", funzione: "CSS", output: "Che cosa mostra", quiz: "Quiz" },
  },
  js: {
    nome: "JavaScript", brand: "Javale", segno: "JS", dir: "lingue/js/", file: "script.js", monaco: "javascript", motore: "js",
    stampa: "console.log()", leggi: "prompt()", versione: "ES2023 · browser", desc: "Bro Code, MDN e CS50",
    fmt: { programma: "Programma", funzione: "Funzione", output: "Che cosa stampa", quiz: "Quiz" },
  },
};
// ?lang=c nell'indirizzo, altrimenti l'ultimo scelto
const LANG = (() => {
  const q = new URLSearchParams(location.search).get("lang");
  let l = null;
  try { l = q || JSON.parse(localStorage.getItem("pythonle-lang")); } catch (e) {}
  if (!LINGUE[l]) l = "py";
  try { localStorage.setItem("pythonle-lang", JSON.stringify(l)); } catch (e) {}
  return l;
})();
const LG = LINGUE[LANG];
document.documentElement.dataset.lang = LANG;
// gli esercizi e il corso del linguaggio scelto (script normali: vanno caricati prima di app.js)
document.write(`<script src="${LG.dir}challenges.js"><\/script><script src="${LG.dir}corso.js"><\/script><script src="${LG.dir}spiegazioni.js"><\/script>` + (LANG === "js" ? `<script src="js-motore.js"><\/script>` : ""));
