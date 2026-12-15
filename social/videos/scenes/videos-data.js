/* Guiones visuales, narración y captions de la primera semana (16–22 dic 2026).
   Generados para el motor player.js; cada pieza dura entre 26,2 y 30,0 s.
   La voz se sintetiza localmente con Piper TTS a partir de voice.segments. */
window.VOICE_CONFIG = { model: "es_ES-davefx-medium", lengthScale: 0.92, lead: 0.12, sentenceSilence: 0.08 };

window.VIDEOS = {
  "2026-12-16-vendes-por-instagram": {
    title: "Vendes por Instagram y en Google no apareces",
    pillar: "Resolver",
    date: "2026-12-16",
    duration: 29.0,
    coverTime: 2.4,
    scenes: [
      {
        start: 0, end: 3.6, theme: "dark", className: "hook", tag: "Resolver · 01/07",
        chamibot: "alerta", chamibotPos: "hero",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Resolver · 01/07</p>
          <h1 class="hero-title" style="font-size:92px" data-anim="up" data-delay="0.12">Vendes por <span class="hl">Instagram</span>.<br>En Google <em>no apareces</em>.</h1>
          <p class="hero-lede" data-anim="up" data-delay="0.55">Y el cliente que te busca hoy se va con otro.</p>
          <div class="mock-search mt-36" data-anim="up" data-delay="0.85" style="max-width:790px">
            <span class="search-icon"></span><span>tu negocio</span><span class="caret"></span>
          </div>`
      },
      {
        start: 3.6, end: 9.1, theme: "cream", tag: "La escena cotidiana", ghost: "01",
        chamibot: "piensa", chamibotPos: "corner",
        html: `
          <div class="row row--top" style="gap:24px">
            <div class="grow" data-anim="up" data-delay="0.05">
              <p class="kicker">Lo que pasa hoy</p>
              <h2 class="title title--sm">Tu negocio vive en tus <em>mensajes</em>.</h2>
              <p class="lede lede--sm">Te escriben y respondes una y otra vez lo mismo.</p>
              <div class="chat-stack mt-24" style="max-width:500px">
                <div class="chat-bubble" data-anim="up" data-delay="0.48"><small>Cliente</small>¿Tienen disponible?</div>
                <div class="chat-bubble" data-anim="up" data-delay="0.74"><small>Cliente</small>¿Cuánto cuesta?</div>
                <div class="chat-bubble chat-bubble--right" data-anim="up" data-delay="1.0"><small>Tú</small>Te paso la info…</div>
                <div class="chat-bubble chat-bubble--red" data-anim="up" data-delay="1.26"><small>Cliente</small>¿Y cómo hago el pedido?</div>
              </div>
            </div>
            <div data-anim="right" data-delay="0.18" style="flex:0 0 252px; padding-top:8px">
              <div class="ui-card" style="padding:18px">
                <p class="ui-label">Así te ven hoy</p>
                <div class="row" style="gap:12px">
                  <div style="width:68px;height:68px;border-radius:50%;background:var(--orange);border:2px solid var(--ink);display:grid;place-items:center;font-family:var(--serif);font-weight:600;font-size:28px">Tú</div>
                  <div><p class="ui-h" style="font-size:25px">Tu negocio</p><p class="ui-p" style="font-size:19px">Solo en redes</p></div>
                </div>
                <div class="stack stack--sm mt-14">
                  <div class="chat-bubble" style="font-size:19px;padding:9px 13px;background:var(--cream-deep);box-shadow:none">Pregunta lo mismo</div>
                  <div class="chat-bubble" style="font-size:19px;padding:9px 13px;background:var(--cream-deep);box-shadow:none">No ve tu carta</div>
                  <div class="chat-bubble" style="font-size:19px;padding:9px 13px;background:var(--cream-deep);box-shadow:none">No sabe cómo pedir</div>
                </div>
              </div>
            </div>
          </div>`
      },
      {
        start: 9.1, end: 17.3, theme: "dark", tag: "Cómo se resuelve", ghost: "02",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Una web hace el trabajo repetido</p>
          <h2 class="title title--md" data-anim="up" data-delay="0.1">Una web propia <em>ordena</em> lo que hoy repites por mensaje.</h2>
          <div class="stack stack--sm mt-30">
            <div class="step-card" data-anim="up" data-delay="0.32"><span class="step-num">01</span><div><p class="step-title">Explica qué haces y para quién</p><p class="step-sub">Tu propuesta clara en la portada.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.52"><span class="step-num">02</span><div><p class="step-title">Muestra tu carta, catálogo o servicios</p><p class="step-sub">El cliente consulta sin pedirte todo por mensaje.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.72"><span class="step-num">03</span><div><p class="step-title">Deja un botón claro para contactarte</p><p class="step-sub">El visitante sabe cuál es el siguiente paso.</p></div></div>
          </div>`
      },
      {
        start: 17.3, end: 22.5, theme: "cream", tag: "Prueba real · Ross Pastry",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Así se ve en la práctica</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Una web pensada para <em>pedir sin mil mensajes</em>.</h2>
          <div class="browser mt-20" data-anim="up" data-delay="0.26">
            <div class="browser-bar"><span class="dots"><i></i><i></i><i></i></span><span class="browser-url">rosspastry.vercel.app</span></div>
            <div class="browser-screen"><img src="../../../web/assets/portfolio/rosspastry-desktop.webp" alt="" data-zoom="1.05" data-zoom-delay="0.3" data-zoom-dur="4.8"></div>
          </div>
          <p class="lede lede--sm" style="max-width:680px" data-anim="up" data-delay="0.52">Carta, galería y pasos de pedido claros. Proyecto entregado por +58Studio.</p>`
      },
      {
        start: 22.5, end: 29, theme: "red", tag: "Siguiente paso",
        chamibot: "saluda", chamibotPos: "hero",
        html: `
          <div class="cta-wrap">
            <p class="kicker" data-anim="up" data-delay="0.04">+58Studio · +58CODE</p>
            <h2 class="cta-title" data-anim="up" data-delay="0.1" style="max-width:800px">Tu web no necesita ser enorme.<br>Necesita ser <em>clara</em>.</h2>
            <p class="cta-sub" data-anim="up" data-delay="0.36">Hablemos de tu proyecto.</p>
            <span class="cta-email" data-anim="up" data-delay="0.52">more58studio@gmail.com</span>
          </div>`
      }
    ],
    voice: {
      segments: [
        { scene: 0, text: "Vendes por Instagram. Pero en Google no apareces.", captions: ["Vendes por *Instagram*.\nPero en Google *no apareces*."] },
        { scene: 1, text: "Tu negocio vive respondiendo mensajes: precios, horarios, cómo comprar.", captions: ["Tu negocio vive respondiendo mensajes.", "Precios, horarios, *cómo comprar*."] },
        { scene: 2, text: "Una web propia ordena lo que repites: qué haces, tu carta o servicios y un botón claro para contactarte.", captions: ["Una web propia ordena\nlo que *repites*.", "Qué haces, tu carta o servicios\ny un *botón claro* para contactarte."] },
        { scene: 3, text: "Así se ve en Ross Pastry: carta, galería y pasos de pedido claros.", captions: ["Así se ve en *Ross Pastry*:\ncarta, galería y pasos de pedido claros."] },
        { scene: 4, text: "Tu web no necesita ser enorme. Necesita ser clara. Hablemos de tu proyecto.", captions: ["Tu web no necesita ser enorme.\nNecesita ser *clara*.", "Hablemos de tu *proyecto*.\nmore58studio@gmail.com"] }
      ]
    }
  },

  "2026-12-17-de-pdf-a-web": {
    title: "De PDF corporativo a web local",
    pillar: "Construir en público",
    date: "2026-12-17",
    duration: 27.8,
    coverTime: 2.4,
    scenes: [
      {
        start: 0, end: 5.2, theme: "dark", className: "hook", tag: "Construir en público · 02/07",
        ghost: "PDF", chamibot: "senala", chamibotPos: "hero",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Construir en público · 02/07</p>
          <h1 class="hero-title hero-title--sm" data-anim="up" data-delay="0.12">Teníamos un<br><span class="hl">PDF&nbsp;corporativo</span>.<br>Lo convertimos en<br><em>esta web</em>.</h1>
          <p class="hero-lede" data-anim="up" data-delay="0.52">Misma identidad. Otra forma de leerla.</p>`
      },
      {
        start: 5.2, end: 10.1, theme: "cream", tag: "Antes · PDF corporativo", ghost: "01",
        chamibot: "piensa", chamibotPos: "corner",
        html: `
          <div class="row" style="gap:28px">
            <div data-anim="left" data-delay="0.1">
              <div class="doc-card">
                <p class="doc-kicker">Documento base</p>
                <h3>Presentación Corporativa +58Studio</h3>
                <div class="doc-lines"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
              </div>
            </div>
            <div class="grow" data-anim="up" data-delay="0.28">
              <p class="kicker">El punto de partida</p>
              <h2 class="title title--sm">Un PDF está pensado para <em>imprimir</em>, no para navegar en el celular.</h2>
              <p class="lede lede--sm">La información estaba. Faltaba convertirla en una experiencia clara: secciones, jerarquía y llamadas a la acción.</p>
            </div>
          </div>`
      },
      {
        start: 10.1, end: 16.4, theme: "dark", tag: "Después · Web local",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">El resultado</p>
          <h2 class="title title--md" data-anim="up" data-delay="0.08">Una portada que responde en <em>3 segundos</em>.</h2>
          <div class="browser browser--big mt-24" data-anim="up" data-delay="0.26">
            <div class="browser-bar"><span class="dots"><i></i><i></i><i></i></span><span class="browser-url">+58Studio · web local (vista previa)</span></div>
            <div class="browser-screen" style="max-height:600px"><img src="../../../social/assets/screens/web-home-desktop.webp" alt="" data-zoom="1.06" data-zoom-delay="0.2" data-zoom-dur="5.4"></div>
          </div>
          <p class="lede lede--sm" style="max-width:690px" data-anim="up" data-delay="0.55">Quién eres, qué haces y cómo contactarte, sin perderse en páginas.</p>`
      },
      {
        start: 16.4, end: 23.1, theme: "cream", tag: "Cómo lo hicimos",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Del PDF a la web</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Tres decisiones antes de tocar código.</h2>
          <div class="stack stack--sm mt-24">
            <div class="step-card" data-anim="up" data-delay="0.26"><span class="step-num">01</span><div><p class="step-title">Ordenar la historia</p><p class="step-sub">Qué necesita entender cada visitante y en qué orden.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.46"><span class="step-num">02</span><div><p class="step-title">Diseñar la experiencia</p><p class="step-sub">Tipografía, ritmo, secciones y versión móvil.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.66"><span class="step-num">03</span><div><p class="step-title">Construir y probar</p><p class="step-sub">HTML, CSS y JavaScript; navegación, enlaces y accesibilidad revisados.</p></div></div>
          </div>`
      },
      {
        start: 23.1, end: 27.8, theme: "red", tag: "Siguiente paso",
        chamibot: "saluda", chamibotPos: "hero",
        html: `
          <div class="cta-wrap">
            <p class="kicker" data-anim="up" data-delay="0.04">+58Studio · +58CODE</p>
            <h2 class="cta-title" data-anim="up" data-delay="0.1" style="max-width:820px">Si tu negocio solo tiene un PDF o un perfil, <em>empecemos por ordenar la historia</em>.</h2>
            <p class="cta-sub" data-anim="up" data-delay="0.34">Hablemos de tu proyecto.</p>
            <span class="cta-email" data-anim="up" data-delay="0.5">more58studio@gmail.com</span>
          </div>`
      }
    ],
    voice: {
      segments: [
        { scene: 0, text: "Teníamos un PDF corporativo. Lo convertimos en esta web.", captions: ["Teníamos un *PDF corporativo*.\nLo convertimos en *esta web*."] },
        { scene: 1, text: "Un PDF está pensado para imprimir, no para navegar en el celular.", captions: ["Un PDF está pensado para imprimir,\nno para *navegar en el celular*."] },
        { scene: 2, text: "Una portada que responde en tres segundos: quién eres, qué haces y cómo contactarte.", captions: ["Una portada que responde\nen *3 segundos*.", "Quién eres, qué haces\ny cómo *contactarte*."] },
        { scene: 3, text: "Ordenamos, diseñamos, construimos y probamos. La web sigue en vista previa local.", captions: ["Ordenamos, diseñamos,\nconstruimos y *probamos*.", "La web sigue en *vista previa local*."] },
        { scene: 4, text: "Si solo tienes un PDF o un perfil, hablemos de tu proyecto.", captions: ["¿Solo tienes un PDF o un perfil?", "Hablemos de tu *proyecto*.\nmore58studio@gmail.com"] }
      ]
    }
  },

  "2026-12-18-ia-o-formulario": {
    title: "¿Tu negocio necesita IA? Quizá primero ordenar un formulario",
    pillar: "Desmitificar",
    date: "2026-12-18",
    duration: 29.4,
    coverTime: 2.4,
    scenes: [
      {
        start: 0, end: 5.3, theme: "dark", className: "hook", tag: "Desmitificar · 03/07",
        ghost: "IA", chamibot: "piensa", chamibotPos: "hero",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Desmitificar · 03/07</p>
          <h1 class="hero-title hero-title--sm" data-anim="up" data-delay="0.12">¿Tu negocio necesita <span class="hl">IA</span>?<br>Quizá primero necesita <em>ordenar un formulario</em>.</h1>
          <p class="hero-lede" data-anim="up" data-delay="0.54">La IA no arregla el desorden: lo acelera.</p>`
      },
      {
        start: 5.3, end: 9.4, theme: "cream", tag: "Mito vs realidad", ghost: "01",
        chamibot: "alerta", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Mito vs realidad</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">“Para ordenar mi negocio necesito <em>IA</em>.”</h2>
          <div class="compare mt-24">
            <div class="compare-card compare-card--bad" data-anim="left" data-delay="0.3">
              <p class="compare-label">Mito</p>
              <p class="compare-title">Comprar IA<br>y esperar magia.</p>
              <p class="compare-sub">Si el proceso está desordenado, la IA solo acelera el desorden.</p>
            </div>
            <div class="compare-card" data-anim="right" data-delay="0.46">
              <p class="compare-label">Realidad</p>
              <p class="compare-title">Ordenar el proceso<br>primero.</p>
              <p class="compare-sub">Un formulario, un registro y un aviso claro ya resuelven mucho.</p>
            </div>
          </div>`
      },
      {
        start: 9.4, end: 16.3, theme: "dark", tag: "Así se ve",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Automatización sencilla</p>
          <h2 class="title title--md" data-anim="up" data-delay="0.08">Captura el dato, guárdalo y <em>avisa</em>.</h2>
          <div class="flow mt-30">
            <div class="flow-node" data-anim="up" data-delay="0.3"><p class="fn-tag">Paso 01</p><p class="fn-title">Formulario web</p></div>
            <span class="flow-arrow" data-anim="right" data-delay="0.44">→</span>
            <div class="flow-node flow-node--accent" data-anim="up" data-delay="0.52"><p class="fn-tag">Paso 02</p><p class="fn-title">Registro ordenado</p></div>
            <span class="flow-arrow" data-anim="right" data-delay="0.66">→</span>
            <div class="flow-node flow-node--dark" data-anim="up" data-delay="0.74"><p class="fn-tag">Paso 03</p><p class="fn-title">Aviso automático</p></div>
          </div>
          <div class="ui-card mt-24" data-anim="up" data-delay="0.92" style="display:flex;gap:16px;align-items:center;padding:18px 22px">
            <span class="big-badge" style="font-size:17px;padding:8px 13px">Sin magia</span>
            <p class="ui-h" style="font-size:27px">El dato llega completo, a la persona correcta y sin copiar y pegar.</p>
          </div>`
      },
      {
        start: 16.3, end: 24.2, theme: "cream", tag: "La regla",
        chamibot: "piensa", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Antes de la IA</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Primero ordena el proceso.<br><em>Después</em> evalúa si necesitas IA.</h2>
          <div class="stack stack--sm mt-24">
            <div class="step-card" data-anim="up" data-delay="0.28"><span class="step-num step-num--dark">01</span><div><p class="step-title">¿Qué dato entra?</p><p class="step-sub">Quién lo envía y qué necesitas saber.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.48"><span class="step-num">02</span><div><p class="step-title">¿Dónde debe quedar?</p><p class="step-sub">Una tabla, un sistema o un responsable claro.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.68"><span class="step-num step-num--red">03</span><div><p class="step-title">¿Quién recibe el aviso?</p><p class="step-sub">Y qué debe hacer cuando llega.</p></div></div>
          </div>`
      },
      {
        start: 24.2, end: 29.4, theme: "red", tag: "Hablemos claro",
        chamibot: "saluda", chamibotPos: "hero",
        html: `
          <div class="cta-wrap">
            <p class="kicker" data-anim="up" data-delay="0.04">+58Studio · +58CODE</p>
            <h2 class="cta-title" data-anim="up" data-delay="0.1" style="max-width:850px">Si tu negocio vive en hojas de cálculo y mensajes sueltos, <em>hablemos de ordenarlo</em>.</h2>
            <span class="cta-email mt-30" data-anim="up" data-delay="0.5">more58studio@gmail.com</span>
          </div>`
      }
    ],
    voice: {
      segments: [
        { scene: 0, text: "¿Tu negocio necesita inteligencia artificial? Primero, ordena un formulario.", captions: ["¿Tu negocio necesita *IA*?\nPrimero, ordena un *formulario*."] },
        { scene: 1, text: "La inteligencia artificial no arregla el desorden: lo acelera.", captions: ["La IA no arregla el desorden:\nlo *acelera*."] },
        { scene: 2, text: "Captura el dato, guárdalo y avisa. Llega completo, a la persona correcta, sin copiar y pegar.", captions: ["Captura el dato, guárdalo y *avisa*.", "Llega completo, a la persona correcta,\nsin *copiar y pegar*."] },
        { scene: 3, text: "Ordena el proceso: qué dato entra y quién recibe el aviso. Después evalúa si necesitas inteligencia artificial.", captions: ["Ordena el proceso:\nqué dato entra y quién recibe el *aviso*.", "Después evalúa si necesitas *IA*."] },
        { scene: 4, text: "Si vives en hojas de cálculo y mensajes sueltos, hablemos de ordenarlo.", captions: ["Si vives en hojas de cálculo\ny mensajes sueltos…", "*Hablemos de ordenarlo*.\nmore58studio@gmail.com"] }
      ]
    }
  },

  "2026-12-19-ross-pastry-demo": {
    title: "Ross Pastry: una web pensada para pedir sin mil mensajes",
    pillar: "Demo",
    date: "2026-12-19",
    duration: 30.0,
    coverTime: 2.4,
    scenes: [
      {
        start: 0, end: 3.6, theme: "dark", className: "hook", tag: "Demo · Proyecto entregado",
        ghost: "58", chamibot: "senala", chamibotPos: "hero",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Demo · 04/07</p>
          <h1 class="hero-title hero-title--sm" data-anim="up" data-delay="0.12">Así se ve una web pensada para <span class="hl">pedir sin mil mensajes</span>.</h1>
          <p class="hero-lede" data-anim="up" data-delay="0.54">Ross Pastry · Repostería artesanal en Coro, Falcón.</p>`
      },
      {
        start: 3.6, end: 10.8, theme: "cream", tag: "Ross Pastry · 01 Carta y galería",
        chamibot: "neutral", chamibotPos: "corner",
        html: `
          <div class="row" style="gap:28px; align-items:center">
            <div data-anim="up" data-delay="0.1" style="flex:0 0 250px">
              <div class="phone phone--sm"><img src="../../../social/assets/captures/ross-galeria-mobile.webp" alt=""></div>
            </div>
            <div class="grow" data-anim="up" data-delay="0.24">
              <p class="kicker">01 · Carta y galería</p>
              <h2 class="title title--sm">El cliente ve productos y trabajos <em>reales</em> antes de escribir.</h2>
              <p class="lede lede--sm">La carta y la galería responden la primera pregunta sin que tengas que enviar fotos una por una.</p>
            </div>
          </div>`
      },
      {
        start: 10.8, end: 17.4, theme: "dark", tag: "Ross Pastry · 02 Pasos claros",
        chamibot: "piensa", chamibotPos: "corner",
        html: `
          <div class="row" style="gap:26px; align-items:center">
            <div class="grow" data-anim="up" data-delay="0.08">
              <p class="kicker">02 · Pasos claros</p>
              <h2 class="title title--sm">Qué celebrar, fecha, tema, tamaño o una <em>referencia</em>.</h2>
              <p class="lede lede--sm">El sitio guía el pedido paso a paso para que el cliente sepa qué contar desde el primer mensaje.</p>
              <div class="chip-row mt-24">
                <span class="chip chip--accent">Celebración</span><span class="chip">Fecha</span><span class="chip">Tema</span><span class="chip">Tamaño</span><span class="chip">Referencia</span>
              </div>
            </div>
            <div data-anim="right" data-delay="0.22" style="flex:0 0 330px">
              <div class="ui-card" style="padding:14px"><img src="../../../social/assets/captures/ross-como-pedir-crop.webp" alt="" style="width:100%;border-radius:16px"></div>
            </div>
          </div>`
      },
      {
        start: 17.4, end: 23.1, theme: "cream", tag: "Ross Pastry · 03 Contacto",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <div class="row" style="gap:28px; align-items:center">
            <div data-anim="up" data-delay="0.1" style="flex:0 0 250px">
              <div class="phone phone--sm"><img src="../../../web/assets/portfolio/rosspastry-mobile.webp" alt=""></div>
            </div>
            <div class="grow" data-anim="up" data-delay="0.24">
              <p class="kicker">03 · Contacto directo</p>
              <h2 class="title title--sm">Botón de WhatsApp para <em>iniciar el pedido</em>.</h2>
              <p class="lede lede--sm">Aparece en la portada y en los puntos de contacto del sitio. Sin vueltas innecesarias.</p>
              <p class="lede lede--sm strong">Carta + galería + pasos + contacto: una ruta clara para pedir.</p>
            </div>
          </div>`
      },
      {
        start: 23.1, end: 30, theme: "red", tag: "Proyecto entregado por +58Studio",
        chamibot: "celebra", chamibotPos: "hero",
        html: `
          <div class="cta-wrap">
            <p class="kicker" data-anim="up" data-delay="0.04">Proyecto entregado por +58Studio</p>
            <h2 class="cta-title" data-anim="up" data-delay="0.1" style="max-width:820px">¿Quieres una web así para <em>tu negocio</em>?</h2>
            <p class="cta-sub" data-anim="up" data-delay="0.34">Hablemos de tu proyecto.</p>
            <span class="cta-email" data-anim="up" data-delay="0.5">more58studio@gmail.com</span>
          </div>`
      }
    ],
    voice: {
      segments: [
        { scene: 0, text: "Así se ve una web pensada para pedir sin mil mensajes.", captions: ["Así se ve una web pensada\npara *pedir sin mil mensajes*."] },
        { scene: 1, text: "Ross Pastry, repostería artesanal en Coro, Falcón. Carta y galería para ver antes de escribir.", captions: ["Ross Pastry, repostería artesanal\nen *Coro, Falcón*.", "Carta y galería para ver\nantes de *escribir*."] },
        { scene: 2, text: "El sitio guía el pedido: celebración, fecha, tema, tamaño o referencia.", captions: ["El sitio guía el pedido:\ncelebración, fecha y tema.", "Tamaño o *referencia*."] },
        { scene: 3, text: "Botón de WhatsApp para iniciar el pedido, en la portada y en los puntos de contacto.", captions: ["Botón de *WhatsApp*\npara iniciar el pedido,", "en la portada y en los\n*puntos de contacto*."] },
        { scene: 4, text: "Proyecto entregado por más cincuenta y ocho Studio. ¿Quieres una web así? Hablemos de tu proyecto.", captions: ["Proyecto entregado por *+58Studio*.", "¿Quieres una web así?\nHablemos de tu *proyecto*.", "more58studio@gmail.com"] }
      ]
    }
  },

  "2026-12-20-web-bonita": {
    title: "Una web bonita que no explica qué vendes es solo un adorno",
    pillar: "Mito / error + CTA",
    date: "2026-12-20",
    duration: 26.2,
    coverTime: 2.4,
    scenes: [
      {
        start: 0, end: 4.4, theme: "dark", className: "hook", tag: "Mito / error · 05/07",
        ghost: "web", chamibot: "alerta", chamibotPos: "hero",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Error frecuente</p>
          <h1 class="hero-title hero-title--sm" data-anim="up" data-delay="0.12">Una web <span class="hl">bonita</span> que no explica qué vendes<br>es solo un <em>adorno</em>.</h1>
          <p class="hero-lede" data-anim="up" data-delay="0.52">Y un adorno no te consigue clientes.</p>`
      },
      {
        start: 4.4, end: 11, theme: "cream", tag: "Decide en segundos", ghost: "01",
        chamibot: "piensa", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Tu visitante decide rápido</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Si tu web no responde esto, el cliente <em>se va a otra parte</em>.</h2>
          <div class="stack stack--sm mt-24">
            <div class="step-card" data-anim="up" data-delay="0.28"><span class="step-num">01</span><div><p class="step-title">¿Qué haces?</p><p class="step-sub">Tu propuesta en una frase clara.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.46"><span class="step-num">02</span><div><p class="step-title">¿Para quién?</p><p class="step-sub">Que tu cliente se reconozca.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.64"><span class="step-num">03</span><div><p class="step-title">¿Cómo te contacto?</p><p class="step-sub">Un botón visible y sin rodeos.</p></div></div>
          </div>`
      },
      {
        start: 11, end: 17.7, theme: "dark", tag: "Web que trabaja",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Una web que trabaja tiene</p>
          <h2 class="title title--md" data-anim="up" data-delay="0.08">Tres cosas que sí <em>importan</em>.</h2>
          <div class="stack stack--sm mt-24">
            <div class="step-card" data-anim="up" data-delay="0.26"><span class="step-num">01</span><div><p class="step-title">Una promesa clara en la portada</p><p class="step-sub">Qué resuelves y para quién, sin rodeos.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.46"><span class="step-num">02</span><div><p class="step-title">Prueba visual real</p><p class="step-sub">Trabajos, capturas o demos que se entiendan.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.66"><span class="step-num">03</span><div><p class="step-title">Un solo botón para contactarte</p><p class="step-sub">El siguiente paso, sin laberinto.</p></div></div>
          </div>`
      },
      {
        start: 17.7, end: 21.3, theme: "cream", tag: "Adorno vs herramienta",
        chamibot: "saluda", chamibotPos: "corner",
        html: `
          <div class="compare">
            <div class="compare-card compare-card--bad" data-anim="left" data-delay="0.1">
              <p class="compare-label">Adorno</p>
              <p class="compare-title">“Somos líderes en calidad y compromiso.”</p>
              <p class="compare-sub">Bonito, pero el visitante no sabe qué vendes ni qué hacer.</p>
            </div>
            <div class="compare-card" data-anim="right" data-delay="0.26">
              <p class="compare-label">Herramienta</p>
              <p class="compare-title">“Web profesional para tu negocio.”</p>
              <p class="compare-sub">Qué es, para quién es y cómo contactarte en un solo lugar.</p>
            </div>
          </div>
          <p class="lede mt-24 center" data-anim="up" data-delay="0.46">La diferencia no es más diseño: es <span class="strong">claridad</span>.</p>`
      },
      {
        start: 21.3, end: 26.2, theme: "red", tag: "Revisión sin rodeos",
        chamibot: "saluda", chamibotPos: "hero",
        html: `
          <div class="cta-wrap">
            <p class="kicker" data-anim="up" data-delay="0.04">+58Studio · +58CODE</p>
            <h2 class="cta-title" data-anim="up" data-delay="0.1" style="max-width:830px">Si tu web no responde esas 3 preguntas, <em>hablemos</em>.</h2>
            <span class="cta-email mt-30" data-anim="up" data-delay="0.46">more58studio@gmail.com</span>
          </div>`
      }
    ],
    voice: {
      segments: [
        { scene: 0, text: "Una web bonita que no explica qué vendes es solo un adorno.", captions: ["Una web *bonita* que no explica\nqué vendes es solo un *adorno*."] },
        { scene: 1, text: "Si no responde qué haces, para quién es y cómo contactarte, el cliente se va a otra parte.", captions: ["Si tu web no responde qué haces,\npara quién es y cómo *contactarte*…", "el cliente se va a *otra parte*."] },
        { scene: 2, text: "Una web que trabaja tiene una promesa clara, prueba visual real y un solo botón para contactarte.", captions: ["Una web que trabaja tiene\nuna promesa *clara*.", "Prueba visual real y un solo botón\npara *contactarte*."] },
        { scene: 3, text: "La diferencia no es más diseño: es claridad.", captions: ["La diferencia no es más diseño:\nes *claridad*."] },
        { scene: 4, text: "Si tu web no responde esas tres preguntas, hablemos de tu proyecto.", captions: ["Si tu web no responde esas 3 preguntas…", "*Hablemos* de tu proyecto.\nmore58studio@gmail.com"] }
      ]
    }
  },

  "2026-12-21-comardica-demo": {
    title: "COMARDICA: dos negocios, dos caminos claros en una web",
    pillar: "Demostrar",
    date: "2026-12-21",
    duration: 29.7,
    coverTime: 2.4,
    scenes: [
      {
        start: 0, end: 4.1, theme: "dark", className: "hook", tag: "Demo · Proyecto entregado",
        ghost: "2", chamibot: "senala", chamibotPos: "hero",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Demo · 06/07</p>
          <h1 class="hero-title hero-title--sm" data-anim="up" data-delay="0.12">Dos negocios.<br><span class="hl">Dos caminos claros</span><br>en una sola web.</h1>
          <p class="hero-lede" data-anim="up" data-delay="0.52">COMARDICA · Sitio corporativo bilingüe (ES / EN).</p>`
      },
      {
        start: 4.1, end: 12.2, theme: "cream", tag: "COMARDICA · Dos divisiones", ghost: "01",
        chamibot: "piensa", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">El reto</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Una empresa con dos divisiones necesita que el visitante entienda en segundos <em>dónde entrar</em>.</h2>
          <div class="row mt-24" style="gap:14px">
            <div class="ui-card grow" data-anim="up" data-delay="0.3"><p class="ui-label">División 01</p><p class="ui-h">Construcción e Ingeniería</p></div>
            <div class="ui-card grow" data-anim="up" data-delay="0.44"><p class="ui-label">División 02</p><p class="ui-h">Crude Oil Brokers</p></div>
          </div>`
      },
      {
        start: 12.2, end: 17.8, theme: "dark", tag: "COMARDICA · Estructura",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Un sitio corporativo completo</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Bilingüe <em>ES / EN</em>, con secciones que ordenan la historia.</h2>
          <div class="shots mt-20">
            <figure class="shot" data-anim="up" data-delay="0.24"><img src="../../../social/assets/captures/comardica-nosotros.webp" alt=""><figcaption>Nosotros</figcaption></figure>
            <figure class="shot" data-anim="up" data-delay="0.36"><img src="../../../social/assets/captures/comardica-proyectos.webp" alt=""><figcaption>Proyectos</figcaption></figure>
            <figure class="shot" data-anim="up" data-delay="0.48"><img src="../../../social/assets/captures/comardica-equipo.webp" alt=""><figcaption>Equipo</figcaption></figure>
            <figure class="shot" data-anim="up" data-delay="0.6"><img src="../../../social/assets/captures/comardica-contacto.webp" alt=""><figcaption>Contacto</figcaption></figure>
          </div>`
      },
      {
        start: 17.8, end: 24.1, theme: "cream", tag: "COMARDICA · Sitio publicado",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Proyecto entregado por +58Studio</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Así se ve la portada en <em>escritorio</em>.</h2>
          <div class="browser browser--big mt-20" data-anim="up" data-delay="0.24">
            <div class="browser-bar"><span class="dots"><i></i><i></i><i></i></span><span class="browser-url">comardicaweb.vercel.app</span></div>
            <div class="browser-screen" style="max-height:520px"><img src="../../../web/assets/portfolio/comardica-desktop.webp" alt="" data-zoom="1.05" data-zoom-delay="0.2" data-zoom-dur="5.2"></div>
          </div>`
      },
      {
        start: 24.1, end: 29.7, theme: "red", tag: "Tu empresa, clara desde el primer clic",
        chamibot: "celebra", chamibotPos: "hero",
        html: `
          <div class="cta-wrap">
            <p class="kicker" data-anim="up" data-delay="0.04">+58Studio · +58CODE</p>
            <h2 class="cta-title" data-anim="up" data-delay="0.1" style="max-width:850px">¿Tu empresa necesita ordenar su <em>presencia digital</em>?</h2>
            <p class="cta-sub" data-anim="up" data-delay="0.34">Hablemos de tu proyecto.</p>
            <span class="cta-email" data-anim="up" data-delay="0.5">more58studio@gmail.com</span>
          </div>`
      }
    ],
    voice: {
      segments: [
        { scene: 0, text: "Dos negocios. Dos caminos claros en una sola web.", captions: ["Dos negocios.\n*Dos caminos claros* en una sola web."] },
        { scene: 1, text: "COMARDICA tiene dos divisiones: Construcción e Ingeniería y Crude Oil Brokers. El visitante sabe dónde entrar.", captions: ["COMARDICA tiene dos divisiones:", "Construcción e Ingeniería\ny *Crude Oil Brokers*.", "El visitante sabe\n*dónde entrar*."] },
        { scene: 2, text: "Bilingüe en español e inglés: ordena nosotros, proyectos, equipo y contacto.", captions: ["Bilingüe *ES / EN*:\nnosotros, proyectos, equipo y *contacto*."] },
        { scene: 3, text: "Así se ve la portada en escritorio. Proyecto entregado por más cincuenta y ocho Studio.", captions: ["Así se ve la portada\nen *escritorio*.", "Proyecto entregado por *+58Studio*."] },
        { scene: 4, text: "¿Tu empresa necesita ordenar su presencia digital? Hablemos de tu proyecto.", captions: ["¿Tu empresa necesita ordenar\nsu *presencia digital*?", "Hablemos de tu *proyecto*.\nmore58studio@gmail.com"] }
      ]
    }
  },

  "2026-12-22-que-es-una-api": {
    title: "¿Qué es una API y cómo sirve a tu negocio?",
    pillar: "Educar",
    date: "2026-12-22",
    duration: 26.7,
    coverTime: 2.4,
    scenes: [
      {
        start: 0, end: 5.1, theme: "dark", className: "hook", tag: "Educar · 07/07",
        ghost: "API", chamibot: "piensa", chamibotPos: "hero",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Educar · 07/07</p>
          <h1 class="hero-title hero-title--sm" data-anim="up" data-delay="0.12">¿Qué es una <span class="hl">API</span>?<br>Piensa en el <em>mesero</em> entre tu web y tu negocio.</h1>
          <p class="hero-lede" data-anim="up" data-delay="0.54">Tú pides algo; alguien lo lleva, lo procesa y te trae la respuesta.</p>`
      },
      {
        start: 5.1, end: 10, theme: "cream", tag: "La idea en una frase", ghost: "01",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">En palabras simples</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">Cada vez que tu web conecta con otra herramienta, hay una <em>API</em> trabajando.</h2>
          <div class="flow mt-30">
            <div class="flow-node" data-anim="up" data-delay="0.3"><p class="fn-tag">Tú</p><p class="fn-title">Tu web</p></div>
            <span class="flow-arrow" data-anim="right" data-delay="0.44">↔</span>
            <div class="flow-node flow-node--accent" data-anim="up" data-delay="0.52"><p class="fn-tag">Mensajero</p><p class="fn-title">API</p></div>
            <span class="flow-arrow" data-anim="right" data-delay="0.66">↔</span>
            <div class="flow-node flow-node--dark" data-anim="up" data-delay="0.74"><p class="fn-tag">Destino</p><p class="fn-title">Registro o aviso</p></div>
          </div>`
      },
      {
        start: 10, end: 16.1, theme: "dark", tag: "Ejemplo cotidiano",
        chamibot: "piensa", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">Un ejemplo sencillo</p>
          <h2 class="title title--md" data-anim="up" data-delay="0.08">Alguien llena un formulario y <em>pasa esto</em>.</h2>
          <div class="stack stack--sm mt-26">
            <div class="step-card" data-anim="up" data-delay="0.28"><span class="step-num step-num--dark">01</span><div><p class="step-title">El cliente escribe sus datos</p><p class="step-sub">Nombre, necesidad y forma de contacto.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.48"><span class="step-num">02</span><div><p class="step-title">La API envía los datos a tu registro</p><p class="step-sub">Una tabla, un sistema o tu correo, según el alcance.</p></div></div>
            <div class="step-card" data-anim="up" data-delay="0.68"><span class="step-num step-num--red">03</span><div><p class="step-title">Te llega un aviso ordenado</p><p class="step-sub">Sin copiar y pegar de mil lados.</p></div></div>
          </div>`
      },
      {
        start: 16.1, end: 21.7, theme: "cream", tag: "Lo importante",
        chamibot: "senala", chamibotPos: "corner",
        html: `
          <p class="kicker" data-anim="up" data-delay="0.05">No necesitas ser técnico</p>
          <h2 class="title title--sm" data-anim="up" data-delay="0.08">No necesitas entender la jerga.<br>Necesitas saber <em>qué proceso quieres ordenar</em>.</h2>
          <div class="row mt-24" style="gap:14px">
            <div class="ui-card grow" data-anim="up" data-delay="0.3"><p class="ui-label">Pregunta 01</p><p class="ui-h">¿Qué herramientas ya usas?</p></div>
            <div class="ui-card grow" data-anim="up" data-delay="0.44"><p class="ui-label">Pregunta 02</p><p class="ui-h">¿Qué dato se pierde hoy?</p></div>
          </div>`
      },
      {
        start: 21.7, end: 26.7, theme: "red", tag: "+58CODE · Tecnología y sistemas",
        chamibot: "saluda", chamibotPos: "hero",
        html: `
          <div class="cta-wrap">
            <p class="kicker" data-anim="up" data-delay="0.04">+58CODE · Tecnología y sistemas</p>
            <h2 class="cta-title" data-anim="up" data-delay="0.1" style="max-width:850px">¿Tienes una idea para conectar tus <em>herramientas</em>?</h2>
            <p class="cta-sub" data-anim="up" data-delay="0.34">Hablemos de tu proyecto.</p>
            <span class="cta-email" data-anim="up" data-delay="0.5">more58studio@gmail.com</span>
          </div>`
      }
    ],
    voice: {
      segments: [
        { scene: 0, text: "¿Qué es una API? Piensa en el mesero entre tu web y tu negocio.", captions: ["¿Qué es una *API*?\nPiensa en el *mesero* entre tu web y tu negocio."] },
        { scene: 1, text: "Cada vez que tu web conecta con otra herramienta, hay una API trabajando.", captions: ["Cada vez que tu web conecta\ncon otra herramienta…", "hay una *API* trabajando."] },
        { scene: 2, text: "Alguien llena un formulario: la API envía los datos a tu registro y te llega un aviso ordenado.", captions: ["Alguien llena un formulario:", "La API envía los datos\na tu *registro*…", "…y te llega un *aviso ordenado*."] },
        { scene: 3, text: "No necesitas entender la jerga. Necesitas saber qué proceso quieres ordenar.", captions: ["No necesitas entender la *jerga*.", "Necesitas saber qué proceso\nquieres *ordenar*."] },
        { scene: 4, text: "¿Tienes una idea para conectar tus herramientas? Hablemos de tu proyecto.", captions: ["¿Tienes una idea para conectar\ntus *herramientas*?", "Hablemos de tu *proyecto*.\nmore58studio@gmail.com"] }
      ]
    }
  }
};
