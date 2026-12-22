// PYTHONLE — il motore di Javale: esegue il JavaScript di chi risolve gli esercizi.
// Lo stesso file gira in tre posti: nel Web Worker del sito (js-worker.js), nell'iframe delle pagine con il DOM
// e in Node durante il build (tools/lingue/verifica_js.cjs), così i risultati attesi sono quelli che vede il sito.
// - console.log scrive in un buffer con un formato fisso; prompt() legge dalle righe del test
// - setTimeout e setInterval: nei test il tempo è virtuale (nessuna attesa vera, ordine esatto); nel terminale è reale
// - Math.random ha un seme e Date parte da un'ora data: rieseguendo con le stesse risposte il programma fa le stesse cose
(function (G) {
  const FINE = { fine: true }, MAX_OUT = 64000, MAX_TIMER = 3000;
  const nativoTimeout = G.setTimeout, D0 = G.Date, canale = typeof MessageChannel !== "undefined" ? MessageChannel : null;

  // il formato di console.log, simile alla console del browser
  function formatta(v, prof = 0, visti = []) {
    if (typeof v === "string") return prof ? "'" + v + "'" : v;
    if (v === null) return "null";
    if (v === undefined) return "undefined";
    if (typeof v === "number") return Object.is(v, -0) ? "-0" : String(v);
    if (typeof v === "bigint") return v + "n";
    if (typeof v === "symbol" || typeof v === "boolean") return String(v);
    if (typeof v === "function") return /^class\b/.test(Function.prototype.toString.call(v)) ? `[class ${v.name}]` : `[Function: ${v.name || "(anonima)"}]`;
    if (visti.includes(v)) return "[Circular]";
    if (v instanceof D0) return isNaN(v) ? "Invalid Date" : v.toString();
    if (v instanceof Error || (v && typeof v.message === "string" && typeof v.name === "string" && typeof v.stack === "string")) return `${v.name}: ${v.message}`;
    if (v instanceof RegExp) return String(v);
    if (typeof v.nodeType === "number" && typeof v.nodeName === "string") return `<${v.nodeName.toLowerCase()}>`;
    if (prof > 4) return Array.isArray(v) ? "[Array]" : "[Object]";
    const dentro = [...visti, v], f = x => formatta(x, prof + 1, dentro);
    if (Array.isArray(v)) return "[" + v.map(f).join(", ") + "]";
    if (v instanceof Map) return `Map(${v.size}) {` + [...v].map(([a, b]) => f(a) + " => " + f(b)).join(", ") + "}";
    if (v instanceof Set) return `Set(${v.size}) {` + [...v].map(f).join(", ") + "}";
    if (typeof Promise !== "undefined" && v instanceof Promise) return "Promise {…}";
    const c = v.constructor && v.constructor.name, tipo = c && c !== "Object" ? c + " " : "";
    return tipo + "{" + Object.keys(v).map(k => (/^[A-Za-z_$][\w$]*$/.test(k) ? k : "'" + k + "'") + ": " + f(v[k])).join(", ") + "}";
  }

  function seme(s) { // mulberry32
    let a = s >>> 0;
    return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }

  // gli errori più comuni, spiegati in italiano (il testo originale resta tra parentesi)
  const TRAD = [
    [/^(.+) is not defined$/, "«$1» non è definita: dichiarala con let o const prima di usarla (o controlla come è scritta)"],
    [/^(.+) is not a function$/, "«$1» non è una funzione: controlla il nome e che cosa contiene"],
    [/^(.+) is not a constructor$/, "«$1» non si può usare con new"],
    [/^(.+) is not iterable$/, "«$1» non si può scorrere: serve un array, una stringa o simili"],
    [/^Cannot read properties of (undefined|null) \(reading '(.+)'\)$/, "stai leggendo «$2» da un valore $1"],
    [/^Cannot set properties of (undefined|null) \(setting '(.+)'\)$/, "stai scrivendo «$2» su un valore $1"],
    [/^Assignment to constant variable\.?$/, "non puoi riassegnare una variabile const: usa let se deve cambiare"],
    [/^Cannot access '(.+)' before initialization$/, "«$1» è usata prima della riga in cui è dichiarata"],
    [/^Maximum call stack size exceeded$/, "troppe chiamate una dentro l'altra: la ricorsione non si ferma mai?"],
    [/^Invalid array length$/, "la lunghezza dell'array non è valida"],
    [/^Class constructor (.+) cannot be invoked without 'new'$/, "la classe «$1» si crea con new"],
    [/^Must call super constructor.*$/, "nel costruttore di una sottoclasse devi chiamare super() prima di usare this"],
  ];
  function traduci(msg) {
    for (const [re, it] of TRAD) if (re.test(msg)) return msg.replace(re, it) + ` (${msg})`;
    return msg;
  }
  function errore(e) {
    if (!e || typeof e !== "object" || !("message" in e)) return { etype: "Errore", error: "il programma ha lanciato: " + formatta(e), line: null };
    const m = /main\.js:(\d+)(?::(\d+))?/.exec(String(e.stack || "")), etype = e.name || "Errore";
    return { etype, error: traduci(String(e.message)), line: m ? +m[1] : null, col: m && m[2] ? +m[2] : 1 };
  }

  // Esegue src. Opzioni: stdin (righe per prompt), interattivo (si ferma quando mancano righe), virtuale (timer senza attese),
  // seme, ora (Date.now iniziale), rete ({url: dati} per un fetch finto), tick (attesa fornita da chi ospita), emetti (testo appena stampato).
  // Risponde con { out, state: "done" | "input", error, etype, line }.
  G.pylEsegui = async function (src, o = {}) {
    let out = "", finito = false, usati = 0, errato = null, stato = "done", ora = 0, seq = 1, coda = [], volanti = 0, tsu = 0;
    const stdin = o.stdin || [], virtuale = o.virtuale !== false, base = o.ora != null ? o.ora : D0.now();
    const emetti = o.emetti || (() => {});
    const scrivi = t => {
      if (finito) return;
      if (out.length + t.length > MAX_OUT) { errato = errato || { etype: "Errore", error: "il programma stampa troppo: ciclo infinito?", line: null }; finito = true; throw FINE; }
      out += t; emetti(t);
    };
    const riga = (...a) => scrivi(a.map(x => formatta(x)).join(" ") + "\n");
    G.console = { log: riga, info: riga, debug: riga, warn: riga, error: riga, table: riga, dir: riga, group: riga, groupEnd() {}, clear() {}, time() {}, timeEnd() {}, assert(c, ...a) { if (!c) riga(...a); } };
    G.alert = m => riga(m == null ? "" : m);
    G.confirm = () => true;
    G.prompt = msg => {
      if (o.interattivo && msg != null) scrivi(String(msg) + (/\s$/.test(String(msg)) ? "" : " "));
      if (usati < stdin.length) return String(stdin[usati++]);
      if (o.interattivo) { stato = "input"; finito = true; throw FINE; }
      errato = { etype: "Input", error: "il programma chiede con prompt() più valori di quelli previsti da questo test", line: null };
      finito = true;
      throw FINE;
    };
    Math.random = seme(o.seme == null ? 12345 : o.seme);
    class Data extends D0 { constructor(...a) { if (a.length) super(...a); else super(base + ora); } static now() { return base + ora; } }
    G.Date = Data;
    const metti = (f, ms, a, ripeti) => { const id = seq++, d = Math.max(0, +ms || 0); coda.push({ id, f, a, t: ora + d, n: id, rep: ripeti ? Math.max(1, d) : 0 }); return id; };
    G.setTimeout = (f, ms, ...a) => metti(f, ms, a, false);
    G.setInterval = (f, ms, ...a) => metti(f, ms, a, true);
    G.clearTimeout = G.clearInterval = id => { coda = coda.filter(x => x.id !== id); };
    if (o.rete) {
      G.fetch = async url => {
        const u = String(url);
        const dati = Object.prototype.hasOwnProperty.call(o.rete, u) ? o.rete[u] : undefined;
        if (dati === undefined) return { ok: false, status: 404, statusText: "Not Found", json: async () => { throw new SyntaxError("Unexpected token N in JSON at position 0"); }, text: async () => "Not Found" };
        return { ok: true, status: 200, statusText: "OK", json: async () => JSON.parse(JSON.stringify(dati)), text: async () => JSON.stringify(dati) };
      };
    } else if (typeof G.fetch === "function") {
      const vero = G.__pylFetch = G.__pylFetch || G.fetch;
      G.fetch = (...a) => { volanti++; return vero(...a).finally(() => { volanti--; }); };
    }
    const tick = o.tick || (ms => new Promise(r => {
      if (ms > 0 || !canale) return nativoTimeout(r, ms);
      const c = new canale(); c.port1.onmessage = () => { c.port1.close(); r(); }; c.port2.postMessage(0);
    }));
    G.__pylRifiuto = e => { if (e !== FINE && !errato) { errato = errore(e); finito = true; } };

    const prova = f => { try { f(); } catch (e) { if (e !== FINE && !errato) { errato = errore(e); finito = true; } } };
    prova(() => { (0, eval)(src + "\n//# sourceURL=main.js"); });
    // i timer: il prossimo che scade, in ordine di tempo, con le promesse lasciate finire fra uno e l'altro
    const giri = async () => {
      let n = 0;
      while (!finito) {
        await tick(0);
        if (finito) break;
        if (!coda.length) {
          if (volanti) { await tick(20); continue; }
          await tick(0);
          if (!coda.length && !volanti) break;
          continue;
        }
        coda.sort((a, b) => a.t - b.t || a.n - b.n);
        const x = coda.shift();
        if (!virtuale && x.t > ora) await tick(x.t - ora);
        ora = x.t;
        if (x.rep) { x.t = ora + x.rep; x.n = seq++; coda.push(x); }
        if (++n > MAX_TIMER) { errato = { etype: "Errore", error: "un timer non si ferma mai: manca clearInterval?", line: null }; finito = true; break; }
        prova(() => { if (typeof x.f === "function") x.f(...x.a); });
      }
    };
    await giri();
    G.__pylGiri = giri;
    return { out, state: stato, ...(errato || {}) };
  };

  // Il confronto tollerante dell'output, come confronta_output in harness.py
  const righe = s => s.trim().split(/\r?\n/).filter(r => r.trim()).map(r => r.trim().split(/\s+/).join(" "));
  const parole = s => s.toLowerCase().match(/-?\d+(?:[.,]\d+)?|\p{L}+/gu) || [];
  const num = x => { const n = Number(x.replace(",", ".")); return x.trim() === "" || isNaN(n) ? null : n; };
  const sottoseq = (p, g, u) => { let i = 0; for (const x of g) if (i < p.length && u(p[i], x)) i++; return i === p.length; };
  const tokUguali = (e, g) => {
    const a = num(e), b = num(g);
    if (a !== null && b !== null) {
      const t = e.replace(",", "."), dec = t.includes(".") ? t.split(".")[1].length : 0, f = 10 ** dec;
      return Math.abs(Math.round(b * f) / f - a) < 1e-9 || Math.abs(a - b) <= 1e-6 * Math.max(1, Math.abs(a));
    }
    return e === g;
  };
  G.pylConfronta = function (got, exp) {
    const g = righe(got), e = righe(exp), gl = g.map(x => x.toLowerCase()), el = e.map(x => x.toLowerCase());
    if (g.join("\n") === e.join("\n")) return [true, null];
    if (gl.join("\n") === el.join("\n")) return [true, "maiuscole e minuscole diverse dal testo: va bene lo stesso"];
    if (e.length && sottoseq(el, gl, (a, b) => a === b)) return [true, "hai stampato anche altre righe: va bene lo stesso"];
    const pe = parole(exp), pg = parole(got);
    if (pe.length && sottoseq(pe, pg, tokUguali)) return [true, "i valori sono giusti, ma il testo intorno è scritto in modo diverso: va bene lo stesso"];
    if (!g.length) return [false, "il programma non ha stampato niente"];
    for (let i = 0; i < Math.min(e.length, g.length); i++) if (el[i] !== gl[i]) return [false, `la riga ${i + 1} dovrebbe essere '${e[i]}', invece è '${g[i]}'`];
    return [false, g.length < e.length ? `mancano delle righe: dovrebbero essere ${e.length}, ne hai stampate ${g.length}` : `ci sono righe in più: dovrebbero essere ${e.length}, ne hai stampate ${g.length}`];
  };

  // ---- pagine con il DOM: lo script gira in un iframe, che può bloccare il sito se ha un ciclo infinito.
  // Per questo ogni while e for riceve un controllo del tempo nella condizione; le righe non cambiano.
  G.pylGuardia = function (s) {
    const ins = [], n = s.length;
    let prec = "";
    const salta = i => { // salta stringhe e commenti: risponde con la posizione dopo, o -1 se a i non ce n'è
      const c = s[i];
      if (c === "/" && s[i + 1] === "/") { while (i < n && s[i] !== "\n") i++; return i; }
      if (c === "/" && s[i + 1] === "*") { const e = s.indexOf("*/", i + 2); return e < 0 ? n : e + 2; }
      if (c === '"' || c === "'") { i++; while (i < n && s[i] !== c && s[i] !== "\n") i += s[i] === "\\" ? 2 : 1; return i + 1; }
      if (c === "`") {
        i++;
        while (i < n && s[i] !== "`") {
          if (s[i] === "\\") { i += 2; continue; }
          if (s[i] === "$" && s[i + 1] === "{") { let d = 1; i += 2; while (i < n && d) { const k = salta(i); if (k > 0) { i = k; continue; } if (s[i] === "{") d++; else if (s[i] === "}") d--; i++; } continue; }
          i++;
        }
        return i + 1;
      }
      if (c === "/" && /^$|[(,=:\[!&|?{};+\-*%<>~^]$/.test(prec)) { // un'espressione regolare
        let cl = false; i++;
        while (i < n && s[i] !== "\n" && (cl || s[i] !== "/")) { if (s[i] === "\\") i++; else if (s[i] === "[") cl = true; else if (s[i] === "]") cl = false; i++; }
        return i + 1;
      }
      return -1;
    };
    const chiusa = a => { // da una parentesi aperta: la chiusa corrispondente e i ; al primo livello
      let d = 0, i = a; const pv = [];
      while (i < n) {
        const k = salta(i);
        if (k > 0) { i = k; continue; }
        if (s[i] === "(" || s[i] === "[" || s[i] === "{") d++;
        else if (s[i] === ")" || s[i] === "]" || s[i] === "}") { d--; if (!d) return { fine: i, pv }; }
        else if (s[i] === ";" && d === 1) pv.push(i);
        prec = s[i]; i++;
      }
      return null;
    };
    let i = 0;
    while (i < n) {
      const k = salta(i);
      if (k > 0) { i = k; continue; }
      const m = /^[A-Za-z_$][\w$]*/.exec(s.slice(i, i + 40));
      if (m) {
        const w = m[0], dopo = i + w.length, pr = i ? s[i - 1] : "";
        if ((w === "while" || w === "for") && pr !== ".") {
          let a = dopo;
          while (a < n && /\s/.test(s[a])) a++;
          if (s[a] === "(") {
            const salvo = prec, c = chiusa(a);
            prec = salvo;
            if (c && w === "while") ins.push([a + 1, "__g()&&("], [c.fine, ")"]);
            else if (c && c.pv.length === 2) {
              const vuota = !s.slice(c.pv[0] + 1, c.pv[1]).trim();
              ins.push(vuota ? [c.pv[0] + 1, "__g()"] : [c.pv[0] + 1, "__g()&&("]);
              if (!vuota) ins.push([c.pv[1], ")"]);
            }
          }
        }
        prec = w; i = dopo;
        continue;
      }
      if (!/\s/.test(s[i])) prec = s[i];
      i++;
    }
    ins.sort((a, b) => b[0] - a[0]);
    let r = s;
    for (const [p, t] of ins) r = r.slice(0, p) + t + r.slice(p);
    return r;
  };
  // il controllo del tempo: al massimo un secondo e mezzo per ogni pezzo di codice (l'avvio, un clic…)
  G.pylControllo = function () {
    let c = 0, t0 = 0, attivo = false;
    G.__g = () => {
      if (!attivo) { attivo = true; t0 = D0.now(); Promise.resolve().then(() => { attivo = false; }); }
      if (!(++c & 1023) && D0.now() - t0 > 1500) throw new Error("tempo scaduto: ciclo infinito?");
      return true;
    };
  };

  // Dentro l'iframe: esegue lo script e, nei test, controlla le richieste con questi aiuti
  function aiuti(d) {
    const q = s => d.querySelector(s), qa = s => [...d.querySelectorAll(s)];
    const evento = (e, tipo, init) => e.dispatchEvent(new (tipo.startsWith("key") ? KeyboardEvent : MouseEvent)(tipo, { bubbles: true, cancelable: true, ...init }));
    return {
      q, qa, d, has: s => !!q(s), n: s => qa(s).length,
      txt: s => { const e = q(s); return e ? e.textContent.replace(/\s+/g, " ").trim() : null; },
      attr: (s, a) => { const e = q(s); return e ? e.getAttribute(a) : null; },
      val: s => { const e = q(s); return e ? e.value : null; },
      stile: (s, p) => { const e = q(s); return e ? getComputedStyle(e).getPropertyValue(p).trim() : null; },
      classe: (s, c) => { const e = q(s); return !!e && e.classList.contains(c); },
      clic: s => { const e = q(s); if (e) e.click(); },
      passa: s => { const e = q(s); if (e) evento(e, "mouseover"); },
      esci: s => { const e = q(s); if (e) evento(e, "mouseout"); },
      tasto: (k, s) => { const e = s ? q(s) : d.body; if (e) { evento(e, "keydown", { key: k }); evento(e, "keyup", { key: k }); } },
      scrivi: (s, v) => { const e = q(s); if (e) { e.value = v; e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); } },
      spunta: (s, v) => { const e = q(s); if (e) { e.checked = v; e.dispatchEvent(new Event("change", { bubbles: true })); } },
    };
  }
  G.pylNellaPagina = async function (src, test) {
    const manda = m => parent.postMessage({ pyl: true, ...m }, "*");
    G.pylControllo();
    let visto = 0;
    const r = await G.pylEsegui(G.pylGuardia(src), { virtuale: !!test, seme: 12345, ora: test ? 1741000000000 : undefined, stdin: [], interattivo: false, emetti: test ? null : t => manda({ out: t }) });
    visto = r.out.length;
    if (!test) return manda({ fine: true, error: r.error, etype: r.etype, line: r.line });
    if (r.error) return manda({ fine: true, error: r.error, etype: r.etype, line: r.line, out: r.out });
    const H = aiuti(document), k = Object.keys(H), v = Object.values(H), valuta = x => new Function(...k, `return (${x});`)(...v);
    let ok = false, got = "", sbaglio = null;
    try {
      if (test.azione) { valuta(test.azione); await G.__pylGiri(); }
      ok = !!valuta(test.js);
      if (test.val) { const x = valuta(test.val); got = x == null ? "(non c'è)" : String(x); }
    } catch (e) { sbaglio = e; }
    return manda({ fine: true, ok, got: got || (ok ? "sì" : "no"), out: r.out.slice(0, visto), error: sbaglio ? errore(sbaglio).error : null, etype: sbaglio ? "Errore" : null });
  };
  // la pagina con lo script dentro (motore: il tag <script> che carica questo file)
  G.pylSrcdoc = function (pagina, src, test, motore) {
    const dati = JSON.stringify([src, test || null]).replace(/</g, "\\u003c");
    const coda = `${motore}<script>pylNellaPagina(...${dati});<\/script>`;
    return /<\/body>/i.test(pagina) ? pagina.replace(/<\/body>/i, () => coda + "</body>") : pagina + coda;
  };
})(globalThis);
