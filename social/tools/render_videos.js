#!/usr/bin/env node
/*
 * Renderiza las escenas de +58Studio cuadro a cuadro y genera el video silencioso + portada.
 * Requisitos:
 *   - Servidor local en http://127.0.0.1:8099 sirviendo la raíz del repositorio.
 *   - playwright-core accesible (NODE_PATH o variable PLAYWRIGHT_CORE).
 *   - FFmpeg en PATH o variable FFMPEG.
 * Uso:
 *   node social/tools/render_videos.js [slug ...]
 */
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

let playwright;
try {
  playwright = require(process.env.PLAYWRIGHT_CORE || "playwright-core");
} catch (err) {
  console.error("No se encontró playwright-core. Define NODE_PATH o PLAYWRIGHT_CORE.");
  process.exit(1);
}

const ROOT = path.resolve(__dirname, "..", "..");
const DATA_FILE = path.join(ROOT, "social", "videos", "scenes", "videos-data.js");
const WORK_ROOT = path.join(ROOT, "social", "audio", "work");
const IMAGES_DIR = path.join(ROOT, "social", "exports", "imagenes");
const EDGE = process.env.EDGE_PATH || "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe";
const FFMPEG = process.env.FFMPEG || "ffmpeg";
const BASE_URL = process.env.SCENE_BASE_URL || "http://127.0.0.1:8099/social/videos/scenes/scene.html?v=";
const FPS = 30;
const W = 1080;
const H = 1920;

function loadVideos() {
  const window = {};
  const code = fs.readFileSync(DATA_FILE, "utf8");
  // eslint-disable-next-line no-new-func
  new Function("window", code)(window);
  return window.VIDEOS || {};
}

function run(cmd, args, opts = {}) {
  const res = spawnSync(cmd, args, { stdio: "inherit", ...opts });
  if (res.status !== 0) throw new Error(`${cmd} falló con código ${res.status}`);
}

async function renderOne(browser, slug, video, coversOnly) {
  const workDir = path.join(WORK_ROOT, slug);
  const framesDir = path.join(workDir, "frames");
  fs.mkdirSync(framesDir, { recursive: true });
  fs.mkdirSync(IMAGES_DIR, { recursive: true });
  // Limpiar cuadros anteriores para no mezclar duraciones.
  for (const name of fs.readdirSync(framesDir)) {
    if (/^frame-\d+\.jpg$/.test(name)) fs.unlinkSync(path.join(framesDir, name));
  }

  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(BASE_URL + encodeURIComponent(slug), { waitUntil: "networkidle", timeout: 60000 });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(async () => {
    await Promise.all([...document.images].map((img) => img.decode().catch(() => {})));
  });
  const duration = await page.evaluate(() => window.DURATION);
  const broken = await page.evaluate(() =>
    [...document.images].filter((img) => !img.complete || !img.naturalWidth).map((img) => img.getAttribute("src"))
  );
  if (broken.length) throw new Error(`Imágenes rotas en ${slug}: ${broken.join(", ")}`);

  // Portada: frame del hook con composición centrada para el recorte cuadrado del perfil.
  const coverTime = Math.min(duration - 0.1, video.coverTime || 2.4);
  await page.evaluate(async (t) => {
    document.body.classList.add("cover-mode");
    window.renderFrame(t);
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
  }, coverTime);
  await page.screenshot({
    path: path.join(IMAGES_DIR, `${slug}-portada.jpg`),
    type: "jpeg",
    quality: 92,
  });
  await page.evaluate(() => document.body.classList.remove("cover-mode"));
  if (coversOnly) {
    await page.close();
    console.log(`[${slug}] portada actualizada`);
    return;
  }

  const totalFrames = Math.round(duration * FPS);
  console.log(`\n[${slug}] ${duration}s · ${totalFrames} cuadros`);
  const started = Date.now();
  for (let i = 0; i < totalFrames; i++) {
    const t = i / FPS;
    await page.evaluate(async (time) => {
      window.renderFrame(time);
      await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    }, t);
    await page.screenshot({
      path: path.join(framesDir, `frame-${String(i).padStart(5, "0")}.jpg`),
      type: "jpeg",
      quality: 88,
    });
    if (i % 90 === 0 || i === totalFrames - 1) {
      const elapsed = ((Date.now() - started) / 1000).toFixed(0);
      console.log(`  ${i + 1}/${totalFrames} (${elapsed}s)`);
    }
  }
  await page.close();
  if (errors.length) throw new Error(`Errores JS en ${slug}: ${errors.join(" | ")}`);

  const silent = path.join(workDir, "video-silent.mp4");
  run(FFMPEG, [
    "-y", "-loglevel", "error",
    "-framerate", String(FPS),
    "-i", path.join(framesDir, "frame-%05d.jpg"),
    "-vf", "scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p",
    "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-c:v", "libx264", "-preset", "medium", "-crf", "19",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart",
    silent,
  ]);
  console.log(`[${slug}] video silencioso: ${silent}`);
}

(async () => {
  const videos = loadVideos();
  const coversOnly = process.argv.includes("--covers-only");
  const args = process.argv.slice(2).filter((a) => !a.startsWith("--"));
  const slugs = args.length ? args : Object.keys(videos);
  for (const slug of slugs) {
    if (!videos[slug]) {
      console.error("Video no encontrado en videos-data.js:", slug);
      process.exit(1);
    }
  }
  if (!fs.existsSync(EDGE)) {
    console.error("No se encontró Edge en:", EDGE);
    process.exit(1);
  }
  const browser = await playwright.chromium.launch({ executablePath: EDGE, headless: true });
  try {
    for (const slug of slugs) {
      await renderOne(browser, slug, videos[slug], coversOnly);
    }
  } finally {
    await browser.close();
  }
  console.log("\nRender completado.");
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
