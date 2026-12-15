# Auditoría y crecimiento orgánico en TikTok — guía ligera de +58Studio

**Base:** adaptación en español de la metodología de `aronhy/tiktok-agent-skills` (MIT; ver `social/tools/THIRD-PARTY-NOTICES.md`). Ese repositorio está pensado para TikTok Shop y anuncios pagados con un MCP de pago (KSS MCP). Aquí se conserva solo lo útil para una cuenta orgánica de servicios: **diagnóstico público con evidencia, plan de 30 días y embudo con una sola CTA**, sin costes, sin credenciales de pago y sin automatizar mensajes ni comentarios.

**Fecha:** 15 de diciembre de 2026. **Aplica a:** `@more58studio` mientras la cuenta sea orgánica y el objetivo sea llevar tráfico a `more58studio@gmail.com`.

## 1. Qué se puede y qué no se hace

| Sí | No |
|---|---|
| Revisar el perfil público y las métricas que el usuario aporte (capturas o API oficial cuando esté aprobada). | Usar cookies, scraping autenticado, contraseñas, OTP o KSS MCP de pago. |
| Citar muestras pequeñas con fecha, enlace y límites explícitos. | Rellenar datos faltantes con ceros o suponer métricas que no se midieron. |
| Proponer ganchos, guiones, formatos y un plan semanal. | Responder DMs o comentarios automáticamente, seguir cuentas o comprar interacciones. |
| Medir clics al correo, conversaciones iniciadas y leads cualificados. | Prometer ingresos, seguidores, ventas ni tiempos de respuesta no verificados. |
| Probar una variable por semana (ángulo, hook, formato, hora). | Cambiar todo a la vez y atribuir el resultado a una sola causa. |

## 2. Evidencia y confianza (A / B / C)

Todo hallazgo del diagnóstico se etiqueta:

- **A — Verificado:** dato de la app en modo profesional, panel de la cuenta, API oficial o captura directa con fecha. Ejemplo: retención media de los últimos 7 videos.
- **B — Indicio público:** lo observable sin sesión (bio, portada, títulos, número de videos, likes/comentarios visibles en una muestra). Puede variar por región, dispositivo, caché o formato de la vista.
- **C — Hipótesis:** interpretación o suposición a validar. Ejemplo: «los hooks con pregunta podrían retener más en nuestra audiencia».

Reglas:
1. Un dato faltante se escribe **«sin dato»**, nunca como cero ni como promedio inventado.
2. Una muestra pequeña no se generaliza: indica `n`, fecha y criterio de selección. Si solo se ven 10 videos, no se afirma «el mejor formato de la cuenta».
3. Las métricas de terceros (competencia) suelen ser **B**; no se comparan directamente con las **A** propias sin advertir la diferencia.
4. Cada informe separa **hechos**, **limitaciones** y **siguientes pasos**.

## 3. Diagnóstico de cuenta en 20 minutos

**Entradas:** URL pública `https://www.tiktok.com/@more58studio`, ventana de fechas (por defecto últimos 30 días), máximo de videos a revisar (por defecto 50 o todos los disponibles), objetivo del mes y 1–2 cuentas de referencia si el usuario las aporta.

1. **Perfil:** nombre visible, handle, bio (¿dice qué hace y para quién?), enlace (recordar: la web aún no está publicada; el contacto confirmado es el correo), foto, categoría si existe.
2. **Muestra de videos:** para cada pieza revisada anota fecha, pilar (Resolver, Construir en público, Desmitificar, Demo, Mito/error, Demostrar, Educar), hook visual/hablado, duración, CTA y métricas visibles. Marca la fuente: `A` (panel propio), `B` (vista pública) o `C` (hipótesis).
3. **Patrones:** qué pilares aparecen más, qué hooks se repiten, dónde está la CTA, si el formato es serie, demo, pantalla o talking head.
4. **Brechas:** qué no se está midiendo (retención, guardados, compartidos, clics al correo), qué pilar falta, qué semana quedó sin publicar.
5. **Plan de 30 días:** conserva lo que ya funciona, elige **una** hipótesis por semana y define el indicador que la validará.

Plantilla mínima de hallazgo:

```text
Hallazgo: [frase corta]
Evidencia: [A/B/C] · [fuente/enlace/fecha] · n = [n]
Límite: [qué no se puede concluir]
Acción: [cambio concreto para la próxima semana]
Métrica de éxito: [indicador + umbral acordado antes de medir]
```

## 4. Plan de crecimiento orgánico de 30 días

| Semana | Foco | Entregable | Medición |
|---|---|---|---|
| 1 | Consistencia y línea base | 7 piezas con Chamibot, voz y CTA a correo; revisión semanal | Retención media, guardados, compartidos, clics al correo (A o manual) |
| 2 | Hipótesis de hook | 2 hooks nuevos en piezas comparables, una variable a la vez | Retención en primeros 3–5 s y tasa de finalización |
| 3 | Hipótesis de formato | Alternar demo real y explicación con pantalla; mantener pilar y CTA | Guardados + compartidos + conversaciones iniciadas |
| 4 | Revisión y siguiente ciclo | Informe con evidencia A/B/C y backlog del mes siguiente | Leads cualificados y costo/tiempo de producción |

Indicadores de +58Studio, en orden de prioridad:
1. **Conversaciones iniciadas** desde el CTA de correo (señal de negocio).
2. **Guardados y compartidos** (señal de utilidad).
3. **Retención** en los primeros 3–5 s y porcentaje de visualización completa.
4. **Crecimiento de seguidores** (consecuencia, no objetivo único).

Sin métricas A todavía, el informe semanal debe decir explícitamente «datos pendientes» y registrar solo lo observado.

## 5. Contenido que genera leads (una sola CTA)

1. **Una pieza = un problema = una acción.** El CTA confirmado es «Hablemos de tu proyecto» → `more58studio@gmail.com`; no hay WhatsApp empresarial ni web publicada.
2. **CTA en el cierre y en la caption**, no tres acciones compitiendo (guardar + comentar + compartir + DM + link).
3. **Cualificación suave:** pide en el correo o en el primer contacto el tipo de negocio, qué necesita ordenar y cómo contactarle. No hay formulario ni automatización de respuesta todavía.
4. **Seguimiento manual:** el usuario responde desde su correo; el agente redacta borradores si se los pide, pero no envía mensajes ni DMs.
5. **Separación estricta:** orgánico, pagado y leads se reportan por separado; no se atribuye una venta a TikTok sin trazabilidad.

## 6. Lista de verificación semanal

- [ ] 7 piezas producidas o justificadas si falta algún día.
- [ ] Captions revisados con `caption_lint_es.py` (≤5 hashtags, una CTA, correo correcto).
- [ ] Hooks medidos con `hookscore_es.py` y guiones con `beats_es.py` antes de producir.
- [ ] Aprobación humana registrada en el calendario antes de publicar.
- [ ] Métricas registradas con fuente y nivel de evidencia; huecos marcados «sin dato».
- [ ] Aprendizajes de la semana y un experimento para la siguiente.
