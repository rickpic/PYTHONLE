// PYTHONLE — Javale: esegue in Node le soluzioni di riferimento con lo stesso motore del sito (js-motore.js).
// Uso: node verifica_js.cjs lavori.json risultati.json
// Ogni lavoro: { id, src, stdin, rete }. Ogni risultato: { id, out, error, etype }.
const fs = require("fs"), path = require("path"), vm = require("vm");
const MOTORE = new vm.Script(fs.readFileSync(path.join(__dirname, "..", "..", "js-motore.js"), "utf8"), { filename: "js-motore.js" });
const ORA = 1741000000000; // come ORA_TEST in app.js
const [, , entrata, uscita] = process.argv;
const lavori = JSON.parse(fs.readFileSync(entrata, "utf8"));

let rifiuto = null;
process.on("unhandledRejection", e => { rifiuto = e; });

async function corri(l) {
  const ctx = vm.createContext({ structuredClone, queueMicrotask }); // nel browser ci sono già
  MOTORE.runInContext(ctx);
  ctx.__lavoro = { src: l.src, opz: { stdin: l.stdin || [], rete: l.rete, virtuale: true, seme: 12345, ora: ORA, tick: () => new Promise(r => setImmediate(r)) } };
  rifiuto = null;
  const p = vm.runInContext("pylEsegui(__lavoro.src, __lavoro.opz)", ctx, { timeout: 8000 });
  const r = await p;
  await new Promise(r2 => setImmediate(r2));
  return { id: l.id, out: r.out, error: r.error || (rifiuto ? String(rifiuto) : null), etype: r.etype || null };
}

(async () => {
  const fuori = [];
  for (const l of lavori) {
    try { fuori.push(await corri(l)); } catch (e) { fuori.push({ id: l.id, out: "", error: String(e.message || e), etype: "Build" }); }
  }
  fs.writeFileSync(uscita, JSON.stringify(fuori));
})();
