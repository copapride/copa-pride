"""Flyer de las finales (Copa Oro y Copa Plata), 1080x1350 para redes / WhatsApp.
Uso: python3 herramientas/flyer_finales.py <carpeta_salida>   (con un servidor en :8765 sirviendo la raíz del repo)
Lee data.js para equipos, horarios y canchas; los equipos de cada partido se pasan acá (los ganadores/perdedores de semis)."""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
D = json.loads(subprocess.check_output(["node", "-e",
    "global.window={};eval(require('fs').readFileSync('data.js','utf8'));process.stdout.write(JSON.stringify({eq:window.LIGA_DATA.equipos,pa:window.LIGA_DATA.partidos}))"], cwd=RAIZ))
EQ = {e["id"]: e for e in D["eq"]}; PA = {p["id"]: p for p in D["pa"]}

COPAS = [
    ("oro", "COPA ORO", {"final": ("m39", "e1", "e13"), "tercero": ("m37", "e6", "e5")}),
    ("plata", "COPA PLATA", {"final": ("m40", "e14", "e4"), "tercero": ("m38", "e11", "e2")}),
]
def info(pid):
    p = PA[pid]; h = (p.get("hora") or "").replace(":00", "") ; c = p.get("cancha") or "Cancha a definir"
    return f"{h} hs" if h else "Horario a definir", c
def eq(e): x = EQ[e]; return x["nombre"], x.get("escudo", "")

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;background:#070605;overflow:hidden}
body{font-family:'Archivo',Arial,sans-serif;color:#f5f1e6}
.p{position:relative;width:1080px;height:1350px;padding:58px 70px 46px 86px;display:flex;flex-direction:column;
  background:radial-gradient(900px 620px at 50% 46%,rgba(var(--rgb),.16),transparent 70%),linear-gradient(180deg,#131110 0%,#0a0908 100%)}
.p::before{content:"";position:absolute;left:0;top:0;bottom:0;width:14px;background:linear-gradient(#e40303,#ff8c00,#ffed00,#008026,#004dff,#750787)}
.p::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.018) 0 1px,transparent 1px 44px);pointer-events:none}
.cab{display:flex;justify-content:space-between;align-items:flex-start;position:relative;z-index:1}
.ceja{font-family:'Archivo',Arial,sans-serif;font-weight:700;letter-spacing:.32em;font-size:20px;color:var(--c1)}
h1{font-family:'Anton';font-weight:400;font-size:150px;line-height:.9;margin-top:10px;background:var(--grad);-webkit-background-clip:text;color:transparent;letter-spacing:.005em}
.sub{margin-top:14px;font-size:28px;font-weight:600;color:#d8d1c0}.sub b{color:#fff}
.logo{height:150px}
.final{position:relative;z-index:1;margin-top:70px;display:flex;flex-direction:column;align-items:center}
.lbl{font-family:'Anton';font-size:42px;letter-spacing:.14em;color:#fff}
.lbl small{display:block;text-align:center;font-family:'Archivo',Arial,sans-serif;font-weight:700;font-size:18px;letter-spacing:.3em;color:var(--c1);margin-bottom:6px}
.duelo{position:relative;width:100%;display:grid;grid-template-columns:1fr 210px 1fr;align-items:center;margin-top:30px}
.eq{display:flex;flex-direction:column;align-items:center;gap:20px}
.esc{width:280px;height:280px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,rgba(255,255,255,.07),rgba(255,255,255,.015) 70%);border:2px solid rgba(var(--rgb),.55);box-shadow:0 0 0 10px rgba(var(--rgb),.06),0 20px 60px rgba(0,0,0,.6)}
.esc img{width:200px;height:200px;object-fit:contain;filter:drop-shadow(0 8px 18px rgba(0,0,0,.6))}
.nom{font-family:'Anton';font-size:44px;letter-spacing:.03em;text-transform:uppercase;text-align:center;line-height:1}
.centro{display:flex;flex-direction:column;align-items:center;gap:6px}
.copa{font-size:92px;line-height:1;filter:drop-shadow(0 0 22px rgba(var(--rgb),.55))}
.vs{font-family:'Anton';font-size:40px;color:var(--c1);letter-spacing:.1em}
.linea{position:absolute;top:140px;height:2px;background:linear-gradient(90deg,transparent,rgba(var(--rgb),.9));width:120px}
.linea.i{left:calc(50% - 105px - 118px)}.linea.d{right:calc(50% - 105px - 118px);transform:scaleX(-1)}
.pill{margin-top:34px;display:inline-flex;gap:18px;align-items:center;padding:16px 34px;border-radius:999px;background:var(--grad);color:#111;font-weight:800;font-size:30px;letter-spacing:.02em;box-shadow:0 12px 34px rgba(0,0,0,.5)}
.pill i{width:7px;height:7px;border-radius:50%;background:#111;display:block}
.ter{position:relative;z-index:1;margin-top:auto;margin-bottom:auto;border:1.5px solid rgba(var(--rgb),.35);background:rgba(255,255,255,.025);border-radius:6px;padding:24px 34px 28px;display:grid;grid-template-columns:1fr auto;align-items:center;gap:16px 26px}
.ter .tt{grid-column:1/-1;display:flex;align-items:baseline;gap:16px;font-family:'Archivo',Arial,sans-serif;font-weight:800;letter-spacing:.24em;font-size:17px;color:var(--c1);line-height:1.5}
.ter .tt b{font-family:'Anton';font-weight:400;font-size:40px;letter-spacing:.06em;color:#fff}
.mini{display:flex;align-items:center;justify-content:flex-start;gap:22px;white-space:nowrap}
.mini .e{display:flex;align-items:center;gap:14px;font-family:'Anton';font-size:32px;text-transform:uppercase}
.mini img{width:70px;height:70px;object-fit:contain}
.mini .v{font-family:'Anton';font-size:26px;color:var(--c1)}
.ter .hr{white-space:nowrap;text-align:right;font-weight:800;font-size:26px;line-height:1.3}.ter .hr small{display:block;font-weight:600;font-size:19px;color:#bdb5a3}
.pie{position:relative;z-index:1;margin-top:0;padding-top:22px;border-top:1px solid rgba(255,255,255,.12);display:flex;justify-content:space-between;align-items:center}
.pie span{font-family:'Anton';font-size:30px;letter-spacing:.08em;color:var(--c1)}
.pie img{height:62px}
.oro{--c1:#e6bd5e;--rgb:230,189,94;--grad:linear-gradient(135deg,#f3d27a 0%,#d6a23a 50%,#a8761d 100%)}
.plata .copa{filter:grayscale(1) brightness(1.35) drop-shadow(0 0 22px rgba(220,225,235,.5))}
.plata{--c1:#d3d7de;--rgb:205,211,220;--grad:linear-gradient(135deg,#ffffff 0%,#c9ced6 48%,#8d939c 100%)}
"""

def pagina(cls, titulo, d):
    fid, a, b = d["final"]; tid, c, e = d["tercero"]
    hf, cf = info(fid); ht, ct = info(tid)
    (na, ea), (nb, eb), (nc, ec), (ne, ee) = eq(a), eq(b), eq(c), eq(e)
    copa = "🏆"
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="p {cls}">
<div class="cab"><div><div class="ceja">COPA PRIDE 2026 · DEFINICIONES</div><h1>{titulo}</h1>
<div class="sub"><b>Sábado 12/12</b> · Final y 3er puesto</div></div><img class="logo" src="/img/logo-copa.png"></div>
<div class="final"><div class="lbl"><small>GRAN</small>FINAL</div>
<div class="duelo"><div class="linea i"></div><div class="linea d"></div>
<div class="eq"><div class="esc"><img src="/{ea}"></div><div class="nom">{na}</div></div>
<div class="centro"><div class="copa">{copa}</div><div class="vs">VS</div></div>
<div class="eq"><div class="esc"><img src="/{eb}"></div><div class="nom">{nb}</div></div></div>
<div class="pill">{hf}<i></i>{cf}</div></div>
<div class="ter"><div class="tt">PARTIDO POR EL<b>3ER PUESTO</b></div>
<div class="mini"><div class="e"><img src="/{ec}">{nc}</div><div class="v">VS</div><div class="e">{ne}<img src="/{ee}"></div></div>
<div class="hr">{ht}<small>{ct}</small></div></div>
<div class="pie"><span>JUNTXS POR EL DEPORTE</span><img src="/img/liga-pride.png"></div>
</div></body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for cls, tit, d in COPAS:
            html = os.path.join(RAIZ, f"_flyer_{cls}.html")
            open(html, "w").write(pagina(cls, tit, d))
            pg = await b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
            await pg.goto(f"http://localhost:8765/_flyer_{cls}.html"); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=os.path.join(OUT, f"Finales_{tit.title().replace(' ', '_')}_12-12.png"))
            await pg.close(); os.remove(html)
        await b.close()
    print("Listo:", OUT)
asyncio.run(main())
