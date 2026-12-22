// Autorización digital de uso de imagen y voz de alumnos (menores) — /autorizacion.
// Una fila por alumno. Guarda quién autoriza, qué opción eligió, la firma (PNG en base64),
// la versión del texto aceptado, fecha, IP y navegador. Se consulta en el panel /admin.

export const VERSION_AUTORIZACION = "v1 · 21 dic 2026";

export const ESQUEMA_AUTORIZACION = `CREATE TABLE IF NOT EXISTS autorizaciones (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  creado TEXT NOT NULL DEFAULT (datetime('now')),
  folio TEXT NOT NULL,
  tutor TEXT NOT NULL,
  parentesco TEXT,
  telefono TEXT NOT NULL,
  correo TEXT,
  alumno TEXT NOT NULL,
  edad INTEGER,
  opcion TEXT NOT NULL,
  nombre_pub TEXT NOT NULL,
  firma TEXT NOT NULL,
  version TEXT NOT NULL,
  ip TEXT,
  navegador TEXT,
  cancelada TEXT,
  cancelada_por TEXT
)`;

export const OPCIONES = {
  todas: "Sí autorizo fotos y videos individuales y en grupo",
  grupo: "Solo fotos y videos en grupo, sin ser la persona principal",
  no: "No autorizo el uso de su imagen",
};
export const NOMBRE_PUB = { pila: "Pueden usar solo su nombre de pila", no: "No publicar su nombre" };

const limpiar = (v, max = 120) => String(v ?? "").replace(/\s+/g, " ").trim().slice(0, max);
const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

export function validarAutorizacion(d) {
  const t = {
    tutor: limpiar(d.tutor),
    parentesco: limpiar(d.parentesco, 40),
    telefono: String(d.telefono ?? "").replace(/\D/g, ""),
    correo: limpiar(d.correo, 120).toLowerCase(),
    firma: String(d.firma ?? ""),
  };
  if (t.telefono.length === 12 && t.telefono.startsWith("52")) t.telefono = t.telefono.slice(2);
  const errores = [];
  if (t.tutor.split(" ").filter(Boolean).length < 2) errores.push("Escribe tu nombre completo (nombre y apellido).");
  if (!t.parentesco) errores.push("Elige tu parentesco con el alumno.");
  if (t.telefono.length !== 10) errores.push("El WhatsApp debe tener 10 dígitos.");
  if (t.correo && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(t.correo)) errores.push("Revisa el correo.");
  if (!/^data:image\/png;base64,[A-Za-z0-9+/=]+$/.test(t.firma) || t.firma.length < 1500) errores.push("Falta tu firma.");
  if (t.firma.length > 400000) errores.push("La firma es demasiado grande. Bórrala y fírmala de nuevo.");
  if (d.acepto !== "si") errores.push("Marca que leíste y aceptas la autorización.");
  const hijos = (Array.isArray(d.hijos) ? d.hijos : []).slice(0, 6).map((h) => ({
    alumno: limpiar(h?.alumno),
    edad: parseInt(h?.edad, 10),
    opcion: OPCIONES[h?.opcion] ? h.opcion : "",
    nombre_pub: NOMBRE_PUB[h?.nombre_pub] ? h.nombre_pub : "",
  }));
  if (!hijos.length) errores.push("Agrega al menos un alumno.");
  hijos.forEach((h, i) => {
    const q = hijos.length > 1 ? ` (alumno ${i + 1})` : "";
    if (h.alumno.split(" ").filter(Boolean).length < 2) errores.push("Escribe el nombre completo del alumno" + q + ".");
    if (!(h.edad >= 2 && h.edad <= 25)) errores.push("Escribe una edad válida" + q + ".");
    if (!h.opcion) errores.push("Elige qué autorizas" + q + ".");
    if (!h.nombre_pub && h.opcion !== "no") errores.push("Elige si podemos usar su nombre de pila" + q + ".");
    if (h.opcion === "no") h.nombre_pub = "no";
  });
  return { tutor: t, hijos, errores };
}

export async function guardarAutorizacion(request, env) {
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, errores: ["Datos inválidos."] }, 400); }
  if (d.sitio) return json({ ok: true, folio: "—" }); // trampa para bots
  const { tutor: t, hijos, errores } = validarAutorizacion(d);
  if (errores.length) return json({ ok: false, errores }, 400);
  await env.DB.prepare(ESQUEMA_AUTORIZACION).run();
  const folio = "LBR-" + new Date(Date.now() - 6 * 3600e3).toISOString().slice(2, 10).replace(/-/g, "") + "-" + crypto.randomUUID().slice(0, 4).toUpperCase();
  const ip = request.headers.get("cf-connecting-ip") || "";
  const nav = (request.headers.get("user-agent") || "").slice(0, 300);
  await env.DB.batch(hijos.map((h) => env.DB.prepare(
    `INSERT INTO autorizaciones (folio, tutor, parentesco, telefono, correo, alumno, edad, opcion, nombre_pub, firma, version, ip, navegador)
     VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)`
  ).bind(folio, t.tutor, t.parentesco, t.telefono, t.correo, h.alumno, h.edad, h.opcion, h.nombre_pub, t.firma, VERSION_AUTORIZACION, ip, nav)));
  return json({ ok: true, folio, fecha: new Date().toISOString(), version: VERSION_AUTORIZACION });
}
