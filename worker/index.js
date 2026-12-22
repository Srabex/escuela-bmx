// Legado BMX Racing (antes Centauros BMX Race): sitio estático + lista de espera en D1 + panel /admin.
import { atenderAdmin } from "./admin.js";
import { guardarAutorizacion } from "./autorizacion.js";

const DOMINIO = "legadobmx.com";
// Dominios viejos o alternos que se redirigen al principal (solo GET/HEAD; los POST se atienden igual).
const REDIRIGIR = new Set(["www.legadobmx.com", "centaurosbmxrace.com", "www.centaurosbmxrace.com"]);

export const ESQUEMA = `CREATE TABLE IF NOT EXISTS registros (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  creado TEXT NOT NULL DEFAULT (datetime('now')),
  estado TEXT NOT NULL DEFAULT 'espera',
  alumno TEXT NOT NULL,
  edad INTEGER,
  nivel TEXT,
  experiencia TEXT,
  equipo TEXT,
  tutor TEXT NOT NULL,
  parentesco TEXT,
  telefono TEXT NOT NULL,
  correo TEXT,
  origen TEXT,
  comentarios TEXT
)`;

let listo = false;
async function asegurarTablas(db) {
  if (listo) return;
  await db.prepare(ESQUEMA).run();
  listo = true;
}

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

const limpiar = (v, max = 120) => String(v ?? "").replace(/\s+/g, " ").trim().slice(0, max);

export function validar(d) {
  const r = {
    alumno: limpiar(d.alumno),
    edad: parseInt(d.edad, 10),
    nivel: limpiar(d.nivel, 40),
    experiencia: limpiar(d.experiencia, 60),
    equipo: limpiar(d.equipo, 60),
    tutor: limpiar(d.tutor),
    parentesco: limpiar(d.parentesco, 40),
    telefono: String(d.telefono ?? "").replace(/\D/g, ""),
    correo: limpiar(d.correo, 120).toLowerCase(),
    origen: limpiar(d.origen, 60),
    comentarios: limpiar(d.comentarios, 500),
  };
  if (r.telefono.length === 12 && r.telefono.startsWith("52")) r.telefono = r.telefono.slice(2);
  const errores = [];
  if (r.alumno.split(" ").filter(Boolean).length < 2) errores.push("Escribe el nombre completo del alumno (nombre y apellido).");
  if (!(r.edad >= 2 && r.edad <= 70)) errores.push("Escribe una edad válida.");
  if (r.tutor.split(" ").filter(Boolean).length < 2) errores.push("Escribe el nombre completo del papá, mamá o tutor.");
  if (r.telefono.length !== 10) errores.push("El WhatsApp debe tener 10 dígitos.");
  if (r.correo && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(r.correo)) errores.push("Revisa el correo.");
  return { datos: r, errores };
}

async function registrar(request, env) {
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, errores: ["Datos inválidos."] }, 400); }
  if (d.sitio) return json({ ok: true }); // trampa para bots
  const { datos: r, errores } = validar(d);
  if (errores.length) return json({ ok: false, errores }, 400);
  await asegurarTablas(env.DB);
  await env.DB.prepare(
    `INSERT INTO registros (alumno, edad, nivel, experiencia, equipo, tutor, parentesco, telefono, correo, origen, comentarios)
     VALUES (?,?,?,?,?,?,?,?,?,?,?)`
  ).bind(r.alumno, r.edad, r.nivel, r.experiencia, r.equipo, r.tutor, r.parentesco, r.telefono, r.correo, r.origen, r.comentarios).run();
  return json({ ok: true });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (REDIRIGIR.has(url.hostname) && (request.method === "GET" || request.method === "HEAD")) {
      url.hostname = DOMINIO;
      return Response.redirect(url.toString(), 301);
    }
    if (/^\/admin(\/|\.html)?$/.test(url.pathname) || url.pathname.startsWith("/api/admin/")) {
      try { return await atenderAdmin(request, env, url, ESQUEMA); }
      catch (e) { console.error(e); return json({ ok: false, error: "Error del servidor: " + (e.message || e) }, 500); }
    }
    if (url.pathname === "/api/autorizacion") {
      if (request.method !== "POST") return json({ ok: false }, 405);
      try { return await guardarAutorizacion(request, env); }
      catch (e) { console.error(e); return json({ ok: false, errores: ["No pudimos guardar la autorización. Intenta de nuevo o escríbenos por WhatsApp."] }, 500); }
    }
    if (url.pathname === "/nombre" || url.pathname === "/nombre.html") return Response.redirect(new URL("/", url).toString(), 302);
    if (url.pathname === "/api/registro") {
      if (request.method !== "POST") return json({ ok: false }, 405);
      try { return await registrar(request, env); }
      catch (e) { console.error(e); return json({ ok: false, errores: ["No pudimos guardar el registro. Intenta de nuevo o escríbenos por WhatsApp."] }, 500); }
    }
    return env.ASSETS.fetch(request);
  },
};
