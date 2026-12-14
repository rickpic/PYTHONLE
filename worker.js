// PYTHONLE — Python nel browser: Pyodide gira in un Web Worker,
// così un ciclo infinito si può fermare chiudendo il worker
importScripts("https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js");

const HOME = "/home/pyodide";
const FILES = ["metrics.py", "harness.py", "linter.py", "analisi.py", "vendor/pyflakes/__init__.py", "vendor/pyflakes/checker.py", "vendor/pyflakes/messages.py"];
let py, harness, jedi = false;
const ready = (async () => {
  py = await loadPyodide();
  const texts = await Promise.all(FILES.map(f => fetch(f, { cache: "no-cache" }).then(r => r.text())));
  py.FS.mkdirTree(HOME + "/vendor/pyflakes");
  FILES.forEach((f, i) => py.FS.writeFile(`${HOME}/${f}`, texts[i]));
  // percorso assoluto: il codice del giocatore cambia cartella (file degli esercizi)
  py.runPython(`import sys; sys.path.insert(0, '${HOME}'); sys.setrecursionlimit(3000)`);
  harness = py.pyimport("harness");
  postMessage({ type: "ready", version: py.version });
  // IntelliSense: Jedi si carica dopo, senza bloccare l'esecuzione
  py.loadPackage("jedi").then(() => { py.runPython("import jedi"); jedi = true; postMessage({ type: "jedi" }); }).catch(() => {});
})().catch(err => postMessage({ type: "fail", error: String(err) }));

onmessage = async e => {
  await ready;
  const { id, kind, src, tests, files, line, col, inputs, seed, fn, ret, grade, testlib, cartella } = e.data;
  try {
    let out;
    if (kind === "run") out = harness.run_tests(src, JSON.stringify(tests));
    else if (kind === "bottoni") out = harness.run_bottoni(src, grade, testlib, JSON.stringify(files || {}), JSON.stringify(tests || []), cartella);
    else if (kind === "script") out = harness.run_script(src, JSON.stringify(files || {}), JSON.stringify(inputs || []), seed || 0);
    else if (kind === "repl") out = harness.repl(line, JSON.stringify(inputs || []));
    else if (kind === "complete") out = jedi ? harness.complete(src, line, col) : "[]";
    else if (kind === "signature") out = jedi ? harness.signature(src, line, col) : "[]";
    else if (kind === "hover") out = jedi ? harness.hover(src, line, col) : "{}";
    else out = harness.measure(src, fn || "", ret !== false);
    postMessage({ id, data: JSON.parse(out) });
  } catch (err) {
    postMessage({ id, data: { error: String(err).split("\n").slice(-2).join(" ") } });
  }
};
