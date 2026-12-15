# Publicador local — APIs oficiales de TikTok e Instagram

**Estado (16-12-2026):** código preparado y pruebas locales en seco aprobadas (18 tests). La app gratuita de TikTok for Developers ya está creada (Login Kit + Content Posting API con Direct Post) y su página de callback está publicada en https://isaacoronam.github.io/58studio-callback/ (HTTP 200). `config.json` local ya tiene el Client Key y el redirect URI; el icono 1024×1024 está en `social/assets/tiktok-app-icon-1024.png`. El Client Secret de Sandbox se guardó y el **OAuth de TikTok en Sandbox quedó completado** (token cifrado guardado; scopes `video.publish` y `user.info.basic`). El dry-run de TikTok ya solo queda bloqueado por la **aprobación humana** de la pieza. **Aún no hay publicación ni cuenta de Instagram conectada:** falta aprobar una pieza y hacer una prueba privada `SELF_ONLY`, crear la app de Meta y, para publicación pública en TikTok, pasar la revisión y auditoría de Content Posting API.

**Objetivo:** publicar 1 video diario a las **19:00 America/Caracas (UTC-4)** desde la PC local con APIs oficiales gratuitas, previa aprobación humana semanal. Sin contraseñas, OTP, cookies ni automatización de DMs/comentarios.

## Archivos

- `publisher.py`: CLI y proveedores TikTok Content Posting API e Instagram Content Publishing API (solo biblioteca estándar de Python).
- `queue.json`: cola de la semana 1 generada por `node social/tools/build_drafts.js` (7 piezas, horario `19:00:00-04:00`, captions por plataforma). No guarda secretos.
- `approvals.json`: aprobación humana por pieza (`false` por defecto). **No la marques como aprobada sin revisar el video.**
- `config.example.json`: plantilla de configuración local (sin secretos).
- `setup_scheduler.ps1`: registra la tarea diaria de Windows Task Scheduler (por defecto solo muestra el plan; con `-Install` la instala).
- `tests/test_publisher.py`: 18 pruebas sin red (DPAPI, OAuth, payloads, flujos simulados, preflight, zona horaria, aprobaciones).

## Dónde viven los datos locales (fuera del repositorio)

- Carpeta: `%LOCALAPPDATA%\58StudioPublisher` (se puede cambiar con `STUDIO_PUBLISHER_HOME`).
- `config.json`: IDs públicos y opciones (no secretos).
- `secrets.dpapi`: secretos de app y tokens OAuth cifrados con **DPAPI de Windows** (ámbito del usuario). Nunca se imprimen ni se versionan.
- `state.json`: estado de publicación, `publish_id`/media IDs y estados OAuth pendientes.
- El repo solo guarda código, cola, aprobaciones y documentación.

## 1. Preparar la configuración local

```powershell
python social/publisher/publisher.py init
notepad "$env:LOCALAPPDATA\58StudioPublisher\config.json"
```

Rellena en `config.json` los IDs públicos cuando tengas las apps (ver abajo). Los secretos se guardan cifrados con:

```powershell
python social/publisher/publisher.py set-secret tiktok_client_secret
python social/publisher/publisher.py set-secret meta_app_secret
```

Cada comando pide el valor de forma oculta; también acepta `--value-stdin` para automatización local. **No pases secretos por el chat ni los pegues en Git.**

## 2. TikTok for Developers (gratis)

Requisitos y pasos oficiales (verificados el 15-12-2026 en `developers.tiktok.com`):

1. Entra con `more58studio@gmail.com` a https://developers.tiktok.com/ y crea una app gratuita.
2. Añade **Login Kit** (web) y **Content Posting API**. En la configuración de Content Posting API activa **Direct Post**; solicita el scope `video.publish` (y `user.info.basic` para Login Kit).
3. Registra un **redirect URI HTTPS** (TikTok exige HTTPS y rechaza `localhost`). La app ya usa `https://isaacoronam.github.io/58studio-callback/`: página estática publicada en GitHub Pages (repo `Isaacoronam/58studio-callback`) que solo muestra la URL de retorno para copiarla; no usa cookies, analítica, fuentes externas ni peticiones de red. Debe coincidir exactamente con `tiktok.redirect_uri` en `config.json`.
4. El **Client Key** (`awoym2awobu1mn79`) ya está en `tiktok.client_key`. Guarda el **Client Secret** tú mismo, sin pegarlo en el chat, con `python social/publisher/publisher.py set-secret tiktok_client_secret` (entrada oculta). Si no lo tienes, genera uno nuevo en el portal.
5. Con el secreto guardado, ejecuta `python social/publisher/publisher.py auth-url tiktok`. Abre la URL en tu navegador e inicia sesión tú; autoriza los permisos. La página de callback mostrará la URL completa: pulsa «Copiar URL» y ejecuta:
   ```powershell
   python social/publisher/publisher.py auth-exchange tiktok --redirect-url "<URL_COPIADA>"
   ```
   El código se canjea localmente; los tokens quedan cifrados. El `state` evita CSRF.
6. `publisher.py` renueva el token de acceso (2 h) con el refresh token (180 días) automáticamente; rota el refresh token en cada renovación. Si no se usa por más de 180 días, hay que repetir el OAuth.
7. **Prueba privada primero:** deja `tiktok.privacy_level` en `"SELF_ONLY"` (valor por defecto) y publica una pieza de prueba cuando esté aprobada. Según TikTok, hasta que la app pase la auditoría de Content Posting API, las publicaciones directas quedan restringidas a visualización privada. Para publicación pública diaria hay que **solicitar la auditoría** de la app (gratuita) y, cuando la aprueben, cambiar `privacy_level` a `"PUBLIC_TO_EVERYONE"`.
8. La API sube el MP4 directamente desde la PC (`FILE_UPLOAD`), sin necesidad de servidor público. Límite de 6 peticiones/minuto por token y topes diarios de publicación de TikTok.

**Error `client_key` al iniciar sesión (app en Draft):** TikTok responde «No se pudo iniciar sesión con TikTok… client_key» si se intenta autorizar con el Client Key de **Production** mientras la app no está aprobada. Para probar sin revisión hay que usar **Sandbox**:

1. En el portal de la app, cambia el toggle de **Production** a **Sandbox** y pulsa **Create Sandbox** (puedes clonar la configuración de Production). Si no aparece la opción, crea o únete a una organización en el portal.
2. En el Sandbox, confirma Login Kit (redirect URI `https://isaacoronam.github.io/58studio-callback/`), Content Posting API con Direct Post, scopes `user.info.basic` y `video.publish`, y pulsa **Apply changes**.
3. En **Sandbox settings → Target users**, añade la cuenta de TikTok que va a autorizar (inicia sesión y acepta los términos de desarrollador). Puede tardar hasta 1 hora en mostrarse.
4. Copia el **Client Key y Client Secret del Sandbox**: son distintos a los de Production (el Client Key de Sandbox suele empezar por `sb`). Actualiza `tiktok.client_key` en `config.json` y guarda el secreto de Sandbox con `set-secret tiktok_client_secret` (sobrescribe el de Production).
5. Repite `auth-url tiktok` → autorizar → `auth-exchange`. En Sandbox solo se puede publicar en privado (`SELF_ONLY`) y para los Target users; cuando la app sea aprobada y esté **Live**, vuelve a las credenciales de Production y repite OAuth.

**Datos de la app en el portal de TikTok (`+58Studio`):**

- **App icon:** `social/assets/tiktok-app-icon-1024.png` (PNG 1024×1024, ~255 KB, isotipo oficial sobre crema `#F4EBDD`).
- **Category:** Business (o Productivity si no aparece).
- **Description (91 caracteres):** `Herramienta de +58Studio para preparar y publicar contenido propio sobre desarrollo web y automatización.`
- **Scopes:** deja solo `user.info.basic` y `video.publish`; quita `video.upload` si el portal lo permite (no se usa: el publicador hace Direct Post con `FILE_UPLOAD`, no borradores).
- **Content Posting API:** Direct Post activado. **Verify domains** no hace falta con `FILE_UPLOAD`; solo sería necesario para `PULL_FROM_URL`.
- **Web/Desktop URL, Terms of Service URL y Privacy Policy URL:** pendientes hasta publicar la web, el dominio y las páginas legales reales. No inventar URLs.
- **App review:** no enviar todavía. Requiere explicación de productos/scopes (0/1000), video demo del flujo completo y, si la app nunca fue aprobada, Sandbox. Las URLs legales y la web publicada son requisito previo.

## 3. Instagram (Meta) — cuenta Creator + app gratuita

Requisitos oficiales (verificados el 15-12-2026 en `developers.facebook.com`):

1. **Cambio de cuenta (lo haces tú en la app):** perfil → ☰ → Configuración y privacidad → Tipo de cuenta y herramientas → Cambiar tipo de cuenta → Profesional → **Creador**. Es gratis y reversible.
2. Crea una app gratuita en https://developers.facebook.com/apps/ y añade el producto **Instagram** con **Instagram API** (Instagram Login). No requiere página de Facebook según la documentación vigente de Meta para este flujo.
3. Añade los permisos/scopes `instagram_business_basic` e `instagram_business_content_publish`. Configura el redirect URI HTTPS (puedes usar la misma página de callback `https://isaacoronam.github.io/58studio-callback/` si la registras igual en Meta) y actualiza `instagram.redirect_uri` en `config.json`.
4. Copia el **App ID** en `instagram.app_id` y guarda el **App Secret** con `set-secret meta_app_secret`.
5. Ejecuta `python social/publisher/publisher.py auth-url instagram`, autoriza en el navegador y canjea la URL de redirección con `auth-exchange instagram --redirect-url "..."`. Se obtiene un token de usuario de Instagram de larga duración (~60 días), renovable.
6. **Modo de subida (`instagram.upload_mode`):**
   - `resumable` (valor por defecto): crea el contenedor con `upload_type=resumable` y sube el MP4 local a `rupload.facebook.com`. La documentación de Meta indica que el upload resumible aplica a apps con **Facebook Login for Business**; si tu app usa Instagram Login puro, este paso puede no estar habilitado. **Probar con una pieza antes de confiar en este modo**; si falla, usar `public_url`.
   - `public_url`: la API de Instagram exige que el video esté en una **URL HTTPS pública** para descargarlo. Configura `instagram.media_url_template` (por ejemplo `https://tu-hosting-publico/{slug}.mp4`) y sube antes cada MP4 a ese hosting. Sin URL pública, este modo no funciona en la PC local.
7. La publicación en Instagram se hace en dos pasos: crear contenedor (`POST /<IG_ID>/media`), esperar estado `FINISHED` y publicar (`POST /<IG_ID>/media_publish`). Límite: 100 publicaciones API por cuenta cada 24 h.
8. Si la app está en modo desarrollo, el usuario administrador puede autorizar su propia cuenta; revisa en el panel de Meta si tu caso exige revisión de app para uso continuo.

## 4. Aprobación semanal

Por defecto todas las piezas están en `false` en `approvals.json`. Después de revisar video, audio, portada, caption y ortografía:

```powershell
python social/publisher/publisher.py approve 2026-12-16-vendes-por-instagram --by "Isaac"
```

O edita `social/publisher/approvals.json` a mano (`true`/`false`). Para retirar una aprobación: `approve <slug> --revoke`. El agente no debe aprobar por su cuenta ni publicar sin esa marca.

## 5. Simulación y publicación

```powershell
# Ver estado sin imprimir secretos
python social/publisher/publisher.py status

# Simulación de la próxima pieza vencida (no requiere tokens ni publica)
python social/publisher/publisher.py publish --due --dry-run --as-of "2026-12-16T23:05:00+00:00"

# Simulación de una pieza concreta
python social/publisher/publisher.py publish --slug 2026-12-16-vendes-por-instagram --dry-run

# Publicar una pieza aprobada (solo cuando todo esté configurado)
python social/publisher/publisher.py publish --slug 2026-12-16-vendes-por-instagram --platform all

# Lo que ejecutará el programador: como máximo una pieza vencida por corrida
python social/publisher/publisher.py publish --due
```

Reglas de seguridad:
- Sin aprobación no publica (en `--due` sale con código 0 e informa «pendiente de aprobación»; en `--slug` sale con error).
- Si hay varias piezas vencidas sin publicar, `--due` procesa solo la más antigua y avisa; no publica dos el mismo día.
- Si falta video, caption, permiso, app o token, el preflight lo reporta y no llama a la API.
- Si una plataforma falla, guarda el error en `state.json` (fuera del repo), no marca publicado y devuelve código 1.
- No hay reintento ciego ni publicación duplicada: una pieza ya publicada en una plataforma se omite en esa plataforma.
- Todo se registra con fecha UTC; la cola usa `-04:00` (America/Caracas).

## 6. Programador local (Windows Task Scheduler)

La PC está en zona horaria `Venezuela Standard Time` (UTC-4), así que 19:00 local = 19:00 Caracas. El script verifica la zona horaria antes de instalar.

```powershell
# Ver el plan sin instalar nada
powershell -ExecutionPolicy Bypass -File social\publisher\setup_scheduler.ps1

# Instalar la tarea diaria (requiere haber configurado tokens y aprobaciones)
powershell -ExecutionPolicy Bypass -File social\publisher\setup_scheduler.ps1 -Install
```

La tarea `58Studio Publisher diario` ejecuta `publisher.py publish --due` todos los días a las 19:00 con `StartWhenAvailable` (si la PC estaba apagada, corre al encender) y sin detenerse si usa batería. Si la PC está apagada mucho tiempo, solo se publica la pieza vencida más antigua por corrida; las demás quedan pendientes y se avisa en el log. **Aún no se ha instalado la tarea** porque no hay apps/tokens ni piezas aprobadas.

## 7. Qué falta y qué no se pudo probar

- **Hecho:** app de TikTok creada, callback publicado y registrado, icono 1024×1024 generado, `config.json` local con Client Key de Sandbox y redirect URI, videos/portadas ordenados en `social/exports/videos/` y `social/exports/imagenes/`, OAuth de TikTok Sandbox completado con token cifrado. Instagram está en modo Creator (confirmado por el usuario).
- **Pendiente del usuario:** revisar y aprobar cada pieza; crear la app gratuita de Meta y guardar `meta_app_secret`; cuando la app de TikTok pase a Live, volver a credenciales de Production y repetir OAuth.
- **Pendiente de publicación:** probar una publicación real en TikTok empezando en `SELF_ONLY` (Sandbox solo permite privado y Target users) y una en Instagram; confirmar el modo de subida de Instagram (`resumable` requiere Facebook Login for Business; `public_url` exige hosting HTTPS público del MP4).
- **Pendiente de portal/revisión:** publicar web, dominio y páginas legales reales para completar Web/Desktop URL, Terms of Service URL y Privacy Policy URL; pedir la auditoría de Content Posting API para publicación pública directa en TikTok; preparar explicación y video demo de revisión; no enviar la app a revisión todavía.
- **Pendiente de automatización:** instalar la tarea de Task Scheduler con `setup_scheduler.ps1 -Install` y ejecutar una corrida real cuando existan tokens y aprobaciones.
- Las APIs y permisos pueden cambiar; revisa la documentación oficial antes de configurar y tras cada cambio de versión.
