// PYTHONLE — helper presi dall'arcade (Sala Giochi): storage, seeded random, sprites, chiptune sounds
(function () {
  // i progressi di ogni linguaggio stanno separati (Python tiene le chiavi di prima)
  const PFX = "pythonle-" + (typeof LANG !== "undefined" && LANG !== "py" ? LANG + "-" : "");
  const store = {
    get(k, d = null) { try { const v = localStorage.getItem(PFX + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(PFX + k, JSON.stringify(v)); } catch (e) {} },
  };

  function rng(seed) {
    return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  }
  function shuffle(arr, rand = Math.random) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  // Day number (local calendar), used for "daily" puzzles
  function dayNumber() { const d = new Date(); return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }

  // Draws an ASCII sprite: each character is a palette key, "." is transparent
  function sprite(ctx, rows, pal, x, y, s = 1, flip = false) {
    const w = rows[0].length;
    for (let r = 0; r < rows.length; r++) {
      for (let c = 0; c < w; c++) {
        const ch = rows[r][flip ? w - 1 - c : c];
        if (!pal[ch]) continue;
        ctx.fillStyle = pal[ch];
        ctx.fillRect(Math.round(x + c * s), Math.round(y + r * s), s, s);
      }
    }
  }

  // Low-resolution canvas that is scaled up for a crisp pixel look
  function lowres(canvas, targetH = 200) {
    const ctx = canvas.getContext("2d");
    const st = { w: 0, h: 0, ctx };
    function fit() {
      const scale = Math.max(1, Math.round(innerHeight / targetH));
      st.h = Math.ceil(innerHeight / scale); st.w = Math.ceil(innerWidth / scale);
      canvas.width = st.w; canvas.height = st.h;
      canvas.style.width = st.w * scale + "px"; canvas.style.height = st.h * scale + "px";
      ctx.imageSmoothingEnabled = false;
    }
    addEventListener("resize", fit); fit();
    return st;
  }

  let actx = null, muted = store.get("muted", false);
  function tone(freqs, { type = "square", len = 0.09, gap = 0.08, vol = 0.05 } = {}) {
    if (muted) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      freqs.forEach((f, i) => {
        const t = actx.currentTime + i * gap, o = actx.createOscillator(), g = actx.createGain();
        o.type = type; o.frequency.value = f;
        g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
        o.connect(g).connect(actx.destination); o.start(t); o.stop(t + len + 0.02);
      });
    } catch (e) {}
  }
  const sfx = {
    good: () => tone([523, 659, 784, 1047]),
    ok: () => tone([440, 554]),
    bad: () => tone([220, 165], { type: "sawtooth", len: 0.15, gap: 0.12 }),
    tick: () => tone([880], { len: 0.03, vol: 0.02 }),
    type: () => tone([300 + Math.random() * 80], { len: 0.02, vol: 0.015 }),
    bubble: () => tone([600, 900], { type: "sine", len: 0.06, gap: 0.05, vol: 0.04 }),
  };
  function setMuted(m) { muted = m; store.set("muted", m); }
  function isMuted() { return muted; }

  window.Arcade = { store, rng, shuffle, dayNumber, sprite, lowres, sfx, setMuted, isMuted };
})();
