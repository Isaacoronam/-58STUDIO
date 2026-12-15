#!/usr/bin/env node
/*
 * Genera las listas de cues de audio para Real SFX a partir de videos-data.js.
 * Salida: social/audio/cues/<slug>.json (una por video).
 * Uso: node social/tools/build_audio_cues.js
 */
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const DATA_FILE = path.join(ROOT, "social", "videos", "scenes", "videos-data.js");
const OUT_DIR = path.join(ROOT, "social", "audio", "cues");
fs.mkdirSync(OUT_DIR, { recursive: true });

const window = {};
new Function("window", fs.readFileSync(DATA_FILE, "utf8"))(window);
const VIDEOS = window.VIDEOS;

function round(n) { return Math.round(n * 100) / 100; }

function extractAnims(html) {
  const re = /<([a-z0-9]+)([^>]*?)data-anim="([^"]+)"[^>]*?data-delay="([\d.]+)"[^>]*>/gi;
  const out = [];
  let m;
  while ((m = re.exec(html)) !== null) {
    const attrs = m[2];
    const cls = (/class="([^"]*)"/.exec(attrs) || [null, ""])[1];
    out.push({ tag: m[1], cls, anim: m[3], delay: parseFloat(m[4]) });
  }
  return out.sort((a, b) => a.delay - b.delay);
}

for (const [slug, video] of Object.entries(VIDEOS)) {
  const cues = [];
  const scenes = video.scenes;

  // Hook: entrada sonora en los primeros 3 s.
  cues.push({ t: 0.06, type: "whoosh", len: 0.55, g: 0.78 });
  cues.push({ t: 0.42, type: "hit", g: 0.86 });
  cues.push({ t: 0.95, type: "pop", g: 0.58 });

  scenes.forEach((scene, i) => {
    const s = scene.start;
    const e = scene.end;
    const isHook = i === 0;
    const isLast = i === scenes.length - 1;
    const html = scene.html || "";

    if (!isHook) {
      cues.push({ t: round(s - 0.02), type: "wipe", g: 0.74 });
    }

    if (isLast) {
      cues.push({ t: round(s + 0.08), type: "hit", g: 0.82 });
      const m = /cta-email[^>]*data-delay="([\d.]+)"/.exec(html);
      const delay = m ? parseFloat(m[1]) : 0.48;
      cues.push({ t: round(s + delay), type: "chime", g: 0.68 });
      return;
    }

    if (isHook) {
      // Pequeño acento en la búsqueda / primer elemento animado tardío.
      const late = extractAnims(html).find((a) => a.delay >= 0.8 && a.delay < 1.4);
      if (late) cues.push({ t: round(s + late.delay), type: "tick", g: 0.5 });
      return;
    }

    const anims = extractAnims(html);
    const picked = [];
    const push = (el, type, g) => {
      if (picked.length >= 4) return;
      if (el.delay < 0.15) return;
      if (s + el.delay > e - 0.2) return;
      if (picked.some((p) => Math.abs(p.t - round(s + el.delay)) < 0.12)) return;
      const cue = { t: round(s + el.delay), type, g };
      cues.push(cue);
      picked.push(cue);
    };

    let usedCamera = false;
    let usedPaper = false;
    let bubbles = 0;
    let steps = 0;
    for (const el of anims) {
      const cls = el.cls || "";
      if (/browser\b/.test(cls) && !usedCamera) { push(el, "camera", 0.56); usedCamera = true; }
      else if (/doc-card/.test(cls) && !usedPaper) { push(el, "paper", 0.62); usedPaper = true; }
      else if (/chat-bubble/.test(cls)) {
        if (bubbles < 2) { push(el, bubbles === 0 ? "pop" : "click", 0.46); bubbles++; }
      }
      else if (/step-card/.test(cls)) {
        if (steps < 3) { push(el, steps === 0 ? "pop" : "tick", 0.5); steps++; }
      }
      else if (/flow-node/.test(cls)) { push(el, "tick", 0.48); }
      else if (/compare-card/.test(cls)) { push(el, "pop", 0.5); }
      else if (/shot\b/.test(cls) || /\bshot\b/.test(cls)) { push(el, "tick", 0.46); }
      else if (/ui-card|big-badge/.test(cls)) { push(el, "pop", 0.5); }
      else if (/phone\b/.test(cls)) { push(el, "camera", 0.54); }
      else if (/title\b/.test(cls)) { push(el, "pop", 0.46); }
      if (picked.length >= 4) break;
    }
    // Si la escena quedó sin acentos, pon un tick suave en el primer elemento.
    if (!picked.length && anims.length) {
      const el = anims.find((a) => a.delay >= 0.2);
      if (el) cues.push({ t: round(s + el.delay), type: "tick", g: 0.46 });
    }
  });

  // Ordenar y quitar duplicados demasiado cercanos.
  cues.sort((a, b) => a.t - b.t);
  const clean = [];
  for (const c of cues) {
    if (clean.length && c.type === clean[clean.length - 1].type && Math.abs(c.t - clean[clean.length - 1].t) < 0.12) continue;
    clean.push(c);
  }

  const payload = { video: slug, duration: video.duration, cues: clean };
  const outPath = path.join(OUT_DIR, slug + ".json");
  fs.writeFileSync(outPath, JSON.stringify(payload, null, 2) + "\n", "utf8");
  console.log(slug, "→", clean.length, "cues");
}
