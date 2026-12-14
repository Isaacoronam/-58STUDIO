# Fuentes externas y notas de compatibilidad

**Comprobación:** 14-12-2026. Revisa de nuevo antes de usar, porque repositorios y formatos evolucionan.

## Formato de Skills y agentes

- OpenCode Skills: https://opencode.ai/docs/skills/
  - Skill de proyecto: `.opencode/skills/<skill-id>/SKILL.md`.
  - Documentos, scripts y referencias pueden vivir junto a `SKILL.md`; el ID se deriva del path. En proyectos también detecta la ruta compatible `.agents/skills`.
- OpenCode Agents: https://opencode.ai/docs/agents
  - Agente Markdown: `.opencode/agents/<name>.md`.
  - Para subagentes, `mode: subagent`; el body es el system prompt.

## Repositorios solicitados

1. Instagram Agent Skill — https://github.com/Jakeschincariol/instagram-agent-skill
   - README describe 13 skills; incluye fórmulas de hooks para Reels, investigación de contenido destacado/outliers, caption linter y humanizer, además de perfil y planificación.
   - MIT indicada en el repo; volver a comprobar licencia antes de integrar código.
2. TikTok Skills — https://github.com/sergebulaev/tiktok-skills
   - README describe 8 skills de hooks, captions, trends, contenido semanal y humanización; el flujo usa borrador y aprobación.
   - Aclara que el paquete no genera el video final; el video debe grabarse/renderizarse por separado.
   - MIT indicada en el repo; volver a comprobar licencia antes de integrar código.
3. MoneyPrinterTurbo — https://github.com/harry0703/MoneyPrinterTurbo
   - README actual documenta WebUI, CLI, desktop, generación de guion/voz/footage/subtítulos/música; local requiere Python 3.11+ según README.
   - API keys/proveedores pueden ser necesarios y pueden tener costes.
   - La documentación advierte que parte de la música incluida por defecto procede de YouTube y puede tener problemas de copyright: eliminar/sustituir por audio autorizado.

## Referentes de contenido proporcionados por el usuario

Consulta `creator-benchmark.md` (incluida dentro de este paquete) para el estado de verificación y las lecciones iniciales. La identidad de la cuenta debe confirmarse en la plataforma oficial antes de atribuirle contenidos.

## Reglas de fuente y licencia

- Prefiere el README, la licencia, documentación y releases oficiales de cada repositorio.
- No clones ni redistribuyas repositorios completos como parte del kit de +58Studio.
- No copies scripts, fórmulas, listas de hooks o assets de terceros dentro de la skill salvo que exista base de licencia y atribución suficiente; prioriza describir procesos originales.
- Registra URL, commit/tag o fecha de revisión, licencia y diferencias relevantes al integrar.
