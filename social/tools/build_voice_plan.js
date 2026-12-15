#!/usr/bin/env node
/*
 * Exporta el plan de narración de social/videos/scenes/videos-data.js a JSON
 * para que build_voice.py sintetice la voz sin parsear JavaScript.
 * Salida: social/audio/voice/plan.json
 * Uso: node social/tools/build_voice_plan.js
 */
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const DATA_FILE = path.join(ROOT, "social", "videos", "scenes", "videos-data.js");
const OUT_DIR = path.join(ROOT, "social", "audio", "voice");
const OUT_FILE = path.join(OUT_DIR, "plan.json");

const window = {};
new Function("window", fs.readFileSync(DATA_FILE, "utf8"))(window);
const VIDEOS = window.VIDEOS || {};
const config = Object.assign(
  { model: "es_ES-davefx-medium", lengthScale: 0.92, lead: 0.12, sentenceSilence: 0.08 },
  window.VOICE_CONFIG || {}
);

const out = {
  generated_by: "social/tools/build_voice_plan.js",
  config: {
    model: config.model,
    lengthScale: config.lengthScale,
    lead: config.lead,
    sentenceSilence: config.sentenceSilence,
  },
  videos: {},
};

let totalWords = 0;
let totalSegments = 0;
for (const [slug, video] of Object.entries(VIDEOS)) {
  if (!video.voice || !Array.isArray(video.voice.segments)) {
    throw new Error(`Falta voice.segments en ${slug}`);
  }
  const segments = video.voice.segments.map((seg, i) => {
    const scene = video.scenes[seg.scene];
    if (!scene) throw new Error(`${slug}: segmento ${i} apunta a escena inexistente`);
    if (!seg.text || !seg.text.trim()) throw new Error(`${slug}: segmento ${i} sin texto`);
    totalWords += seg.text.trim().split(/\s+/).length;
    totalSegments += 1;
    return {
      scene: seg.scene,
      text: seg.text,
      captions: seg.captions || [seg.text],
      scene_start: scene.start,
      scene_end: scene.end,
    };
  });
  out.videos[slug] = {
    duration: video.duration,
    title: video.title,
    date: video.date,
    segments,
  };
}

if (!fs.existsSync(OUT_DIR)) fs.mkdirSync(OUT_DIR, { recursive: true });
fs.writeFileSync(OUT_FILE, JSON.stringify(out, null, 2) + "\n", "utf8");
console.log(
  `Plan de voz: ${Object.keys(out.videos).length} videos, ${totalSegments} segmentos, ${totalWords} palabras → ${OUT_FILE}`
);
