# +58Studio

Repositorio de trabajo de **+58Studio** para desarrollar su presencia digital y mejorar su propuesta empresarial con **OpenCode**.

Incluye la skill `58studio-business-suite`, el subagente `unidad-02-diseno` y las fuentes de contexto de la empresa (documento corporativo, logos y referencias). Todavía no contiene la web corporativa: se construirá después de la revisión de negocio.

## Estructura

- `.opencode/skills/58studio-business-suite/SKILL.md`: skill de negocio, web y crecimiento para OpenCode.
- `.opencode/agents/unidad-02-diseno.md`: subagente de diseño y auditoría UX/UI.
- `shared/58studio-growth/references/`: contexto de empresa, estrategia de negocio, principios UX, checklist web/SEO, marketing y benchmark.
- `shared/58studio-growth/assets/source-documents/Presentacion_Corporativa_58Studio.pdf`: PDF corporativo, fuente principal.
- `shared/58studio-growth/assets/brand/`: logotipo e isotipo originales.
- `install-to-project.ps1`: instalador del kit en otro proyecto.
- `kit-manifest.json`: inventario del kit.

## Uso en OpenCode

Abre OpenCode en esta carpeta. La skill se descubre en `.opencode/skills/58studio-business-suite/SKILL.md` (ID `58studio-business-suite`) y el subagente en `.opencode/agents/unidad-02-diseno.md`.

Si la sesión no los detecta, recarga o reinicia OpenCode. Ejemplos de invocación:

- “Usa la skill 58studio-business-suite en modo business-review. Analiza nuestro documento corporativo, detecta debilidades en la propuesta de negocio y propón mejoras antes de desarrollar la página web.”
- “Usa la skill 58studio-business-suite en modo web y convierte el PDF corporativo en la web de +58Studio.”
- “Delega la auditoría visual en unidad-02-diseno.”

Modos disponibles: `business-review`, `web`, `ux-review`, `seo-launch`, `social-plan`, `content` y `video`.

La skill lee sus fuentes con rutas relativas a `shared/`; mantén esa carpeta en la raíz del repositorio.

## Instalación en otro proyecto

Desde la raíz de este repo:

```powershell
.\install-to-project.ps1 -ProjectRoot "C:\ruta\del\proyecto"
```

Si PowerShell bloquea la ejecución de scripts por su política de ejecución, ejecútalo solo para esa sesión con:

```powershell
powershell -ExecutionPolicy Bypass -File .\install-to-project.ps1 -ProjectRoot "C:\ruta\del\proyecto"
```

El instalador copia `.opencode/` y `shared/` a la raíz del proyecto destino. Si un archivo ya existe, crea una copia `.58studio-backup` antes de sobrescribirlo. No instala nada globalmente.

Para usar `unidad-02-diseno` en todos los proyectos, copia `.opencode/agents/unidad-02-diseno.md` a `~/.config/opencode/agents/unidad-02-diseno.md`. En proyectos distintos a +58Studio, el agente debe aplicar la biblioteca UX de forma general y no imponer la marca +58Studio.

## Fuentes y límites

- El PDF y los PNG se adjuntan como contexto; no se sube ningún repositorio de terceros ni se incorporan sus assets.
- Los repos de Instagram/TikTok/MoneyPrinterTurbo se citan para inspección y patrones de flujo. Revisa licencias, cambios y versiones antes de instalar o reutilizar código.
- `more58studio@gmail.com` está registrado como correo destinado a abrir/configurar las cuentas sociales, no como email público de contacto.
- No se añadió número de WhatsApp, dominio, teléfono, RIF, razón social, Google Analytics ID ni datos legales inventados.
- Los textos legales requieren datos reales y revisión jurídica en las jurisdicciones aplicables.
- La skill prepara y verifica. No crea cuentas ni publica contenido automáticamente; el titular mantiene control de accesos y aprueba publicaciones.

## Actualización

La skill contiene una revisión inicial de los recursos enlazados a fecha 14-12-2026. Revalidar periódicamente documentación oficial, perfiles de referencia y versiones antes de tomar decisiones técnicas o de marketing.
