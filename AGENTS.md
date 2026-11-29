# Centauros BMX Race (escuela de BMX)

Escuela presencial de BMX Race en Chihuahua. Proyecto con Jorge Acosta; Sebas lleva administración, programa y plataforma. **Independiente de BMX Mentors (plataforma de Nacho Cattana): no mezclar.** Nacho solo aparece como invitado ocasional a clínicas (sin nombre en el sitio por ahora).

## Estado (23 nov 2026)

- Cascarón de landing en `public/index.html` (HTML/CSS/JS estático, sin compilación; modelo Luigi's Clean). Todo lo que falta está marcado con `<span class="pend">Pendiente</span>` y hay una lista de pendientes al final de la página. **Ya no es borrador (28 nov 2026):** sin banner, sin `noindex` y sin lista de pendientes; lo que falta se dice al público como "Por confirmar" o "Pregúntanos por WhatsApp" (Semillero hora, sede del bowl, inscripción y clase muestra, trayectoria y foto de Fabián, Maps). Precios publicados: $1,200 Semillero y $1,000 niveles.
- Publicado en el Worker `escuela-bmx`: https://escuela-bmx.srab17-6.workers.dev (build vacío, deploy `npx wrangler deploy`, producción en `main`).
- **Dominio: centaurosbmxrace.com** (comprado en Cloudflare, 28 nov 2026). Conectado como Custom domain del Worker (raíz y www, 28 nov 2026). Canonical, og:url y og:image ya apuntan ahí.
- Correo oficial: **hola@centaurosbmxrace.com** → Email Routing de Cloudflare a centaurosbmxrace@gmail.com (catch-all también al Gmail). Solo se publica hola@. **Envío (28 nov 2026):** Gmail "Enviar como" hola@ por SMTP de Resend. Google quita "Enviar como" con SMTP de terceros en enero 2027: revisar entonces (Google Workspace, app de correo o Cloudflare Email Sending, que ya tiene SMTP en `smtp.mx.cloudflare.net:465`, usuario `api_token`).
- Redes apartadas (28 nov 2026): Instagram y Facebook "Centauros BMX Race" con perfil y portada (`diseno/redes/`). No se publica nada hasta el 15 dic 2026.
- Plan: inscripciones abren 15 dic 2026 (liga de inscripción con lista de espera + panel admin de alumnos, tutores, nivel y pagos); clases arrancan en enero 2027.

## Lista de espera (28 nov 2026)

- Página `/registro` (`public/registro.html`): alumno (nombre completo, edad, nivel, experiencia, bici y casco) y tutor (nombre completo, parentesco, WhatsApp, correo opcional, cómo se enteró, comentarios) + casilla de aviso de datos. Guarda en D1 `centaurosbmx` (ID eef98d17-339a-4c97-a0d2-0cfbc5d32e59), tabla `registros` (se crea sola; `estado` = 'espera'). Worker `worker/index.js` (`/api/registro`, redirige www → raíz). Botón en `#inscripcion` de la portada.
- Los registros se ven y se inscriben en el panel `/admin` (pestaña Lista de espera). `estado`: espera, contactado, inscrito, descartado.

## Panel administrativo `/admin` (28 nov 2026)

- `public/admin.html` + `worker/admin.js` (rutas `/admin` y `/api/admin/*`). Misma D1 `centaurosbmx`; tablas nuevas que se crean solas: `alumnos` (nombre, edad, nivel Semillero/Nivel 1/Nivel 2/Por evaluar, estado activo/baja, cuota, alta, tutor, parentesco, telefono, correo, notas, registro_id) y `pagos` (alumno_id, concepto Mensualidad/Inscripción/Clase muestra/Otro, mes YYYY-MM, monto, fecha, metodo, nota, registro_por = correo del admin).
- Pestañas: **Cobranza** (por mes: pagado / debe / meses atrás, botón Registrar pago y Recordar por WhatsApp al tutor), **Alumnos** (buscar, filtros, editar, historial, descargar CSV), **Lista de espera** (Inscribir → pasa a alumnos con cuota de su nivel; WhatsApp marca "contactado"; Descartar), **Pagos del mes** (por fecha de pago, total por forma de pago, borrar).
- Mensualidades empiezan en `INICIO = "2027-01"` (en `admin.html`); un alumno debe desde max(INICIO, mes de alta). Cuota por defecto: Semillero $1,200, demás $1,000 (editable por alumno para descuentos).
- **Acceso:** Cloudflare Access (team `asesorsebas`), app con rutas `centaurosbmxrace.com/admin` y `centaurosbmxrace.com/api/admin`. El Worker verifica el token de Access (`ACCESS_TEAM`, `ACCESS_AUD`) y que el correo esté en `ADMIN_EMAILS` (vars en `wrangler.jsonc`). Si `ACCESS_AUD` está vacío el panel responde 403 (cerrado, nunca abierto). App de Access "Centauros Panel" creada el 28 nov 2026 (One-time PIN, sesión 1 mes, política "dmins Centauros"); para dar acceso a alguien: agregar su correo en esa política Y en `ADMIN_EMAILS`.
- Probar en local: `node herramientas/dev.mjs` → http://localhost:8787/admin (D1 simulada con `node:sqlite`, sin login gracias a `DEV_EMAIL` solo en localhost).

## Marca (25 nov 2026, propuesta en revisión)

- Nombre: **Centauros BMX Race** (por Villa, "el Centauro del Norte", y porque corredor y bici van como uno solo). Falta revisar IMPI, dominio y redes.
- **Logo oficial (25 nov 2026): corredor con rayas de velocidad** (la cola de caballo se quitó; las rayas son el guiño sutil al centauro). Original: `diseno/marca/logo-oficial-gemini.jpg`; sin fondo: `diseno/marca/logo-principal.png`. En la página: mascota `public/img/centauro.webp` e ícono/favicon = casco. Manual de identidad: https://claude.ai/artifact/VCkmgNmGMtMym56snYCsLp (Design System). Versiones a una tinta (negro/blanco), mascota calcomanía y casco en `diseno/marca/`; manual en PDF `diseno/marca/Centauros-BMX-Race-Manual-de-identidad.pdf` (fuente `manual.html`) con mockups de merch en `diseno/marca/aplicaciones/`. Pendiente vector de Edder. Idea de rayas en forma de cola (28 nov 2026): se probó dibujarlas en código y a Sebas no le gustó (se veía chueco); se revirtió y se queda el logo actual. No pedirle a Gemini "cola de caballo" (la dibuja literal). Boceto en `diseno/marca/boceto-cola/`.
- Página alineada al manual (25 nov 2026): fondo blanco hueso #F6F4EF, logo una tinta blanco en el pie, OG `public/og.jpg` (fuente `diseno/og.html`, mascota; cambiar por foto real cuando haya), `site.webmanifest`, `favicon.ico`.
- Documentos con la marca en `diseno/documentos/` (propuesta de pago para Fabián, HTML → PDF con Playwright).

### Logo nuevo (29 nov 2026, en votación)

- Los socios pidieron logo nuevo. Descartados: corredor actual con rayas, escudo con C y crin (no les gustó la "colita"), escudos y engranes de Gemini. **Base elegida por Jorge y Héctor:** C angular con rayas de velocidad + "CENTAUROS" itálica ancha + "BMX RACE" entre líneas (imagen de Gemini `diseno/marca/logo-final/base.png`).
- Vectorizado por Claude (`trazar.py` → `trazos.json`; `generar.py` → `svg/`; `render.py` → `png/`). Piezas: C, rayas, nombre, BMX RACE, líneas. Variantes: 1 México (rayas verde/blanco/rojo), 2 marca (rojo/tierra + plata), 3 negro-plata-rojo; cada una en oscuro, claro y transparente, más ícono (C con rayas) y una tinta blanco/negro. Lámina para votar: `opciones-color.jpg`.
- **No tocar página, favicon, redes ni manual hasta que elijan color.** Después: cambiar todo de un jalón y pedir a Edder revisión fina del vector para bordado.

## Datos confirmados

- Sedes: pista **La Cantera** (Parque Extremo La Cantera) y **ciclopista de la Ciudad Deportiva**. Bowl: lugar pendiente.
- Horario: martes y jueves 6:00 pm pista; miércoles 6:00 pm ciclopista; sábado 9:00 am bowl. Semillero martes y jueves (hora pendiente).
- Edades: Semillero de 3–4 a 6 años con bici de balance (strider); de 6 en adelante, ya con pedales, entrenan con los demás. Después del Semillero hay 2 niveles: Nivel 1 = principiante e intermedio; Nivel 2 = experto.
- Precios tentativos: Semillero $1,200/mes; demás $1,000/mes. Inscripción y clase muestra pendientes.
- Entrenador principal: **Fabián** (corredor de BMX). Auxiliares sin nombre todavía (Carlos Luis Mateo no ha confirmado: no ponerlo).
- Ya tienen sensores y ProGate.
- Gimnasio, nutriólogo y psicólogo deportivo: ideas de Jorge, sin convenio todavía (marcados como pendiente).
- WhatsApp de prueba: el de Sebas, 614 235 5166 (`WA` en el script). Mensajes empiezan "Hola, vengo de la página de Centauros BMX Race." Ya cambiado a "Hola, vengo de centaurosbmxrace.com".

## Tono y mensaje

- Diferenciador: **metodología**. Entrenan corredores profesionales (Jorge pidió plural, 23 nov 2026) y entrenan "lado a lado" (side by side: el entrenador rueda junto al niño simulando competencia). Entrena alguien que ha sentido la bici (no solo condición física y fuerza) y enseña con tacto y paciencia para que los niños quieran seguir.
- Por qué nace (Héctor, socio, 25 nov 2026): que los niños aprendan y se diviertan (si no, se aburren y se van en 5–6 años); técnicas y disciplinas nuevas, no siempre lo mismo; BMX para todos (compitan o no); formar comunidad donde el que sabe comparte. Sección `#porque` en la página.
- No pelear con nadie ni prometer de más: no decir "la primera" ni "la única", no nombrar a otras escuelas.
- Nombre: no usar "Dorados de Chihuahua" (marca de los equipos profesionales).
- Formulario de inscripción sin fecha de nacimiento ni datos médicos (menores; eso se ve en persona).

## Antes de publicar (estándar `claude/estandar-sitios.md`)

- Nombre, logo y colores; OG 1200×630 con foto real (`diseno/og.html` → `public/og.jpg`); favicon .ico/.png, apple-touch-icon, icon-192/512, `site.webmanifest`; datos estructurados `SportsActivityLocation`; quitar banner y `noindex`; robots y sitemap.
- Cloudflare: Import a repository → `Srabex/escuela-bmx`, build vacío, deploy `npx wrangler deploy`.
