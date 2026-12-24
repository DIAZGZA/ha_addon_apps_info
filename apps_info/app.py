#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inventario de Apps — panel (ingress) de add-ons instalados en Home Assistant.

Lee la lista de add-ons del Supervisor y muestra, por cada uno: nombre, slug,
versión instalada, estado, si hay una versión nueva disponible (version_latest) y
la fecha de la última actualización DETECTADA por este panel.

El Supervisor NO expone una fecha de actualización por add-on, así que la
calculamos nosotros: guardamos en /data la versión vista de cada add-on y, cuando
detectamos que cambia, anotamos la fecha. En la primera observación se marca como
«base» (desde cuándo empezamos a vigilar).

Solo librería estándar.
"""
import html as _html
import json
import logging
import os
import sys
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

LOG = logging.getLogger("apps_info")

SUPERVISOR = "http://supervisor"
SUPERVISOR_TOKEN = (os.environ.get("SUPERVISOR_TOKEN") or "").strip()
WEB_PORT = int(os.environ.get("WEB_PORT", "8099"))
VERSION = (os.environ.get("ADDON_VERSION") or "").strip()
SHOW_STOPPED = (os.environ.get("SHOW_STOPPED", "true") or "").lower() in ("1", "true", "yes", "on")
try:
    SCAN_MIN = int(os.environ.get("SCAN_INTERVAL_MIN", "30") or 30)
except ValueError:
    SCAN_MIN = 30
SCAN_MIN = max(5, min(1440, SCAN_MIN))
DATA_FILE = "/data/state.json"
_LOCK = threading.Lock()


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().replace(microsecond=0).isoformat()


def sup_addons():
    """Devuelve (lista_addons, error)."""
    if not SUPERVISOR_TOKEN:
        return None, ("No hay SUPERVISOR_TOKEN. Este panel debe ejecutarse como add-on de "
                      "Home Assistant con hassio_api: true y hassio_role: manager.")
    req = urllib.request.Request(SUPERVISOR + "/addons",
                                 headers={"Authorization": "Bearer " + SUPERVISOR_TOKEN})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return None, "Supervisor HTTP %s: %s" % (e.code, e.read().decode("utf-8", "replace")[:200])
    except Exception as e:  # noqa: BLE001
        return None, "No se pudo contactar con el Supervisor: %s" % e
    return (((d or {}).get("data") or {}).get("addons") or []), None


def _valid_slug(s) -> bool:
    s = (s or "").strip()
    return bool(s) and all(c in "abcdefghijklmnopqrstuvwxyz0123456789_-" for c in s)


def sup_update(slug: str):
    """Actualiza un add-on a su última versión vía Supervisor. Devuelve (ok, error)."""
    if not SUPERVISOR_TOKEN:
        return False, "No hay SUPERVISOR_TOKEN."
    if not _valid_slug(slug):
        return False, "slug no válido"
    req = urllib.request.Request(SUPERVISOR + "/addons/%s/update" % slug, data=b"{}", method="POST",
                                 headers={"Authorization": "Bearer " + SUPERVISOR_TOKEN,
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            r.read()
        return True, None
    except urllib.error.HTTPError as e:
        return False, "Supervisor HTTP %s: %s" % (e.code, e.read().decode("utf-8", "replace")[:200])
    except Exception as e:  # noqa: BLE001
        return False, "No se pudo actualizar: %s" % e


def load_state() -> dict:
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:  # noqa: BLE001
        return {}


def save_state(st: dict) -> None:
    try:
        os.makedirs("/data", exist_ok=True)
        tmp = DATA_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(st, f, ensure_ascii=False)
        os.replace(tmp, DATA_FILE)
    except Exception as e:  # noqa: BLE001
        LOG.warning("No se pudo guardar el estado: %s", e)


def scan():
    """Escanea el Supervisor, actualiza /data y devuelve (filas, error)."""
    addons, err = sup_addons()
    if err:
        return None, err
    with _LOCK:
        st = load_state()
        now = now_iso()
        changed = False
        for a in addons:
            slug = a.get("slug")
            ver = str(a.get("version"))
            rec = st.get(slug)
            if rec is None:
                st[slug] = {"version": ver, "first_seen": now, "last_change": now,
                            "baseline": True, "name": a.get("name")}
                changed = True
            elif str(rec.get("version")) != ver:
                rec["version"] = ver
                rec["last_change"] = now
                rec["baseline"] = False
                rec["name"] = a.get("name")
                changed = True
        if changed:
            save_state(st)
        rows = []
        for a in addons:
            if a.get("state") != "started" and not SHOW_STOPPED:
                continue
            slug = a.get("slug")
            rec = st.get(slug, {})
            rows.append({
                "name": a.get("name") or slug,
                "slug": slug,
                "version": str(a.get("version")),
                "version_latest": str(a.get("version_latest")),
                "update": bool(a.get("update_available")),
                "state": a.get("state"),
                "last_change": rec.get("last_change"),
                "baseline": bool(rec.get("baseline", False)),
                "repository": a.get("repository"),
                "url": a.get("url"),
            })
    rows.sort(key=lambda r: (not r["update"], (r["name"] or "").lower()))
    updates = sum(1 for r in rows if r["update"])
    return {"rows": rows, "total": len(rows), "updates": updates,
            "scanned_at": now_iso(), "scan_min": SCAN_MIN}, None


def _scanner_loop():
    while True:
        time.sleep(SCAN_MIN * 60)
        try:
            scan()
        except Exception as e:  # noqa: BLE001
            LOG.warning("escaneo periódico falló: %s", e)


class Handler(BaseHTTPRequestHandler):
    server_version = "AppsInventory/1.0"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        if LOG.isEnabledFor(logging.DEBUG):
            LOG.debug("web: " + fmt, *args)

    def _send(self, body, status=200, ctype="text/html; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        try:
            self.wfile.write(data)
        except Exception:  # noqa: BLE001
            pass

    def _path(self):
        return self.path.split("?", 1)[0].rstrip("/") or "/"

    def do_GET(self):
        p = self._path()
        if p.endswith("/data"):
            payload, err = scan()
            if err:
                self._send(json.dumps({"error": err}), status=502, ctype="application/json")
            else:
                self._send(json.dumps(payload, ensure_ascii=False), ctype="application/json")
            return
        if p.endswith("/health"):
            self._send(json.dumps({"ok": bool(SUPERVISOR_TOKEN)}), ctype="application/json")
            return
        self._send(INDEX_HTML.replace("__VERSION__", _html.escape(VERSION or "—")))

    def do_POST(self):
        p = self._path()
        if not p.endswith("/update"):
            self._send(json.dumps({"error": "not found"}), status=404, ctype="application/json")
            return
        length = int(self.headers.get("Content-Length", 0) or 0)
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except Exception:  # noqa: BLE001
            self._send(json.dumps({"error": "JSON inválido"}), status=400, ctype="application/json")
            return
        slug = (body.get("slug") or "").strip()
        if not _valid_slug(slug):
            self._send(json.dumps({"error": "slug no válido"}), status=400, ctype="application/json")
            return
        ok, msg = sup_update(slug)
        if ok:
            scan()  # refresca el estado tras actualizar (anota la nueva versión y su fecha)
        self._send(json.dumps({"ok": ok, "error": None if ok else msg}, ensure_ascii=False),
                   status=200 if ok else 502, ctype="application/json")


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                        datefmt="%H:%M:%S", stream=sys.stdout)
    # Primer escaneo (crea la base de fechas) y lanzamiento del vigilante periódico.
    try:
        _, err = scan()
        if err:
            LOG.warning("primer escaneo: %s", err)
    except Exception as e:  # noqa: BLE001
        LOG.warning("primer escaneo falló: %s", e)
    threading.Thread(target=_scanner_loop, daemon=True).start()
    httpd = ThreadingHTTPServer(("0.0.0.0", WEB_PORT), Handler)
    LOG.info("Inventario de Apps escuchando en :%d (escaneo cada %d min)", WEB_PORT, SCAN_MIN)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


INDEX_HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Inventario de Apps</title>
<style>
  :root{
    --bg:#0f1115; --card:#171a21; --line:#272b36; --txt:#e8eaf0; --mut:#9aa3b2;
    --accent:#03a9f4; --upd:#ffb300; --ok:#4caf50; --stop:#6b7280; --err:#ef5350;
  }
  *{box-sizing:border-box;}
  body{margin:0;background:var(--bg);color:var(--txt);
       font-family:system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;}
  header{display:flex;align-items:center;gap:10px;padding:14px 18px;
         background:linear-gradient(90deg,#11151c,#171a21);border-bottom:1px solid var(--line);
         position:sticky;top:0;z-index:5;}
  header b{font-size:17px;} header small{color:var(--mut);}
  .wrap{padding:16px 18px 40px;}
  .bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:14px;}
  .chip{background:var(--card);border:1px solid var(--line);border-radius:999px;
        padding:6px 12px;font-size:13px;color:var(--mut);}
  .chip b{color:var(--txt);}
  .chip.upd{border-color:var(--upd);color:var(--upd);} .chip.upd b{color:var(--upd);}
  button{background:var(--accent);color:#031018;border:0;border-radius:8px;
         padding:8px 14px;font-weight:600;cursor:pointer;}
  button:disabled{opacity:.6;cursor:default;}
  button.up{background:var(--upd);color:#241a00;padding:4px 11px;font-size:12px;margin-left:8px;border-radius:7px;}
  input[type=search]{background:var(--card);border:1px solid var(--line);color:var(--txt);
         border-radius:8px;padding:8px 12px;min-width:200px;}
  table{width:100%;border-collapse:collapse;background:var(--card);
        border:1px solid var(--line);border-radius:12px;overflow:hidden;}
  th,td{padding:11px 12px;text-align:left;border-bottom:1px solid var(--line);font-size:14px;
        vertical-align:top;}
  th{color:var(--mut);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em;
     cursor:pointer;user-select:none;white-space:nowrap;}
  tr:last-child td{border-bottom:0;}
  tr.hasupd{background:rgba(255,179,0,.06);}
  .slug{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:var(--mut);font-size:12px;}
  .ver{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;}
  .pill{display:inline-block;padding:2px 9px;border-radius:999px;font-size:12px;font-weight:600;}
  .pill.ok{background:rgba(76,175,80,.15);color:#8bd98e;}
  .pill.stop{background:rgba(107,114,128,.2);color:#b3b9c4;}
  .pill.upd{background:rgba(255,179,0,.18);color:#ffcb52;}
  .pill.cur{background:rgba(3,169,244,.15);color:#6fd0ff;}
  .date small{color:var(--mut);}
  .base{color:var(--mut);font-size:11px;}
  .msg{padding:16px;border:1px solid var(--line);border-radius:12px;background:var(--card);color:var(--mut);}
  .err{border-color:var(--err);color:#ff9a97;}
  .foot{color:var(--mut);font-size:11px;text-align:center;padding:14px;}
  a{color:var(--accent);text-decoration:none;}
</style>
</head>
<body>
<header>
  <b>📦 Inventario de Apps</b>
  <small>v__VERSION__ · add-ons instalados</small>
</header>
<div class="wrap">
  <div class="bar">
    <span class="chip">Total: <b id="c-total">—</b></span>
    <span class="chip upd" id="c-upd-chip">Con actualización: <b id="c-upd">—</b></span>
    <input type="search" id="q" placeholder="Filtrar por nombre o slug…">
    <button id="refresh">Refrescar</button>
    <span class="chip" id="c-when"></span>
  </div>
  <div id="out"><div class="msg">Cargando…</div></div>
</div>
<div class="foot">Inventario de Apps v__VERSION__ · DIAZGZA · for Home Assistant</div>
<script>
const out=document.getElementById('out'), q=document.getElementById('q'), btn=document.getElementById('refresh');
let DATA=null, sortKey='upd', sortDir=-1;
function esc(s){return (s==null?'':String(s)).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));}
function fdate(iso,base){
  if(!iso) return '<span class="base">—</span>';
  const d=new Date(iso); if(isNaN(d)) return esc(iso);
  const s=d.toLocaleString(undefined,{year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'});
  return esc(s)+(base?' <span class="base">(base)</span>':'');
}
function render(){
  if(!DATA){return;}
  if(DATA.error){out.innerHTML='<div class="msg err">'+esc(DATA.error)+'</div>';return;}
  document.getElementById('c-total').textContent=DATA.total;
  document.getElementById('c-upd').textContent=DATA.updates;
  document.getElementById('c-upd-chip').style.display=DATA.updates?'':'none';
  document.getElementById('c-when').textContent='Escaneado: '+fdate(DATA.scanned_at,false).replace(/<[^>]+>/g,'');
  const term=(q.value||'').toLowerCase();
  let rows=DATA.rows.filter(r=>!term||(r.name||'').toLowerCase().includes(term)||(r.slug||'').toLowerCase().includes(term));
  rows.sort((a,b)=>{
    let va,vb;
    if(sortKey==='upd'){va=a.update?1:0;vb=b.update?1:0;}
    else if(sortKey==='date'){va=a.last_change||'';vb=b.last_change||'';}
    else {va=(a[sortKey]||'').toString().toLowerCase();vb=(b[sortKey]||'').toString().toLowerCase();}
    if(va<vb)return -1*sortDir; if(va>vb)return 1*sortDir; return 0;
  });
  if(!rows.length){out.innerHTML='<div class="msg">No hay add-ons que mostrar.</div>';return;}
  let h='<table><thead><tr>'+
    '<th data-k="name">Nombre</th><th data-k="slug">Slug</th>'+
    '<th data-k="version">Versión</th><th data-k="date">Última actualización</th>'+
    '<th data-k="upd">Nueva versión</th><th data-k="state">Estado</th></tr></thead><tbody>';
  for(const r of rows){
    const upd=r.update
      ? '<span class="pill upd">⬆ '+esc(r.version_latest)+'</span>'+
        '<button class="up" data-slug="'+esc(r.slug)+'" data-name="'+esc(r.name)+'">Actualizar</button>'
      : '<span class="pill cur">al día</span>';
    const st=r.state==='started'
      ? '<span class="pill ok">en marcha</span>'
      : '<span class="pill stop">'+esc(r.state||'—')+'</span>';
    h+='<tr class="'+(r.update?'hasupd':'')+'">'+
       '<td>'+esc(r.name)+'</td>'+
       '<td class="slug">'+esc(r.slug)+'</td>'+
       '<td class="ver">'+esc(r.version)+'</td>'+
       '<td class="date">'+fdate(r.last_change,r.baseline)+'</td>'+
       '<td>'+upd+'</td>'+
       '<td>'+st+'</td></tr>';
  }
  h+='</tbody></table>';
  out.innerHTML=h;
  out.querySelectorAll('th[data-k]').forEach(th=>th.onclick=()=>{
    const k=th.dataset.k; if(sortKey===k){sortDir*=-1;}else{sortKey=k;sortDir=(k==='upd'||k==='date')?-1:1;}
    render();
  });
  out.querySelectorAll('button.up').forEach(b=>b.onclick=async()=>{
    if(!confirm('¿Actualizar "'+b.dataset.name+'" a la última versión?\n\nPuede tardar un rato (descarga o compila la imagen).'))return;
    b.disabled=true; b.textContent='Actualizando…';
    try{
      const r=await fetch('update',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({slug:b.dataset.slug})});
      const j=await r.json();
      if(j.ok){ b.textContent='✓ Actualizado'; setTimeout(load,800); }
      else { b.disabled=false; b.textContent='Actualizar'; alert('No se pudo actualizar: '+(j.error||'error')); }
    }catch(e){ b.disabled=false; b.textContent='Actualizar'; alert('Error de red: '+e); }
  });
}
async function load(){
  btn.disabled=true; btn.textContent='Refrescando…';
  try{
    const r=await fetch('data',{headers:{'Cache-Control':'no-cache'}});
    DATA=await r.json();
  }catch(e){DATA={error:'No se pudo cargar: '+e};}
  render();
  btn.disabled=false; btn.textContent='Refrescar';
}
btn.onclick=load; q.oninput=render;
load();
setInterval(load, 120000);
</script>
</body>
</html>
"""


if __name__ == "__main__":
    raise SystemExit(main())
