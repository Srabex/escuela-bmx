import { ESQUEMA_AUTORIZACION } from "./autorizacion.js";

// Panel administrativo de Legado BMX Racing (antes Centauros): alumnos, tutores, niveles y pagos.
// Protegido con Cloudflare Access (team asesorsebas). El Worker vuelve a verificar
// el token de Access y que el correo esté en ADMIN_EMAILS. Si falta la
// configuración, el panel queda cerrado (nunca abierto por error).

const TABLAS = [
  `CREATE TABLE IF NOT EXISTS alumnos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    creado TEXT NOT NULL DEFAULT (datetime('now')),
    registro_id INTEGER,
    nombre TEXT NOT NULL,
    edad INTEGER,
    nivel TEXT NOT NULL DEFAULT 'Por evaluar',
    estado TEXT NOT NULL DEFAULT 'activo',
    cuota INTEGER NOT NULL DEFAULT 1000,
    alta TEXT,
    tutor TEXT,
    parentesco TEXT,
    telefono TEXT,
    correo TEXT,
    notas TEXT
  )`,
  `CREATE TABLE IF NOT EXISTS pagos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    creado TEXT NOT NULL DEFAULT (datetime('now')),
    alumno_id INTEGER NOT NULL,
    concepto TEXT NOT NULL DEFAULT 'Mensualidad',
    mes TEXT,
    monto INTEGER NOT NULL,
    fecha TEXT NOT NULL,
    metodo TEXT,
    nota TEXT,
    registro_por TEXT
  )`,
  `CREATE INDEX IF NOT EXISTS pagos_alumno ON pagos (alumno_id)`,
];

export const NIVELES = ["Semillero", "Nivel 1", "Nivel 2", "Por evaluar"];
export const ESTADOS = ["activo", "baja"];
export const CONCEPTOS = ["Mensualidad", "Inscripción", "Clase muestra", "Otro"];
export const METODOS = ["Efectivo", "Transferencia", "Otro"];
export const cuotaDe = (nivel) => (nivel === "Semillero" ? 1200 : 1000);

let listo = false;
export async function asegurarTablasAdmin(db, esquemaRegistros) {
  if (listo) return;
  await db.prepare(esquemaRegistros).run();
  for (const sql of TABLAS) await db.prepare(sql).run();
  listo = true;
}

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" },
  });

const txt = (v, max = 120) => String(v ?? "").replace(/\s+/g, " ").trim().slice(0, max);
const entero = (v) => { const n = parseInt(String(v ?? "").replace(/[^\d-]/g, ""), 10); return Number.isFinite(n) ? n : null; };
const esFecha = (v) => /^\d{4}-\d{2}-\d{2}$/.test(v || "");
const esMes = (v) => /^\d{4}-(0[1-9]|1[0-2])$/.test(v || "");

// Mapea el texto del formulario público al nivel del panel.
export function nivelDeRegistro(t) {
  t = String(t || "");
  if (t.startsWith("Semillero")) return "Semillero";
  if (t.startsWith("Nivel 1")) return "Nivel 1";
  if (t.startsWith("Nivel 2")) return "Nivel 2";
  return "Por evaluar";
}

export function validarAlumno(d) {
  const nivel = NIVELES.includes(d.nivel) ? d.nivel : "Por evaluar";
  const r = {
    nombre: txt(d.nombre),
    edad: entero(d.edad),
    nivel,
    estado: ESTADOS.includes(d.estado) ? d.estado : "activo",
    cuota: entero(d.cuota) ?? cuotaDe(nivel),
    alta: esFecha(d.alta) ? d.alta : null,
    tutor: txt(d.tutor),
    parentesco: txt(d.parentesco, 40),
    telefono: String(d.telefono ?? "").replace(/\D/g, ""),
    correo: txt(d.correo).toLowerCase(),
    notas: txt(d.notas, 1000),
  };
  if (r.telefono.length === 12 && r.telefono.startsWith("52")) r.telefono = r.telefono.slice(2);
  const errores = [];
  if (r.nombre.length < 2) errores.push("Escribe el nombre del alumno.");
  if (r.edad !== null && !(r.edad >= 2 && r.edad <= 70)) errores.push("Revisa la edad.");
  if (r.cuota < 0 || r.cuota > 100000) errores.push("Revisa la cuota mensual.");
  if (r.telefono && r.telefono.length !== 10) errores.push("El WhatsApp debe tener 10 dígitos.");
  return { datos: r, errores };
}

export function validarPago(d) {
  const r = {
    alumno_id: entero(d.alumno_id),
    concepto: CONCEPTOS.includes(d.concepto) ? d.concepto : "Mensualidad",
    mes: esMes(d.mes) ? d.mes : null,
    monto: entero(d.monto),
    fecha: esFecha(d.fecha) ? d.fecha : null,
    metodo: METODOS.includes(d.metodo) ? d.metodo : "Efectivo",
    nota: txt(d.nota, 300),
  };
  const errores = [];
  if (!r.alumno_id) errores.push("Elige al alumno.");
  if (!(r.monto > 0 && r.monto <= 100000)) errores.push("Escribe el monto.");
  if (!r.fecha) errores.push("Elige la fecha del pago.");
  if (r.concepto === "Mensualidad" && !r.mes) errores.push("Elige de qué mes es la mensualidad.");
  if (r.concepto !== "Mensualidad") r.mes = r.mes || (r.fecha ? r.fecha.slice(0, 7) : null);
  return { datos: r, errores };
}

// ---------- Cloudflare Access ----------
const b64url = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/").padEnd(Math.ceil(s.length / 4) * 4, "=")), (c) => c.charCodeAt(0));
let certs = { claves: null, hasta: 0 };

async function verificarAccess(request, env) {
  const team = env.ACCESS_TEAM, aud = env.ACCESS_AUD;
  if (!team || !aud) return null; // sin configurar → cerrado
  const token = request.headers.get("cf-access-jwt-assertion");
  if (!token) return null;
  const [h, p, s] = token.split(".");
  if (!h || !p || !s) return null;
  const head = JSON.parse(new TextDecoder().decode(b64url(h)));
  const pay = JSON.parse(new TextDecoder().decode(b64url(p)));
  const iss = `https://${team}.cloudflareaccess.com`;
  if (pay.iss !== iss) return null;
  const auds = Array.isArray(pay.aud) ? pay.aud : [pay.aud];
  if (!auds.includes(aud)) return null;
  if (!pay.exp || pay.exp * 1000 < Date.now()) return null;
  if (!certs.claves || certs.hasta < Date.now()) {
    const r = await fetch(`${iss}/cdn-cgi/access/certs`);
    certs = { claves: (await r.json()).keys || [], hasta: Date.now() + 3600e3 };
  }
  const jwk = certs.claves.find((k) => k.kid === head.kid);
  if (!jwk) return null;
  const clave = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", clave, b64url(s), new TextEncoder().encode(h + "." + p));
  return ok ? String(pay.email || "").toLowerCase() : null;
}

const listaAdmins = (env) => String(env.ADMIN_EMAILS || "").toLowerCase().split(/[\s,;]+/).filter(Boolean);

// Devuelve el correo del admin o null. En local (localhost) se puede usar DEV_EMAIL.
export async function quienEs(request, env) {
  const url = new URL(request.url);
  let correo = null;
  if (env.DEV_EMAIL && url.hostname === "localhost") correo = env.DEV_EMAIL;
  else { try { correo = await verificarAccess(request, env); } catch (e) { console.error(e); } }
  if (!correo) return null;
  return listaAdmins(env).includes(correo) ? correo : null;
}

// ---------- Rutas ----------
export async function atenderAdmin(request, env, url, esquemaRegistros) {
  const correo = await quienEs(request, env);
  if (!correo) {
    if (url.pathname.startsWith("/api/")) return json({ ok: false, error: "Sin acceso. Entra con tu correo autorizado." }, 403);
    return new Response("Sin acceso a este panel.", { status: 403, headers: { "content-type": "text/plain; charset=utf-8", "x-robots-tag": "noindex" } });
  }
  if (!url.pathname.startsWith("/api/")) {
    const r = await env.ASSETS.fetch(new Request(new URL("/admin", url), request));
    const h = new Headers(r.headers);
    h.set("cache-control", "no-store");
    h.set("x-robots-tag", "noindex");
    return new Response(r.body, { status: r.status, headers: h });
  }
  const db = env.DB;
  await asegurarTablasAdmin(db, esquemaRegistros);
  const ruta = url.pathname.replace("/api/admin", "");
  let d = {};
  if (request.method === "POST") { try { d = await request.json(); } catch { return json({ ok: false, error: "Datos inválidos." }, 400); } }
  else if (ruta !== "/datos" && ruta !== "/encuesta-nombre" && ruta !== "/autorizaciones" && ruta !== "/autorizacion/firma") return json({ ok: false }, 405);

  if (ruta === "/encuesta-nombre") {
    await db.prepare(`CREATE TABLE IF NOT EXISTS encuesta_nombre (
      id INTEGER PRIMARY KEY AUTOINCREMENT, creado TEXT NOT NULL DEFAULT (datetime('now')),
      nombre TEXT NOT NULL, rol TEXT, respuestas TEXT NOT NULL)`).run();
    const r = await db.prepare("SELECT * FROM encuesta_nombre ORDER BY id DESC").all();
    return json({ ok: true, respuestas: r.results });
  }

  if (ruta === "/autorizaciones") {
    await db.prepare(ESQUEMA_AUTORIZACION).run();
    const r = await db.prepare("SELECT id, creado, folio, tutor, parentesco, telefono, correo, alumno, edad, opcion, nombre_pub, version, ip, cancelada, cancelada_por FROM autorizaciones ORDER BY id DESC").all();
    return json({ ok: true, autorizaciones: r.results });
  }

  if (ruta === "/autorizacion/firma") {
    await db.prepare(ESQUEMA_AUTORIZACION).run();
    const r = await db.prepare("SELECT firma FROM autorizaciones WHERE id=?").bind(entero(url.searchParams.get("id"))).first();
    return json({ ok: !!r, firma: r ? r.firma : null });
  }

  if (ruta === "/autorizacion/cancelar") {
    await db.prepare(ESQUEMA_AUTORIZACION).run();
    const quitar = d.deshacer === true;
    await db.prepare("UPDATE autorizaciones SET cancelada=?, cancelada_por=? WHERE id=?")
      .bind(quitar ? null : new Date().toISOString().slice(0, 10), quitar ? null : correo, entero(d.id)).run();
    return json({ ok: true });
  }

  if (ruta === "/datos") {
    const [a, p, r] = await db.batch([
      db.prepare("SELECT * FROM alumnos ORDER BY nombre COLLATE NOCASE"),
      db.prepare("SELECT * FROM pagos ORDER BY fecha DESC, id DESC"),
      db.prepare("SELECT * FROM registros ORDER BY id DESC"),
    ]);
    return json({ ok: true, yo: correo, alumnos: a.results, pagos: p.results, registros: r.results });
  }

  if (ruta === "/alumno") {
    const { datos: r, errores } = validarAlumno(d);
    if (errores.length) return json({ ok: false, errores }, 400);
    const id = entero(d.id);
    const campos = ["nombre", "edad", "nivel", "estado", "cuota", "alta", "tutor", "parentesco", "telefono", "correo", "notas"];
    if (id) {
      await db.prepare(`UPDATE alumnos SET ${campos.map((c) => c + "=?").join(",")} WHERE id=?`).bind(...campos.map((c) => r[c]), id).run();
      return json({ ok: true, id });
    }
    const res = await db.prepare(`INSERT INTO alumnos (${campos.join(",")}) VALUES (${campos.map(() => "?").join(",")})`).bind(...campos.map((c) => r[c])).run();
    return json({ ok: true, id: res.meta.last_row_id });
  }

  if (ruta === "/inscribir") {
    const reg = await db.prepare("SELECT * FROM registros WHERE id=?").bind(entero(d.registro_id)).first();
    if (!reg) return json({ ok: false, error: "No encontré ese registro." }, 404);
    const ya = await db.prepare("SELECT id FROM alumnos WHERE registro_id=?").bind(reg.id).first();
    if (ya) return json({ ok: true, id: ya.id });
    const nivel = nivelDeRegistro(reg.nivel);
    const notas = [reg.experiencia && "Experiencia: " + reg.experiencia, reg.equipo && "Equipo: " + reg.equipo, reg.comentarios && "Comentarios: " + reg.comentarios, reg.origen && "Se enteró por: " + reg.origen].filter(Boolean).join(" · ");
    const alta = esFecha(d.alta) ? d.alta : new Date().toISOString().slice(0, 10);
    const res = await db.prepare(
      `INSERT INTO alumnos (registro_id, nombre, edad, nivel, estado, cuota, alta, tutor, parentesco, telefono, correo, notas)
       VALUES (?,?,?,?, 'activo', ?,?,?,?,?,?,?)`
    ).bind(reg.id, reg.alumno, reg.edad, nivel, cuotaDe(nivel), alta, reg.tutor, reg.parentesco, reg.telefono, reg.correo, notas).run();
    await db.prepare("UPDATE registros SET estado='inscrito' WHERE id=?").bind(reg.id).run();
    return json({ ok: true, id: res.meta.last_row_id });
  }

  if (ruta === "/registro/estado") {
    const estado = ["espera", "contactado", "descartado"].includes(d.estado) ? d.estado : null;
    if (!estado) return json({ ok: false, error: "Estado inválido." }, 400);
    await db.prepare("UPDATE registros SET estado=? WHERE id=?").bind(estado, entero(d.id)).run();
    return json({ ok: true });
  }

  if (ruta === "/pago") {
    const { datos: r, errores } = validarPago(d);
    if (errores.length) return json({ ok: false, errores }, 400);
    const existe = await db.prepare("SELECT id FROM alumnos WHERE id=?").bind(r.alumno_id).first();
    if (!existe) return json({ ok: false, errores: ["Ese alumno no existe."] }, 400);
    const res = await db.prepare(
      "INSERT INTO pagos (alumno_id, concepto, mes, monto, fecha, metodo, nota, registro_por) VALUES (?,?,?,?,?,?,?,?)"
    ).bind(r.alumno_id, r.concepto, r.mes, r.monto, r.fecha, r.metodo, r.nota, correo).run();
    return json({ ok: true, id: res.meta.last_row_id });
  }

  if (ruta === "/pago/borrar") {
    await db.prepare("DELETE FROM pagos WHERE id=?").bind(entero(d.id)).run();
    return json({ ok: true });
  }

  return json({ ok: false, error: "Ruta no encontrada." }, 404);
}
