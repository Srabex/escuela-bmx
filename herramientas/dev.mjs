// Servidor local: simula D1 con node:sqlite y los assets de public/.
// Uso: node herramientas/dev.mjs  →  http://localhost:8787 (panel en /admin sin login)
import { DatabaseSync } from "node:sqlite";
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join } from "node:path";
import worker from "../worker/index.js";

const sql = new DatabaseSync(process.env.DB_FILE || ":memory:");
const stmt = (q, args = []) => ({
  bind: (...a) => stmt(q, a),
  async run() { const r = sql.prepare(q).run(...args); return { meta: { last_row_id: Number(r.lastInsertRowid), changes: r.changes } }; },
  async all() { return { results: sql.prepare(q).all(...args) }; },
  async first() { return sql.prepare(q).get(...args) ?? null; },
});
const DB = { prepare: (q) => stmt(q), batch: (l) => Promise.all(l.map((s) => s.all())) };
const tipos = { ".html": "text/html; charset=utf-8", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".ico": "image/x-icon", ".svg": "image/svg+xml", ".webmanifest": "application/manifest+json" };
const ASSETS = { async fetch(req) {
  let p = new URL(req.url).pathname; if (p === "/") p = "/index.html"; else if (!extname(p)) p += ".html";
  try { return new Response(await readFile(join("public", p)), { headers: { "content-type": tipos[extname(p)] || "application/octet-stream" } }); }
  catch { return new Response("No encontrado", { status: 404 }); }
} };
const env = { DB, ASSETS, ACCESS_TEAM: "asesorsebas", ACCESS_AUD: "", ADMIN_EMAILS: "prueba@local", DEV_EMAIL: process.env.DEV_EMAIL ?? "prueba@local" };

createServer(async (req, res) => {
  const body = ["GET", "HEAD"].includes(req.method) ? undefined : await new Promise((ok) => { const c = []; req.on("data", (d) => c.push(d)); req.on("end", () => ok(Buffer.concat(c))); });
  const r = await worker.fetch(new Request("http://localhost:8787" + req.url, { method: req.method, headers: req.headers, body }), env);
  res.writeHead(r.status, Object.fromEntries(r.headers)); res.end(Buffer.from(await r.arrayBuffer()));
}).listen(8787, () => console.log("http://localhost:8787"));
