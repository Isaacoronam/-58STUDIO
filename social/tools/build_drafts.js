#!/usr/bin/env node
/*
 * Genera la documentación de la semana 1:
 *  - social/videos/semana-1/<slug>.md (guion, escenas, captions y checklist)
 *  - social/drafts/semana-1.md (hoja única para copiar/pegar al subir borradores)
 * Uso: node social/tools/build_drafts.js
 */
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const DATA_FILE = path.join(ROOT, "social", "videos", "scenes", "videos-data.js");
const OUT_VIDEOS = path.join(ROOT, "social", "videos", "semana-1");
const OUT_DRAFTS = path.join(ROOT, "social", "drafts");
fs.mkdirSync(OUT_VIDEOS, { recursive: true });
fs.mkdirSync(OUT_DRAFTS, { recursive: true });

const window = {};
new Function("window", fs.readFileSync(DATA_FILE, "utf8"))(window);
const VIDEOS = window.VIDEOS;

const IG = {
  "2026-12-16-vendes-por-instagram": "Tu negocio vende por Instagram, pero cuando alguien te busca en Google no encuentra un lugar propio que explique qué haces. Una web profesional ordena la información, responde las dudas repetidas y deja un botón claro para contactarte.\n\n¿Te suena? Hablemos de tu proyecto: more58studio@gmail.com\n\n#WebProfesional #Pymes #Emprendimiento #DesarrolloWeb #Venezuela",
  "2026-12-17-de-pdf-a-web": "Nuestro punto de partida fue un PDF corporativo. El reto: convertirlo en una web que se entienda en el celular.\n\nAsí ordenamos la historia, diseñamos la experiencia y construimos la portada de +58Studio. La web sigue en vista previa local: sin publicar todavía.\n\n¿Tienes un PDF o un perfil que necesita convertirse en una web clara? Escríbenos: more58studio@gmail.com\n\n#ProcesoDeDiseño #WebCorporativa #Pymes #DesarrolloWeb #ConstruirEnPúblico",
  "2026-12-18-ia-o-formulario": "Antes de comprar IA, revisa si el problema es de proceso: un dato que entra por mensaje, se copia a una hoja y se pierde.\n\nUn formulario, un registro ordenado y un aviso claro ya resuelven mucho. Después evaluamos si la IA aporta algo real a ese flujo.\n\nSi tu negocio vive en hojas de cálculo y mensajes sueltos, hablemos: more58studio@gmail.com\n\n#Automatización #Pymes #Procesos #Tecnología #Emprendimiento",
  "2026-12-19-ross-pastry-demo": "Ross Pastry, repostería artesanal en Coro, Falcón: carta, galería y pasos de pedido claros en una web que guía al cliente antes de escribir. Botón de WhatsApp en la portada y en los puntos de contacto.\n\nProyecto entregado por +58Studio. ¿Quieres una web así para tu negocio? Hablemos: more58studio@gmail.com\n\n#RossPastry #ProyectoEntregado #DiseñoWeb #Pymes #Coro #Falcón",
  "2026-12-20-web-bonita": "Que una web sea bonita no alcanza. Si el visitante no entiende qué haces, para quién es y cómo contactarte, se va.\n\nUna web que trabaja tiene una promesa clara en la portada, prueba visual real y un solo botón para dar el siguiente paso.\n\nSi tu web no responde esas 3 preguntas, hablemos: more58studio@gmail.com\n\n#WebProfesional #DiseñoWeb #Pymes #Claridad #Emprendimiento",
  "2026-12-21-comardica-demo": "COMARDICA es una empresa con dos divisiones: Construcción e Ingeniería y Crude Oil Brokers. El sitio corporativo bilingüe (ES/EN) organiza nosotros, proyectos, equipo, divisiones y contacto para que el visitante entienda dónde entrar.\n\nProyecto entregado por +58Studio. ¿Tu empresa necesita ordenar su presencia digital? more58studio@gmail.com\n\n#ProyectoEntregado #SitioCorporativo #Pymes #Construcción #Venezuela",
  "2026-12-22-que-es-una-api": "Una API es el intermediario que lleva datos de un lado a otro: tu web pide algo, la API lo comunica a otra herramienta y vuelve la respuesta.\n\nEjemplo: alguien llena un formulario, la API guarda los datos en tu registro y te llega un aviso ordenado.\n\nNo necesitas entender la jerga: necesitas saber qué proceso quieres ordenar y qué herramientas ya usas. ¿Tienes una idea para conectar herramientas? Hablemos: more58studio@gmail.com\n\n#API #Automatización #DesarrolloWeb #Pymes #Tecnología"
};

const TT = {
  "2026-12-16-vendes-por-instagram": "Vendes por Instagram y en Google no apareces. Una web propia explica qué haces, muestra tu carta o servicios y deja un botón claro para contactarte. Hablemos de tu proyecto: more58studio@gmail.com #pymes #web #emprendimiento #desarrolloweb",
  "2026-12-17-de-pdf-a-web": "Convertimos nuestro PDF corporativo en una web local. Primero ordenamos la historia, después diseñamos y construimos. ¿Tu negocio solo tiene un PDF o un perfil? Hablemos: more58studio@gmail.com #web #diseño #pymes #desarrolloweb",
  "2026-12-18-ia-o-formulario": "¿Tu pyme necesita IA o primero necesita ordenar un formulario? Si el proceso está desordenado, la IA solo acelera el desorden. Hablemos de ordenar tu proceso: more58studio@gmail.com #automatizacion #pymes #tecnologia #emprendimiento",
  "2026-12-19-ross-pastry-demo": "Así se ve una web pensada para pedir sin mil mensajes: carta, galería, pasos claros y botón de WhatsApp. Proyecto entregado por +58Studio para Ross Pastry. ¿Quieres algo así? more58studio@gmail.com #diseñoweb #reposteria #pymes #coro #falcon",
  "2026-12-20-web-bonita": "Una web bonita que no explica qué vendes es solo un adorno. Responde 3 preguntas: qué haces, para quién y cómo te contactan. ¿Tu web lo hace? Hablemos: more58studio@gmail.com #web #pymes #diseño #emprendimiento",
  "2026-12-21-comardica-demo": "Dos negocios, dos caminos claros en una sola web. Así organizamos el sitio corporativo bilingüe de COMARDICA: nosotros, proyectos, equipo y contacto. Proyecto entregado por +58Studio. more58studio@gmail.com #webcorporativa #diseñoweb #pymes #venezuela",
  "2026-12-22-que-es-una-api": "¿Qué es una API? Piensa en un mesero entre tu web y tu negocio: lleva datos, procesa y trae respuestas. Si quieres conectar tus herramientas, hablemos: more58studio@gmail.com #api #tecnologia #automatizacion #pymes #desarrolloweb"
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

const dayNames = ["Domingo", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"];

const draftLines = [];
draftLines.push("# Borradores manuales — Semana 1 (16–22 dic 2026)");
draftLines.push("");
draftLines.push("**Estado:** videos renderizados y pendientes de revisión humana. La subida es manual: abre la app, sube el MP4 como borrador, elige la portada, pega el caption que corresponda, revisa y publica solo cuando apruebes.");
draftLines.push("");
draftLines.push("**Regla de seguridad:** no compartas contraseñas, códigos OTP ni cookies. No se conectó ninguna API de Instagram ni TikTok.");
draftLines.push("");
draftLines.push("| Día | Pieza | Video | Portada | Plataformas | Estado |");
draftLines.push("|---|---|---|---|---|---|");

for (const [slug, video] of Object.entries(VIDEOS)) {
  const date = new Date(video.date + "T12:00:00Z");
  const dayName = dayNames[date.getUTCDay()];
  const hookText = stripHtml(video.scenes[0].html);
  const videoPath = `social/exports/${slug}.mp4`;
  const coverPath = `social/exports/${slug}-portada.jpg`;
  draftLines.push(`| ${dayName} ${video.date.slice(8)}/12 | ${video.title} | \`${videoPath}\` | \`${coverPath}\` | IG + TikTok | Borrador manual listo |`);

  const lines = [];
  lines.push(`# ${dayName} ${video.date} — ${video.title}`);
  lines.push("");
  lines.push(`- **Slug:** \`${slug}\``);
  lines.push(`- **Pilar:** ${video.pillar}`);
  lines.push(`- **Duración:** ${video.duration.toFixed(1).replace(".", ",")} s`);
  lines.push(`- **Video:** \`social/exports/${slug}.mp4\``);
  lines.push(`- **Portada:** \`social/exports/${slug}-portada.jpg\``);
  lines.push(`- **Estado:** borrador manual; requiere revisión humana antes de publicar.`);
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
  lines.push("## Subtítulos cinéticos");
  lines.push("");
  video.captions.forEach((c) => {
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
  lines.push("- [ ] Vi el video completo con sonido y sin sonido.");
  lines.push("- [ ] El hook se entiende en los primeros 3 segundos.");
  lines.push("- [ ] La portada es legible en miniatura.");
  lines.push("- [ ] Revisé ortografía, cifras y nombres propios.");
  lines.push("- [ ] La CTA es una sola y el correo es correcto: more58studio@gmail.com.");
  lines.push("- [ ] Verifiqué que el video no tenga datos privados ni material no autorizado.");
  lines.push("- [ ] Subí como borrador y revisé el encuadre/zona segura dentro de la app.");
  lines.push("- [ ] Si añado música desde la biblioteca oficial de la plataforma, vuelvo a revisar niveles.");
  lines.push("- [ ] Publiqué manualmente solo después de aprobar.");
  lines.push("");
  lines.push("## Notas de producción");
  lines.push("");
  lines.push("- Estilo: Chamibot cinético (ver `social/videos/STYLE-GUIDE.md`).");
  lines.push("- Datos de negocio: `shared/58studio-growth/references/company-profile.md`.");
  lines.push("- Créditos de audio: `social/audio/CREDITS.md`; QA: `social/audio/QA-15-12-2026.md`.");
  lines.push("- No se usó música de terceros; solo efectos con licencia documentada.");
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
  draftLines.push(`- **Video:** \`${videoPathFor(slug)}\``);
  draftLines.push(`- **Portada:** \`social/exports/${slug}-portada.jpg\``);
  draftLines.push(`- **Guion:** \`social/videos/semana-1/${slug}.md\``);
  draftLines.push("");
  draftLines.push("**Caption Instagram:**");
  draftLines.push("");
  draftLines.push(IG[slug]);
  draftLines.push("");
  draftLines.push("**Caption TikTok:**");
  draftLines.push("");
  draftLines.push(TT[slug]);
  draftLines.push("");
  draftLines.push("**Checklist rápido:** revisar video con y sin sonido · portada legible · ortografía y nombres · CTA única a more58studio@gmail.com · subir como borrador · publicar solo tras aprobar.");
  draftLines.push("");
}

function videoPathFor(slug) { return `social/exports/${slug}.mp4`; }

fs.writeFileSync(path.join(OUT_DRAFTS, "semana-1.md"), draftLines.join("\n"), "utf8");
console.log("Guiones:", fs.readdirSync(OUT_VIDEOS).length, "→", OUT_VIDEOS);
console.log("Borradores:", path.join(OUT_DRAFTS, "semana-1.md"));
