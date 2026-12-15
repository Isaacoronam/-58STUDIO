#!/usr/bin/env node
/*
 * Genera la documentación de la semana 1 y la cola del publicador:
 *  - social/videos/semana-1/<slug>.md (guion, narración, escenas, captions y checklist)
 *  - social/drafts/semana-1.md (hoja única de borradores)
 *  - social/publisher/queue.json (cola semanal con horario 19:00 America/Caracas)
 *  - social/publisher/approvals.json (solo si no existe; nunca sobrescribe aprobaciones)
 * Uso: node social/tools/build_drafts.js
 */
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const DATA_FILE = path.join(ROOT, "social", "videos", "scenes", "videos-data.js");
const OUT_VIDEOS = path.join(ROOT, "social", "videos", "semana-1");
const OUT_DRAFTS = path.join(ROOT, "social", "drafts");
const OUT_PUBLISHER = path.join(ROOT, "social", "publisher");
fs.mkdirSync(OUT_VIDEOS, { recursive: true });
fs.mkdirSync(OUT_DRAFTS, { recursive: true });
fs.mkdirSync(OUT_PUBLISHER, { recursive: true });

const window = {};
new Function("window", fs.readFileSync(DATA_FILE, "utf8"))(window);
const VIDEOS = window.VIDEOS;
const VOICE_CONFIG = window.VOICE_CONFIG || { model: "es_ES-davefx-medium", lengthScale: 0.92 };
const PUBLISH_OFFSET = "-04:00";
const PUBLISH_TIME = "19:00:00";

const IG = {
  "2026-12-16-vendes-por-instagram":
    "Tu negocio vende por Instagram, pero cuando alguien te busca en Google no encuentra un lugar propio que explique qué haces.\n\nUna web profesional ordena la información, responde las dudas repetidas y deja un botón claro para contactarte.\n\n¿Te suena? Hablemos de tu proyecto: more58studio@gmail.com\n\n#WebProfesional #Pymes #Emprendimiento #DesarrolloWeb #Venezuela",
  "2026-12-17-de-pdf-a-web":
    "Nuestro punto de partida fue un PDF corporativo.\n\nEl reto: convertirlo en una web que se entienda en el celular. Así ordenamos la historia, diseñamos la experiencia y construimos la portada de +58Studio. La web sigue en vista previa local: sin publicar todavía.\n\n¿Tienes un PDF o un perfil que necesita convertirse en una web clara? Escríbenos: more58studio@gmail.com\n\n#ProcesoDeDiseño #WebCorporativa #Pymes #DesarrolloWeb #ConstruirEnPúblico",
  "2026-12-18-ia-o-formulario":
    "Antes de comprar IA, revisa si el problema es de proceso:\n\nun dato que entra por mensaje, se copia a una hoja y se pierde. Un formulario, un registro ordenado y un aviso claro ya resuelven mucho. Después evaluamos si la IA aporta algo real a ese flujo.\n\nSi tu negocio vive en hojas de cálculo y mensajes sueltos, hablemos de ordenarlo: more58studio@gmail.com\n\n#Automatización #Pymes #Procesos #Tecnología #Emprendimiento",
  "2026-12-19-ross-pastry-demo":
    "Ross Pastry, repostería artesanal en Coro, Falcón: una web que guía el pedido antes de escribir.\n\nCarta, galería, pasos claros y botón de WhatsApp en la portada y en los puntos de contacto.\n\nProyecto entregado por +58Studio. ¿Quieres una web así para tu negocio? Hablemos de tu proyecto: more58studio@gmail.com\n\n#RossPastry #DiseñoWeb #Pymes #Coro #Falcón",
  "2026-12-20-web-bonita":
    "Que una web sea bonita no alcanza:\n\nsi no responde 3 preguntas (qué haces, para quién es y cómo contactarte), el visitante se va. Una web que trabaja tiene una promesa clara en la portada, prueba visual real y un solo botón para dar el siguiente paso.\n\nSi tu web no responde esas 3 preguntas, hablemos de tu proyecto: more58studio@gmail.com\n\n#WebProfesional #DiseñoWeb #Pymes #Claridad #Emprendimiento",
  "2026-12-21-comardica-demo":
    "COMARDICA es una empresa con dos divisiones: Construcción e Ingeniería y Crude Oil Brokers.\n\nEl sitio corporativo bilingüe (ES/EN) organiza nosotros, proyectos, equipo, divisiones y contacto para que el visitante entienda dónde entrar.\n\nProyecto entregado por +58Studio. ¿Tu empresa necesita ordenar su presencia digital? Hablemos de tu proyecto: more58studio@gmail.com\n\n#ProyectoEntregado #SitioCorporativo #Pymes #Construcción #Venezuela",
  "2026-12-22-que-es-una-api":
    "Una API es el intermediario que lleva datos de un lado a otro.\n\nTu web pide algo, la API lo comunica a otra herramienta y vuelve la respuesta. Ejemplo: alguien llena un formulario, la API guarda los datos en tu registro y te llega un aviso ordenado.\n\nNo necesitas entender la jerga: necesitas saber qué proceso quieres ordenar y qué herramientas ya usas. ¿Tienes una idea para conectar herramientas? Hablemos de tu proyecto: more58studio@gmail.com\n\n#API #Automatización #DesarrolloWeb #Pymes #Tecnología",
};

const TT = {
  "2026-12-16-vendes-por-instagram":
    "Vendes por Instagram y en Google no apareces.\n\nUna web propia explica qué haces, muestra tu carta o servicios y deja un botón claro para contactarte. Hablemos de tu proyecto: more58studio@gmail.com #pymes #web #emprendimiento #desarrolloweb",
  "2026-12-17-de-pdf-a-web":
    "Convertimos nuestro PDF corporativo en una web local.\n\nPrimero ordenamos la historia, después diseñamos y construimos. ¿Tu negocio solo tiene un PDF o un perfil? Hablemos: more58studio@gmail.com #web #diseño #pymes #desarrolloweb",
  "2026-12-18-ia-o-formulario":
    "¿Tu pyme necesita IA o primero necesita ordenar un formulario?\n\nSi el proceso está desordenado, la IA solo acelera el desorden. Hablemos de ordenar tu proceso: more58studio@gmail.com #automatizacion #pymes #tecnologia #emprendimiento",
  "2026-12-19-ross-pastry-demo":
    "Ross Pastry: una web pensada para pedir sin mil mensajes.\n\nCarta, galería y pasos claros. Proyecto entregado por +58Studio. ¿Quieres algo así? Hablemos: more58studio@gmail.com #diseñoweb #reposteria #pymes #coro #falcon",
  "2026-12-20-web-bonita":
    "Una web bonita que no explica qué vendes es solo un adorno.\n\nResponde 3 preguntas: qué haces, para quién y cómo te contactan. ¿Tu web lo hace? Hablemos: more58studio@gmail.com #web #pymes #diseño #emprendimiento",
  "2026-12-21-comardica-demo":
    "Dos negocios, dos caminos claros en una sola web.\n\nAsí organizamos el sitio corporativo bilingüe de COMARDICA: nosotros, proyectos, equipo y contacto. Proyecto entregado por +58Studio. Hablemos: more58studio@gmail.com #webcorporativa #diseñoweb #pymes #venezuela",
  "2026-12-22-que-es-una-api":
    "¿Qué es una API?\n\nPiensa en un mesero entre tu web y tu negocio: lleva datos, procesa y trae respuestas. Si quieres conectar tus herramientas, hablemos: more58studio@gmail.com #api #tecnologia #automatizacion #pymes #desarrolloweb",
};

function stripHtml(html) {
  return html
    .replace(/<br\s*\/?>/gi, " / ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/g, " ")
    .replace(/&amp;/g, "&")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/\s+/g, " ")
    .trim();
}

function mdCaption(text) {
  return text.replace(/\*([^*]+)\*/g, "**$1**");
}

function words(text) {
  return text.replace(/\*/g, "").trim().split(/\s+/).filter(Boolean).length;
}

// Réplica de buildCaptionCues() de player.js para documentar los subtítulos con tiempos.
function captionCues(video) {
  const cues = [];
  const voice = video.voice;
  const lead = Number.isFinite(voice.lead) ? voice.lead : 0.12;
  voice.segments.forEach((seg) => {
    const scene = video.scenes[seg.scene];
    const caps = seg.captions && seg.captions.length ? seg.captions : [seg.text];
    const weights = caps.map((t) => Math.max(2, words(t) + (/[\w.+-]+@[\w-]+\.[\w.-]+/.test(t) ? 4 : 0)));
    const total = weights.reduce((a, b) => a + b, 0);
    const ws = scene.start + lead;
    const we = Math.max(ws + 0.6, scene.end - 0.16);
    let cur = ws;
    caps.forEach((text, i) => {
      const share = ((we - ws) * weights[i]) / total;
      const end = i === caps.length - 1 ? we : cur + share - 0.04;
      cues.push({ start: cur, end: Math.max(cur + 0.35, end), text });
      cur += share;
    });
  });
  return cues;
}

const dayNames = ["Domingo", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"];
const draftLines = [];
draftLines.push("# Borradores manuales — Semana 1 (16–22 dic 2026)");
draftLines.push("");
draftLines.push("**Estado:** 7 piezas renderizadas con **voz sintética local + cama musical CC0 + SFX**, medidas a ~−14 LUFS y pendientes de revisión humana. La subida sigue siendo manual mientras no se completen las apps y el OAuth oficial de `social/publisher/`.");
draftLines.push("");
draftLines.push("**Regla de seguridad:** no compartas contraseñas, códigos OTP ni cookies. No hay tokens ni apps conectadas todavía. Ninguna pieza se publica sin aprobación humana explícita.");
draftLines.push("");
draftLines.push("| Día | Pieza | Video | Portada | Plataformas | Estado |");
draftLines.push("|---|---|---|---|---|---|");
for (const [slug, video] of Object.entries(VIDEOS)) {
  const date = new Date(video.date + "T12:00:00Z");
  const dayName = dayNames[date.getUTCDay()];
  draftLines.push(`| ${dayName} ${video.date.slice(8)}/12 | ${video.title} | \`social/exports/videos/${slug}.mp4\` | \`social/exports/imagenes/${slug}-portada.jpg\` | IG + TikTok | Borrador listo para revisión |`);
}

for (const [slug, video] of Object.entries(VIDEOS)) {
  const date = new Date(video.date + "T12:00:00Z");
  const dayName = dayNames[date.getUTCDay()];
  const hookText = stripHtml(video.scenes[0].html);
  const lines = [];
  lines.push(`# ${dayName} ${video.date} — ${video.title}`);
  lines.push("");
  lines.push(`- **Slug:** \`${slug}\``);
  lines.push(`- **Pilar:** ${video.pillar}`);
  lines.push(`- **Duración:** ${video.duration.toFixed(1).replace(".", ",")} s`);
  lines.push(`- **Video:** \`social/exports/videos/${slug}.mp4\``);
  lines.push(`- **Portada:** \`social/exports/imagenes/${slug}-portada.jpg\``);
  lines.push(`- **Voz:** Piper TTS 1.9.1 local, modelo \`${VOICE_CONFIG.model}\` (length_scale ${VOICE_CONFIG.lengthScale}); guion hablado alineado a las escenas.`);
  lines.push("- **Música:** «Unpretentious Reveal (no drums)» de Drakensson (CC0 1.0), cama instrumental con ducking bajo la voz.");
  lines.push("- **SFX:** biblioteca Openverse CC0 + uisfx CC0 colocados con Real SFX.");
  lines.push("- **Estado:** borrador; requiere revisión humana antes de aprobar o publicar.");
  lines.push("");
  lines.push("## Hook y escenas");
  lines.push("");
  lines.push("**Texto del hook:** " + hookText);
  lines.push("");
  video.scenes.forEach((sc, i) => {
    lines.push(`### Escena ${i + 1} · ${sc.start.toFixed(1)}–${sc.end.toFixed(1)} s · tema ${sc.theme}`);
    lines.push("");
    lines.push("- **Etiqueta:** " + (sc.tag || "—"));
    lines.push("- **Texto en pantalla:** " + stripHtml(sc.html));
    lines.push("");
  });
  lines.push("## Narración hablada (voz sintética)");
  lines.push("");
  video.voice.segments.forEach((seg) => {
    lines.push(`- **Escena ${seg.scene + 1}:** ${seg.text}`);
  });
  lines.push("");
  lines.push("## Subtítulos cinéticos");
  lines.push("");
  captionCues(video).forEach((c) => {
    lines.push(`- \`${c.start.toFixed(1)}–${c.end.toFixed(1)} s\` — ${mdCaption(c.text).replace(/\n/g, " / ")}`);
  });
  lines.push("");
  lines.push("## Caption para Instagram");
  lines.push("");
  lines.push(IG[slug]);
  lines.push("");
  lines.push("## Caption para TikTok");
  lines.push("");
  lines.push(TT[slug]);
  lines.push("");
  lines.push("## Checklist antes de publicar");
  lines.push("");
  lines.push("- [ ] Vi y escuché el video completo en el celular (voz clara, música presente, SFX sin tapar la voz).");
  lines.push("- [ ] El hook se entiende en los primeros 5 segundos y la portada es legible en miniatura.");
  lines.push("- [ ] Revisé ortografía, acentos, cifras, nombres propios y pronunciación de marca (Ross Pastry, COMARDICA, +58Studio).");
  lines.push("- [ ] La CTA es una sola y el correo es correcto: more58studio@gmail.com.");
  lines.push("- [ ] El caption pasó `caption_lint_es.py` (máx. 5 hashtags, una CTA, correo confirmado).");
  lines.push("- [ ] Verifiqué que el video no tenga datos privados ni material no autorizado.");
  lines.push("- [ ] Si publico manualmente, subo como borrador y reviso encuadre/zona segura dentro de la app.");
  lines.push("- [ ] Si uso API oficial, la pieza está aprobada en `social/publisher/approvals.json` y la app/token están configurados.");
  lines.push("- [ ] Publiqué solo después de aprobar.");
  lines.push("");
  lines.push("## Notas de producción");
  lines.push("");
  lines.push("- Estilo: Chamibot cinético (ver `social/videos/STYLE-GUIDE.md`).");
  lines.push("- Datos de negocio: `shared/58studio-growth/references/company-profile.md`.");
  lines.push("- Créditos de audio: `social/audio/CREDITS.md`; QA: `social/audio/QA-15-12-2026.md`.");
  lines.push("- Voz y muestras: `social/audio/voice/README.md` y `social/audio/voice/muestras-voces.html`.");
  lines.push("");
  fs.writeFileSync(path.join(OUT_VIDEOS, slug + ".md"), lines.join("\n"), "utf8");
}

draftLines.push("");
draftLines.push("## Detalle por pieza");
draftLines.push("");
for (const [slug, video] of Object.entries(VIDEOS)) {
  const date = new Date(video.date + "T12:00:00Z");
  const dayName = dayNames[date.getUTCDay()];
  draftLines.push(`## ${dayName} ${video.date.slice(8)}/12 — ${video.title}`);
  draftLines.push("");
  draftLines.push(`- **Video:** \`social/exports/videos/${slug}.mp4\``);
  draftLines.push(`- **Portada:** \`social/exports/imagenes/${slug}-portada.jpg\``);
  draftLines.push(`- **Guion:** \`social/videos/semana-1/${slug}.md\``);
  draftLines.push(`- **Horario objetivo:** 19:00 America/Caracas (UTC-4) — ${video.date}T${PUBLISH_TIME}${PUBLISH_OFFSET}`);
  draftLines.push("");
  draftLines.push("**Caption Instagram:**");
  draftLines.push("");
  draftLines.push(IG[slug]);
  draftLines.push("");
  draftLines.push("**Caption TikTok:**");
  draftLines.push("");
  draftLines.push(TT[slug]);
  draftLines.push("");
  draftLines.push("**Checklist rápido:** escuchar voz + música + SFX · portada legible · ortografía y nombres · una CTA al correo confirmado · revisar con `caption_lint_es.py` · aprobar en `social/publisher/approvals.json` · publicar solo tras aprobar.");
  draftLines.push("");
}
fs.writeFileSync(path.join(OUT_DRAFTS, "semana-1.md"), draftLines.join("\n"), "utf8");

// Cola del publicador (sin credenciales ni estado de aprobación)
const pieces = [];
for (const [slug, video] of Object.entries(VIDEOS)) {
  pieces.push({
    slug,
    date: video.date,
    publish_at: `${video.date}T${PUBLISH_TIME}${PUBLISH_OFFSET}`,
    timezone: "America/Caracas",
    title: video.title,
    pillar: video.pillar,
    duration: video.duration,
    video: `social/exports/videos/${slug}.mp4`,
    cover: `social/exports/imagenes/${slug}-portada.jpg`,
    captions: { instagram: IG[slug], tiktok: TT[slug] },
  });
}
const queue = {
  generated_by: "social/tools/build_drafts.js",
  week: { start: "2026-12-16", end: "2026-12-22", timezone: "America/Caracas", publish_time: "19:00" },
  notes: "Cola de borradores de la semana 1. Las aprobaciones viven en social/publisher/approvals.json; el estado de publicación y los tokens viven fuera del repo. No publicar sin aprobación humana y OAuth oficial configurado.",
  pieces,
};
fs.writeFileSync(path.join(OUT_PUBLISHER, "queue.json"), JSON.stringify(queue, null, 2) + "\n", "utf8");

const approvalsFile = path.join(OUT_PUBLISHER, "approvals.json");
if (!fs.existsSync(approvalsFile)) {
  const approvals = {
    week: "2026-12-16..2026-12-22",
    timezone: "America/Caracas",
    note: "Aprobación humana obligatoria. Cambia false a true (o usa publisher.py approve --slug ... --by nombre) solo después de revisar la pieza. Este archivo no guarda secretos.",
    approved_by: "",
    approved_at: "",
    pieces: {},
  };
  for (const slug of Object.keys(VIDEOS)) approvals.pieces[slug] = false;
  fs.writeFileSync(approvalsFile, JSON.stringify(approvals, null, 2) + "\n", "utf8");
}

console.log("Guiones:", fs.readdirSync(OUT_VIDEOS).length, "→", OUT_VIDEOS);
console.log("Borradores:", path.join(OUT_DRAFTS, "semana-1.md"));
console.log("Cola del publicador:", path.join(OUT_PUBLISHER, "queue.json"), "| piezas:", pieces.length);
