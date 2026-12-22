// PYTHONLE — sfida del giorno, allenamento per capitoli e prove a tempo
const { store, rng, shuffle, dayNumber, sfx } = Arcade;
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const EPOCH = Date.UTC(2026, 10, 1) / 864e5; // PYTHONLE #1 = 1 novembre 2026
const TODAY = dayNumber();
const RUN_TIMEOUT = 10000;
// tema scuro e neon di base; il chiaro si sceglie con il pulsante in alto
const isDark = () => document.documentElement.dataset.theme !== "light";
const themeParam = new URLSearchParams(location.search).get("theme"); // ?theme=dark per provare un tema senza salvarlo
if (themeParam === "dark" || themeParam === "light") document.documentElement.dataset.theme = themeParam;
else if (Arcade.store.get("theme2")) document.documentElement.dataset.theme = Arcade.store.get("theme2");
if (!isDark()) document.querySelector('meta[name="theme-color"]').content = "#ffffff";
function applyTheme() {
  document.querySelector('meta[name="theme-color"]').content = getComputedStyle(document.documentElement).getPropertyValue("--ground").trim() || (isDark() ? "#000000" : "#ffffff"); // la barra del browser segue il fondo
  if (window.monaco && editor) monaco.editor.setTheme(temaEditor());
  if (mode === "home") renderHome(); // gli anelli prendono i colori del tema
}
const BYID = Object.fromEntries(CHALLENGES.map(c => [c.id, c]));
// CODE: tutto ciò che si scrive nell'editor (funzioni e programmi); QUIZ: le domande (scelta multipla e "che cosa stampa")
const CODE = CHALLENGES.filter(c => c.kind === "code"), QUIZ = CHALLENGES.filter(c => c.kind !== "code");
// gli esami di prova (papillon.js, generato da tools/papillon.py): esercizi a parte, ognuno con i suoi test
const ESAMI = LANG === "py" && typeof PAPILLON !== "undefined" ? PAPILLON : [];
const nomeEsame = e => `Esame ${e.n}`;
for (const e of ESAMI) for (const x of e.esercizi) {
  const firma = (x.starter.match(/^def [^\n]*:/m) || [`def ${x.nome}():`])[0];
  BYID[`${e.id}-${x.nome}`] = { kind: "code", fmt: "funzione", id: `${e.id}-${x.nome}`, title: `${nomeEsame(e)} · ${x.nome}`, ch: 0, diff: "boss",
    text: "", sig: firma.replace(/:$/, ""), fn: x.nome, starter: (e.testa ? e.testa + "\n\n" : "") + x.starter, tests: [], hidden: [], par: 0, bot: { esame: e, es: x } };
}
const botIds = e => e.esercizi.map(x => `${e.id}-${x.nome}`);
const QUIZ_B = LANG === "py" && typeof PAPILLON_QUIZ !== "undefined" ? PAPILLON_QUIZ : [];
QUIZ_B.forEach(q => { BYID[q.id] = q; });
// i nomi dei tipi di esercizio dipendono dal linguaggio (in Htmle: Pagina, CSS, Che cosa mostra)
const FMT = { ...LG.fmt };
const DIFFS = ["facile", "medio", "difficile", "boss"];
const DIFF_D = { facile: 0.8, medio: 1, difficile: 1.25, boss: 1.5 };
const CHS = Object.keys(CHAPTERS).map(Number);

// ---------------------------------------------------------------- utilità
const fmt = ms => { const s = Math.max(0, Math.floor(ms / 1000)), h = Math.floor(s / 3600), mm = String(Math.floor(s / 60) % 60).padStart(2, "0"), ss = String(s % 60).padStart(2, "0"); return h ? `${h}:${mm}:${ss}` : `${mm}:${ss}`; };
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const num = d => d - EPOCH + 1;
const dateLabel = d => new Date(d * 864e5).toLocaleDateString("it-IT", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
const chTag = c => `<span class="tag ch">${c.ch === 13 ? "Extra" : "Cap. " + c.ch}</span>`;
const diffTag = c => `<span class="tag ${c.diff}">${c.diff}</span>`;
function toast(t, ms = 1600) { const el = $("toast"); el.textContent = t; el.classList.remove("hidden"); clearTimeout(el._t); el._t = setTimeout(() => el.classList.add("hidden"), ms); }

// Progressi: id → { s: risolta, b: miglior punteggio, q: quiz giusto al primo colpo (1/0) }
const prog = store.get("prog", {});
const saveProg = () => store.set("prog", prog);
const solved = id => !!(prog[id] && prog[id].s);
// i progressi degli esercizi funzione diventati programmi passano al nuovo id
for (const id of Object.keys(prog)) if (!BYID[id] && BYID["p-" + id] && !prog["p-" + id]) prog["p-" + id] = prog[id];

// ---------------------------------------------------------------- sfida del giorno
const DAILY_POOL = CODE.filter(c => c.diff !== "facile" && (c.fmt === "funzione" || c.fmt === "programma"));
// ---- quello che conosci già: i capitoli dei moduli del corso che hai guardato (almeno metà delle lezioni)
function capitoliVisti() {
  if (typeof MODULI === "undefined" || typeof LEZ === "undefined") return new Set(CHS);
  const visti = new Set();
  for (const m of MODULI) {
    const ls = m.lezioni.map(k => LEZ[k]).filter(Boolean);
    if (ls.length && ls.filter(l => vMax >= l.end - 5).length >= ls.length / 2) m.ch.forEach(n => visti.add(n));
  }
  return visti;
}
// i capitoli che servono davvero per scrivere la soluzione di riferimento (Python), oltre a quello dell'esercizio
const SERVE = [
  [/^\s*def\s/m, 5], [/^\s*class\s/m, 9], [/^\s*class\s+\w+\s*\(\s*\w/m, 10], [/\bsuper\(\)/, 10],
  [/^\s*(try|except|finally)\b|\braise\b|\bopen\(|\bwith\s/m, 7],
  [/\bdict\(|\bset\(|\.items\(\)|\.keys\(\)|\.values\(\)|\{[^{}]*:[^{}]*\}|\bfrozenset\b/, 8],
  [/\[[^\]]*\bfor\b|\.append\(|\blist\(|\btuple\(/, 6], [/\b(for|while)\b/, 4], [/\bif\b/, 3],
  [/\blambda\b|\byield\b|\bnonlocal\b|\bglobal\b/, 99],
];
function capitoliServono(c) {
  const k = new Set(c.ch === 13 ? [] : [c.ch]);
  if (LANG === "py") {
    // le f-string e le stringhe non contano: {a: b} dentro un testo non è un dizionario
    const src = (c.ref || "").replace(/#.*$/gm, "").replace(/("""|\'\'\')[\s\S]*?\1|"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*'/g, "''");
    for (const [re, n] of SERVE) if (re.test(src)) k.add(n);
    if (c.fmt === "funzione") k.add(5);
  }
  return k;
}
const allaPortata = (c, visti = capitoliVisti()) => [...capitoliServono(c)].every(n => visti.has(n)) && !novitaDi(c).length;
// la sfida del giorno: tra gli esercizi che sai già fare con quello che hai visto nel corso, mai boss;
// i difficili solo dai capitoli che hai finito da un po' (non dal modulo che stai guardando adesso)
function dailyChallenge(d) {
  const visti = capitoliVisti(), here = typeof LEZIONI !== "undefined" && LEZIONI.find(x => vMax >= x.start && vMax < x.end);
  const ora = new Set(here && typeof MODULI !== "undefined" ? (MODULI.find(m => m.id !== "m7" && m.lezioni.includes(here[0])) || { ch: [] }).ch : []);
  let pool = DAILY_POOL.filter(c => c.diff !== "boss" && allaPortata(c, visti) && (c.diff === "medio" || ![...capitoliServono(c)].some(n => ora.has(n))));
  if (pool.length < 5) pool = CODE.filter(c => (c.fmt === "funzione" || c.fmt === "programma") && c.diff !== "boss" && allaPortata(c, visti));
  if (!pool.length) pool = DAILY_POOL;
  const n = pool.length, k = d - EPOCH, cycle = Math.floor(k / n);
  const order = shuffle([...Array(n).keys()], rng(cycle * 7919 + 2026));
  return pool[order[((k % n) + n) % n]];
}
const dayKey = () => "day-" + TODAY;
function loadDaily() {
  const s = store.get(dayKey());
  if (s && !BYID[s.id] && BYID["x-" + s.id]) s.id = "x-" + s.id; // stato salvato dalla prima versione
  return s && BYID[s.id] ? s : null;
}
function loadStats() { return store.get("stats", { played: 0, solved: 0, streak: 0, best: 0, last: null, top: 0, sum: 0, dist: [0, 0, 0, 0, 0] }); }
const curStreak = s => s.last !== null && s.last >= TODAY - 1 ? s.streak : 0;
const BANDS = [[0, "< 600"], [600, "600–899"], [900, "900–1199"], [1200, "1200–1499"], [1500, "1500+"]];
const band = p => BANDS.reduce((b, [min], i) => p >= min ? i : b, 0);

// PUNTI = 1000 × D × T × L × S × E (spiegato anche nel "?")
function scoreOf(c, ms, m, fails) {
  const D = DIFF_D[c.diff];
  const T = 0.3 + 0.7 * 0.5 ** (ms / 60000 / 20);
  const L = clamp(Math.sqrt(c.par / m.tokens), 0.5, 1.3);
  const S = clamp(1 + 0.04 * m.style, 0.9, 1.5);
  const E = Math.max(0.6, 1 - 0.08 * fails);
  return { D, T, L, S, E, total: Math.round(1000 * D * T * L * S * E) };
}

// ---------------------------------------------------------------- Python nel browser (Pyodide in un Web Worker)
let worker, pyReady = false, jediReady = false, seq = 0;
const pending = new Map();
function setPy(s) {
  $("pyState").className = "sbi " + s;
  const nome = LANG === "py" ? "Python" : LANG === "js" ? "JavaScript" : LG.motore === "clang" ? "clang" : "Anteprima";
  $("pyState").innerHTML = { loading: `<i class="codicon codicon-loading codicon-modifier-spin"></i>${nome}: carico…`, ready: `<i class="codicon codicon-check"></i>${nome} pronto`, fail: `<i class="codicon codicon-error"></i>${nome} non disponibile` }[s];
  updateButtons();
}
function startWorker() {
  if (LANG !== "py") return startMotore();
  pyReady = false; jediReady = false; setPy("loading");
  worker = new Worker("worker.js");
  worker.onmessage = e => {
    const m = e.data;
    if (m.type === "ready") { pyReady = true; setPy("ready"); if (m.programmi) registraProgrammi(JSON.parse(m.programmi)); measureNow(); return; }
    if (m.type === "jedi") { jediReady = true; setStatus(); return; }
    if (m.type === "fail") { setPy("fail"); toast("Non riesco a caricare Python (serve internet la prima volta)", 4000); return; }
    const p = pending.get(m.id);
    if (p) { pending.delete(m.id); clearTimeout(p.timer); p.resolve(m.data); }
  };
}
function py(msg, timeout) {
  if (LANG !== "py") return motore(msg);
  return new Promise(resolve => {
    const id = ++seq, p = { resolve };
    if (timeout) p.timer = setTimeout(() => {
      // Ciclo infinito o codice lentissimo: buttiamo via il worker e ne avviamo uno nuovo
      pending.delete(id); worker.terminate();
      pending.forEach(q => { clearTimeout(q.timer); q.resolve(null); }); pending.clear();
      startWorker();
      resolve({ error: `Tempo scaduto: più di ${timeout / 1000} secondi. Ciclo infinito o algoritmo troppo lento?`, timeout: true });
    }, timeout);
    pending.set(id, p); worker.postMessage({ id, ...msg });
  });
}

// ---------------------------------------------------------------- C e C++ (clang via serve.py), HTML e JavaScript (nel browser)
// stesso formato di risposta del worker Python: { results, notes, metrics } oppure { error, etype, line }
let TOKEN = null;
async function startMotore() {
  setPy("loading");
  if (LG.motore === "browser" || LG.motore === "js") { pyReady = true; setPy("ready"); return; }
  try {
    const r = await fetch("/api/token");
    if (!r.ok) throw new Error(r.status);
    TOKEN = (await r.json()).token; pyReady = true; setPy("ready"); measureNow();
  } catch (e) {
    setPy("fail");
    toast("Per compilare serve il server del sito: riaprilo dall'app PYTHONLE nel Dock", 5000);
  }
}
async function api(path, body) {
  try {
    const r = await fetch(path, { method: "POST", headers: { "Content-Type": "application/json", "X-Pythonle-Token": TOKEN || "" }, body: JSON.stringify({ lang: LANG, ...body }) });
    if (!r.ok) return { error: `Il server ha rifiutato la richiesta (${r.status}): riapri il sito dall'app PYTHONLE nel Dock.` };
    return await r.json();
  } catch (e) {
    return { error: "Il server del sito non risponde: riaprilo dall'app PYTHONLE nel Dock." };
  }
}
// la lunghezza della soluzione in "token", contati come in tools/build_lingue.py (commenti esclusi)
function contaToken(src) {
  if (LANG === "html") return (src.replace(/<!--[\s\S]*?-->/g, "").match(/<\/?[a-zA-Z][\w-]*|[\w-]+(?==)|"[^"]*"|[{}:;]|[^\s<>"{}:;=\/]+/g) || []).length;
  return (src.replace(/\/\/.*$/gm, "").replace(/\/\*[\s\S]*?\*\//g, "")
    .match(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[A-Za-z_]\w*|\d+(?:\.\d+)?|==|!=|<=|>=|&&|\|\||\+\+|--|->|<<|>>|::|[+\-*\/%=<>!&|^~?:;,.(){}\[\]#]/g) || []).length;
}
const metricheNative = src => ({ tokens: contaToken(src), style: 0, features: [] });
const problemiClang = ps => (ps || []).map(p => ({ line: p.line, col: p.col, endLine: p.line, endCol: p.col + 1, sev: p.sev, msg: p.msg }));
async function motore(msg) {
  if (msg.kind === "measure") {
    if (LANG === "html") return { ...metricheNative(msg.src), problems: [] };
    if (LANG === "js") return { ...metricheNative(msg.src), problems: await problemiJs() };
    const r = await api("/api/check", { src: msg.src });
    return { ...metricheNative(msg.src), problems: problemiClang(r.problems) };
  }
  if (msg.kind === "run") {
    if (LANG === "html") return provaHtml(msg.src, msg.tests);
    if (LANG === "js") return provaJs(msg.src, msg.tests);
    const r = await api("/api/test", { src: msg.src, tests: msg.tests });
    return { ...r, metrics: { ...metricheNative(msg.src), problems: problemiClang(r.problems) } };
  }
  return { error: "non disponibile per questo linguaggio" };
}
// HTML: la pagina va in un iframe senza script; i test la interrogano da qui con questi aiuti
function pagina(src, cls = "hframe") {
  return new Promise(res => {
    const f = document.createElement("iframe");
    f.className = cls; f.setAttribute("sandbox", "allow-same-origin"); f.setAttribute("title", "Anteprima della pagina");
    f.onload = () => res(f);
    f.srcdoc = src;
    document.body.appendChild(f);
  });
}
function aiutiHtml(w, d) {
  const q = s => d.querySelector(s), qa = s => [...d.querySelectorAll(s)];
  const css = (s, p) => { const e = q(s); return e ? w.getComputedStyle(e).getPropertyValue(p).trim().replace(/^flow-(start|end)$/, "flex-$1") : null; }; // Chrome 158+ scrive flow-start/flow-end per flex-start/flex-end
  return {
    q, qa, d, w, css,
    has: s => !!q(s), n: s => qa(s).length,
    txt: s => { const e = q(s); return e ? e.textContent.replace(/\s+/g, " ").trim() : null; },
    attr: (s, a) => { const e = q(s); return e ? e.getAttribute(a) : null; },
    px: (s, p) => parseFloat(css(s, p)),
    rect: s => { const e = q(s); return e ? e.getBoundingClientRect() : null; },
  };
}
async function provaHtml(src, tests) {
  const f = await pagina(src);
  const H = aiutiHtml(f.contentWindow, f.contentDocument), names = Object.keys(H), vals = Object.values(H);
  const valuta = expr => new Function(...names, `return (${expr});`)(...vals);
  const results = tests.map(t => {
    let ok = false, got = "";
    try { ok = !!valuta(t.js); } catch (e) { ok = false; }
    if (t.val) { try { const v = valuta(t.val); got = v == null ? "(non c'è)" : String(v); } catch (e) { got = "(non c'è)"; } }
    return { ok, got: got || (ok ? "sì" : "no"), ...(ok ? {} : { why: t.desc }) };
  });
  f.remove();
  return { results, notes: [], metrics: metricheNative(src) };
}
// JavaScript: ogni test in un Worker nuovo (programmi e funzioni) o in un iframe con la pagina dell'esercizio (DOM)
const ORA_TEST = 1741000000000; // i test usano sempre lo stesso "adesso"
function corriJs(src, opz, ms, diretta) {
  return new Promise(res => {
    const w = new Worker("js-worker.js");
    let buf = "";
    const fine = r => { clearTimeout(tm); w.terminate(); res(r); };
    const tm = setTimeout(() => fine({ out: buf, state: "done", timeout: true, error: `Tempo scaduto: più di ${ms / 1000} secondi. Ciclo infinito o timer che non si ferma?` }), ms);
    w.onmessage = e => { if (e.data.r) return fine(e.data.r); buf += e.data.t; if (diretta) diretta(buf); };
    w.onerror = e => fine({ out: buf, state: "done", etype: "SyntaxError", error: e.message || "errore", line: e.lineno || null });
    w.postMessage({ src, opz: { ...opz, diretta: !!diretta } });
  });
}
function iframeJs(src, test, cls = "hframe") {
  const f = document.createElement("iframe");
  f.className = cls; f.setAttribute("sandbox", "allow-scripts allow-forms"); f.setAttribute("title", "La pagina dell'esercizio");
  const motore = `<script src="${new URL("js-motore.js", location.href).href}"><\/script>`;
  f.srcdoc = pylSrcdoc(ch.dom, src, test, motore);
  return f;
}
function provaDom(src, t) {
  return new Promise(res => {
    const f = iframeJs(src, t);
    const fine = r => { clearTimeout(tm); removeEventListener("message", ascolta); f.remove(); res(r); };
    const ascolta = e => { if (e.source === f.contentWindow && e.data && e.data.pyl && e.data.fine) fine(e.data); };
    const tm = setTimeout(() => fine({ error: "Tempo scaduto: ciclo infinito?", etype: "Errore" }), 6000);
    addEventListener("message", ascolta);
    document.body.appendChild(f);
  });
}
const rigaProblema = r => r.line ? [{ line: r.line, sev: "error", msg: r.error }] : [];
async function provaJs(src, tests) {
  const metrics = { ...metricheNative(src), problems: await problemiJs() };
  const sintassi = metrics.problems.filter(p => p.sev === "error" && p.sintassi);
  if (sintassi.length) return { error: sintassi[0].msg, etype: "Errore di sintassi", problems: sintassi, results: null, metrics };
  const results = await Promise.all(tests.map(async t => {
    if (ch.dom) {
      const r = await provaDom(src, t);
      if (r.error) return { ok: false, got: r.got || "no", why: t.desc, error: r.error, etype: r.etype, problems: rigaProblema(r), raw: `${r.etype || "Errore"}: ${r.error}` };
      return { ok: r.ok, got: r.got, ...(r.ok ? {} : { why: t.desc }) };
    }
    const r = await corriJs(src + "\n;" + (t.driver || ""), { stdin: t.stdin || [], rete: t.rete, virtuale: true, seme: 12345, ora: ORA_TEST }, 4000);
    const x = { out: (r.out || "").slice(-1500), got: (r.out || "").replace(/\n$/, "").slice(-1500) || "(niente)" };
    if (r.error) return { ...x, ok: false, error: r.error, etype: r.etype || "Errore", problems: rigaProblema(r), raw: `${r.etype ? r.etype + ": " : ""}${r.error}` };
    if (t.esatto) {
      const g = r.out.replace(/\n$/, "").split("\n").map(l => l.trimEnd()), e = t.expected.split("\n").map(l => l.trimEnd());
      const ok = g.join("\n") === e.join("\n"), i = e.findIndex((l, k) => l !== g[k]);
      return { ...x, ok, ...(ok ? {} : { why: i >= 0 && g[i] != null ? `la riga ${i + 1} dovrebbe essere '${e[i]}', invece è '${g[i]}' (qui contano anche gli spazi)` : `le righe dovrebbero essere ${e.length}, ne hai stampate ${g.length}` }) };
    }
    const [ok, nota] = pylConfronta(r.out, t.expected);
    return { ...x, ok, ...(ok ? (nota ? { note: [nota] } : {}) : { why: nota }) };
  }));
  return { results, notes: [...new Set(results.flatMap(r => r.note || []))], metrics };
}
// gli errori nell'editor li trova il servizio di TypeScript dentro Monaco, tradotti in italiano
const DIAG_JS = { 2304: [/Cannot find name '(.+?)'.*/, "nome non dichiarato «$1»: dichiaralo con let o const (o controlla come è scritto)"], 2552: [/Cannot find name '(.+?)'\. Did you mean '(.+?)'.*/, "nome non dichiarato «$1»: forse volevi «$2»?"], 2588: [/Cannot assign to '(.+?)'.*/, "«$1» è una const: non si può riassegnare (usa let)"], 6133: [/'(.+?)' is declared but.*/, "«$1» non viene mai usata"] };
const SINTASSI_JS = [[/^'(.+)' expected\.$/, "qui manca «$1»"], [/^Expression expected\.$/, "qui manca un'espressione"], [/^Variable declaration expected\.$/, "qui manca il nome della variabile"], [/^Identifier expected.*$/, "qui manca un nome"], [/^Declaration or statement expected\.$/, "questa riga non è un'istruzione valida (una graffa di troppo?)"], [/^Unterminated string literal\.$/, "la stringa non è chiusa: manca la virgoletta finale"], [/^Unterminated template literal\.$/, "il template non è chiuso: manca l'apice inverso"], [/^Invalid character\.$/, "carattere non valido"], [/^Unexpected token.*$/, "qui c'è qualcosa di inatteso"], [/^Missing initializer in const declaration\.?$/, "a una const va dato subito un valore"], [/^'const' declarations must be initialized\.$/, "a una const va dato subito un valore"]];
async function problemiJs() {
  if (!window.monaco || !mainModel) return [];
  try {
    const uri = mainModel.uri, w = await (await monaco.languages.typescript.getJavaScriptWorker())(uri), nome = uri.toString();
    const [sin, sem, sug] = await Promise.all([w.getSyntacticDiagnostics(nome), w.getSemanticDiagnostics(nome), w.getSuggestionDiagnostics(nome)]);
    const testo = d => typeof d.messageText === "string" ? d.messageText : d.messageText.messageText;
    const voce = (d, sev, msg, sintassi) => {
      const a = mainModel.getPositionAt(d.start), b = mainModel.getPositionAt(d.start + (d.length || 1));
      return { line: a.lineNumber, col: a.column, endLine: b.lineNumber, endCol: b.column, sev, msg, sintassi };
    };
    const conosciuti = (l, sev) => l.filter(d => DIAG_JS[d.code]).map(d => voce(d, sev, testo(d).replace(...DIAG_JS[d.code])));
    const sintassi = [...new Map(sin.map(d => voce(d, "error", SINTASSI_JS.reduce((m, [re, it]) => m.replace(re, it), testo(d)), true)).map(p => [`${p.line}|${p.msg}`, p])).values()];
    return [...sintassi, ...conosciuti(sem, "error"), ...conosciuti(sug, "warning")];
  } catch (e) { return []; }
}
// Esegui: nel terminale, con i timer veri. A ogni prompt() il programma riparte da capo con le risposte già date (stesso seme, stessa ora)
async function runJs() {
  const me = ++runId, src = getCode(), seme = Math.floor(Math.random() * 1e9), ora = Date.now(), inputs = [], t0 = performance.now();
  term(`<span class="prompt-s">$</span> ${ch.dom ? "apri index.html con script.js" : "node script.js"}`, "cmd");
  if (ch.dom) return anteprimaJs(src, me);
  const sint = (await problemiJs()).filter(p => p.sintassi);
  if (sint.length) { term(errorHtml({ etype: "Errore di sintassi", problems: sint }), "errblock"); wireLinks($("conOut")); return term("Il programma non parte: correggi gli errori segnati nell'editor (scheda Problemi).", "status bad"); }
  const out = stream();
  let shown = 0;
  const mostra = buf => { if (me === runId && buf.length > shown) { streamText(out, buf.slice(shown)); shown = buf.length; } };
  const passo = async () => {
    busy = true; updateButtons();
    const r = await corriJs(src, { stdin: inputs, interattivo: true, virtuale: false, seme, ora }, 20000, mostra);
    busy = false; updateButtons();
    if (me !== runId) return;
    mostra(r.out || "");
    if (r.state === "input") return askInput(out, v => { if (me === runId) { streamText(out, v + "\n"); inputs.push(v); passo(); } });
    if (!shown) out.remove();
    if (r.error) { term(r.timeout ? esc(r.error) : errorHtml({ etype: r.etype, problems: rigaProblema(r), raw: `${r.etype}: ${r.error}` }), r.timeout ? "status bad" : "errblock"); return term(`Il programma si è fermato per un errore${r.line ? ` alla riga ${r.line}` : ""}.`, "status bad"); }
    if (!shown) term(`<b>Il programma non ha stampato niente.</b> Per mostrare i risultati usa <code>${LG.stampa}</code>.`, "info");
    term(`Programma terminato (${Math.round(performance.now() - t0)} ms).`, "status good");
  };
  await passo();
}
// esercizi con il DOM: la pagina vera, cliccabile, con sotto quello che stampa console.log
let ascoltaVivo = null;
function anteprimaJs(src, me) {
  if (ascoltaVivo) removeEventListener("message", ascoltaVivo);
  const f = iframeJs(src, null, "preview"), log = stream();
  $("conOut").insertBefore(f, log);
  ascoltaVivo = e => {
    if (me !== runId || e.source !== f.contentWindow || !e.data || !e.data.pyl) return;
    if (e.data.out) streamText(log, e.data.out);
    if (e.data.fine && e.data.error) term(errorHtml({ etype: e.data.etype, problems: rigaProblema(e.data), raw: `${e.data.etype}: ${e.data.error}` }), "errblock");
  };
  addEventListener("message", ascoltaVivo);
}
// il terminale di C e C++ (interattivo: si ferma su scanf/cin e aspetta la riga) e l'anteprima di HTML
let sid = null, anteprimaViva = false;
async function anteprima() {
  anteprimaViva = true;
  const old = $("conOut").querySelector("iframe.preview");
  const f = await pagina(getCode(), "preview");
  $("conOut").innerHTML = ""; $("conOut").appendChild(f);
  if (old) old.remove();
}
async function runNativo() {
  showPane("term");
  $("conOut").innerHTML = "";
  if (LANG === "html") return anteprima();
  if (LANG === "js") return runJs();
  const me = ++runId, t0 = performance.now();
  term(`<span class="prompt-s">$</span> ${LANG === "c" ? "clang main.c -o main" : "clang++ main.cpp -o main"} &amp;&amp; ./main`, "cmd");
  const files = {};
  ch.tests.forEach(t => Object.assign(files, t.files || {}));
  const out = stream();
  let shown = 0;
  const gestisci = r => {
    busy = false; updateButtons();
    if (me !== runId) return;
    if (r.problems) showMetrics({ ...metricheNative(getCode()), problems: problemiClang(r.problems) });
    if (r.etype) {
      out.remove();
      term(errorHtml(r), "errblock"); wireLinks($("conOut"));
      return term("Il programma non si compila: correggi gli errori segnati nell'editor (scheda Problemi).", "status bad");
    }
    const o = r.out || "";
    streamText(out, o.slice(shown)); shown = o.length;
    if (r.state === "input") return askInput(out, v => {
      if (me !== runId) return;
      streamText(out, v + "\n");
      busy = true; updateButtons();
      api("/api/input", { sid, line: v }).then(gestisci);
    });
    if (!o) out.remove();
    if (r.error) return term(esc(r.error), "status bad");
    if (!o) term(`<b>Il programma non ha stampato niente.</b> Per mostrare i risultati usa <code>${LG.stampa}</code>.`, "info");
    term(`Programma terminato${r.exit ? ` con codice ${esc(String(r.exit))}` : ""} (${Math.round(performance.now() - t0)} ms).`, r.exit ? "status" : "status good");
  };
  busy = true; updateButtons();
  const r = await api("/api/script", { src: getCode(), files });
  sid = r.sid || null;
  gestisci(r);
}
function introTerminale() {
  $("conIn").parentElement.classList.add("hidden");
  if (LANG === "html") {
    document.querySelector('.ptabs [data-p="term"]').textContent = "Anteprima";
    term(`Premi <b>▶ Esegui</b> (F5) per vedere la pagina qui: poi si aggiorna da sola mentre scrivi.`, "info");
  } else if (LANG === "js") term(`Terminale. Premi <b>▶ Esegui</b> (F5) per eseguire <code>${LG.file}</code>: quando il programma chiede qualcosa con <code>${LG.leggi}</code>, scrivi la risposta qui e premi Invio. Negli esercizi sul DOM qui compare la pagina, cliccabile.`, "info");
  else term(`Terminale. Premi <b>▶ Esegui</b> (F5) per compilare <code>${LG.file}</code> con clang ed eseguirlo: quando il programma legge con <code>${LG.leggi}</code>, scrivi la risposta qui e premi Invio.`, "info");
}

// ---------------------------------------------------------------- editor Monaco con tema neon
let editor = null, quiet = false, mainModel = null, aTimer;
const editorReady = new Promise(resolve => {
  const base = "https://cdn.jsdelivr.net/npm/monaco-editor@0.52.2/min";
  window.MonacoEnvironment = { getWorkerUrl: () => "data:text/javascript;charset=utf-8," + encodeURIComponent(`self.MonacoEnvironment={baseUrl:'${base}/'};importScripts('${base}/vs/base/worker/workerMain.js');`) };
  require.config({ paths: { vs: base + "/vs" } });
  require(["vs/editor/editor.main"], () => {
    // tema synthwave per lo scuro (rosa, ciano, verde menta) e una versione sobria per il chiaro
    // un tema dell'editor per linguaggio: Python synthwave, C monocromatico, C++ blu (come GitHub), HTML rosso e ambra.
    // [primo piano, commento, parola chiave, stringa, escape, numero, tipo, delimitatore, operatore, predefinito, tag, nome attributo, valore attributo, accento]
    const PAL = {
      py: { dark: ["e8e9f5", "7a7fa8", "ff7edb", "72f1b8", "fede5d", "f97e72", "36f9f6", "b8bacd", "fede5d", "36f9f6", "ff7edb", "fede5d", "72f1b8", "#c4ff3d"],
            light: ["14141f", "6b6d85", "b8137e", "0f7a48", "a55a00", "c11c3a", "0e7490", "4a4b5c", "4a4b5c", "0e7490", "b8137e", "a55a00", "0f7a48", "#4d7c0f"] },
      c: { dark: ["e6e6e6", "6e6e73", "ffffff", "a1a1a6", "d4d4d4", "d4d4d4", "f5f5f7", "8e8e93", "c7c7cc", "ffffff", "ffffff", "c7c7cc", "a1a1a6", "#ffffff"],
           light: ["1d1d1f", "8e8e93", "000000", "4a4a4c", "2c2c2e", "3a3a3c", "1d1d1f", "636366", "3a3a3c", "000000", "000000", "3a3a3c", "4a4a4c", "#000000"] },
      cpp: { dark: ["e6edf3", "6a7a99", "52a8ff", "a5d6ff", "79c0ff", "79c0ff", "00d4ff", "8b9bb4", "c7d7f0", "8ab4ff", "52a8ff", "79c0ff", "a5d6ff", "#3291ff"],
             light: ["1f2328", "6e7781", "0058c4", "0a3069", "0550ae", "0550ae", "0091b3", "57606a", "24292f", "3b4cdb", "0058c4", "0550ae", "0a3069", "#0070f3"] },
      html: { dark: ["f2e8e8", "8a7070", "ff5c8a", "ffd8a8", "ffb020", "ff9a76", "ff8a3d", "c08a8a", "e8c4c4", "ff8a3d", "ff6b6b", "ffb020", "ffd8a8", "#ff4d4d"],
              light: ["2b1d1d", "8e7f7f", "c4245c", "7a3b00", "a14a00", "c4245c", "b04a00", "8a5a5a", "4a3030", "b04a00", "b80004", "a14a00", "7a3b00", "#d30005"] },
      js: { dark: ["f5f5f5", "7d7d82", "ff7a00", "ffc48a", "ffa04d", "ffa04d", "ffffff", "a1a1a6", "d4d4d4", "ffffff", "ff7a00", "ffa04d", "ffc48a", "#ff7a00"],
            light: ["111111", "6e6e73", "a84300", "8a3a00", "a84300", "a84300", "000000", "636366", "3a3a3c", "000000", "a84300", "a84300", "8a3a00", "#e06a00"] },
    };
    const neon = (dark, bg) => {
      const [fg, com, kw, str, esc_, num, typ, del, op, pre, tag, an, av, acc] = PAL[LANG][dark ? "dark" : "light"];
      const tinta = a => acc + a; // l'accento con trasparenza (#rrggbb + aa)
      return {
        base: dark ? "vs-dark" : "vs", inherit: true,
        rules: [
          { token: "", foreground: fg }, { token: "comment", foreground: com, fontStyle: "italic" },
          { token: "keyword", foreground: kw, fontStyle: "bold" }, { token: "string", foreground: str }, { token: "string.escape", foreground: esc_ },
          { token: "number", foreground: num }, { token: "type", foreground: typ }, { token: "delimiter", foreground: del },
          { token: "operator", foreground: op }, { token: "identifier", foreground: fg }, { token: "predefined", foreground: pre },
          { token: "tag", foreground: tag, fontStyle: LANG === "html" ? "bold" : "" }, { token: "metatag", foreground: tag }, { token: "attribute.name", foreground: an },
          { token: "attribute.value", foreground: av }, { token: "delimiter.html", foreground: del }, { token: "keyword.directive", foreground: kw },
          // token più specifici che altrimenti prenderebbero i colori del tema base di Monaco
          { token: "metatag.content", foreground: av }, { token: "attribute.value.number", foreground: num }, { token: "attribute.value.unit", foreground: num },
          { token: "attribute.value.hex", foreground: num }, { token: "number.hex", foreground: num }, { token: "number.float", foreground: num }, { token: "string.html", foreground: str },
          { token: "metatag.html", foreground: tag }, { token: "metatag.content.html", foreground: av }, { token: "attribute.value.number.css", foreground: num },
          { token: "attribute.value.unit.css", foreground: num }, { token: "attribute.value.hex.css", foreground: num }, { token: "attribute.value.css", foreground: av },
          { token: "attribute.name.css", foreground: an }, { token: "tag.css", foreground: tag }, { token: "keyword.css", foreground: kw },
        ],
        colors: {
          "editor.background": bg, "editor.foreground": "#" + fg, "editorGutter.background": bg, "minimap.background": bg,
          "editorLineNumber.foreground": dark ? "#4a4c58" : "#a3a4b0", "editorLineNumber.activeForeground": acc,
          "editor.lineHighlightBackground": dark ? "#ffffff08" : "#0000000a", "editor.lineHighlightBorder": "#00000000",
          "editor.selectionBackground": tinta(dark ? "40" : "30"), "editorCursor.foreground": acc,
          "editorIndentGuide.background1": dark ? "#ffffff10" : "#00000012", "editorIndentGuide.activeBackground1": dark ? "#ffffff30" : "#00000030",
          "editorBracketMatch.background": tinta("22"), "editorBracketMatch.border": acc,
          "editorWidget.background": dark ? "#1a1a1c" : "#ffffff", "editorSuggestWidget.background": dark ? "#1a1a1c" : "#ffffff",
          "editorSuggestWidget.border": dark ? "#3a3a3d" : "#d2d2d7", "editorSuggestWidget.selectedBackground": tinta("2a"),
          "editorSuggestWidget.highlightForeground": acc,
          "editorHoverWidget.background": dark ? "#1a1a1c" : "#ffffff", "editorHoverWidget.border": dark ? "#3a3a3d" : "#d2d2d7",
          "editorError.foreground": dark ? "#ff4d6d" : "#e5294b", "editorWarning.foreground": "#ffab2e", "editorInfo.foreground": dark ? "#22d3ee" : "#0891b2",
          "scrollbarSlider.background": dark ? "#ffffff1c" : "#00000018", "editorOverviewRuler.border": "#00000000",
          "editorStickyScroll.background": bg, "editor.findMatchBackground": tinta("44"),
          // le parentesi colorate a coppie prendono i colori del tema (in Python restano quelli di Monaco)
          ...(LANG === "py" ? {} : { "editorBracketHighlight.foreground1": "#" + tag, "editorBracketHighlight.foreground2": "#" + an, "editorBracketHighlight.foreground3": "#" + av,
                                     "editorBracketHighlight.unexpectedBracket.foreground": dark ? "#ff4d6d" : "#e5294b" }),
        },
      };
    };
    monaco.editor.defineTheme("neon-light", neon(false, "#ffffff"));
    // lo sfondo dell'editor è quello delle schede del linguaggio
    monaco.editor.defineTheme("neon-dark", neon(true, LANG === "c" ? "#191919" : "#111112"));
    if (LANG === "py") { registraDracula(); registerCompletions(); }
    if (LANG === "js") {
      // gli errori li chiede problemiJs(): Monaco non deve segnarli una seconda volta
      const jd = monaco.languages.typescript.javascriptDefaults;
      jd.setDiagnosticsOptions({ noSyntaxValidation: true, noSemanticValidation: true, noSuggestionDiagnostics: true });
      jd.setCompilerOptions({ allowJs: true, checkJs: true, allowNonTsExtensions: true, target: monaco.languages.typescript.ScriptTarget.ESNext, lib: ["esnext", "dom"], noEmit: true });
    }
    // il modello di soluzione.py è creato a mano: quello creato in automatico verrebbe eliminato aprendo un file di dati
    editor = monaco.editor.create($("editor"), {
      model: monaco.editor.createModel("", LG.monaco, monaco.Uri.parse("file:///" + LG.file)), theme: temaEditor(),
      fontFamily: "'JetBrains Mono', Menlo, monospace", fontSize: 14, lineHeight: 22, fontLigatures: false,
      tabSize: 4, insertSpaces: true, minimap: { enabled: innerWidth > 1100, renderCharacters: false, scale: 1 },
      wordWrap: innerWidth > 1100 ? "off" : "on", // su tablet e telefono le righe lunghe vanno a capo invece di uscire dallo schermo
      stickyScroll: { enabled: true }, scrollbar: { verticalScrollbarSize: 12, horizontalScrollbarSize: 10 }, overviewRulerBorder: false, automaticLayout: true, scrollBeyondLastLine: false,
      renderLineHighlight: "all", bracketPairColorization: { enabled: true }, guides: { indentation: true, bracketPairs: true },
      padding: { top: 10, bottom: 10 }, cursorBlinking: "smooth", smoothScrolling: true, fixedOverflowWidgets: true,
      "semanticHighlighting.enabled": true,
      autoClosingBrackets: "always", autoIndent: "full", formatOnType: false, suggest: { showWords: true }, quickSuggestions: true,
    });
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => run(false));
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter, () => run(true));
    editor.addCommand(monaco.KeyCode.F5, () => runScript());
    editor.onDidChangeCursorPosition(e => { $("sbPos").textContent = `Rg ${e.position.lineNumber}, Col ${e.position.column}`; });
    mainModel = editor.getModel();
    addEventListener("resize", () => editor.updateOptions({ minimap: { enabled: innerWidth > 1100, renderCharacters: false }, wordWrap: innerWidth > 1100 ? "off" : "on" }));
    editor.onDidChangeModelContent(() => {
      if (quiet || !st || editor.getModel() !== mainModel) return;
      st.code = editor.getValue(); saveCode();
      clearTimeout(mTimer); mTimer = setTimeout(measureNow, 350);
      if (LANG === "html" && anteprimaViva && !$("paneConsole").classList.contains("hidden")) { clearTimeout(aTimer); aTimer = setTimeout(anteprima, 400); }
    });
    resolve();
  });
});

// Python nello stile Dracula di VS Code: colorazione apposta (self, parametri, classi, decoratori) e tema Dracula
const temaEditor = () => LANG === "py" ? (isDark() ? "dracula" : "alucard") : isDark() ? "neon-dark" : "neon-light";
function registraDracula() {
  const kw = ["and", "as", "assert", "async", "await", "break", "class", "continue", "def", "del", "elif", "else", "except", "finally", "for", "from", "global", "if", "import", "in", "is", "lambda", "match", "case", "nonlocal", "not", "or", "pass", "raise", "return", "try", "while", "with", "yield"];
  const builtin = ["abs", "all", "any", "bin", "bool", "chr", "dict", "divmod", "enumerate", "filter", "float", "format", "frozenset", "getattr", "hasattr", "hex", "input", "int", "isinstance", "issubclass", "iter", "len", "list", "map", "max", "min", "next", "object", "open", "ord", "pow", "print", "range", "repr", "reversed", "round", "set", "setattr", "sorted", "str", "sum", "super", "tuple", "type", "zip", "property", "staticmethod", "classmethod", "Exception", "ValueError", "TypeError", "KeyError", "IndexError", "ZeroDivisionError", "FileNotFoundError", "RecursionError", "AttributeError", "NameError", "StopIteration"];
  monaco.languages.setMonarchTokensProvider("python", {
    keywords: kw, builtins: builtin,
    tokenizer: {
      root: [
        [/#.*$/, "comment"],
        [/@[A-Za-z_][\w.]*/, "decorator"],
        [/\b(def)(\s+)([A-Za-z_]\w*)/, ["keyword", "", { token: "function.def", next: "@firma" }]],
        [/\b(class)(\s+)([A-Za-z_]\w*)/, ["keyword", "", "type.class"]],
        [/\b(self|cls)\b/, "self"],
        [/\b(True|False|None)\b/, "constant"],
        [/[fFrRbBuU]{0,2}"""/, "string", "@str3d"],
        [/[fFrRbBuU]{0,2}'''/, "string", "@str3s"],
        [/[fFrRbBuU]{0,2}"/, "string", "@strd"],
        [/[fFrRbBuU]{0,2}'/, "string", "@strs"],
        [/\b\d[\d_]*(\.\d*)?([eE][+-]?\d+)?j?\b|\b0[xXoObB][\da-fA-F_]+\b|\.\d+/, "number"],
        [/[A-Za-z_]\w*(?=\s*\()/, { cases: { "@keywords": "keyword", "@builtins": "builtin", "[A-Z].*": "type.class", "@default": "function.call" } }],
        [/[A-Za-z_]\w*/, { cases: { "@keywords": "keyword", "@builtins": "builtin", "[A-Z][A-Za-z0-9]*[a-z][A-Za-z0-9]*": "type.class", "@default": "identifier" } }],
        [/:=|->|[-+*/%=<>!&|^~]+/, "operator"],
        [/[()[\]{},.:;]/, "delimiter"],
        [/\s+/, ""],
      ],
      // dentro la firma di una funzione: i parametri in arancione corsivo
      firma: [
        [/\(/, "delimiter"],
        [/\b(self|cls)\b/, "self"],
        [/\*{1,2}/, "operator"],
        [/[A-Za-z_]\w*(?=\s*(=|,|\)|:))/, "parameter"],
        [/=/, "operator", "@predefinito"],
        [/\)/, "delimiter", "@pop"],
        [/:/, "operator", "@pop"],
        [/[,\s]+/, ""],
        [/[A-Za-z_]\w*/, "builtin"],
      ],
      predefinito: [
        [/(?=[,)])/, "", "@pop"],
        [/"[^"]*"|'[^']*'/, "string"],
        [/\d+(\.\d+)?/, "number"],
        [/\b(True|False|None)\b/, "constant"],
        [/[^,)"'\d]+/, ""],
      ],
      str3d: [[/\{[^}]*\}/, "string.brace"], [/"""/, "string", "@pop"], [/[^"{]+|["{]/, "string"]],
      str3s: [[/\{[^}]*\}/, "string.brace"], [/'''/, "string", "@pop"], [/[^'{]+|['{]/, "string"]],
      strd: [[/\\./, "string.escape"], [/\{[^}"]*\}/, "string.brace"], [/"/, "string", "@pop"], [/[^\\"{]+|\{/, "string"], [/$/, "string", "@pop"]],
      strs: [[/\\./, "string.escape"], [/\{[^}']*\}/, "string.brace"], [/'/, "string", "@pop"], [/[^\\'{]+|\{/, "string"], [/$/, "string", "@pop"]],
    },
  });
  // come VS Code: i parametri di una funzione restano arancioni (corsivi) anche dentro il suo corpo
  monaco.languages.registerDocumentSemanticTokensProvider("python", {
    getLegend: () => ({ tokenTypes: ["parameter"], tokenModifiers: [] }),
    provideDocumentSemanticTokens(model) {
      const righe = model.getLinesContent(), dati = [];
      let ultimaRiga = 0, ultimaCol = 0, pila = []; // pila di {rientro, parametri}
      const rientro = r => r.match(/^\s*/)[0].length;
      for (let i = 0; i < righe.length; i++) {
        const r = righe[i];
        if (!r.trim() || r.trim().startsWith("#")) continue;
        const ind = rientro(r);
        while (pila.length && ind <= pila[pila.length - 1].rientro) pila.pop();
        const def = r.match(/^\s*def\s+\w+\s*\(([^)]*)\)/);
        if (def) {
          const nomi = def[1].split(",").map(x => x.replace(/[*\s]/g, "").split(/[:=]/)[0]).filter(n => n && n !== "self" && n !== "cls");
          pila.push({ rientro: ind, parametri: new Set(nomi) });
          continue;
        }
        if (!pila.length) continue;
        const attivi = new Set(pila.flatMap(p => [...p.parametri]));
        // salta il testo tra virgolette e i commenti
        const pulita = r.replace(/(["'])(?:\\.|(?!\1).)*\1/g, m => " ".repeat(m.length)).replace(/#.*$/, m => " ".repeat(m.length));
        for (const m of pulita.matchAll(/[A-Za-z_]\w*/g)) {
          if (!attivi.has(m[0]) || pulita[m.index - 1] === ".") continue;
          const dr = i - ultimaRiga, dc = dr === 0 ? m.index - ultimaCol : m.index;
          dati.push(dr, dc, m[0].length, 0, 0);
          ultimaRiga = i; ultimaCol = m.index;
        }
      }
      return { data: new Uint32Array(dati) };
    },
    releaseDocumentSemanticTokens() {},
  });
  // stessi ruoli di colore per il tema scuro (Dracula) e per quello chiaro (Alucard, la versione chiara ufficiale)
  const tema = (dark, c) => ({
    base: dark ? "vs-dark" : "vs", inherit: false,
    rules: [
      { token: "", foreground: c.fg }, { token: "comment", foreground: c.comment, fontStyle: dark ? "" : "italic" },
      { token: "keyword", foreground: c.pink }, { token: "operator", foreground: c.pink }, { token: "delimiter", foreground: c.fg },
      { token: "function.def", foreground: c.green }, { token: "function.call", foreground: c.green },
      { token: "type.class", foreground: c.cyan }, { token: "builtin", foreground: c.cyan },
      { token: "decorator", foreground: c.green, fontStyle: "italic" }, { token: "self", foreground: c.purple, fontStyle: "italic" },
      { token: "parameter", foreground: c.orange, fontStyle: "italic" }, { token: "constant", foreground: c.purple }, { token: "number", foreground: c.purple },
      { token: "string", foreground: c.yellow }, { token: "string.escape", foreground: c.pink }, { token: "string.brace", foreground: c.purple },
      { token: "identifier", foreground: c.fg },
    ],
    colors: {
      "editor.background": "#" + c.bg, "editor.foreground": "#" + c.fg,
      "editorLineNumber.foreground": "#" + c.comment, "editorLineNumber.activeForeground": "#" + c.fg,
      "editor.lineHighlightBackground": "#" + c.line + "75", "editor.lineHighlightBorder": "#" + c.line,
      "editor.selectionBackground": "#" + c.sel, "editor.inactiveSelectionBackground": "#" + c.sel + "75",
      "editorCursor.foreground": "#" + c.fg, "editorWhitespace.foreground": "#" + c.guide,
      "editorIndentGuide.background1": "#" + c.guide, "editorIndentGuide.activeBackground1": "#" + c.comment,
      "editorBracketMatch.background": "#" + c.sel, "editorBracketMatch.border": "#" + c.comment,
      "editorGutter.background": "#" + c.bg, "minimap.background": "#" + c.dark, "editorStickyScroll.background": "#" + c.bg,
      "editorWidget.background": "#" + c.dark, "editorSuggestWidget.background": "#" + c.dark, "editorSuggestWidget.selectedBackground": "#" + c.sel,
      "editorSuggestWidget.border": "#" + c.sel, "editorSuggestWidget.highlightForeground": "#" + c.purple,
      "editorHoverWidget.background": "#" + c.dark, "editorHoverWidget.border": "#" + c.sel, "scrollbarSlider.background": "#" + c.sel + "80",
      "editorError.foreground": "#" + c.red, "editorWarning.foreground": "#" + c.orange,
    },
  });
  monaco.editor.defineTheme("dracula", tema(true, { bg: "282A36", dark: "21222C", fg: "F8F8F2", comment: "6272A4", line: "44475A", sel: "44475A", guide: "3B3A52",
    pink: "FF79C6", green: "50FA7B", cyan: "8BE9FD", purple: "BD93F9", orange: "FFB86C", yellow: "F1FA8C", red: "FF5555" }));
  monaco.editor.defineTheme("alucard", tema(false, { bg: "FFFBEB", dark: "F5F0DC", fg: "1F1F1F", comment: "6C664B", line: "ECE6CF", sel: "CFCFDE", guide: "E0D9BF",
    pink: "A3144D", green: "14710A", cyan: "036A96", purple: "644AC9", orange: "A34D14", yellow: "846E15", red: "CB3A2A" }));
}

const KW = "False None True and as assert break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield".split(" ");
const BUILTINS = "abs all any bin bool chr dict divmod enumerate filter float format frozenset hex input int isinstance issubclass iter len list map max min next open ord pow print range repr reversed round set sorted str sum super tuple type zip".split(" ");
const SNIPPETS = [
  ["def", "def ${1:nome}(${2:parametri}):\n\t${3:pass}", "Definizione di funzione"],
  ["for", "for ${1:x} in ${2:sequenza}:\n\t${3:pass}", "Ciclo for"],
  ["fori", "for ${1:i} in range(${2:n}):\n\t${3:pass}", "Ciclo for con range"],
  ["while", "while ${1:condizione}:\n\t${2:pass}", "Ciclo while"],
  ["if", "if ${1:condizione}:\n\t${2:pass}", "if"],
  ["ifelse", "if ${1:condizione}:\n\t${2:pass}\nelse:\n\t${3:pass}", "if / else"],
  ["class", "class ${1:Nome}:\n\tdef __init__(self${2:, parametri}):\n\t\t${3:pass}", "Classe con costruttore"],
  ["try", "try:\n\t${1:pass}\nexcept ${2:Exception} as e:\n\t${3:pass}", "try / except"],
  ["with", "with open(${1:nome}) as f:\n\t${2:pass}", "Apri un file"],
  ["lc", "[${1:x} for ${2:x} in ${3:sequenza}]", "List comprehension"],
  ["dc", "{${1:k}: ${2:v} for ${3:k}, ${4:v} in ${5:d}.items()}", "Dict comprehension"],
];
const JEDI_KIND = { function: "Function", class: "Class", module: "Module", instance: "Variable", statement: "Variable",
  param: "Variable", keyword: "Keyword", property: "Property", path: "File" };
const askJedi = msg => jediReady && pyReady && !busy ? py(msg) : Promise.resolve(null);
function registerCompletions() {
  const K = monaco.languages.CompletionItemKind, SN = monaco.languages.CompletionItemInsertTextRule.InsertAsSnippet;
  monaco.languages.registerCompletionItemProvider("python", {
    triggerCharacters: ["."],
    async provideCompletionItems(model, pos) {
      const w = model.getWordUntilPosition(pos);
      const range = { startLineNumber: pos.lineNumber, endLineNumber: pos.lineNumber, startColumn: w.startColumn, endColumn: w.endColumn };
      const before = model.getLineContent(pos.lineNumber).slice(0, pos.column - 1);
      if (/(^|[^.])#/.test(before) || /^\s*$/.test(before) && !w.word) return { suggestions: [] };
      const r = await askJedi({ kind: "complete", src: model.getValue(), line: pos.lineNumber, col: pos.column - 1 });
      const smart = (r || []).map((c, i) => ({ label: c.label, kind: K[JEDI_KIND[c.kind] || "Text"], insertText: c.label, detail: c.detail, range, sortText: String(i).padStart(3, "0") }));
      if (/\.\w*$/.test(before)) return { suggestions: smart }; // dopo il punto: solo i metodi veri dell'oggetto
      const seen = new Set(smart.map(x => x.label));
      const words = [...new Set(model.getValue().match(/[A-Za-z_]\w*/g) || [])].filter(x => x !== w.word && !seen.has(x));
      return { suggestions: [
        ...SNIPPETS.map(([l, t, d]) => ({ label: l, kind: K.Snippet, insertText: t, insertTextRules: SN, documentation: d, range, sortText: "~" + l })),
        ...smart,
        ...(r ? [] : [...KW.map(k => ({ label: k, kind: K.Keyword, insertText: k, range, sortText: "z" + k })),
          ...BUILTINS.map(b => ({ label: b, kind: K.Function, insertText: b, range, sortText: "y" + b }))]),
        ...words.filter(x => !KW.includes(x) && !BUILTINS.includes(x)).map(x => ({ label: x, kind: K.Variable, insertText: x, range, sortText: "x" + x })),
      ] };
    },
  });
  monaco.languages.registerSignatureHelpProvider("python", {
    signatureHelpTriggerCharacters: ["(", ","],
    async provideSignatureHelp(model, pos) {
      const r = await askJedi({ kind: "signature", src: model.getValue(), line: pos.lineNumber, col: pos.column - 1 });
      if (!r || !r.length) return null;
      const s = r[0];
      return { value: { signatures: [{ label: s.label, documentation: s.doc, parameters: s.params.map(p => ({ label: p })) }], activeSignature: 0, activeParameter: s.index ?? 0 }, dispose() {} };
    },
  });
  monaco.languages.registerHoverProvider("python", {
    async provideHover(model, pos) {
      const w = model.getWordAtPosition(pos);
      if (!w) return null;
      const r = await askJedi({ kind: "hover", src: model.getValue(), line: pos.lineNumber, col: pos.column - 1 });
      if (!r || !r.doc) return null;
      return { range: new monaco.Range(pos.lineNumber, w.startColumn, pos.lineNumber, w.endColumn), contents: [{ value: "```text\n" + r.doc + "\n```" }] };
    },
  });
}
function setCode(text, readOnly) {
  return editorReady.then(() => {
    showFile(null);
    quiet = true; editor.setValue(text); quiet = false;
    editor.updateOptions({ readOnly: !!readOnly });
    monaco.editor.setModelMarkers(editor.getModel(), "py", []);
    problems = []; renderProblems(); setStatus();
    clearTimeout(mTimer); mTimer = setTimeout(measureNow, 60); // il codice è cambiato tutto insieme: rianalizzalo
    if (!readOnly) editor.focus();
  });
}
const getCode = () => mainModel ? mainModel.getValue() : (st ? st.code : "");

// ---------------------------------------------------------------- stato della sfida aperta
let mode = "home", ch = null, st = null, ctx = { list: [], idx: 0 }, busy = false, mTimer;
let P = store.get("prova"); // prova a tempo in corso o appena finita
// esercizi rinominati o tolti dopo la prova salvata (le funzioni diventate programmi hanno l'id "p-…"):
// si tengono quelli che esistono ancora, altrimenti la prova si chiude invece di bloccare la pagina
if (P && Array.isArray(P.ids)) {
  const cur = P.ids[P.cur];
  P.ids = P.ids.map(id => BYID[id] ? id : BYID["p-" + id] ? "p-" + id : null).filter(Boolean);
  P.cur = Math.max(0, P.ids.indexOf(BYID[cur] ? cur : "p-" + cur));
  if (!P.ids.length) P = null;
  store.set("prova", P);
} else if (P) { P = null; store.set("prova", null); }
const inProva = () => mode === "prova";
const isOver = () => inProva() ? P.done : !!(st && (st.solved && mode === "daily" || st.gaveUp && mode === "daily"));
function saveCode() {
  if (mode === "daily") store.set(dayKey(), st);
  else if (mode === "practice") store.set("code-" + ch.id, st.code);
  else if (inProva() && !P.done) { (P.ans[ch.id] = P.ans[ch.id] || {}).code = st.code; store.set("prova", P); }
}

// ---------------------------------------------------------------- viste
const VIEWS = ["vHome", "vCorso", "vList", "vCode", "vQuiz", "vProva", "vPapillon", "vImpara", "vProgrammi"];
function show(view, tab) {
  VIEWS.forEach(v => $(v).classList.toggle("hidden", v !== view));
  // un solo h1 nella pagina: quello della schermata visibile (gli altri titoli restano uguali ma non sono h1)
  document.querySelectorAll(".title").forEach(el => {
    const want = el.closest("section").id === view ? "H1" : "DIV";
    if (el.tagName === want) return;
    const n = document.createElement(want);
    for (const a of el.attributes) n.setAttribute(a.name, a.value);
    n.innerHTML = el.innerHTML; el.replaceWith(n);
  });
  document.querySelectorAll("#tabs button").forEach(b => { b.classList.toggle("on", b.dataset.view === tab); b.setAttribute("aria-current", b.dataset.view === tab ? "page" : "false"); });
  document.body.dataset.view = view;
  document.body.classList.remove("navhide", "scrolled"); lastY = 0;
  moveNavInd();
  enterView(view);
  // l'indirizzo segue la schermata, così si può tornare con Indietro o salvarla nei preferiti
  const h = { vHome: "#oggi", vList: "#allenamento", vCorso: "#corso", vProva: "#prova", vPapillon: "#papillon", vImpara: "#impara", vProgrammi: "#programmi" }[view] || (ch && (view === "vCode" || view === "vQuiz") && mode !== "daily" && !inProva() ? "#esercizio/" + ch.id : null);
  if (h && location.hash !== h) history.replaceState(null, "", h);
  $("main").scrollTo(0, 0); window.scrollTo(0, 0);
}
function goHome() { mode = "home"; st = null; renderHome(); show("vHome", "home"); }

// ---------------------------------------------------------------- movimento
// Solo transform e opacity; con "riduci movimento" non si anima niente.
const calm = matchMedia("(prefers-reduced-motion: reduce)");
if (!calm.matches) document.documentElement.classList.add("anim");
const seen = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
function enterView(view) {
  const sec = $(view);
  // il titolo sale da una maschera: serve uno span dentro
  sec.querySelectorAll(".titlerow .title, .hero .title").forEach(el => { if (!el.querySelector(":scope > span")) el.innerHTML = `<span>${el.innerHTML}</span>`; });
  if (!sec.classList.contains("screen")) return;
  sec.classList.remove("enter"); void sec.offsetWidth; sec.classList.add("enter");
  // le schede entrano dal basso quando arrivano sullo schermo, una dopo l'altra
  sec.querySelectorAll(".panel:not(.rv)").forEach((p, i) => { p.classList.add("rv"); p.style.setProperty("--i", i % 3); });
  sec.querySelectorAll(".rv").forEach(p => { p.classList.remove("in"); seen.observe(p); });
}
// la riga Volt sotto la scheda attiva scorre da una scheda all'altra
const navInd = document.createElement("span");
navInd.className = "navind"; navInd.setAttribute("aria-hidden", "true");
$("tabs").appendChild(navInd);
function moveNavInd() {
  const b = document.querySelector("#tabs button.on");
  if (!b) { navInd.style.opacity = 0; return; }
  navInd.style.opacity = 1;
  navInd.style.width = b.offsetWidth + "px";
  navInd.style.transform = `translateX(${b.offsetLeft}px)`;
}
// la barra in alto: vetro quando la pagina è scorsa, nascosta scorrendo verso il basso, di nuovo su
// appena si torna indietro, si porta il mouse in cima o si arriva con il tasto Tab
let lastY = 0;
$("main").addEventListener("scroll", () => {
  const y = $("main").scrollTop, b = document.body;
  b.classList.toggle("scrolled", y > 8);
  if (Math.abs(y - lastY) < 6) return;
  b.classList.toggle("navhide", y > lastY && y > 160);
  lastY = y;
}, { passive: true });
addEventListener("mousemove", e => { if (e.clientY < 64) document.body.classList.remove("navhide"); }, { passive: true });
document.querySelector(".topnav").addEventListener("focusin", () => document.body.classList.remove("navhide"));
addEventListener("resize", moveNavInd);
document.fonts && document.fonts.ready.then(moveNavInd);
// i numeri contano fino al valore, gli anelli si disegnano
function countUp(root) {
  root.querySelectorAll("[data-count]").forEach(el => {
    const to = +el.dataset.count;
    if (calm.matches || !to) { el.textContent = to; return; }
    const t0 = performance.now(), dur = 1100;
    const step = now => { const k = Math.min(1, (now - t0) / dur); el.textContent = Math.round(to * (1 - Math.pow(2, -10 * k))); if (k < 1) requestAnimationFrame(step); else el.textContent = to; };
    el.textContent = 0; requestAnimationFrame(step);
  });
}
function drawRings(root) {
  const arcs = root.querySelectorAll("circle[data-off]");
  if (calm.matches) { arcs.forEach(c => c.style.strokeDashoffset = c.dataset.off); return; }
  requestAnimationFrame(() => requestAnimationFrame(() => arcs.forEach(c => c.style.strokeDashoffset = c.dataset.off)));
}
document.querySelectorAll("#tabs button").forEach(b => b.onclick = () => {
  const v = b.dataset.view;
  if (v === "home") goHome();
  if (v === "list") goList();
  if (v === "corso") goCorso();
  if (v === "papillon") goPapillon();
  if (v === "programmi") goProgrammi();
  if (v === "impara") goImpara();
  if (v === "prova") { if (P && !P.done) openProvaItem(P.cur || 0); else { mode = "provaSetup"; renderProvaSetup(); show("vProva", "prova"); } }
});
// il logo apre il menu dei linguaggi: ognuno è un sito a sé, con i suoi esercizi, corso e progressi
$("logoBtn").innerHTML = `<span class="lmark" aria-hidden="true">${esc(LG.segno)}</span><span translate="no">${LG.brand}</span><i class="codicon codicon-chevron-down" aria-hidden="true"></i>`;
$("logoBtn").setAttribute("aria-label", `${LG.brand}: scegli il linguaggio`);
$("logoBtn").setAttribute("aria-haspopup", "menu"); $("logoBtn").setAttribute("aria-expanded", "false");
const langMenu = document.createElement("div");
langMenu.className = "langmenu hidden"; langMenu.id = "langMenu"; langMenu.setAttribute("role", "menu");
langMenu.innerHTML = `<p class="lmh">Linguaggio</p>` + Object.entries(LINGUE).map(([k, l]) => `<a role="menuitemradio" aria-checked="${k === LANG}" class="lmi${k === LANG ? " on" : ""}" href="?lang=${k}#oggi"><span class="lmark">${esc(l.segno)}</span><span class="lmt"><b>${esc(l.nome)}</b><span>${esc(l.desc)}</span></span>${k === LANG ? '<i class="codicon codicon-check" aria-hidden="true"></i>' : ""}</a>`).join("");
document.querySelector(".topnav").appendChild(langMenu);
const menuLang = open => { langMenu.classList.toggle("hidden", !open); $("logoBtn").setAttribute("aria-expanded", String(open)); if (open) langMenu.querySelector(".lmi.on, .lmi").focus(); };
$("logoBtn").onclick = e => { e.stopPropagation(); menuLang(langMenu.classList.contains("hidden")); };
document.addEventListener("click", e => { if (!langMenu.contains(e.target)) menuLang(false); });
langMenu.addEventListener("keydown", e => {
  const it = [...langMenu.querySelectorAll(".lmi")], i = it.indexOf(document.activeElement);
  if (e.key === "ArrowDown") { e.preventDefault(); it[(i + 1) % it.length].focus(); }
  if (e.key === "ArrowUp") { e.preventDefault(); it[(i - 1 + it.length) % it.length].focus(); }
  if (e.key === "Escape") { menuLang(false); $("logoBtn").focus(); }
});
$("sbLang").innerHTML = `<i class="codicon codicon-json" aria-hidden="true"></i>${esc(LG.versione)}`;
$("fname").textContent = LG.file; $("crumbFile").textContent = LG.file;
if (LANG === "html") $("exTitle").textContent = "Requisiti";
document.title = LG.brand.toUpperCase();
if (LANG === "js") $("helpRun").innerHTML = `Il codice gira nel browser, separato dal sito: un ciclo infinito viene fermato dopo qualche secondo. Nel terminale puoi rispondere a <code>${LG.leggi}</code>; nei test il tempo di <code>setTimeout</code> scorre subito, nell'ordine giusto. Negli esercizi sul DOM la pagina è già pronta in <code>index.html</code>.`;
else if (LANG !== "py") $("helpRun").innerHTML = LANG === "html"
  ? "L'HTML e il CSS si vedono nell'anteprima, dentro il sito. I test controllano gli elementi della pagina e gli stili calcolati dal browser."
  : `Il codice viene compilato con clang sul tuo computer dal server del sito (aprilo dall'app PYTHONLE nel Dock). Nel terminale puoi rispondere a <code>${LG.leggi}</code>. I file degli esercizi sui file sono già nella cartella di lavoro.`;

// ---------------------------------------------------------------- OGGI
// anelli di avanzamento concentrici (come quelli di Fitness): [frazione, colore, nome, valore]
function ringsSvg(rings) {
  const R = [62, 47, 32];
  return `<svg viewBox="0 0 150 150" role="img" aria-label="${rings.map(r => `${r[2]} ${Math.round(r[0] * 100)}%`).join(", ")}">` + rings.map(([f, col], i) => {
    const r = R[i], c = 2 * Math.PI * r, off = c * (1 - Math.min(1, f));
    return `<circle cx="75" cy="75" r="${r}" stroke="${col}" stroke-width="13" opacity=".2"/>${f > 0.004 ? `<circle cx="75" cy="75" r="${r}" stroke="${col}" stroke-width="13" stroke-dasharray="${c}" stroke-dashoffset="${c}" data-off="${off}" transform="rotate(-90 75 75)"/>` : ""}`;
  }).join("") + `</svg><table class="ringlegend">` + rings.map(([, col, name, val]) => `<tr><td><i style="background:${col}"></i>${name}</td><td>${val}</td></tr>`).join("") + `</table>`;
}
function renderHome() {
  const c = dailyChallenge(TODAY), d = loadDaily(), h = new Date().getHours();
  // il saluto e il fatto del giorno, presi dai dati
  $("homeGreet").innerHTML = `<span>${h < 13 ? "Buongiorno" : h < 18 ? "Buon pomeriggio" : "Buonasera"}.</span>`;
  const day = dateLabel(TODAY).replace(/^./, x => x.toUpperCase());
  $("homeDate").textContent = !d ? `${day}. La sfida #${num(TODAY)} è di livello ${c.diff}.` : d.solved ? `${day}. Sfida di oggi risolta in ${fmt(d.end - d.start)}.` : d.gaveUp ? `${day}. La sfida di oggi è chiusa: domani ce n'è una nuova.` : `${day}. Hai una sfida in corso.`;
  // la sfida del giorno, sulla scheda invertita
  let x = `<div class="dhead"><h2>Sfida del giorno</h2><span class="num">#${num(TODAY)}</span></div>`;
  if (!d) {
    x += `<div class="dtitle">Un esercizio nuovo, scelto tra quello che hai già visto nel corso.</div>
      <div class="dmeta">${diffTag(c)}<span class="num">${c.tests.length} esempi · ${c.hidden.length} test nascosti</span></div>
      <p>Il titolo si scopre quando la inizi. Il cronometro parte in quel momento e non si ferma se chiudi la pagina.</p>
      <div class="row"><button class="btn primary" id="btnStart">Inizia la sfida</button></div>`;
  } else if (d.solved || d.gaveUp) {
    x += `<div class="dtitle">${esc(BYID[d.id].title)}</div><div class="dmeta">${diffTag(BYID[d.id])}</div>
      <div class="dstate ${d.solved ? "ok" : "ko"}">${d.solved ? `Risolta in <span class="num">${fmt(d.end - d.start)}</span> · <span class="num">${d.result.total}</span> punti` : "Ti sei arreso: la serie riparte da zero"}</div>
      <p class="num" id="homeNext"></p>
      <div class="row"><button class="btn" id="btnStart">Rivedi</button>${d.solved ? '<button class="btn primary" id="btnShareHome">Copia risultato</button>' : ""}</div>`;
  } else {
    x += `<div class="dtitle">${esc(BYID[d.id].title)}</div><div class="dmeta">${diffTag(BYID[d.id])}</div>
      <div class="dstate run">In corso da <span class="num" id="homeClock">${fmt(Date.now() - d.start)}</span></div>
      <div class="row"><button class="btn primary" id="btnStart">Riprendi</button></div>`;
  }
  $("dailyBox").innerHTML = x;
  $("btnStart").onclick = startDaily;
  // l'azione grande sotto il saluto porta alla sfida del giorno
  $("btnHero").textContent = !d ? "Inizia la sfida" : d.solved || d.gaveUp ? "Continua ad allenarti" : "Riprendi la sfida";
  $("btnHero").onclick = !d || !(d.solved || d.gaveUp) ? startDaily : goList;
  if ($("btnShareHome")) $("btnShareHome").onclick = share;
  // i numeri
  const codeOk = CODE.filter(c => solved(c.id)).length, quizOk = QUIZ.filter(c => prog[c.id] && prog[c.id].q).length;
  const hist = store.get("prove", []), best = hist.length ? Math.max(...hist.map(p => p.pct)) : null, streak = curStreak(loadStats());
  const vidFrac = Math.min(1, vMax / VIDEO.durata);
  $("kpis").innerHTML = [
    ["Esercizi risolti", `<span data-count="${codeOk}">${codeOk}</span><small>/ ${CODE.length}</small>`, codeOk ? `${Math.round(codeOk / CODE.length * 100)}% del totale` : `Inizia dal capitolo ${LANG === "js" ? 1 : 2}`],
    ["Domande azzeccate", `<span data-count="${quizOk}">${quizOk}</span><small>/ ${QUIZ.length}</small>`, quizOk ? `${Math.round(quizOk / QUIZ.length * 100)}% del totale` : `Quiz e «${LG.fmt.output.toLowerCase()}»`],
    ["Serie", `<span data-count="${streak}">${streak}</span><small>${streak === 1 ? "giorno" : "giorni"}</small>`, streak ? "Sfide del giorno di fila" : "Risolvi la sfida di oggi"],
    ["Migliore prova", best == null ? `<span class="dim">—</span>` : `<span data-count="${best}">${best}</span><small>%</small>`, best == null ? "Nessuna prova ancora" : `Su ${hist.length} prov${hist.length === 1 ? "a" : "e"}`],
  ].map(([l, v, cap]) => `<div class="kst"><span class="kv">${v}</span><span class="kl">${l}</span><span class="kc">${cap}</span></div>`).join("");
  countUp($("kpis"));
  const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  $("rings").innerHTML = ringsSvg([
    [codeOk / CODE.length, css("--d1"), "Codice", `${Math.round(codeOk / CODE.length * 100)}%`],
    [quizOk / QUIZ.length, css("--d2"), "Quiz", `${Math.round(quizOk / QUIZ.length * 100)}%`],
    [vidFrac, css("--d3"), "Video", `${Math.round(vidFrac * 100)}%`]]);
  drawRings($("rings"));
  // corso video: la prossima lezione
  const nx = LEZIONI.find(l => lezStato(l) !== "ok");
  $("nextBox").innerHTML = `<h2>Corso video</h2>` + (nx ? `<p class="meta" style="margin:14px 0 0">Prossima lezione · <span class="num">${nx[0]}</span></p><div class="lt">${esc(nx[1])}</div>
    <p class="meta">Sei a <span class="num">${fmtH(vMax)}</span> di <span class="num">${fmtH(VIDEO.durata)}</span>. Ogni modulo ha appunti ed esercizi collegati.</p>
    <div class="meter" style="margin:14px 0 16px"><i style="width:${vidFrac * 100}%;background:var(--d3)"></i></div>
    <h3 style="margin:0 0 4px">Dopo</h3><ul class="after">${LEZIONI.slice(LEZIONI.indexOf(nx) + 1, LEZIONI.indexOf(nx) + 4).map(l => `<li><span class="num">${l[0]}</span>${esc(l[1])}</li>`).join("")}</ul>
    <div class="row"><button class="btn primary" id="btnVid"><i class="codicon codicon-play"></i>Riprendi il video</button></div>` : `<p>Hai visto tutto il video.</p>`);
  if ($("btnVid")) $("btnVid").onclick = () => goCorso(MODULI.find(m => m.lezioni.includes(nx[0]))?.id, Math.max(nx.start, Math.min(vMax, nx.end - 5)));
  // gli ultimi sette giorni della sfida del giorno
  $("weekBox").innerHTML = `<h2>Questa settimana</h2>` + [6, 5, 4, 3, 2, 1, 0].map(k => {
    const dd = TODAY - k, y = store.get("day-" + dd), lab = new Date(dd * 864e5).toLocaleDateString("it-IT", { weekday: "short", day: "numeric", timeZone: "UTC" });
    const res = !y ? `<span class="dim">—</span>` : y.solved ? `<span class="good num">${y.result.total} pt</span>` : y.gaveUp ? `<span class="bad">arreso</span>` : `<span class="warn">in corso</span>`;
    return `<div class="wk${k === 0 ? " today" : ""}"><span class="wd">${lab}</span><span class="wt">${y && BYID[y.id] ? esc(BYID[y.id].title) : k === 0 ? "Oggi" : `<span class="dim">Non giocata</span>`}</span>${res}</div>`;
  }).join("");
  // capitoli
  $("bars").innerHTML = CHS.map(n => {
    const cs = CODE.filter(c => c.ch === n), qs = QUIZ.filter(c => c.ch === n);
    const a = cs.filter(c => solved(c.id)).length, b = qs.filter(c => prog[c.id] && prog[c.id].q).length;
    return `<button class="bar" data-ch="${n}" title="Apri gli esercizi di questo capitolo"><span class="lab">${n === 13 ? "Sfide extra" : `${n}. ${esc(CHAPTERS[n])}`}</span>
      <div class="meter"><i style="width:${cs.length ? a / cs.length * 100 : 0}%"></i><i class="q" style="width:${qs.length ? b / qs.length * 100 : 0}%"></i></div>
      <span class="num">${a + b}/${cs.length + qs.length}</span></button>`;
  }).join("");
  document.querySelectorAll(".bar").forEach(b => b.onclick = () => { F = { ...ALL_F(), chs: [+b.dataset.ch] }; saveF(); goList(); });
}
function startDaily() {
  mode = "daily";
  let d = loadDaily();
  if (!d) {
    const s = loadStats(); s.played++; store.set("stats", s);
    const c = dailyChallenge(TODAY);
    d = { id: c.id, start: Date.now(), code: c.starter, fails: 0, attempts: [] };
    store.set(dayKey(), d); sfx.good();
  }
  ctx = { list: [d.id], idx: 0 };
  openCode(BYID[d.id], d);
}
$("btnContinua").onclick = () => {
  const visti = capitoliVisti();
  const order = CHALLENGES.filter(c => c.ch !== 13 && allaPortata(c, visti)).sort((a, b) => a.ch - b.ch || DIFFS.indexOf(a.diff) - DIFFS.indexOf(b.diff));
  if (!order.length) order.push(...CHALLENGES.filter(c => c.ch !== 13));
  const next = order.find(c => !solved(c.id)) || order[0];
  F = { ...ALL_F(), chs: [next.ch], visto: true }; saveF();
  const list = filtered();
  openItem(next.id, { list: list.map(c => c.id), idx: list.indexOf(next) });
};
$("btnProvaHome").onclick = () => document.querySelector('#tabs [data-view="prova"]').click();

// ---------------------------------------------------------------- ALLENAMENTO
// Filtri: insiemi espliciti di capitoli, livelli e tipi (tutti selezionati all'inizio)
const ALL_F = () => ({ chs: [...CHS], diffs: [...DIFFS], kinds: Object.keys(FMT), state: "", q: "" });
let F = store.get("filters3") || ALL_F(), shown = 150;
const saveF = () => store.set("filters3", F);
const KIND_LABEL = LANG === "html" ? { programma: "Pagine", funzione: "CSS", output: "Che cosa mostra", quiz: "Quiz" }
  : { programma: "Programmi", funzione: "Funzioni", output: "Che cosa stampa", quiz: "Quiz" };
const review = id => prog[id] && !prog[id].s && (prog[id].q === 0 || prog[id].g);
$("fDiff").innerHTML = DIFFS.map(d => `<button data-v="${d}">${d[0].toUpperCase() + d.slice(1)}</button>`).join("");
$("fKind").innerHTML = Object.entries(KIND_LABEL).map(([k, l]) => `<button data-v="${k}">${l}</button>`).join("");
function filtered() {
  const q = F.q.trim().toLowerCase();
  const visti = F.visto ? capitoliVisti() : null;
  return CHALLENGES.filter(c => F.chs.includes(c.ch) && F.diffs.includes(c.diff) && F.kinds.includes(c.fmt) && (!visti || allaPortata(c, visti))
    && (!F.state || (F.state === "done" ? solved(c.id) : F.state === "todo" ? !solved(c.id) : review(c.id)))
    && (!q || (c.title + " " + c.text + " " + (c.snippet || "")).toLowerCase().includes(q)));
}
const plain = html => html.replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
function renderList() {
  // barra laterale dei capitoli, con i progressi di ognuno
  $("chList").innerHTML = CHS.map(n => {
    const all = CHALLENGES.filter(c => c.ch === n), ok = all.filter(c => solved(c.id)).length, on = F.chs.includes(n);
    return `<label class="chk ${on ? "" : "off"}" data-ch="${n}"><input type="checkbox" name="ch${n}" ${on ? "checked" : ""}><span class="nm">${n === 13 ? "Sfide extra" : `${n}. ${esc(CHAPTERS[n])}`}</span><span class="cnt">${ok}/${all.length}</span><span class="mm"><i style="width:${ok / all.length * 100}%"></i></span></label>`;
  }).join("");
  $("chList").querySelectorAll(".chk").forEach(el => {
    const n = +el.dataset.ch;
    el.querySelector("input").onchange = e => { F.chs = e.target.checked ? [...F.chs, n] : F.chs.filter(x => x !== n); update(); };
    el.ondblclick = e => { e.preventDefault(); F.chs = [n]; update(); };
  });
  $("fDiff").querySelectorAll("button").forEach(b => b.classList.toggle("on", F.diffs.includes(b.dataset.v)));
  $("fKind").querySelectorAll("button").forEach(b => b.classList.toggle("on", F.kinds.includes(b.dataset.v)));
  $("fState").querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.v === F.state));
  if (document.activeElement !== $("fQ")) $("fQ").value = F.q;
  $("fVisto").querySelector("input").checked = !!F.visto; $("fVisto").classList.toggle("off", !F.visto);

  const list = filtered(), done = list.filter(c => solved(c.id)).length;
  const why = !F.chs.length ? "Seleziona almeno un capitolo a sinistra." : !F.diffs.length ? "Seleziona almeno un livello." : !F.kinds.length ? "Seleziona almeno un tipo." : "Nessuna sfida con questi filtri.";
  const chs = F.chs.length === CHS.length ? "tutti i capitoli" : F.chs.length === 1 ? (F.chs[0] === 13 ? "le sfide extra" : `il capitolo ${F.chs[0]}`) : `${F.chs.length} capitoli`;
  $("listInfo").textContent = list.length ? `Esercizi e quiz da ${chs}, nell'ordine ${LANG === "py" ? "del libro" : "del corso"}. Con le frecce della consegna passi al successivo.` : why;
  $("listMeter").style.width = (list.length ? done / list.length * 100 : 0) + "%";
  $("listHint").textContent = list.length ? `${done} risolte su ${list.length}` : "";
  $("btnBegin").disabled = $("btnRandom").disabled = !list.length;

  // schede raggruppate per capitolo
  const vis = list.slice(0, shown);
  let h = "", cur = null;
  vis.forEach(c => {
    if (c.ch !== cur) {
      if (cur !== null) h += "</div>";
      cur = c.ch;
      const tot = list.filter(x => x.ch === cur);
      h += `<div class="grp"><h2>${cur === 13 ? "Sfide extra" : `Capitolo ${cur} · ${esc(CHAPTERS[cur])}`}</h2><span>${tot.filter(x => solved(x.id)).length}/${tot.length}</span></div><div class="rows">`;
    }
    h += rowItem(c, plain);
  });
  if (cur !== null) h += "</div>";
  $("groups").innerHTML = h || `<div class="empty">${why}</div>`;
  $("btnMore").classList.toggle("hidden", list.length <= shown);
  $("btnMore").textContent = `Mostra altre (${list.length - shown})`;
  $("groups").querySelectorAll(".ri").forEach(el => el.onclick = () => openItem(el.dataset.id, { list: list.map(c => c.id), idx: list.findIndex(c => c.id === el.dataset.id) }));
}
// una riga dell'elenco: titolo e prima riga del testo, tipo, livello, stato
function rowItem(c, plainFn, extra = "") {
  const p = prog[c.id];
  const badge = p && p.s ? `<span class="badge ok">${p.b ? p.b + " pt" : "fatto"}</span>` : review(c.id) ? `<span class="badge ko">da ripassare</span>` : `<span class="badge">da fare</span>`;
  const sub = c.kind !== "code" ? `<code>${esc((c.snippet || plainFn(c.text)).split("\n")[0].slice(0, 70))}</code>` : esc(plainFn(c.text).slice(0, 160));
  return `<button class="ri" data-id="${c.id}"><span class="ri-main"><span class="ri-title">${esc(c.title)}</span><span class="ri-sub">${sub}</span></span><span class="ri-kind">${FMT[c.fmt] || "Codice"}</span>${extra}${diffTag(c)}${badge}</button>`;
}
function update() { shown = 150; saveF(); renderList(); }
function toggle(arr, v) { return arr.includes(v) ? arr.filter(x => x !== v) : [...arr, v]; }
$("chAll").onclick = () => { F.chs = [...CHS]; update(); };
$("chNone").onclick = () => { F.chs = []; update(); };
$("fDiff").onclick = e => { const b = e.target.closest("button"); if (b) { F.diffs = toggle(F.diffs, b.dataset.v); update(); } };
$("fDiff").ondblclick = e => { const b = e.target.closest("button"); if (b) { F.diffs = [b.dataset.v]; update(); } };
$("fKind").onclick = e => { const b = e.target.closest("button"); if (b) { F.kinds = toggle(F.kinds, b.dataset.v); update(); } };
$("fState").onclick = e => { const b = e.target.closest("button"); if (b) { F.state = b.dataset.v; update(); } };
$("fVisto").querySelector("input").onchange = e => { F.visto = e.target.checked; update(); };
$("fQ").oninput = () => { F.q = $("fQ").value; update(); };
$("btnReset2").onclick = () => { F = ALL_F(); update(); };
$("btnMore").onclick = () => { shown += 300; renderList(); };
$("btnBegin").onclick = () => {
  const list = filtered(), c = list.find(x => !solved(x.id)) || list[0];
  if (c) openItem(c.id, { list: list.map(x => x.id), idx: list.indexOf(c) });
};
$("btnRandom").onclick = () => {
  const list = filtered(), todo = list.filter(c => !solved(c.id)), pool = todo.length ? todo : list;
  if (!pool.length) return;
  const c = pool[Math.floor(Math.random() * pool.length)];
  openItem(c.id, { list: list.map(x => x.id), idx: list.indexOf(c) });
};
function goList() { mode = "list"; st = null; renderList(); show("vList", "list"); }
$("btnBack").onclick = () => mode === "daily" ? goHome() : ctx.back === "corso" ? goCorso() : ctx.back === "papillon" ? goPapillon() : ctx.back === "programmi" ? goProgrammi() : goList();
$("qBack").onclick = () => ctx.back === "corso" ? goCorso() : ctx.back === "papillon" ? goPapillon() : goList();


// ---------------------------------------------------------------- CORSO VIDEO (moduli come le settimane di CS50P)
// il video del corso: ogni linguaggio ha il suo (in media/), con locandina e sottotitoli se ci sono
const V = $("vid");
if (LANG !== "py") V.poster = VIDEO.poster || "";
// il video può essere diviso in un file per lezione (VIDEO.parti, vedi tools/dividi_video.py): il lettore resta uno solo
// e lavora con il tempo del corso intero (vT); a fine pezzo passa da solo al successivo
const PARTI = VIDEO.parti
  ? VIDEO.parti.inizi.map((a, i, arr) => { const n = VIDEO.parti.dir + String(i).padStart(2, "0");
      return { src: n + ".mp4", subs: n + ".vtt", start: a, end: i + 1 < arr.length ? arr[i + 1] : VIDEO.durata }; })
  : [{ src: VIDEO.src, subs: VIDEO.subs, start: 0, end: VIDEO.durata }];
let parte = -1, vPend = null;
const vT = () => parte < 0 ? 0 : PARTI[parte].start + V.currentTime;
function caricaParte(i) {
  const showing = [...V.textTracks].some(t => t.mode === "showing"); // i sottotitoli restano accesi se lo erano
  parte = i;
  V.querySelectorAll("track").forEach(t => t.remove());
  if (PARTI[i].subs) {
    const tr = Object.assign(document.createElement("track"), { kind: "subtitles", srclang: "en", label: "Sottotitoli (inglese)", src: PARTI[i].subs });
    V.appendChild(tr);
    tr.track.mode = showing ? "showing" : "hidden";
  }
  V.src = PARTI[i].src; V.preload = "metadata";
}
// porta il video al tempo t del corso intero (se t cade a pochi secondi dall'inizio di un pezzo, parte da quel pezzo)
function vaiA(t, play = true) {
  const i = Math.max(0, PARTI.findLastIndex(p => p.start <= t + 5));
  vPend = () => { V.currentTime = Math.max(0, t - PARTI[i].start); if (play) V.play().catch(() => {}); };
  if (i !== parte) caricaParte(i);
  else if (V.readyState >= 1) { const go = vPend; vPend = null; go(); }
}
V.addEventListener("loadedmetadata", () => { if (vPend) { const go = vPend; vPend = null; go(); } });
V.addEventListener("ended", () => { if (parte + 1 < PARTI.length) vaiA(PARTI[parte + 1].start); });
let vMax = store.get("video-max", LANG === "py" ? 6 * 3600 : 0), curMod = store.get("video-mod", null); // l'utente era arrivato circa alla 6ª ora
const modOf = ch => MODULI.find(m => m.id !== "m7" && m.ch.includes(ch));
const lezStato = l => vMax >= l.end - 5 ? "ok" : vMax >= l.start ? "here" : "";
function psetOf(m) {
  // problem set fisso del modulo: dagli esercizi più facili a un boss, più qualche quiz
  const r = rng([...m.id].reduce((h, ch) => h * 31 + ch.charCodeAt(0), 7)), take = (arr, n) => shuffle(arr, r).slice(0, n);
  const inCh = c => m.ch.includes(c.ch);
  if (LANG === "py" && m.id === "m7") return take(CODE.filter(c => c.diff === "boss" && inCh(c)), 6).map(c => c.id); // i progetti di ripasso del corso Python
  const out = [];
  for (const [d, n] of [["facile", 2], ["medio", 2], ["difficile", 1], ["boss", 1]]) out.push(...take(CODE.filter(c => inCh(c) && c.diff === d), n));
  out.push(...take(QUIZ.filter(inCh), 3));
  return out.map(c => c.id);
}
function goCorso(modId, t) {
  mode = "corso"; st = null;
  const here = LEZIONI.find(l => lezStato(l) === "here");
  const m = MODULI.find(x => x.id === modId) || MODULI.find(x => x.id === curMod) || MODULI.find(x => here && x.lezioni.includes(here[0])) || MODULI[0];
  curMod = m.id; store.set("video-mod", curMod);
  renderCorso(m);
  show("vCorso", "corso");
  if (t != null) vaiA(t);
  else if (parte < 0) vaiA(0, false);
}
function renderCorso(m) {
  $("posIn").value = fmtH(vMax);
  $("modList").innerHTML = MODULI.map((x, i) => {
    const ls = x.lezioni.map(k => LEZ[k]), viste = ls.filter(l => lezStato(l) === "ok").length;
    const ids = CHALLENGES.filter(c => x.ch.includes(c.ch)), ok = ids.filter(c => solved(c.id)).length;
    const here = ls.some(l => lezStato(l) === "here");
    return `<button class="mod ${x.id === m.id ? "on" : ""}" data-id="${x.id}" ${x.id === m.id ? 'aria-current="true"' : ""}><span class="mt">${i}. ${esc(x.titolo)}</span><span class="mn">${ls.length ? `${viste}/${ls.length}` : LANG === "py" ? "libro" : "appunti"}</span>
      <span class="mm" title="video visto · esercizi risolti"><i style="width:${ls.length ? viste / ls.length * 50 : 0}%"></i><b style="width:${ids.length ? ok / ids.length * 50 : 0}%"></b></span>${here ? `<span class="here">Sei qui nel video</span>` : ""}</button>`;
  }).join("");
  $("modList").querySelectorAll(".mod").forEach(el => el.onclick = () => goCorso(el.dataset.id));
  $("mTitle").textContent = m.titolo;
  $("mSub").textContent = m.ch.length ? `${LANG === "py" ? "Libro" : "Esercizi"}: cap. ${m.ch.join(", ")}` : "Facoltativo";
  // l'indice: tutto il video diviso per moduli (oppure solo il modulo aperto); un clic fa partire il video da lì
  const all = store.get("lez-all", true);
  $("lezMode").querySelectorAll("button").forEach(b => { b.classList.toggle("on", (b.dataset.v === "all") === all); b.setAttribute("aria-pressed", String((b.dataset.v === "all") === all)); b.onclick = () => { store.set("lez-all", b.dataset.v === "all"); renderCorso(m); }; });
  const lezRow = l => {
    const s = lezStato(l);
    return `<button class="lez" data-t="${l.start}"><span class="lt">${l.label || l[0]}</span><span class="ln">${esc(l[1])}${l[2] !== "lezione" ? `<span class="kind">${l[2]}</span>` : ""}</span><span class="ls ${s}">${s === "ok" ? "vista" : s === "here" ? "sei qui" : `${Math.max(1, Math.round((l.end - l.start) / 60))} min`}</span></button>`;
  };
  const gruppi = (all ? MODULI : [m]).filter(x => x.lezioni.length);
  $("mLez").innerHTML = gruppi.length ? gruppi.map(x => `<div class="lezgrp${x.id === m.id ? " on" : ""}"><span>${MODULI.indexOf(x)}. ${esc(x.titolo)}</span></div>` + x.lezioni.map(k => lezRow(LEZ[k])).join("")).join("")
    : `<p class="muted">Il video non ha lezioni su questo argomento: ${LANG === "py" ? "studialo sul libro" : "leggi gli appunti qui sotto"} e allenati con il problem set.</p>`;
  $("mLez").querySelectorAll(".lez").forEach(el => el.onclick = () => playAt(+el.dataset.t));
  $("mApp").innerHTML = m.appunti;
  const ps = psetOf(m);
  $("mPsInfo").textContent = ps.length ? `${ps.filter(solved).length} su ${ps.length} risolti. Fai questi dopo aver guardato le lezioni; per allenarti di più apri tutti gli esercizi dei capitoli.` : "";
  $("mPs").innerHTML = ps.map(id => rowItem(BYID[id], plain)).join("");
  $("mPs").querySelectorAll(".ri").forEach(el => el.onclick = () => openItem(el.dataset.id, { list: ps, idx: ps.indexOf(el.dataset.id), back: "corso" }));
  $("mAll").classList.toggle("hidden", !m.ch.length);
  $("mAll").onclick = () => { F = { ...ALL_F(), chs: [...m.ch] }; saveF(); goList(); };
  nowPlaying();
}
// fa partire il video da t; se la lezione è di un altro modulo, apre quel modulo (appunti ed esercizi)
function playAt(t) {
  const l = LEZIONI.find(x => t >= x.start && t < x.end), mm = l && MODULI.find(x => x.lezioni.includes(l[0]));
  if (mm && mm.id !== curMod) return goCorso(mm.id, t);
  vaiA(t);
}
// salta di lezione in lezione: Precedente torna all'inizio di quella in corso se ci sei dentro da più di 5 secondi
function lezStep(d) {
  const t = vT() || vMax, i = Math.max(0, LEZIONI.findIndex(x => t >= x.start && t < x.end));
  const j = d < 0 && t - LEZIONI[i].start > 5 ? i : Math.min(LEZIONI.length - 1, Math.max(0, i + d));
  playAt(LEZIONI[j].start);
}
$("lezPrev").onclick = () => lezStep(-1);
$("lezNext").onclick = () => lezStep(1);
function nowPlaying() {
  const t = vT(), l = LEZIONI.find(x => t >= x.start && t < x.end);
  $("nowPlay").innerHTML = parte >= 0 && t > 0 ? `In riproduzione: <b>${esc(l ? l[1] : "")}</b> · ${fmtH(t)}` : `Clicca una lezione per far partire il video da lì. I sottotitoli si attivano dal pulsante CC del lettore.`;
  let cur = null;
  const playing = parte >= 0 && t > 0;
  $("mLez").querySelectorAll(".lez").forEach(el => { const on = playing && !!l && +el.dataset.t === l.start; el.classList.toggle("cur", on); if (on) cur = el; });
  // la lezione in corso resta visibile nell'indice (si scorre solo la lista, non la pagina)
  const list = $("mLez"), target = cur || list.querySelector(".ls.here")?.closest(".lez");
  if (target && target !== list._last) {
    list._last = target;
    const top = target.offsetTop - list.offsetTop, h = list.clientHeight;
    if (top < list.scrollTop || top > list.scrollTop + h - 60) list.scrollTo({ top: Math.max(0, top - h / 3), behavior: calm.matches ? "auto" : "smooth" });
  }
}
let vSaved = 0;
V.addEventListener("timeupdate", () => {
  const t = vT();
  nowPlaying();
  if (t > vMax && t - vMax < 120) vMax = t; // avanza solo guardando, non saltando avanti
  if (Date.now() - vSaved > 5000) { vSaved = Date.now(); store.set("video-max", vMax); store.set("video-pos", t); }
});
$("posSet").onclick = () => {
  const m = $("posIn").value.trim().match(/^(\d+):(\d{1,2})(?::(\d{1,2}))?$/);
  if (!m) return toast("Scrivi l'orario come 6:07:26");
  vMax = m[3] != null ? +m[1] * 3600 + +m[2] * 60 + +m[3] : +m[1] * 3600 + +m[2] * 60;
  store.set("video-max", vMax); renderCorso(MODULI.find(x => x.id === curMod) || MODULI[0]); toast("Posizione salvata");
};
const videoLink = c => { const m = modOf(c.ch); if (!m || !m.lezioni.length) return ""; const l = LEZ[m.lezioni[0]];
  return `<br>Nel corso video: <a class="vidlink" href="#corso" data-mod="${m.id}" data-t="${l.start}">${esc(m.titolo)}, da ${l.label || l[0]}</a>`; };
function wireVideoLinks(el) { el.querySelectorAll(".vidlink").forEach(a => a.onclick = e => { e.preventDefault(); goCorso(a.dataset.mod, +a.dataset.t); }); }

function openItem(id, c) {
  ctx = c;
  if (mode !== "prova") mode = "practice";
  const x = BYID[id];
  if (x.kind === "quiz") return openQuiz(x);
  if (x.kind === "output") return openOutput(x);
  const s = inProva() ? { id, start: P.start, code: (P.ans[id] && P.ans[id].code) || x.starter, fails: 0, attempts: [] }
    : { id, start: Date.now(), code: store.get("code-" + id) || x.starter, fails: 0, attempts: [] };
  openCode(x, s);
}
function step(d) {
  if (inProva()) return openProvaItem(clamp(P.cur + d, 0, P.ids.length - 1));
  const i = ctx.idx + d;
  if (i < 0 || i >= ctx.list.length) return toast(d > 0 ? "Era l'ultima della lista" : "È la prima della lista");
  openItem(ctx.list[i], { list: ctx.list, idx: i, back: ctx.back });
}

// cose che il video non spiega ma che servono per l'esercizio (novita.js, generato da tools/novita.py)
const novitaDi = c => LANG === "py" && typeof NOVITA !== "undefined" ? (NOVITA.es[c.id] || []) : [];
function novitaHtml(c, quiz) {
  const k = novitaDi(c);
  if (!k.length) return "";
  const intro = quiz ? "Questo codice usa una cosa che il video non spiega" : k.length > 1 ? "Ti servono cose che il video non spiega" : "Ti serve una cosa che il video non spiega";
  const link = x => typeof SPIEG_ARG !== "undefined" && SPIEG_ARG.some(a => a.id === "py-" + x) ? `<a href="#impara" class="nvlink" data-id="py-${x}"><i class="codicon codicon-book"></i> Spiegazione completa in Impara</a>` : "";
  return `<div class="novita"><div class="nhead"><i class="codicon codicon-lightbulb" aria-hidden="true"></i> ${intro}</div>${k.map((x, i) => `<details${i ? "" : " open"}><summary>${esc(NOVITA.temi[x].t)}</summary>${NOVITA.temi[x].h}${link(x)}</details>`).join("")}</div>`;
}
// ---------------------------------------------------------------- vista ESERCIZIO DI CODICE
function openCode(c, s) {
  ch = c; st = s;
  show("vCode", mode === "daily" ? "home" : inProva() ? "prova" : c.bot ? "papillon" : c.prog ? "programmi" : "list");
  renderProvaBar();
  const over = isOver();
  $("cSub").innerHTML = mode === "daily" ? `Sfida del giorno <span class="num">#${num(TODAY)}</span>` : inProva() ? `Esercizio <span class="num">${P.cur + 1}/${P.ids.length}</span>` : `${c.ch === 13 ? "Sfide extra" : `Cap. ${c.ch} · ${esc(CHAPTERS[c.ch])}`} · <span class="num">${ctx.idx + 1}/${ctx.list.length}</span>`;
  $("pTitle").textContent = c.title;
  $("pTags").innerHTML = chTag(c) + diffTag(c) + `<span class="tag fmt">${FMT[c.fmt]}</span>`;
  if (c.bot) openPapillon(c);
  else if (c.prog) openProgetto(c);
  else {
  $("pText").innerHTML = c.text + novitaHtml(c);
  const dati = c.fmt === "programma" && c.tests[0].vars;
  $("pSig").textContent = c.fmt !== "programma" ? c.sig : LANG === "html" ? "Pagina completa: scrivi tutto l'HTML (e il CSS dentro <style>)" : c.dom ? "Scrivi lo script: la pagina è già pronta in index.html" : LANG === "js" ? `Programma completo: leggi con ${LG.leggi} e stampa con ${LG.stampa}` : LANG !== "py" ? `Programma completo: main, leggi con ${LG.leggi} e stampa con ${LG.stampa}` : dati ? "Programma senza def: i dati sono nelle variabili in cima al file, stampa con print()" : "Programma completo: leggi con input(), stampa con print()";
  if (LANG !== "html") $("exTitle").textContent = c.dom ? "Requisiti" : c.fmt === "programma" ? "Cosa deve stampare" : c.fmt === "funzione" ? "Cosa deve restituire" : "Esempi";
  $("pEx").innerHTML = LANG === "html" || c.dom
    ? `<ul class="reqs">${c.tests.map(t => `<li><i class="codicon codicon-circle-large" aria-hidden="true"></i>${esc(t.show)}</li>`).join("")}</ul>`
    : c.fmt === "programma"
    ? c.tests.map(t => {
        // detto in chiaro: con questi dati / scrivendo questo, il tuo output deve essere esattamente…
        const se = dati ? `Se ${Object.entries(t.vars).map(([k, v]) => `<code>${esc(k)} = ${esc(v)}</code>`).join(" e ")}`
          : t.stdin.length ? `Se quando ${esc(LG.leggi)} chiede scrivi ${t.stdin.map(x => `<code>${esc(x)}</code>`).join(", poi ")}` : "Senza scrivere niente";
        return `<div class="ex io2"><div class="cond">${se}, il tuo output deve essere esattamente:</div><pre class="want">${t.expected === "" ? "(una riga vuota)" : esc(t.expected)}</pre></div>`;
      }).join("")
    : c.fmt === "funzione"
    ? c.tests.map(t => `<div class="ex io2"><div class="cond"><code>${esc(t.show)}</code> deve restituire:</div><pre class="want">${esc(t.want)}</pre></div>`).join("")
    : c.tests.map(t => `<div class="ex">${esc(t.show)} <span class="arr">→</span> <span class="want">${esc(t.want)}</span></div>`).join("");
  const files = {};
  c.tests.forEach(t => Object.assign(files, t.files || {}));
  // i file di dati si aprono in sola lettura come schede dell'editor, accanto a soluzione.py
  dataFiles = files;
  $("fileTabs").innerHTML = Object.keys(files).map(n => `<div class="etab data" role="tab" tabindex="0" data-f="${esc(n)}"><i class="codicon codicon-file"></i><span>${esc(n)}</span><i class="codicon codicon-lock ro" title="Sola lettura" aria-label="sola lettura"></i></div>`).join("");
  $("fileTabs").querySelectorAll(".etab").forEach(el => { el.onclick = () => showFile(el.dataset.f); el.onkeydown = e => e.key === "Enter" && showFile(el.dataset.f); });
  $("pFiles").innerHTML = Object.keys(files).length ? `<h2>File nella cartella di lavoro</h2><p class="meta">${c.dom ? `Si aprono nelle schede accanto a ${LG.file}, in sola lettura: il tuo script gira dentro questa pagina.` : `Si aprono nelle schede accanto a ${LG.file}; nel codice li leggi con <code>${LANG === "py" ? "open('nome')" : LANG === "c" ? 'fopen("nome", "r")' : 'ifstream f("nome")'}</code>.`}</p>` + Object.keys(files).map(n =>
    `<button class="linkbtn" data-f="${esc(n)}"><i class="codicon codicon-file"></i> ${esc(n)}</button>`).join(" ") : "";
  $("pFiles").querySelectorAll("[data-f]").forEach(b => b.onclick = () => showFile(b.dataset.f));
  const spiegaCap = SPIEG.find(x => x.ch === c.ch);
  $("pMeta").innerHTML = (spiegaCap && !inProva() ? `<a href="#impara" class="implink" data-id="${spiegaCap.argomenti[0].id}"><i class="codicon codicon-book"></i> Non ti ricordi come si fa? Rileggi «${esc(spiegaCap.titolo)}» in Impara</a><br>` : "") + `Più <span class="num">${c.hidden.length}</span> test nascosti all'invio. La soluzione di riferimento usa <span class="num">${c.par}</span> token` + (prog[c.id] && prog[c.id].b ? `; il tuo record è <span class="num">${prog[c.id].b}</span> punti.` : ".") + (inProva() ? "" : videoLink(c));
  wireVideoLinks($("pMeta"));
  $("pMeta").querySelectorAll(".implink").forEach(a => a.onclick = e => { e.preventDefault(); goImpara(a.dataset.id); });
  $("pText").querySelectorAll(".nvlink").forEach(a => a.onclick = e => { e.preventDefault(); goImpara(a.dataset.id); });
  $("hPar").textContent = `/ ${c.par}`;
  }
  $("navBtns").classList.toggle("hidden", mode === "daily");
  $("btnBack").classList.toggle("hidden", inProva());
  $("btnBack").textContent = mode === "daily" ? "Oggi" : inProva() ? "Prova a tempo" : ctx.back === "corso" ? "Corso video" : ctx.back === "papillon" ? "Esami Papillon" : ctx.back === "programmi" ? "Programmi" : "Allenamento";
  $("btnGive").classList.toggle("hidden", inProva());
  $("btnSubmit").textContent = inProva() ? "Valuta" : "Invia";
  $("btnGive").removeAttribute("data-sure");
  const showRef = over || (mode === "daily" && st.gaveUp);
  const loaded = setCode(st.code, over);
  $("paneTest").innerHTML = over && mode === "daily"
    ? (st.solved ? `<p class="good">Risolta in <span class="num">${fmt(st.end - st.start)}</span> · <span class="num">${st.result.total}</span> punti. <a href="#" id="seeRes">Vedi il risultato</a></p>` : `<p class="bad">Ti sei arreso. <a href="#" id="seeRes">Vedi la soluzione</a></p>`)
    : showRef ? `<h3>Soluzione di riferimento</h3><pre class="refcode">${esc(c.ref)}</pre>`
    : `<p class="dim" style="margin-top:8px"><i class="codicon codicon-play"></i> Esegui (F5) ${LANG === "html" || c.dom ? "mostra l'anteprima della pagina" : "lancia il programma nel terminale"} · <i class="codicon codicon-beaker"></i> prova gli esempi (⌘/Ctrl+Invio) · ${inProva() ? "Valuta prova tutti i test e registra il punteggio" : "Invia prova anche i test nascosti"}.</p>`;
  if ($("seeRes")) $("seeRes").onclick = e => { e.preventDefault(); showResult(); };
  if (inProva() && P.done && P.ans[c.id] && P.ans[c.id].code) $("paneTest").insertAdjacentHTML("afterbegin", `<p class="dim">Il tuo codice è nell'editor; ottenuto ${Math.round((P.ans[c.id].frac || 0) * 100)}% dei test.</p>`);
  showPane("test");
  $("hTok").textContent = "–"; $("hStyle").textContent = "–";
  loaded.then(() => st.metrics ? showMetrics(st.metrics) : measureNow()); // misura solo quando il codice è nell'editor
  updateButtons();
}
// la consegna di un esercizio d'esame: il testo, i file e i test
function openPapillon(c) {
  const { esame: e, es: x } = c.bot;
  $("cSub").innerHTML = `${esc(nomeEsame(e))} · <span class="num">${ctx.idx + 1}/${ctx.list.length}</span>`;
  $("pTags").innerHTML = `<span class="tag ch">Papillon</span><span class="tag boss">${x.punti ?? "?"} punti</span><span class="tag fmt">${esc(x.nome)}</span>`;
  $("pText").innerHTML = `<pre class="consegna">${esc(x.testo)}</pre>`;
  $("pSig").textContent = c.sig;
  $("exTitle").textContent = "Test";
  $("pEx").innerHTML = `<p class="meta">Con <b>Prova</b> o <b>Invia</b> il sito esegue i ${x.test.length} test di <code>grade.py</code> per <code>${esc(x.nome)}</code>: ${x.test.map(t => `<code>${esc(t)}</code>`).join(" ")}.</p>`;
  dataFiles = e.files;
  const nomi = Object.keys(e.files);
  $("fileTabs").innerHTML = nomi.map(n => `<div class="etab data" role="tab" tabindex="0" data-f="${esc(n)}"><i class="codicon codicon-file"></i><span>${esc(n)}</span><i class="codicon codicon-lock ro" title="Sola lettura" aria-label="sola lettura"></i></div>`).join("");
  $("fileTabs").querySelectorAll(".etab").forEach(el => { el.onclick = () => showFile(el.dataset.f); el.onkeydown = ev => ev.key === "Enter" && showFile(el.dataset.f); });
  $("pFiles").innerHTML = nomi.length ? `<h2>File dell'esercizio</h2><p class="meta">Sono nella cartella dei test (per esempio <code>${esc(nomi[0])}</code>).</p>` + nomi.map(n => `<button class="linkbtn" data-f="${esc(n)}"><i class="codicon codicon-file"></i> ${esc(n)}</button>`).join(" ") : "";
  $("pFiles").querySelectorAll("[data-f]").forEach(b => b.onclick = () => showFile(b.dataset.f));
  const p = prog[c.id];
  $("pMeta").innerHTML = p && p.b != null ? `Il tuo miglior risultato: <span class="num">${p.b}</span> su <span class="num">${x.punti}</span> punti.` : "Esame di prova.";
  $("hPar").textContent = "";
  return true;
}
// esegue i test dell'esercizio d'esame e mostra il risultato di ognuno
async function runPapillon() {
  const { esame: e, es: x } = ch.bot, src = getCode();
  busy = true; updateButtons(); showPane("test");
  $("paneTest").innerHTML = `<span class="dim">Eseguo i test di ${esc(x.nome)}…</span>`;
  const r = await py({ kind: "papillon", src, grade: e.grade, testlib: e.testlib, files: e.files, tests: x.test, cartella: e.id }, RUN_TIMEOUT);
  busy = false; updateButtons(); saveCode();
  if (!r) return;
  let h = "";
  if (!r.results) {
    h = `<div class="tsum bad">Il codice non si può eseguire</div>` + errorHtml(r);
    $("paneTest").innerHTML = h; wireLinks($("paneTest")); sfx.bad(); return;
  }
  const ok = r.results.filter(t => t.ok).length, tot = r.results.length;
  const punti = Math.round((x.punti || 0) * ok / tot * 10) / 10;
  h += `<div class="tsum ${ok === tot ? "good" : "bad"}">Test: <span class="num">${ok}</span> su <span class="num">${tot}</span> · <span class="num">${punti}</span> su <span class="num">${x.punti}</span> punti</div>`;
  h += r.results.map(t => {
    const msg = (t.out || "").replace(/\*{10,}\n?/g, "").replace(/\[ERROR\] The expected result is[^\n]*\n/g, "").trim();
    return `<div class="tcase ${t.ok ? "ok" : "ko"}"><div class="thead">${t.ok ? "✓" : "✗"} <code>${esc(t.test)}</code></div>
      ${t.error ? `<div class="trow"><span class="k">errore</span><div>${errorHtml(t)}</div></div>` : ""}
      ${t.why ? `<div class="why">↳ ${esc(t.why)}</div>` : ""}
      ${!t.ok && msg ? `<pre class="stdout">${esc(msg)}</pre>` : ""}</div>`;
  }).join("");
  $("paneTest").innerHTML = h; wireLinks($("paneTest"));
  const pr = prog[ch.id] = prog[ch.id] || {};
  pr.b = Math.max(pr.b || 0, punti);
  if (ok === tot) { pr.s = 1; sfx.good(); toast(`${x.nome} risolto: ${x.punti} punti su ${x.punti}`, 2200); } else sfx.bad();
  saveProg();
}
// la scheda con gli esami
function renderPapillon() {
  $("botList").innerHTML = ESAMI.map(e => {
    const fatti = e.esercizi.filter(x => solved(`${e.id}-${x.nome}`)).length;
    const pt = e.esercizi.reduce((a, x) => a + ((prog[`${e.id}-${x.nome}`] || {}).b || 0), 0), max = e.esercizi.reduce((a, x) => a + (x.punti || 0), 0);
    return `<div class="panel botcard"><div class="bothead"><h2>${esc(nomeEsame(e))}</h2><span class="num">${Math.round(pt * 10) / 10}/${max} punti</span></div>
      <p class="meta">${esc(e.argomenti)}</p>
      <div class="botes">${e.esercizi.map(x => { const id = `${e.id}-${x.nome}`, pr = prog[id] || {};
        return `<button class="botex ${pr.s ? "ok" : pr.b ? "part" : ""}" data-id="${id}" data-e="${e.id}"><b>${esc(x.nome)}</b><span>${x.punti} punti</span><i>${pr.s ? "✓ risolto" : pr.b ? `${pr.b} punti` : "da fare"}</i></button>`; }).join("")}</div>
      <div class="row"><button class="btn primary" data-start="${e.id}">${fatti ? "Continua l'esame" : "Inizia l'esame"}</button><span class="meta">${fatti}/${e.esercizi.length} esercizi risolti</span></div></div>`;
  }).join("");
  if (QUIZ_B.length) {
    const giuste = QUIZ_B.filter(q => prog[q.id] && prog[q.id].q === 1).length, fatte = QUIZ_B.filter(q => prog[q.id] && prog[q.id].q !== undefined).length;
    $("botList").insertAdjacentHTML("beforeend", `<div class="panel botcard"><div class="bothead"><h2>Quiz di prova</h2><span class="num">${giuste}/${QUIZ_B.length} giuste</span></div>
      <p class="meta">Le ${QUIZ_B.length} domande a risposta multipla di prova (eccezioni, stringhe, liste, dizionari, ricorsione, complessità, classi). Dopo ogni risposta vedi se è giusta e perché.</p>
      <div class="row"><button class="btn primary" id="btnBotQuiz">${fatte && fatte < QUIZ_B.length ? "Continua il quiz" : "Inizia il quiz"}</button><button class="btn" id="btnBotQuizMix">In ordine casuale</button><span class="meta">${fatte}/${QUIZ_B.length} risposte date</span></div></div>`);
    const via = list => { mode = "practice"; const i = Math.max(0, list.findIndex(id => !(prog[id] && prog[id].q !== undefined))); openItem(list[i], { list, idx: i, back: "papillon" }); };
    $("btnBotQuiz").onclick = () => via(QUIZ_B.map(q => q.id));
    $("btnBotQuizMix").onclick = () => { const l = shuffle(QUIZ_B.map(q => q.id), rng(Date.now() % 100000)); mode = "practice"; openItem(l[0], { list: l, idx: 0, back: "papillon" }); };
  }
  const apri = (eid, id) => { const e = ESAMI.find(z => z.id === eid), list = botIds(e); mode = "practice"; openItem(id, { list, idx: list.indexOf(id), back: "papillon" }); };
  $("botList").querySelectorAll(".botex").forEach(b => b.onclick = () => apri(b.dataset.e, b.dataset.id));
  $("botList").querySelectorAll("[data-start]").forEach(b => b.onclick = () => { const e = ESAMI.find(z => z.id === b.dataset.start); apri(e.id, botIds(e).find(id => !solved(id)) || botIds(e)[0]); });
}
// ---------------------------------------------------------------- PROGRAMMI: progetti liberi (programmi.py, solo in locale)
let PROGETTI = [];
const LIVELLI_PROG = { 1: ["Livello 1", "numeri, stringhe, condizioni", "facile"], 2: ["Livello 2", "cicli e liste", "facile"],
  3: ["Livello 3", "dizionari, insiemi, funzioni", "medio"], 4: ["Livello 4", "file, eccezioni, ricorsione, ordinamento", "difficile"], 5: ["Livello 5", "classi ed ereditarietà", "boss"] };
const tagLivello = p => { const l = LIVELLI_PROG[p.livello] || ["", "", "medio"]; return `<span class="tag ${l[2]}">${l[0]}</span>`; };
function registraProgrammi(lista) {
  PROGETTI = lista;
  for (const p of lista) BYID[p.id] = { kind: "code", fmt: "programma", id: p.id, title: p.titolo, ch: 0, diff: (LIVELLI_PROG[p.livello] || [])[2] || "medio", text: "", sig: "", fn: "",
    starter: `# ${p.titolo}\n# Scrivi qui il tuo programma: le funzioni richieste in alto,\n# il programma principale in fondo, sotto  if __name__ == "__main__":\n`, tests: [], hidden: [], par: 0, prog: p };
  $("tabProgrammi").classList.toggle("hidden", !lista.length || LANG !== "py");
  if (location.hash === "#programmi") goProgrammi();
  moveNavInd && moveNavInd();
}
function openProgetto(c) {
  const p = c.prog;
  $("cSub").innerHTML = `Programmi · <span class="num">${ctx.idx + 1}/${ctx.list.length}</span>`;
  $("pTags").innerHTML = `<span class="tag ch">${esc(p.tema)}</span>${tagLivello(p)}`;
  $("pText").innerHTML = p.storia;
  $("pSig").textContent = "Il contenuto lo scegli tu: i controlli usano dati inventati a caso";
  $("exTitle").textContent = "Cosa devi usare";
  $("pEx").innerHTML = `<ul class="progreq">${p.usa.map(u => `<li>${esc(u.testo)}</li>`).join("")}</ul>
    <h2>Cosa deve saper fare</h2><ul class="progreq">${p.deve.map(d => `<li>${d}</li>`).join("")}</ul>
    ${p.esempi && p.esempi.length ? `<h2>Per esempio</h2><p class="dim">Così si comporta la soluzione (i tuoi dati possono essere diversi):</p><pre class="progesempi">${p.esempi.map(esc).join("\n")}</pre>` : ""}
    <details class="progpassi"><summary>Da dove cominciare</summary><ol>${p.passi.map(x => `<li>${x}</li>`).join("")}</ol></details>`;
  $("fileTabs").innerHTML = ""; dataFiles = {};
  $("pFiles").innerHTML = "";
  const pr = prog[c.id];
  $("pMeta").innerHTML = pr && pr.s ? "✓ Hai già completato questo programma. Puoi sempre migliorarlo." : "Premi <b>Prova</b> o <b>Invia</b> per far controllare il programma. Con <b>▶ Esegui</b> lo usi davvero nel terminale.";
  $("hPar").textContent = "";
}
async function runProgetto() {
  const p = ch.prog, src = getCode();
  busy = true; updateButtons(); showPane("test");
  $("paneTest").innerHTML = `<span class="dim">Controllo il programma…</span>`;
  const r = await py({ kind: "prog_verifica", progetto: p.id, src }, RUN_TIMEOUT);
  busy = false; updateButtons(); saveCode();
  if (!r) return;
  const riga = (x, d) => `<div class="tcase ${x.ok ? "ok" : "ko"}"><div class="thead">${x.ok ? "✓" : "✗"} ${d}</div>${!x.ok && x.dettaglio ? `<div class="why">↳ ${esc(x.dettaglio)}</div>` : ""}</div>`;
  let h = "";
  if (r.usa) {
    const ok = r.usa.filter(x => x.ok).length;
    h += `<div class="tsum ${ok === r.usa.length ? "good" : "bad"}">Cosa usi: <span class="num">${ok}</span> su <span class="num">${r.usa.length}</span></div>` + r.usa.map(x => riga({ ...x, dettaglio: x.ok ? "" : "non lo trovo nel tuo codice" }, esc(x.testo))).join("");
  }
  if (r.errore) h += `<div class="hintbox bad">${esc(r.errore)}</div>`;
  if (r.deve) {
    const ok = r.deve.filter(x => x.ok).length;
    h += `<div class="tsum ${ok === r.deve.length ? "good" : "bad"}">Cosa sa fare: <span class="num">${ok}</span> su <span class="num">${r.deve.length}</span> <span class="dim">(provato con dati inventati a caso)</span></div>` + r.deve.map(x => riga(x, esc(x.testo))).join("");
  }
  $("paneTest").innerHTML = h; wireLinks($("paneTest"));
  const tutto = r.usa && r.deve && r.usa.every(x => x.ok) && r.deve.every(x => x.ok);
  const pr = prog[ch.id] = prog[ch.id] || {};
  if (tutto) { pr.s = 1; sfx.good(); toast(`${p.titolo}: completato! 🎉`, 2400); } else sfx.bad();
  saveProg();
}
function goProgrammi() {
  mode = "programmi"; st = null;
  const card = p => `<div class="panel botcard progcard"><div class="bothead"><h2>${esc(p.titolo)}</h2>${solved(p.id) ? '<span class="progfatto">✓</span>' : ""}</div>
    <div class="progtema">${esc(p.tema)}</div>
    <div class="progstoria">${p.storia.split("</p>")[0]}</p></div>
    <div class="row"><button class="btn ${solved(p.id) ? "" : "primary"}" data-p="${p.id}">${solved(p.id) ? "Riapri" : store.get("code-" + p.id) ? "Continua" : "Inizia"}</button></div></div>`;
  const livelli = [...new Set(PROGETTI.map(p => p.livello))];
  $("progList").innerHTML = livelli.map(l => {
    const ps = PROGETTI.filter(p => p.livello === l), fatti = ps.filter(p => solved(p.id)).length, info = LIVELLI_PROG[l] || ["Livello " + l, ""];
    return `<h2 class="proglivello">${info[0]} <span class="dim">· ${esc(info[1])} · <span class="num">${fatti}/${ps.length}</span></span></h2><div class="botgrid">${ps.map(card).join("")}</div>`;
  }).join("");
  $("progList").querySelectorAll("[data-p]").forEach(b => b.onclick = () => { const list = PROGETTI.map(p => p.id); mode = "practice"; openItem(b.dataset.p, { list, idx: list.indexOf(b.dataset.p), back: "programmi" }); });
  show("vProgrammi", "programmi");
}
// ---------------------------------------------------------------- IMPARA: le spiegazioni, capitolo per capitolo
const SPIEG = typeof SPIEGAZIONI !== "undefined" ? SPIEGAZIONI : [];
const SPIEG_ARG = SPIEG.flatMap(c => c.argomenti.map(a => ({ ...a, cap: c })));
let impCur = store.get("impara-arg", null);
function goImpara(id) {
  mode = "impara"; st = null;
  const a = SPIEG_ARG.find(x => x.id === id) || SPIEG_ARG.find(x => x.id === impCur) || SPIEG_ARG[0];
  if (!a) { $("impNav").innerHTML = ""; $("impArt").innerHTML = `<h1 class="title">Impara</h1><p class="lede">Le spiegazioni per ${esc(LG.nome)} stanno arrivando.</p>`; show("vImpara", "impara"); return; }
  impCur = a.id; store.set("impara-arg", a.id);
  const letti = store.get("impara-letti", {});
  // titoli colorati: giallo = non spiegato nel video, blu = preso dai libri (legenda in cima al menu)
  const cls = x => (x.tag || []).map(t => " t-" + t).join("");
  const conta = t => SPIEG_ARG.filter(x => (x.tag || []).includes(t)).length;
  $("impNav").innerHTML = (LANG === "py" ? `<div class="implegenda"><span class="t-video">● Non nel video (${conta("video")})</span><span class="t-libro">● Dai libri (${conta("libro")})</span></div>` : "") +
    SPIEG.map(c => `<div class="impcap${c === a.cap ? " on" : ""}"><div class="impct">${c.ch ? `<span class="num">${c.ch}</span>` : ""}${esc(c.titolo)}</div>${c.argomenti.map(x =>
    `<button class="impa${cls(x)}${x.id === a.id ? " on" : ""}${letti[x.id] ? " letto" : ""}" data-id="${x.id}">${esc(x.titolo)}</button>`).join("")}</div>`).join("");
  $("impNav").querySelectorAll(".impa").forEach(b => b.onclick = () => goImpara(b.dataset.id));
  const i = SPIEG_ARG.indexOf(a), prev = SPIEG_ARG[i - 1], next = SPIEG_ARG[i + 1];
  const nEs = a.cap.ch ? CHALLENGES.filter(c => c.ch === a.cap.ch).length : 0;
  const etich = (a.tag || []).map(t => `<span class="imptag t-${t}">${t === "video" ? "Non nel video" : "Dai libri"}</span>`).join("");
  $("impArt").innerHTML = `<div class="impcrumb">${esc(a.cap.titolo)}${etich}</div><h1 class="title${cls(a)}">${esc(a.titolo)}</h1>${a.h}
    <div class="impfoot">${prev ? `<button class="btn" data-go="${prev.id}"><i class="codicon codicon-arrow-left"></i>${esc(prev.titolo)}</button>` : "<span></span>"}
    ${nEs ? `<button class="btn" id="impEs">Esercizi del capitolo (${nEs})</button>` : ""}
    ${next ? `<button class="btn primary" data-go="${next.id}">${esc(next.titolo)}<i class="codicon codicon-arrow-right"></i></button>` : "<span></span>"}</div>`;
  $("impArt").querySelectorAll("[data-go]").forEach(b => b.onclick = () => goImpara(b.dataset.go));
  if ($("impEs")) $("impEs").onclick = () => { F = { ...ALL_F(), chs: [a.cap.ch] }; saveF(); goList(); };
  // anteprima viva degli esempi HTML e CSS
  $("impArt").querySelectorAll(".iprev").forEach(d => {
    const code = d.previousElementSibling.textContent;
    const f = document.createElement("iframe");
    f.setAttribute("sandbox", ""); f.setAttribute("title", "Anteprima dell'esempio");
    f.srcdoc = d.dataset.k === "css" ? `<style>${code}</style><body><h1>Titolo</h1><p>Un paragrafo con un <a href="#">link</a>.</p><div class="box">un div con class="box"</div></body>` : code;
    d.appendChild(f);
  });
  // colori della sintassi, come nell'editor
  editorReady.then(() => $("impArt").querySelectorAll("pre.icode").forEach(pre => {
    const lang = { py: "python", c: "c", cpp: "cpp", js: "javascript", html: "html", css: "css" }[pre.dataset.lang] || LG.monaco;
    monaco.editor.colorize(pre.textContent, lang, { tabSize: 4 }).then(h => { pre.innerHTML = h; });
  }));
  letti[a.id] = 1; store.set("impara-letti", letti);
  show("vImpara", "impara");
  $("impArt").scrollTo?.(0, 0);
  const on = $("impNav").querySelector(".impa.on"); if (on) on.scrollIntoView({ block: "nearest" });
}
function goPapillon() { mode = "papillon"; st = null; renderPapillon(); show("vPapillon", "papillon"); }
if (ESAMI.length) $("tabPapillon").classList.remove("hidden");
function updateButtons() {
  const off = !pyReady || busy || !st || isOver();
  $("btnRun").disabled = off; $("btnSubmit").disabled = off; $("btnScript").disabled = !pyReady || busy || !st;
  $("btnGive").disabled = !st || isOver() || (mode === "daily" && st.gaveUp); $("btnReset").disabled = !st || isOver();
}
async function measureNow() {
  if (!pyReady || !ch || ch.kind !== "code" || !st) return;
  const r = await py({ kind: "measure", src: getCode(), fn: ch.fmt === "programma" ? "" : ch.fn, ret: !ch.inplace });
  if (r) showMetrics(r);
}
let problems = [];
const SEV = { error: 8, warning: 4, info: 2, hint: 1 };
function showMetrics(m) {
  problems = m.problems || [];
  editorReady.then(() => {
    const model = mainModel;
    monaco.editor.setModelMarkers(model, "py", problems.map(p => {
      let { col, endCol } = p;
      if (p.endLine === p.line && endCol <= col + 1) { // allarga la sottolineatura alla parola intera
        const w = model.getWordAtPosition({ lineNumber: p.line, column: col });
        if (w) { col = w.startColumn; endCol = w.endColumn; } else endCol = col + 1;
      }
      return { startLineNumber: p.line, endLineNumber: p.endLine, startColumn: col, endColumn: endCol, message: p.msg,
        severity: SEV[p.sev], source: LANG !== "py" ? (LG.motore === "clang" ? "clang" : LANG === "js" ? "JavaScript" : "HTML") : p.syntax ? "Python" : "PYTHONLE", tags: p.unnecessary ? [1] : [] };
    }));
  });
  renderProblems(); setStatus();
  if (m.syntax) { $("hTok").innerHTML = '<span class="bad">errore di sintassi</span>'; $("hStyle").textContent = "–"; return; }
  $("hTok").innerHTML = `<span class="${m.tokens <= ch.par ? "good" : m.tokens <= ch.par * 1.5 ? "warn" : "bad"}">${m.tokens}</span>`;
  $("hStyle").textContent = (m.style >= 0 ? "+" : "") + m.style;
  $("hStyle").title = m.features.map(f => `${f.pts > 0 ? "+" : ""}${f.pts} ${f.label}`).join("\n") || "Nessun costrutto premiato";
}
const ICON = { error: "error", warning: "warning", info: "info", hint: "lightbulb" };
function renderProblems() {
  const vis = problems;
  $("probCount").textContent = vis.length ? vis.length : "";
  $("paneProblems").innerHTML = vis.length ? vis.map(p => `<div class="pitem ${p.sev}" role="button" tabindex="0" data-line="${p.line}" data-col="${p.col}"><span class="pi codicon codicon-${ICON[p.sev]}"></span><span class="pm">${esc(p.msg)}</span><span class="pl">${LG.file} [Rg ${p.line}, Col ${p.col}]</span></div>`).join("")
    : `<p class="dim" style="margin-top:8px">Nessun problema rilevato nel codice.</p>`;
  $("paneProblems").querySelectorAll(".pitem").forEach(el => { el.onclick = () => gotoLine(+el.dataset.line, +el.dataset.col); el.onkeydown = e => e.key === "Enter" && el.click(); });
}
function setStatus() {
  const e = problems.filter(p => p.sev === "error").length, w = problems.filter(p => p.sev === "warning").length;
  $("sbProb").innerHTML = `<i class="codicon codicon-error ${e ? "bad" : ""}"></i><span class="num ${e ? "bad" : ""}">${e}</span> <i class="codicon codicon-warning ${w ? "warn" : ""}"></i><span class="num ${w ? "warn" : ""}">${w}</span>`;
  $("sbProb").setAttribute("aria-label", `${e} errori, ${w} avvisi: mostra i problemi`);
  $("sbJedi").textContent = LANG !== "py" ? "" : jediReady ? "IntelliSense attivo" : pyReady ? "IntelliSense: carico…" : "";
}
let flash = [];
function gotoLine(n, col = 1) {
  if (!editor || !n) return;
  showFile(null);
  editor.revealLineInCenter(n); editor.setPosition({ lineNumber: n, column: col || 1 }); editor.focus();
  flash = editor.deltaDecorations(flash, [{ range: new monaco.Range(n, 1, n, 1), options: { isWholeLine: true, className: "flashline" } }]);
  setTimeout(() => { flash = editor.deltaDecorations(flash, []); }, 1600);
}
const elapsed = () => st ? (st.end || Date.now()) - st.start : 0;
setInterval(() => {
  if (inProva() && P && !P.done) {
    const left = P.start + P.min * 60000 - Date.now();
    document.querySelectorAll(".provabar .clock").forEach(el => el.textContent = "Mancano " + fmt(left));
    if (st) $("timer").textContent = fmt(left);
    if (left <= 0) finishProva(true);
  } else if (st) $("timer").textContent = fmt(elapsed());
  if ($("homeClock")) { const d = loadDaily(); if (d) $("homeClock").textContent = fmt(Date.now() - d.start); }
  if ($("homeNext")) { const now = new Date(), next = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1); $("homeNext").textContent = `Prossima sfida tra ${fmt(next - now)}`; }
}, 250);

// ---------------------------------------------------------------- pannelli TEST / TERMINALE / PROBLEMI
const PANES = { test: "paneTest", term: "paneConsole", problems: "paneProblems" };
function showPane(p) {
  document.querySelectorAll(".ptabs button").forEach(b => b.classList.toggle("on", b.dataset.p === p));
  Object.entries(PANES).forEach(([k, id]) => $(id).classList.toggle("hidden", k !== p));
  if (p === "term") $("conIn").focus();
}
document.querySelectorAll(".ptabs button[data-p]").forEach(b => b.onclick = () => showPane(b.dataset.p));
$("sbProb").onclick = () => showPane("problems");
$("btnClear").onclick = () => { $("conOut").innerHTML = ""; showPane("term"); };
$("btnMaxPanel").onclick = () => {
  const on = $("wbPanel").classList.toggle("max");
  $("btnMaxPanel").innerHTML = `<i class="codicon codicon-chevron-${on ? "down" : "up"}"></i>`;
  $("btnMaxPanel").title = $("btnMaxPanel").ariaLabel = on ? "Riduci il pannello" : "Ingrandisci il pannello";
};

// ---------------------------------------------------------------- schede dei file: soluzione.py e i file di dati in sola lettura
let dataFiles = {}, curFile = null;
const fileModels = {};
function showFile(name) {
  if (!editor || !mainModel) return;
  if (name && !(name in dataFiles)) name = null;
  curFile = name;
  if (name) {
    const key = ch.id + "/" + name;
    if (!fileModels[key]) fileModels[key] = monaco.editor.createModel(dataFiles[name], name.endsWith(".html") ? "html" : "plaintext");
    editor.setModel(fileModels[key]);
    editor.updateOptions({ readOnly: true });
  } else if (editor.getModel() !== mainModel) {
    editor.setModel(mainModel);
    editor.updateOptions({ readOnly: isOver() });
  }
  $("tabMain").classList.toggle("on", !name);
  $("tabMain").setAttribute("aria-selected", String(!name));
  $("fileTabs").querySelectorAll(".etab").forEach(el => { el.classList.toggle("on", el.dataset.f === name); el.setAttribute("aria-selected", String(el.dataset.f === name)); });
  $("crumbFile").textContent = name || LG.file;
}
$("tabMain").onclick = () => showFile(null);
$("tabMain").onkeydown = e => e.key === "Enter" && showFile(null);

// ---------------------------------------------------------------- divisori trascinabili (consegna | editor, editor / pannello)
function sash(el, axis, cssVar, min, max, key) {
  const root = document.documentElement, saved = store.get(key);
  if (saved) root.style.setProperty(cssVar, saved + "px");
  const set = v => { v = clamp(v, min(), max()); root.style.setProperty(cssVar, v + "px"); store.set(key, v); };
  el.addEventListener("pointerdown", e => {
    e.preventDefault(); el.setPointerCapture(e.pointerId); el.classList.add("drag"); document.body.style.userSelect = "none";
    const rect = (axis === "x" ? $("wbMain") : $("wbPanel").parentElement).getBoundingClientRect();
    const move = ev => set(axis === "x" ? ev.clientX - rect.left : rect.bottom - ev.clientY);
    const up = () => { el.classList.remove("drag"); document.body.style.userSelect = ""; el.removeEventListener("pointermove", move); el.removeEventListener("pointerup", up); };
    el.addEventListener("pointermove", move); el.addEventListener("pointerup", up);
  });
  // anche da tastiera, con le frecce
  el.addEventListener("keydown", e => {
    const cur = parseInt(getComputedStyle(root).getPropertyValue(cssVar)) || 300, d = e.shiftKey ? 40 : 12;
    if (axis === "x" && (e.key === "ArrowLeft" || e.key === "ArrowRight")) { e.preventDefault(); set(cur + (e.key === "ArrowRight" ? d : -d)); }
    if (axis === "y" && (e.key === "ArrowUp" || e.key === "ArrowDown")) { e.preventDefault(); set(cur + (e.key === "ArrowUp" ? d : -d)); }
  });
}
sash($("sashSide"), "x", "--side-w", () => 240, () => innerWidth * .55, "side-w");
sash($("sashPanel"), "y", "--panel-h", () => 90, () => innerHeight * .75, "panel-h");

// Spiegazione in italiano degli errori più comuni
function spiega(r) {
  const t = r.etype, m = r.emsg || "", n = r.name;
  if (!t) return "";
  if (t === "SyntaxError" || t === "IndentationError" || t === "TabError") return `Errore di sintassi: ${r.hint || m}. Python non riesce nemmeno a leggere il programma, quindi non ne esegue nessuna riga.`;
  if (t === "NameError") return `Python non conosce il nome «${n || m}»: forse è scritto male (attenzione a maiuscole e minuscole), oppure lo usi prima di averlo definito o assegnato.`;
  if (t === "UnboundLocalError") return "Usi una variabile dentro la funzione prima di averle dato un valore: siccome più avanti la assegni, per Python è una variabile locale.";
  if (t === "TypeError") {
    if (/not callable/.test(m)) return "Stai chiamando con le parentesi () qualcosa che non è una funzione (forse una variabile con lo stesso nome di una funzione?).";
    if (/missing \d+ required positional argument/.test(m)) return "Hai chiamato la funzione con meno argomenti di quelli che richiede.";
    if (/takes \d+ positional arguments? but \d+ (were|was) given/.test(m)) return "Hai passato più argomenti di quelli che la funzione accetta (nei metodi conta anche self).";
    if (/NoneType/.test(m)) return "Uno dei valori è None: di solito è una funzione senza return, oppure il risultato di un metodo come sort() o append(), che modificano la lista e restituiscono None.";
    if (/can only concatenate|unsupported operand|must be str|can't multiply/.test(m)) return "Stai combinando valori di tipo diverso (per esempio una stringa e un numero): converti prima con str(), int() o float().";
    if (/not subscriptable/.test(m)) return "Usi le parentesi quadre [ ] su un valore che non è una lista, una stringa o un dizionario.";
    if (/not iterable/.test(m)) return "Provi a scorrere con for (o con in) qualcosa che non è una sequenza: se è un numero forse volevi range(n).";
    if (/does not support item assignment/.test(m)) return "Provi a modificare un elemento di un oggetto immutabile (stringa o tupla): devi costruirne uno nuovo.";
    if (/unhashable/.test(m)) return "Le liste (e i dizionari) non possono essere chiavi di un dizionario o elementi di un insieme: usa una tupla.";
    return "L'operazione non è permessa per questo tipo di valore.";
  }
  if (t === "IndexError") return "Hai usato un indice che non esiste: in una sequenza lunga n gli indici validi vanno da 0 a n-1 (o da -1 a -n).";
  if (t === "KeyError") return `La chiave ${m} non è nel dizionario: controlla prima con «in» oppure usa .get(chiave, valore_di_default).`;
  if (t === "ZeroDivisionError") return "Stai dividendo per zero (anche con // o %).";
  if (t === "AttributeError") return /NoneType/.test(m) ? "Il valore è None, quindi non ha metodi: probabilmente viene da una funzione senza return." : `Questo valore non ha l'attributo o il metodo «${n || ""}»: controlla il nome e il tipo del valore.`;
  if (t === "ValueError") return /invalid literal for int/.test(m) ? "int() ha ricevuto una stringa che non rappresenta un numero intero." : /not enough values|too many values/.test(m) ? "Il numero di variabili a sinistra dell'= non corrisponde al numero di valori da spacchettare." : "Il valore ha il tipo giusto ma non è accettabile per questa operazione.";
  if (t === "RecursionError") return "La funzione si richiama troppe volte: manca il caso base, oppure la chiamata ricorsiva non si avvicina mai al caso base.";
  if (t === "FileNotFoundError") return "Il file non esiste nella cartella di lavoro: controlla il nome (i file disponibili sono elencati sotto l'esercizio).";
  if (t === "InputNeiTest") return "Nei test la funzione viene chiamata con i valori già pronti nei parametri: togli input() dalla funzione e usa i parametri. input() puoi usarlo nel programma principale, fuori dalla funzione.";
  return "";
}
const lineLinks = tb => esc(tb).replace(/File &quot;soluzione\.py&quot;, line (\d+)/g, (s, n) => `File &quot;soluzione.py&quot;, <a class="lnk" href="#" data-line="${n}">line ${n}</a>`);
function errorHtml(r) {
  if (LANG !== "py") {
    const ps = (r.problems || []).filter(p => p.sev === "error");
    return ps.length ? `<div class="hintbox bad"><b>${esc(r.etype || "Errore")}</b><br>${ps.slice(0, 6).map(p => `<a class="lnk" href="#" data-line="${p.line}">Riga ${p.line}</a>: ${esc(p.msg)}`).join("<br>")}</div>`
      : `<pre class="trace">${esc(r.raw || r.error || "")}</pre>`;
  }
  const why = spiega(r);
  return `<pre class="trace">${lineLinks(r.tb || r.error || "")}</pre>` + (why ? `<div class="hintbox">${esc(why)}${r.line ? ` <a class="lnk" href="#" data-line="${r.line}">Vai alla riga ${r.line}</a>` : ""}</div>` : "");
}
function wireLinks(el) { el.querySelectorAll(".lnk").forEach(a => a.onclick = e => { e.preventDefault(); gotoLine(+a.dataset.line); }); }
function term(html, cls = "") { const d = document.createElement("div"); d.className = "tl " + cls; d.innerHTML = html; $("conOut").appendChild(d); wireLinks(d); $("conOut").scrollTop = 1e9; return d; }
const termText = (text, cls) => term(esc(text), cls);

// Output del programma in un unico blocco, come nel terminale: il testo di input() e la risposta restano sulla stessa riga
function stream() { const d = term("", "out stream"); return d; }
function streamText(el, text) { if (text) { el.append(text); $("conOut").scrollTop = 1e9; } }
// input(): campo di testo dentro il terminale, subito dopo la domanda
function askInput(el, done) {
  const f = document.createElement("input");
  f.className = "inl"; f.spellcheck = false; f.autocomplete = "off";
  el.appendChild(f); $("conIn").parentElement.classList.add("hidden"); f.focus(); $("conOut").scrollTop = 1e9;
  f.addEventListener("keydown", e => {
    if (e.key !== "Enter") return;
    e.preventDefault(); const v = f.value; f.remove(); if (LANG === "py") $("conIn").parentElement.classList.remove("hidden"); done(v);
  });
}
let runId = 0;
async function runScript() {
  if (!pyReady || busy || !st) return;
  if (LANG !== "py") return runNativo();
  showPane("term");
  $("conOut").innerHTML = ""; $("conIn").parentElement.classList.remove("hidden");
  term(`<span class="prompt-s">$</span> python soluzione.py`, "cmd");
  const files = {};
  ch.tests.forEach(t => Object.assign(files, t.files || {}));
  // il programma viene rieseguito da capo a ogni input() con le risposte già date (stesso seme casuale)
  const me = ++runId, src = getCode(), seed = Math.floor(Math.random() * 1e9), inputs = [], out = stream();
  let shown = 0;
  const step = async () => {
    busy = true; updateButtons();
    const t0 = performance.now();
    const r = await py({ kind: "script", src, files, inputs, seed }, RUN_TIMEOUT);
    busy = false; updateButtons();
    if (!r || me !== runId) return;
    const o = r.out || "";
    streamText(out, o.slice(shown)); shown = o.length;
    if (r.need_input) return askInput(out, v => { if (me === runId) { inputs.push(v); step(); } });
    if (!o) out.remove();
    if (r.error && !r.etype) return term(esc(r.error), "status bad"); // tempo scaduto
    if (r.error) {
      term(errorHtml(r), "errblock");
      term(`Il programma si è fermato per un errore${r.line ? ` alla riga ${r.line}` : ""}.`, "status bad");
      return;
    }
    if (r.exit) term(`Il programma è uscito con exit(${esc(r.exit)}).`, "status");
    if (!o && ch.fmt === "programma") term(`<b>Il programma non ha stampato niente.</b> Ricordati di usare <code>print()</code> per mostrare i risultati.`, "info");
    else if (!o) {
      const defs = (r.defs || []).filter(d => d !== "input");
      const ex = ch.tests.slice(0, 3);
      term(`<b>Il programma è terminato senza stampare niente.</b> È normale: ${defs.length ? `hai definito ${defs.map(d => `<code>${esc(d)}</code>`).join(", ")}, ma nessuno l'ha ancora chiamata.` : "non c'è nessuna print."}
        Per vedere che cosa fa, chiamala qui sotto dopo <code>&gt;&gt;&gt;</code>, oppure clicca un esempio:<div class="chipsrow">${ex.map((t, i) => `<button class="exchip" data-i="${i}">${esc(t.show)}</button>`).join("")}</div>
        <span class="dim">In alternativa aggiungi in fondo al file una riga come <code>print(${esc(ex[0] ? ex[0].code : "funzione(...)")})</code>.</span>`, "info");
      $("conOut").querySelectorAll(".exchip").forEach(b => b.onclick = () => ch.tests[+b.dataset.i].show.split("\n").forEach(l => replRun(l)));
    }
    term(`Programma terminato senza errori (${Math.round(performance.now() - t0)} ms). Le tue funzioni ora sono disponibili qui sotto.`, "status good");
  };
  await step();
}
const hist = []; let hIdx = 0, replChain = Promise.resolve();
function replRun(line) {
  // una riga alla volta, come in IDLE: l'output resta sotto il suo comando
  replChain = replChain.then(() => new Promise(done => {
    term(`<span class="prompt-s">&gt;&gt;&gt;</span> ${esc(line)}`, "cmd");
    const out = stream(), inputs = [];
    let shown = 0;
    const step = async () => {
      const r = await py({ kind: "repl", line, inputs }, RUN_TIMEOUT);
      if (!r) return done();
      const o = r.out || "";
      streamText(out, o.slice(shown)); shown = o.length;
      if (r.need_input) return askInput(out, v => { inputs.push(v); step(); });
      if (!o) out.remove();
      if (r.val != null) termText(r.val, "val");
      if (r.error) term(r.etype ? errorHtml(r) : esc(r.error), "errblock");
      done();
    };
    step();
  }));
}
$("conIn").addEventListener("keydown", e => {
  if (e.key === "ArrowUp") { hIdx = Math.max(0, hIdx - 1); $("conIn").value = hist[hIdx] || ""; e.preventDefault(); return; }
  if (e.key === "ArrowDown") { hIdx = Math.min(hist.length, hIdx + 1); $("conIn").value = hist[hIdx] || ""; e.preventDefault(); return; }
  if (e.key !== "Enter" || !pyReady) return;
  const line = $("conIn").value; $("conIn").value = "";
  if (!line.trim()) return;
  hist.push(line); hIdx = hist.length;
  replRun(line);
});
if (LANG === "py") term(`Terminale Python. Premi <b>▶ Esegui</b> (F5) per lanciare <code>soluzione.py</code>: se il programma usa <code>input()</code>, scrivi la risposta direttamente qui. Poi puoi provare le tue funzioni scrivendo qui sotto, come in IDLE.`, "info");
else introTerminale();

// esecuzione dei test
async function run(all) {
  if (!pyReady || busy || !st || isOver()) return;
  if (ch && ch.bot) return runPapillon();
  if (ch && ch.prog) return runProgetto();
  busy = true; updateButtons(); showPane("test");
  const src = getCode();
  $("paneTest").innerHTML = `<span class="dim">${all ? "Eseguo tutti i test…" : "Eseguo gli esempi…"}</span>`;
  const tests = (all ? [...ch.tests, ...ch.hidden] : ch.tests).map(t => LANG === "py" ? { ...t, ref: ch.ref } : t);
  const r = await py({ kind: "run", src, tests }, RUN_TIMEOUT);
  busy = false;
  if (!r) return updateButtons();
  if (r.metrics) showMetrics({ ...r.metrics, problems });
  let passed = r.results && r.results.every(x => x.ok);
  const missing = (ch.req || []).filter(k => r.metrics && !r.metrics.features.some(f => f.key === k));
  renderOut(r, all, missing);
  if (inProva()) {
    if (all) {
      let frac = r.results ? r.results.filter(x => x.ok).length / r.results.length : 0;
      if (missing.length) frac /= 2;
      const a = P.ans[ch.id] = P.ans[ch.id] || {};
      a.frac = Math.max(a.frac || 0, frac); a.code = src; store.set("prova", P);
      renderProvaBar(); toast(`Valutato: ${Math.round(frac * 100)}% dei test`);
    }
  } else if (all && passed && !missing.length) solve(src, r.metrics);
  else if (all && !r.results) sfx.bad(); // errore di sintassi o tempo scaduto: non conta come invio sbagliato
  else if (all) {
    st.fails++; st.attempts.push(r.results ? r.results.filter(x => x.ok).length / r.results.length : 0); saveCode();
    sfx.bad(); toast(missing.length ? "I test passano, ma la soluzione deve essere ricorsiva" : `Non ancora: −8% per questo invio (${st.fails} sbagliat${st.fails === 1 ? "o" : "i"})`, 2400);
  } else sfx[passed ? "ok" : "bad"]();
  updateButtons();
}
// dove l'output si allontana da quello atteso: prima riga diversa, con le parole diverse evidenziate
function dove(want, got) {
  if (want == null || got == null) return "";
  const W = String(want).split("\n"), G = String(got).split("\n");
  let i = 0; while (i < W.length && i < G.length && W[i] === G[i]) i++;
  const riga = W.length > 1 || G.length > 1 ? `Alla riga <span class="num">${i + 1}</span>: ` : "";
  if (i >= W.length) return `<div class="why diff">${riga}hai stampato una riga in più, <code class="got">${esc(G[i])}</code>, che non doveva esserci.</div>`;
  if (i >= G.length) return `<div class="why diff">${riga}manca la riga <code class="exp">${esc(W[i])}</code>.</div>`;
  const w = W[i], g = G[i];
  if (w.trim() === g.trim()) return `<div class="why diff">${riga}le parole sono giuste, ma ci sono spazi in più o in meno all'inizio o alla fine.</div>`;
  if (w.toLowerCase() === g.toLowerCase()) return `<div class="why diff">${riga}cambia solo qualche maiuscola o minuscola: <code class="exp">${esc(w)}</code> invece di <code class="got">${esc(g)}</code>.</div>`;
  // confronto parola per parola (le virgolette, le parentesi e le virgole contano come parole a sé)
  const tok = t => t.split(/(\s+|[\[\](){},:'"])/).filter(x => x !== "");
  const A = tok(w), B = tok(g), n = A.length, m = B.length;
  if (n * m > 40000) return "";
  const L = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let x = n - 1; x >= 0; x--) for (let y = m - 1; y >= 0; y--) L[x][y] = A[x] === B[y] ? L[x + 1][y + 1] + 1 : Math.max(L[x + 1][y], L[x][y + 1]);
  let x = 0, y = 0, ha = "", hb = "", da = "", db = "";
  const coppie = [], chiudi = () => { if (da.trim() || db.trim()) { const k = da.trim() + "\u0000" + db.trim(); if (!coppie.includes(k)) coppie.push(k); } if (da) ha += `<mark class="exp">${esc(da)}</mark>`; if (db) hb += `<mark class="got">${esc(db)}</mark>`; da = db = ""; };
  while (x < n || y < m) {
    if (x < n && y < m && A[x] === B[y]) { chiudi(); ha += esc(A[x]); hb += esc(B[y]); x++; y++; }
    else if (y < m && (x >= n || L[x][y + 1] >= L[x + 1][y])) db += B[y++];
    else da += A[x++];
  }
  chiudi();
  const frasi = coppie.slice(0, 3).map(k => { const [pa, pb] = k.split("\u0000");
    return pa && pb ? `scrivi <code class="exp">${esc(pa)}</code> al posto di <code class="got">${esc(pb)}</code>` : pa ? `manca <code class="exp">${esc(pa)}</code>` : `togli <code class="got">${esc(pb)}</code>`; });
  return `<div class="why diff">${riga ? riga : "Cosa cambiare: "}${frasi.join("; ")}.<div class="drow"><span class="k">atteso</span><code>${ha}</code></div><div class="drow"><span class="k">tuo</span><code>${hb}</code></div></div>`;
}
// l'errore più comune: print() dentro la funzione invece di return, quindi il risultato è None
function stampaNonRestituisce(x, t) {
  if (ch.fmt === "programma" || LANG !== "py" || !/\bNone\b/.test(x.got || "") || /\bNone\b/.test(t.want || "") || !(x.out || "").trim()) return "";
  // il testo che doveva restituire, senza virgolette, confrontato con quello che hai stampato
  const attesi = [...String(t.want).matchAll(/'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)"/g)].map(m => m[1] ?? m[2]);
  const stampati = x.out.replace(/\n$/, "").split("\n");
  const confronto = attesi.length && attesi.length === stampati.length && attesi.some((a, i) => a !== stampati[i])
    ? dove(attesi.join("\n"), stampati.join("\n")).replace('class="why diff"', 'class="why diff sub"') : "";
  return `<div class="hintbox bad">La tua funzione <b>stampa</b> il risultato con <code>print()</code> ma non lo <b>restituisce</b>, quindi chi la chiama riceve <code>None</code>. Usa <code>return</code> al posto di <code>print()</code>.${confronto ? "<br>E il testo è diverso da quello richiesto:" + confronto : ""}</div>`;
}
function renderOut(r, all, missing) {
  let h = "";
  if (r.error && !r.results) h += `<div class="tsum bad">Il codice non si può eseguire</div>` + errorHtml(r);
  if (missing && missing.length) h += `<div class="hintbox bad">Questa sfida chiede una soluzione ricorsiva: la tua funzione non chiama sé stessa.</div>`;
  if (r.notes && r.notes.length) h += `<div class="hintbox accept">${r.notes.map(n => "≈ " + esc(n)).join("<br>")}</div>`;
  if (r.results) {
    const vis = r.results.slice(0, ch.tests.length), hid = r.results.slice(ch.tests.length);
    const okv = vis.filter(x => x.ok).length;
    h += `<div class="tsum ${okv === vis.length ? "good" : "bad"}">${LANG === "html" || ch.dom ? "Requisiti" : "Prove"}: <span class="num">${okv}</span> su <span class="num">${vis.length}</span> ${LANG === "html" || ch.dom ? "rispettati" : "corretti"}</div>`;
    h += vis.map((x, i) => {
      const t = ch.tests[i];
      // HTML: ogni test è un requisito della consegna; si mostra che cosa ha trovato il controllo
      if (LANG === "html" || ch.dom) return `<div class="tcase ${x.ok ? "ok" : "ko"}"><div class="thead">${x.ok ? "✓" : "✗"} ${esc(t.show)}</div>${!x.ok && x.got && x.got !== "no" ? `<div class="trow"><span class="k">trovato</span><code class="got">${esc(x.got)}</code></div>` : ""}</div>`;
      const out = x.out && ch.fmt !== "programma" && LANG === "py" ? `<div class="trow"><span class="k">ha stampato</span><pre class="stdout">${esc(x.out)}</pre></div>` : "";
      if (x.ok) return `<div class="tcase ok"><div class="thead"><code>${esc(t.show)}</code> <span class="dim">→</span> <code>${esc(x.got)}</code></div>${(x.note || []).map(n => `<div class="why accept">≈ accettato: ${esc(n)}</div>`).join("")}${out}</div>`;
      return `<div class="tcase ko"><div class="thead"><code>${esc(t.show)}</code></div>
        <div class="trow"><span class="k">atteso</span><code class="exp">${esc(t.want)}</code></div>
        ${x.error ? `<div class="trow"><span class="k">errore</span><div>${errorHtml(x)}</div></div>`
          : `<div class="trow"><span class="k">ottenuto</span><code class="got">${esc(x.got)}</code></div>${stampaNonRestituisce(x, t) || (d => d || (x.why ? `<div class="why">↳ ${esc(x.why)}</div>` : ""))(dove(ch.fmt === "programma" ? t.expected : t.want, x.got))}`}
        ${out}</div>`;
    }).join("");
    if (all) {
      const okh = hid.filter(x => x.ok).length;
      h += `<div class="tsum ${okh === hid.length ? "good" : "bad"}">Test nascosti: <span class="num">${okh}</span> su <span class="num">${hid.length}</span> corretti</div><div class="boxes">${hid.map(x => `<i class="${x.ok ? "ok" : "ko"}"></i>`).join("")}</div>`;
      const bad = hid.find(x => !x.ok);
      if (bad) h += `<div class="hintbox">Un test nascosto non passa${bad.error ? ":" : bad.why ? `: ${esc(bad.why)}.` : "."} ${bad.error ? errorHtml(bad) : ""}<br><span class="dim">${LANG === "html" ? "Rileggi la consegna: ogni dettaglio (testi, attributi, valori del CSS) è un controllo." : "Pensa ai casi particolari: lista o stringa vuota, un solo elemento, numeri negativi, valori ripetuti."}</span></div>`;
    }
  }
  $("paneTest").innerHTML = h;
  wireLinks($("paneTest"));
}
function solve(src, m) {
  st.end = Date.now(); st.solved = true; st.code = src; st.metrics = m; st.attempts.push(1);
  st.result = scoreOf(ch, st.end - st.start, m, st.fails);
  const p = prog[ch.id] = prog[ch.id] || {};
  p.s = 1; p.b = Math.max(p.b || 0, st.result.total); saveProg();
  if (mode === "daily") {
    const s = loadStats();
    s.solved++; s.streak = s.last === TODAY - 1 ? s.streak + 1 : 1; s.best = Math.max(s.best, s.streak); s.last = TODAY;
    s.top = Math.max(s.top, st.result.total); s.sum += st.result.total; s.dist[band(st.result.total)]++;
    store.set("stats", s); store.set(dayKey(), st);
    setCode(src, true);
  } else store.set("code-" + ch.id, src);
  sfx.good(); updateButtons();
  toast(`Risolta: ${st.result.total} punti`, 2000);
  setTimeout(showResult, 900);
}
function giveUp() {
  st.end = Date.now(); st.gaveUp = true; st.code = getCode();
  if (mode === "daily") { const s = loadStats(); s.streak = 0; s.last = null; store.set("stats", s); store.set(dayKey(), st); openCode(ch, st); }
  showResult();
  if (mode === "practice") { st.gaveUp = false; st.end = null; const p = prog[ch.id] = prog[ch.id] || {}; p.g = 1; saveProg(); }
}
function showResult() {
  const ok = st.solved && !st.gaveUp;
  $("rTitle").textContent = ok ? (mode === "daily" ? `Risolta · sfida #${num(TODAY)}` : "Risolta") : "Soluzione di riferimento";
  if (ok) {
    const r = st.result, m = st.metrics, f = x => "×" + x.toFixed(2);
    $("rScore").innerHTML = `${r.total}<small>punti</small>`;
    $("rBrk").innerHTML = [
      ["D difficoltà", f(r.D), ch.diff], ["T tempo", f(r.T), fmt(st.end - st.start)],
      ["L lunghezza", f(r.L), `${m.tokens} token (par ${ch.par})${m.chars != null ? ` · ${m.chars} caratteri` : ""}`],
      ["S stile", f(r.S), `${m.style >= 0 ? "+" : ""}${m.style} punti stile`],
      ["E errori", f(r.E), st.fails ? `${st.fails} invi${st.fails === 1 ? "o" : "i"} fallit${st.fails === 1 ? "o" : "i"}` : "nessun invio fallito"],
    ].map(([a, b, c]) => `<tr><td>${a}</td><td>${b}</td><td>${esc(c)}</td></tr>`).join("") + `<tr><td>Totale</td><td>= ${r.total}</td><td>1000 × D × T × L × S × E</td></tr>`;
    $("rChips").innerHTML = m.features.length ? m.features.map(x => `<span class="${x.pts < 0 ? "neg" : ""}">${x.pts > 0 ? "+" : ""}${x.pts} ${esc(x.label)}</span>`).join("") : `<span>${LANG === "py" ? "Nessun costrutto premiato: prova comprehension, lambda, itertools…" : "I punti stile per ora ci sono solo in Python"}</span>`;
  } else {
    $("rScore").innerHTML = `0<small>punti</small>`;
    $("rBrk").innerHTML = `<tr><td colspan="3">${mode === "daily" ? "La serie riparte da zero. " : ""}Qui sotto c'è una soluzione di riferimento (${ch.par} token): studiala e riprova.</td></tr>`;
    $("rChips").innerHTML = "";
  }
  $("rRef").textContent = ch.ref;
  $("rRef").parentElement.open = !ok;
  $("btnShare").classList.toggle("hidden", !(ok && mode === "daily"));
  $("btnResNext").classList.toggle("hidden", mode !== "practice");
  $("resultBox").classList.remove("hidden");
}
$("btnResNext").onclick = () => { $("resultBox").classList.add("hidden"); step(1); };
$("btnRun").onclick = () => run(false);
$("btnSubmit").onclick = () => run(true);
$("btnScript").onclick = runScript;
$("btnPrev").onclick = () => step(-1);
$("btnNext").onclick = () => step(1);
$("btnReset").onclick = () => { if (st && !isOver()) { setCode(ch.starter); toast("Codice iniziale ripristinato"); } };
$("btnGive").onclick = e => {
  const b = e.currentTarget;
  // primo clic: chiede conferma accanto all'icona; secondo clic entro 3 secondi: si arrende
  if (!b.dataset.sure) { b.dataset.sure = 1; b.querySelector(".givelab").textContent = "Sicuro? Clicca di nuovo"; setTimeout(() => delete b.dataset.sure, 3000); return; }
  delete b.dataset.sure; giveUp();
};

// ---------------------------------------------------------------- vista QUIZ
function openQuiz(c) {
  ch = c; st = null;
  show("vQuiz", inProva() ? "prova" : c.botq ? "papillon" : "list");
  renderProvaBar();
  $("qSub").innerHTML = inProva() ? `Prova a tempo · domanda <span class="num">${P.cur + 1}/${P.ids.length}</span>` : c.botq ? `Quiz Papillon · <span class="num">${ctx.idx + 1}/${ctx.list.length}</span>` : `${c.ch === 13 ? "Sfide extra" : `Cap. ${c.ch} · ${esc(CHAPTERS[c.ch])}`} · quiz <span class="num">${ctx.idx + 1}/${ctx.list.length}</span>`;
  $("qTitle").textContent = c.title;
  $("qTags").innerHTML = c.botq ? `<span class="tag ch">Papillon</span><span class="tag fmt">domanda di prova</span>` : chTag(c) + diffTag(c);
  $("qBack").classList.toggle("hidden", inProva());
  $("qBack").textContent = ctx.back === "corso" ? "Corso video" : ctx.back === "papillon" ? "Esami Papillon" : "Allenamento";
  $("qText").innerHTML = c.text + (inProva() ? "" : `<div class="muted" style="font-size:13px;margin-top:6px">${videoLink(c).replace("<br>", "")}</div>` + novitaHtml(c, true));
  wireVideoLinks($("qText"));
  $("qText").querySelectorAll(".nvlink").forEach(a => a.onclick = e => { e.preventDefault(); goImpara(a.dataset.id); });
  $("qSnip").classList.toggle("hidden", !c.snippet);
  if (c.snippet) { $("qSnip").textContent = c.snippet; editorReady.then(() => monaco.editor.colorize(c.snippet, LG.monaco, { tabSize: 4 }).then(html => { if (ch === c) $("qSnip").innerHTML = html; })); }
  $("qExplain").classList.add("hidden");
  const L = "abcd";
  const codice = o => /\n|^(def|class|if|print|s = |idx1)\b/.test(o);
  $("qOpts").innerHTML = c.options.map((o, i) => `<button class="opt${codice(o) ? " code" : ""}" data-i="${i}"><b>${L[i]})</b>${codice(o) ? `<pre>${esc(o)}</pre>` : esc(o)}</button>`).join("");
  $("qOpts").querySelectorAll(".opt").forEach(b => b.onclick = () => answer(+b.dataset.i));
  const prev = inProva() ? P.ans[c.id] : null;
  if (prev && prev.choice != null) reveal(prev.choice, P.done);
}
// ---------------------------------------------------------------- vista CHE COSA STAMPA: si scrive l'output a mano
const normOut = s => s.replace(/\r/g, "").split("\n").map(l => l.replace(/\s+$/, "")).join("\n").replace(/\n+$/, "").replace(/^\n+/, "");
function openOutput(c) {
  ch = c; st = null;
  show("vQuiz", inProva() ? "prova" : "list");
  renderProvaBar();
  $("qSub").innerHTML = inProva() ? `Prova a tempo · domanda <span class="num">${P.cur + 1}/${P.ids.length}</span>` : `${c.ch === 13 ? "Sfide extra" : `Cap. ${c.ch} · ${esc(CHAPTERS[c.ch])}`} · <span class="num">${ctx.idx + 1}/${ctx.list.length}</span>`;
  $("qTitle").textContent = c.title;
  $("qTags").innerHTML = chTag(c) + diffTag(c) + `<span class="tag fmt">Che cosa stampa</span>`;
  $("qBack").classList.toggle("hidden", inProva());
  $("qBack").textContent = ctx.back === "corso" ? "Corso video" : "Allenamento";
  $("qText").innerHTML = c.text + (inProva() ? "" : novitaHtml(c, true));
  $("qSnip").classList.remove("hidden");
  $("qSnip").textContent = c.snippet;
  editorReady.then(() => monaco.editor.colorize(c.snippet, LG.monaco, { tabSize: 4 }).then(html => { if (ch === c) $("qSnip").innerHTML = html; }));
  $("qExplain").classList.add("hidden");
  const righe = c.answer.split("\n").length;
  $("qOpts").innerHTML = `<label class="outlab" for="outAns">L'output, riga per riga</label><textarea id="outAns" class="outans" rows="${Math.max(2, righe + 1)}" spellcheck="false" autocomplete="off" placeholder="Scrivi qui quello che stampa…"></textarea>
    <div class="row"><button class="btn primary" id="outCheck">Verifica</button>${inProva() ? "" : '<button class="btn" id="outShow">Mostra la soluzione</button>'}</div>`;
  const prev = inProva() ? P.ans[c.id] : null;
  if (prev && prev.choice != null) $("outAns").value = prev.choice;
  $("outAns").addEventListener("keydown", e => { if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) $("outCheck").click(); });
  $("outCheck").onclick = () => checkOutput(c, false);
  if ($("outShow")) $("outShow").onclick = () => checkOutput(c, true);
  if (inProva() && P.done) checkOutput(c, true);
  else $("outAns").focus();
}
function checkOutput(c, arreso) {
  const mio = normOut($("outAns").value), giusto = normOut(c.answer), ok = !arreso && mio === giusto;
  if (inProva()) {
    if (!P.done && !arreso) { P.ans[c.id] = { choice: $("outAns").value, ok }; store.set("prova", P); renderProvaBar(); toast("Risposta salvata"); }
    if (!P.done) return;
  } else {
    const p = prog[c.id] = prog[c.id] || {};
    if (p.q === undefined) p.q = ok ? 1 : 0;
    if (ok) p.s = 1;
    if (arreso) p.g = 1;
    saveProg();
    sfx[ok ? "good" : "bad"]();
  }
  let h;
  if (ok) h = `<b class="good">Giusto.</b> ${c.explain}`;
  else {
    const a = mio.split("\n"), b = giusto.split("\n");
    const i = b.findIndex((x, k) => x !== a[k]);
    const dove = arreso ? "" : i >= 0 ? `La riga ${i + 1} dovrebbe essere <code>${esc(b[i])}</code>${a[i] != null ? `, tu hai scritto <code>${esc(a[i])}</code>` : ""}. ` : "Ci sono righe in più. ";
    h = `<b class="${arreso ? "" : "bad"}">${arreso ? "La soluzione." : "Non ancora."}</b> ${dove}${arreso || (inProva() && P.done) ? `<pre class="refcode">${esc(c.answer)}</pre>${c.explain}` : "Riprova, oppure guarda la soluzione."}`;
  }
  $("qExplain").innerHTML = h;
  $("qExplain").classList.remove("hidden");
}

function answer(i) {
  const c = ch;
  if (inProva()) {
    if (P.done) return;
    P.ans[c.id] = { choice: i, ok: i === c.answer }; store.set("prova", P);
    reveal(i, false); renderProvaBar();
    setTimeout(() => P.cur < P.ids.length - 1 && step(1), 350);
    return;
  }
  const p = prog[c.id] = prog[c.id] || {};
  if (p.q === undefined) p.q = i === c.answer ? 1 : 0;
  if (i === c.answer) p.s = 1;
  saveProg();
  sfx[i === c.answer ? "good" : "bad"]();
  reveal(i, true);
}
function reveal(i, full) {
  const c = ch;
  $("qOpts").querySelectorAll(".opt").forEach((b, j) => {
    b.disabled = true;
    if (full) { b.classList.toggle("right", j === c.answer); b.classList.toggle("wrong", j === i && i !== c.answer); }
    else b.classList.toggle("sel", j === i);
  });
  if (full) {
    $("qExplain").innerHTML = `<b class="${i === c.answer ? "good" : "bad"}">${i === c.answer ? "Giusto." : "Sbagliato."}</b> ${c.explain}`;
    $("qExplain").classList.remove("hidden");
  }
}
$("qPrev").onclick = () => step(-1);
$("qNext").onclick = () => step(1);
document.addEventListener("keydown", e => {
  if ($("vQuiz").classList.contains("hidden") || document.querySelector(".modal:not(.hidden)") || e.metaKey || e.ctrlKey || e.target.closest("textarea, input")) return;
  const i = "abcd1234".indexOf(e.key.toLowerCase()) % 4;
  if ("abcd1234".includes(e.key.toLowerCase()) && e.key.length === 1) { const b = $("qOpts").querySelectorAll(".opt")[i]; if (b && !b.disabled) b.click(); }
  if (e.key === "Enter" || e.key === "ArrowRight") step(1);
  if (e.key === "ArrowLeft") step(-1);
});

// ---------------------------------------------------------------- PROVA A TEMPO
$("pCh").innerHTML = `<option value="">Tutti i capitoli</option>` + CHS.filter(n => n !== 13).map(n => `<option value="${n}">Fino al cap. ${n} — ${esc(CHAPTERS[n])}</option>`).join("");
function renderProvaSetup() {
  $("btnProvaResume").classList.toggle("hidden", !(P && !P.done));
  const h = store.get("prove", []);
  $("provaHist").innerHTML = h.length ? h.slice().reverse().slice(0, 12).map(p => `<div><span>${new Date(p.date).toLocaleString("it-IT", { dateStyle: "short", timeStyle: "short" })} · ${p.code} esercizi + ${p.quiz} domande · ${fmt(p.used)}</span><b>${p.pct}%</b></div>`).join("")
    : `<div class="empty">Ancora nessuna prova: qui compariranno data, composizione, tempo usato e risultato.</div>`;
}
$("btnProvaStart").onclick = () => {
  const nc = +$("pCode").value, nq = +$("pQuiz").value, lvl = $("pLevel").value, maxCh = +$("pCh").value || 12;
  const r = Math.random, pick = (arr, n) => shuffle(arr, r).slice(0, n);
  const okCh = c => c.ch <= maxCh && c.ch !== 13;
  let code;
  if (lvl === "boss") code = pick(CODE.filter(c => c.diff === "boss" && okCh(c)), nc);
  else if (lvl === "soft") code = pick(CODE.filter(c => (c.diff === "facile" || c.diff === "medio") && okCh(c)), nc);
  else {
    const boss = pick(CODE.filter(c => c.diff === "boss" && okCh(c)), 1);
    code = boss.concat(pick(CODE.filter(c => (c.diff === "medio" || c.diff === "difficile") && okCh(c)), nc - boss.length));
  }
  const quiz = pick(QUIZ.filter(okCh), nq);
  if (!code.length) return toast("Nessun esercizio con questi filtri");
  P = { ids: [...code, ...quiz].map(c => c.id), start: Date.now(), min: +$("pTime").value, ans: {}, cur: 0, done: false };
  store.set("prova", P); sfx.good();
  openProvaItem(0);
};
$("btnProvaResume").onclick = () => openProvaItem(P.cur || 0);
function openProvaItem(i) {
  mode = "prova"; P.cur = i; store.set("prova", P);
  ctx = { list: P.ids, idx: i };
  openItem(P.ids[i], ctx);
}
function renderProvaBar() {
  const on = inProva() && P;
  ["provaBar1", "provaBar2"].forEach(id => {
    const el = $(id); el.classList.toggle("hidden", !on);
    if (!on) return;
    el.innerHTML = P.ids.map((id, i) => {
      const c = BYID[id], a = P.ans[id];
      let cls = "";
      if (c.kind === "code" && a && a.frac != null) cls = a.frac === 1 ? "full" : a.frac > 0 ? "part" : "ko";
      if (c.kind !== "code" && a && a.choice != null) cls = P.done ? (a.ok ? "full" : "ko") : "done";
      return `<button class="pill ${cls} ${i === P.cur ? "cur" : ""}" data-i="${i}" title="${esc(c.title)}" aria-label="${c.kind !== "code" ? "Domanda" : "Esercizio"} ${i + 1}">${c.kind !== "code" ? "Q" : "E"}${i + 1}</button>`;
    }).join("") + (P.done ? `<span class="clock">Prova consegnata · ${P.pct}%</span><button class="btn small" data-x="out">Esci</button>`
      : `<span class="clock">Mancano ${fmt(P.start + P.min * 60000 - Date.now())}</span><button class="btn small primary" data-x="end">Consegna</button>`);
    el.querySelectorAll(".pill").forEach(b => b.onclick = () => openProvaItem(+b.dataset.i));
    const x = el.querySelector("[data-x]");
    x.onclick = () => x.dataset.x === "end" ? (confirm("Consegnare la prova adesso?") && finishProva(false)) : (mode = "provaSetup", renderProvaSetup(), show("vProva", "prova"));
  });
}
function finishProva(timeUp) {
  if (!P || P.done) return;
  P.done = true; P.end = Math.min(Date.now(), P.start + P.min * 60000);
  let got = 0, max = 0;
  const rows = P.ids.map((id, i) => {
    const c = BYID[id], a = P.ans[id] || {};
    const w = c.kind === "code" ? 10 : 2, v = c.kind === "code" ? w * (a.frac || 0) : (a.ok ? w : 0);
    got += v; max += w;
    return { i, c, v, w };
  });
  P.pct = Math.round(got / max * 100);
  store.set("prova", P);
  const h = store.get("prove", []);
  h.push({ date: Date.now(), pct: P.pct, code: P.ids.filter(id => BYID[id].kind === "code").length, quiz: P.ids.filter(id => BYID[id].kind !== "code").length, used: P.end - P.start });
  store.set("prove", h);
  // anche i progressi dell'allenamento tengono conto della prova
  P.ids.forEach(id => { const a = P.ans[id]; if (!a) return; const p = prog[id] = prog[id] || {};
    if (BYID[id].kind === "code" && a.frac === 1) p.s = 1;
    if (BYID[id].kind !== "code") { if (p.q === undefined) p.q = a.ok ? 1 : 0; if (a.ok) p.s = 1; } });
  saveProg();
  $("prScore").innerHTML = `${P.pct}%<small>${Math.round(got * 10) / 10} su ${max} punti</small>`;
  $("prInfo").textContent = (timeUp ? "Tempo scaduto! " : "") + `Tempo usato: ${fmt(P.end - P.start)} su ${P.min} minuti.`;
  $("prTable").innerHTML = rows.map(({ i, c, v, w }) => `<tr data-i="${i}" style="cursor:pointer"><td>${i + 1}. ${esc(c.title)} <span class="meta">${c.kind !== "code" ? FMT[c.fmt].toLowerCase() : ""}</span> ${diffTag(c)}</td><td>${Math.round(v * 10) / 10}/${w}</td><td>${c.kind === "code" ? Math.round(((P.ans[c.id] || {}).frac || 0) * 100) + "% test" : (P.ans[c.id] ? (P.ans[c.id].ok ? "giusta" : "sbagliata") : "senza risposta")}</td></tr>`).join("");
  $("prTable").querySelectorAll("tr").forEach(tr => tr.onclick = () => { $("provaBox").classList.add("hidden"); openProvaItem(+tr.dataset.i); });
  $("provaBox").classList.remove("hidden");
  sfx[P.pct >= 60 ? "good" : "bad"]();
  if (inProva()) openProvaItem(P.cur);
}

// ---------------------------------------------------------------- statistiche e condivisione
function shareText() {
  const d = loadDaily();
  if (!d || !d.solved) return null;
  const c = BYID[d.id], r = d.result, m = d.metrics;
  // testo da incollare in chat (stile Wordle): qui le emoji sono il contenuto, non l'interfaccia. taste-skill-ignore
  const rows = d.attempts.map(a => a === 1 ? "🟩" : a > 0.5 ? "🟨" : "🟥").join(""); // taste-skill-ignore
  return `🐍 PYTHONLE #${num(TODAY)} · ${c.title} (${c.diff})\n⏱ ${fmt(d.end - d.start)} · 🔤 ${m.tokens} token (par ${c.par}) · ✨ stile ${m.style >= 0 ? "+" : ""}${m.style}\n${rows}\n⭐ ${r.total} punti`; // taste-skill-ignore
}
function share() {
  const t = shareText();
  if (!t) return toast("Risolvi la sfida del giorno per condividerla");
  navigator.clipboard?.writeText(t).then(() => toast("Copiato!"), () => toast("Non riesco a copiare"));
}
function showStats() {
  const s = loadStats();
  $("statsNums").innerHTML = [[s.played, "Giocate"], [s.played ? Math.round(s.solved / s.played * 100) + "%" : "0%", "Risolte"], [curStreak(s), "Serie"], [s.best, "Record serie"]].map(([v, l]) => `<div><b>${v}</b><span>${l}</span></div>`).join("");
  $("statsNums2").innerHTML = [[s.top, "Miglior punteggio"], [s.solved ? Math.round(s.sum / s.solved) : 0, "Media punti"]].map(([v, l]) => `<div><b>${v}</b><span>${l}</span></div>`).join("");
  const d = loadDaily(), mine = d && d.solved ? band(d.result.total) : -1, mx = Math.max(1, ...s.dist);
  $("dist").innerHTML = s.dist.map((n, i) => `<div><span>${BANDS[i][1]}</span><i class="${i === mine ? "me" : ""}" style="width:${Math.max(8, n / mx * 100)}%">${n}</i></div>`).join("");
  const y = dailyChallenge(TODAY - 1);
  $("yTitle").textContent = `Sfida di ieri (#${num(TODAY - 1)}, ${y.title}): soluzione`;
  $("yCode").textContent = y.ref;
  $("btnShare2").classList.toggle("hidden", !shareText());
  const tick = () => { const now = new Date(), next = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1); $("nextIn").textContent = `Prossima sfida tra ${fmt(next - now)}`; };
  tick(); clearInterval(showStats.t); showStats.t = setInterval(tick, 1000);
  $("statsBox").classList.remove("hidden");
}
$("btnShare").onclick = share; $("btnShare2").onclick = share;
$("btnHelp").onclick = () => $("help").classList.remove("hidden");
$("btnStats").onclick = showStats;
document.querySelectorAll("[data-close]").forEach(b => b.onclick = () => b.closest(".modal").classList.add("hidden"));
document.querySelectorAll(".modal").forEach(m => m.addEventListener("click", e => { if (e.target === m) m.classList.add("hidden"); }));
document.addEventListener("keydown", e => { if (e.key === "F5" && !$("vCode").classList.contains("hidden")) { e.preventDefault(); runScript(); } });
document.addEventListener("keydown", e => { if (e.key === "Escape") document.querySelectorAll(".modal").forEach(m => m.classList.add("hidden")); });

// ---------------------------------------------------------------- avvio
startWorker();
if (P && !P.done && Date.now() > P.start + P.min * 60000) { mode = "prova"; finishProva(true); mode = "home"; }
// apre la schermata indicata dall'indirizzo (#allenamento, #corso, #prova, #esercizio/<id>)
function route() {
  const [k, id] = location.hash.slice(1).split("/");
  if (k === "allenamento") goList();
  else if (k === "corso") goCorso();
  else if (k === "prova") document.querySelector('#tabs [data-view="prova"]').click();
  else if (k === "papillon" && ESAMI.length) goPapillon();
  else if (k === "impara") goImpara(id);
  else if (k === "programmi") goProgrammi();
  else if (k === "esercizio" && BYID[id]) { const list = filtered().map(c => c.id); const i = list.indexOf(id); openItem(id, i >= 0 ? { list, idx: i } : { list: [id], idx: 0 }); }
  else goHome();
}
route();
$("btnHow").onclick = () => $("help").classList.remove("hidden");
$("btnTheme").setAttribute("aria-pressed", String(isDark()));
$("btnTheme").onclick = () => {
  const t = isDark() ? "light" : "dark";
  document.documentElement.dataset.theme = t; store.set("theme2", t); applyTheme();
  $("btnTheme").setAttribute("aria-pressed", String(t === "dark"));
};
