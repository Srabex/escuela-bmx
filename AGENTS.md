# Centauros BMX Race (escuela de BMX)

Escuela presencial de BMX Race en Chihuahua. Proyecto con Jorge Acosta; Sebas lleva administración, programa y plataforma. **Independiente de BMX Mentors (plataforma de Nacho Cattana): no mezclar.** Nacho solo aparece como invitado ocasional a clínicas (sin nombre en el sitio por ahora).

## Estado (23 nov 2026)

- Cascarón de landing en `public/index.html` (HTML/CSS/JS estático, sin compilación; modelo Luigi's Clean). Todo lo que falta está marcado con `<span class="pend">Pendiente</span>` y hay una lista de pendientes al final de la página. **Ya no es borrador (28 nov 2026):** sin banner, sin `noindex` y sin lista de pendientes; lo que falta se dice al público como "Por confirmar" o "Pregúntanos por WhatsApp" (Semillero hora, sede del bowl, inscripción y clase muestra, Maps). Foto y trayectoria de Fabián ya puestas (1 dic 2026, `public/img/fabian.webp`; nombre completo Fabián Israel Chacón Rojas, en la página "Fabián Chacón"). Precios publicados: $1,200 Semillero y $1,000 niveles.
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

## Marca (logo nuevo 29 nov 2026)

- Nombre: **Centauros BMX Race** (por Villa, "el Centauro del Norte", y porque corredor y bici van como uno solo). Falta revisar IMPI.
- **Logo oficial (cerrado 29 nov 2026 con 👍 de Jorge, Héctor y Fabián):** C angular con rayas de velocidad + "CENTAUROS" itálica ancha + "BMX RACE" entre líneas, **solo versión México** (C plata #B8BCC2, rayas verde #007A4D / blanco / rojo #CE1126) para TODO. **Ya no se usa la versión negro-plata-rojo.** 3 versiones oficiales: color, una tinta blanco, una tinta negro (+ símbolo = C con rayas). Lo que cambia entre piezas es el jersey (principal negro, alterno blanco con rosa mexicano #E4007C, femenil rosa/lila), nunca el logo. **No reabrir el logo.** Sin escudo nacional ni águila. Pendiente: búsqueda en IMPI (Marcanet) y que Edder redibuje las letras para bordado grande.
- **3 dic 2026 · PROPUESTA de logo nuevo (Sebas lo reabrió; pendiente de aprobación del grupo, NO aplicar todavía):** corredor de BMX Race de lado con la estela como crin de caballo (centauro), placa con C propia, letra Anton ensanchada e inclinada con corte de rampa en la A. **Principal dorado desierto #C9A35B + blanco sobre negro #151618** (rojo #E1251B solo como alterna). Base: imagen de Gemini `diseno/marca/estela/ref-gemini-2.png` vectorizada (`limpio2.py` → `capas-v2.json`; `letras.py`; `final2.py` → `v2/svg/`, `v2/transp/`). Manual v3: `estela/v2/manual-v3.html` → `Centauros-BMX-Race-Manual-v3.pdf`; paquete `Centauros-logo-paquete.zip`; foto de perfil `perfil-b.png`. Concepto en `estela/concepto.md`. La estela redibujada a mano fue rechazada: conservar la trazada. Antes de imprimir: búsqueda inversa (Google Lens) por parecidos. Si se aprueba: aplicar a página, favicon (usar recorte perfil), OG, redes y manual. **Vista previa ya armada en la rama `logo-dorado`** (https://logo-dorado-escuela-bmx.srab17-6.workers.dev): logo nuevo en hero/pie/encabezado/registro/panel, colores dorado #C9A35B (botones con texto oscuro), favicon/íconos con el recorte del corredor, OG nueva, `previews` en `wrangler.jsonc`. Si aprueban: merge de `logo-dorado` a `main` (commit nuevo para que compile) y Depurador de Facebook.
- **3 dic 2026 (tarde) · LOGO ELEGIDO POR SEBAS: "combinado"** (pendiente de 👍 del grupo; el corredor completo quedó descartado porque al grupo le gusta más la C): la **C angular de siempre** + la **crin** (estela del corredor de Gemini, trazada: `combinado/crin_trazo.py` → `crin.json`, puesta con `translate(205 -52) skewX(-12) scale(1.1)` y recortada con máscara bajo la C) + letra de siempre (`trazos.json` 3–4) con **corte de rampa en la A** + **dorado #C9A35B, blanco y negro** (sin verde ni rojo). Se probaron y descartaron: otras letras (Anton, Archivo, etc.), C con herradura/rampa/velocidad, C convertida en herradura. Archivos: `diseno/marca/combinado/` (`combo.py`, `final.py` → `final/svg`, `final/transp`, `final/png-*`; símbolo = C con crin; ícono para perfil/favicon), manual **v4** `combinado/manual-v4.html` → `Centauros-BMX-Race-Manual-v4.pdf` (sin fotos de merch todavía), paquete `Centauros-logo-final.zip`. **Vista previa `logo-dorado` ya actualizada con este logo.** Pendiente: fotos de merch con Gemini (hombre y mujer juvenil) para el manual; si el grupo aprueba → merge `logo-dorado` a `main`, Depurador de Facebook, perfil/portada de redes y WhatsApp.
- Origen: imagen de Gemini `diseno/marca/logo-final/base.png`, vectorizada por Claude: `trazar.py` → `trazos.json` (piezas: C, rayas, nombre, BMX RACE, líneas); `generar.py` → `svg/` (todas las variantes, transparentes, ícono, símbolo, C sola); `render.py` → `png/`. Para recolorear, editar `V` en `generar.py`. Pendiente: Edder revisa nodos para bordado grande.
- En la página: `public/img/logo.svg` (= `1-mexico-transparente.svg`, hero y registro), `logo-blanco.svg` (pie), `simbolo.svg` (= `simbolo-1-mexico.svg`, encabezado, panel, entrenadores). Favicon = C con rayas tricolor recortada (`svg/favicon-mexico.svg`, sobre negro; links con `?v=2` para romper caché); apple-touch/icon-192/512 = `icono-1-mexico`. OG `public/og.jpg?v=4` (fuente `diseno/og.html`; cambiar por foto real cuando haya).
- Redes: `diseno/redes/logo-nuevo/` (perfil = símbolo México, portada-facebook con franja tricolor). Foto del grupo de WhatsApp ya cambiada (29 nov). Las anteriores de `diseno/redes/` son del logo viejo.
- **Manual v2 (29 nov 2026):** `diseno/marca/manual.html` → `Centauros-BMX-Race-Manual-de-identidad.pdf` (11 págs: esencia y voz, logo oficial, versiones oficiales y símbolo, espacio/tamaño/usos incorrectos, paleta, letras, dónde va la marca, láminas de jerseys, uso diario y equipo femenil). Láminas en `diseno/marca/aplicaciones-v2/` (`jerseys.png`, `diario.png`, `merch-ninas.png`): mockups de Gemini con los logos mal escritos tapados y reemplazados por el real (`corregir.py`, `armar-diario.py`, `termo.py`, `nombre.py` pone "NOMBRE" en la espalda). Lámina resumen `logo-final/versiones-oficiales.jpg`. El manual del logo anterior quedó como `manual-v1-corredor.html/.pdf`.
- Historial: logo anterior = corredor con rayas (`logo-principal.png`, mascota, casco); se descartaron la cola de caballo, escudo con C y crin, escudos/engranes de Gemini. Propuestas en `propuesta-jorge/` y `logo-andres/`. No pedirle a Gemini "cola de caballo" (la dibuja literal).
- Documentos con la marca en `diseno/documentos/` (HTML → PDF con Playwright).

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
