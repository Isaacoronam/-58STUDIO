/* Motor determinista de escenas para los videos de +58Studio.
   Cada video se define en videos-data.js y se reproduce con renderFrame(t). */
(function () {
  "use strict";

  const params = new URLSearchParams(window.location.search);
  const slug = params.get("v") || Object.keys(window.VIDEOS || {})[0];
  const VIDEO = (window.VIDEOS || {})[slug];
  const stage = document.getElementById("stage");
  const captionEl = document.getElementById("caption");

  if (!VIDEO) {
    document.body.innerHTML = '<p style="color:#F4EBDD;font-family:sans-serif;padding:40px">Video no encontrado.</p>';
    return;
  }

  const CHAMIBOT_BASE = "../../../shared/58studio-growth/assets/brand/chamibot/chamibot-";
  const LOGO = "../../../web/assets/brand/logotipo-58studio.webp";
  const clamp01 = (v) => Math.max(0, Math.min(1, v));
  const easeOut = (p) => 1 - Math.pow(1 - p, 3);

  // Los subtítulos se derivan de la narración por escena (video.voice) cuando
  // existe; así el texto en pantalla coincide con la voz sintética y conserva
  // la misma fuente de verdad. Se admite `captions` explícito por compatibilidad.
  function buildCaptionCues(video) {
    if (Array.isArray(video.captions) && video.captions.length) return video.captions;
    const cues = [];
    const voice = video.voice;
    if (!voice || !Array.isArray(voice.segments)) return cues;
    const lead = Number.isFinite(voice.lead) ? voice.lead : 0.12;
    voice.segments.forEach(function (seg) {
      const scene = video.scenes[seg.scene];
      if (!scene) return;
      const caps = Array.isArray(seg.captions) && seg.captions.length ? seg.captions : [seg.text];
      const weights = caps.map(function (t) {
        const words = t.replace(/\*/g, "").trim().split(/\s+/).filter(Boolean).length;
        const emailBonus = /[\w.+-]+@[\w-]+\.[\w.-]+/.test(t) ? 4 : 0;
        return Math.max(2, words + emailBonus);
      });
      const totalW = weights.reduce(function (a, b) { return a + b; }, 0);
      const windowStart = scene.start + lead;
      const windowEnd = Math.max(windowStart + 0.6, scene.end - 0.16);
      let cursor = windowStart;
      caps.forEach(function (text, i) {
        const share = (windowEnd - windowStart) * (weights[i] / totalW);
        const end = i === caps.length - 1 ? windowEnd : cursor + share - 0.04;
        cues.push({ start: cursor, end: Math.max(cursor + 0.35, end), text: text });
        cursor += share;
      });
    });
    return cues.sort(function (a, b) { return a.start - b.start; });
  }

  const CAPTIONS = buildCaptionCues(VIDEO);

  document.title = (VIDEO.title || slug) + " — +58Studio";

  const scenes = VIDEO.scenes.map(function (sc, idx) {
    const section = document.createElement("section");
    section.className = "scene theme-" + (sc.theme || "dark") + (sc.className ? " " + sc.className : "");
    section.dataset.start = sc.start;
    section.dataset.end = sc.end;
    const pose = sc.chamibot || (sc.chamibotSeq && sc.chamibotSeq[0] && sc.chamibotSeq[0].pose) || "";
    section.innerHTML =
      '<div class="scene-bg"></div>' +
      (sc.ghost ? '<span class="ghost" aria-hidden="true">' + sc.ghost + "</span>" : "") +
      '<header class="brandbar">' +
        '<img class="brand-logo" src="' + LOGO + '" alt="">' +
        '<span class="brand-tag">' + (sc.tag || VIDEO.tag || "") + "</span>" +
      "</header>" +
      '<div class="scene-body">' + (sc.html || "") + "</div>" +
      (sc.chamibot || sc.chamibotSeq
        ? '<img class="chamibot chamibot--' + (sc.chamibotPos || "corner") + '" data-chamibot="' + pose +
          '" src="' + CHAMIBOT_BASE + pose + '.svg" alt="">'
        : "");
    stage.appendChild(section);
    return {
      data: sc,
      el: section,
      index: idx,
      anims: Array.from(section.querySelectorAll("[data-anim]")),
      zooms: Array.from(section.querySelectorAll("[data-zoom]")),
      chamibot: section.querySelector("[data-chamibot]"),
      currentPose: pose
    };
  });

  function updateAnims(scene, local) {
    scene.anims.forEach(function (el) {
      const type = el.dataset.anim || "fade";
      const delay = parseFloat(el.dataset.delay || "0");
      const dur = parseFloat(el.dataset.dur || "0.38");
      const p = clamp01((local - delay) / Math.max(0.01, dur));
      const e = easeOut(p);
      let transform = "";
      if (type === "up") transform = "translateY(" + ((1 - e) * 38).toFixed(2) + "px)";
      else if (type === "down") transform = "translateY(" + (-(1 - e) * 30).toFixed(2) + "px)";
      else if (type === "left") transform = "translateX(" + (-(1 - e) * 46).toFixed(2) + "px)";
      else if (type === "right") transform = "translateX(" + ((1 - e) * 46).toFixed(2) + "px)";
      else if (type === "scale") transform = "scale(" + (0.84 + 0.16 * e).toFixed(4) + ")";
      else if (type === "pop") transform = "scale(" + (0.7 + 0.3 * e + Math.sin(p * Math.PI) * 0.06).toFixed(4) + ")";
      else if (type === "grow") transform = "scaleX(" + (0.1 + 0.9 * e).toFixed(4) + ")";
      el.style.opacity = p <= 0 ? "0" : String(Math.min(1, p * 1.35));
      el.style.transform = transform;
    });
    scene.zooms.forEach(function (el) {
      const target = parseFloat(el.dataset.zoom || "1.06");
      const delay = parseFloat(el.dataset.zoomDelay || "0");
      const dur = parseFloat(el.dataset.zoomDur || String(Math.max(0.5, scene.data.end - scene.data.start - delay)));
      const p = clamp01((local - delay) / Math.max(0.01, dur));
      const scale = target < 1 ? 1 + (target - 1) * p : 1 + (target - 1) * p;
      el.style.transform = "scale(" + scale.toFixed(4) + ")";
    });
  }

  function updateChamibot(scene, local, t) {
    const img = scene.chamibot;
    if (!img) return;
    if (scene.data.chamibotSeq) {
      let pose = scene.data.chamibotSeq[0].pose;
      scene.data.chamibotSeq.forEach(function (step) {
        if (local >= step.at) pose = step.pose;
      });
      if (pose !== scene.currentPose) {
        img.src = CHAMIBOT_BASE + pose + ".svg";
        scene.currentPose = pose;
      }
    }
    const p = easeOut(clamp01(local / 0.42));
    const bob = Math.sin(t * 2.8 + scene.index * 1.7) * 6;
    const tilt = Math.sin(t * 1.9 + scene.index) * 1.4;
    img.style.opacity = local < 0 ? "0" : String(Math.min(1, p * 1.3));
    img.style.transform =
      "translateY(" + bob.toFixed(2) + "px) rotate(" + tilt.toFixed(2) + "deg) scale(" +
      (0.78 + 0.22 * p + Math.sin(p * Math.PI) * 0.04).toFixed(4) + ")";
  }

  let currentCue = null;
  let capWords = [];

  function buildCaption(cue) {
    captionEl.innerHTML = "";
    capWords = [];
    if (!cue) return;
    cue.text.split("\n").forEach(function (line) {
      const lineEl = document.createElement("div");
      lineEl.className = "cap-line";
      line.trim().split(/\s+/).filter(Boolean).forEach(function (tok) {
        let hl = false;
        let word = tok;
        if (word.startsWith("*")) { hl = true; word = word.slice(1); }
        if (word.endsWith("*")) { hl = true; word = word.slice(0, -1); }
        word = word.replace(/\*/g, "");
        const span = document.createElement("span");
        span.className = "cap-word" + (hl ? " hl" : "");
        span.textContent = word;
        lineEl.appendChild(span);
        capWords.push(span);
      });
      captionEl.appendChild(lineEl);
    });
    const len = cue.text.replace(/[*\n]/g, "").length;
    captionEl.classList.toggle("is-long", len > 42 && len <= 58);
    captionEl.classList.toggle("is-xlong", len > 58);
  }

  function updateCaption(t, theme) {
    captionEl.classList.remove("caption--light", "caption--red");
    if (theme === "cream") captionEl.classList.add("caption--light");
    else if (theme === "red") captionEl.classList.add("caption--red");

    let cue = null;
    for (let i = 0; i < CAPTIONS.length; i++) {
      const c = CAPTIONS[i];
      if (t >= c.start && t < c.end) { cue = c; break; }
    }
    if (cue !== currentCue) {
      currentCue = cue;
      buildCaption(cue);
    }
    if (!cue) return;
    const total = Math.max(0.2, cue.end - cue.start);
    const local = Math.max(0, t - cue.start);
    const n = capWords.length;
    capWords.forEach(function (span, i) {
      const appear = (i / Math.max(1, n)) * Math.min(total * 0.58, 0.9);
      const p = clamp01((local - appear) / 0.12);
      const e = easeOut(p);
      span.style.opacity = p <= 0 ? "0" : String(Math.min(1, p * 1.4));
      span.style.transform =
        "translateY(" + ((1 - e) * 14).toFixed(2) + "px) scale(" + (0.9 + 0.1 * e).toFixed(4) + ")";
    });
  }

  function renderFrame(t) {
    t = Math.max(0, Math.min(VIDEO.duration - 0.0001, t));
    let activeIdx = scenes.length - 1;
    for (let i = 0; i < scenes.length; i++) {
      if (t >= scenes[i].data.start && t < scenes[i].data.end) { activeIdx = i; break; }
    }
    scenes.forEach(function (scene, i) {
      scene.el.classList.toggle("is-active", i === activeIdx);
    });
    const active = scenes[activeIdx];
    const local = t - active.data.start;
    updateAnims(active, local);
    updateChamibot(active, local, t);
    updateCaption(t, active.data.theme || "dark");
    window.__activeScene = activeIdx;
  }

  window.renderFrame = renderFrame;
  window.DURATION = VIDEO.duration;
  window.__VIDEO_SLUG = slug;
  renderFrame(0);
  window.__playerReady = true;
})();
