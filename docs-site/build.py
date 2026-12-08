#!/usr/bin/env python3
"""Builds docs.solvaran.com as static HTML into ../_docs. Content lives in content/*.md (front matter, then Markdown).
Served by the solvaran-site Vercel project: requests on host docs.solvaran.com are rewritten to /_docs/ (see vercel.json)."""
import pathlib, re, html, shutil
from render import md
HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "_docs"
ORDER = ["index","quickstart","installation","community","cloud","concepts","outcome-contracts","discovery","post-fix-verification","historical-impact","recovery","preflight","agents","evidence","integrations","cli","sdk","mcp","security","self-hosting","changelog"]
GROUPS = ["Start","Run Solvaran","Learn","Capabilities","Build","Operate"]
STATUS = {"prerelease":("Pre-release build","s-ok"),"partial":("Partly available","s-part"),"planned":("Planned, not built","s-plan")}
MARK = '<svg width="{s}" height="{s}" viewBox="0 0 64 64" aria-hidden="true"><path fill="#FF5500" d="M21 3 H60 L52 18 H31 L28 24 H47 L28 61 H4 L12 46 H33 L36 40 H17 Z"/></svg>'

def load(name):
    raw = (HERE / "content" / f"{name}.md").read_text()
    head, body = raw.split("\n---\n", 1)
    meta = dict(l.split(": ", 1) for l in head.strip().split("\n"))
    meta["slug"] = name; meta["body"] = body
    return meta

CSS = """
:root{--bg:#0B0B0D;--s1:#111214;--s2:#141518;--l:#1F2226;--l2:#2A2E34;--ink:#F5F5F0;--i2:#B4B4AC;--i3:#94948C;--o:#FF5500;--o2:#FF8A4C}
*{box-sizing:border-box}html{scroll-padding-top:84px}html,body{margin:0;background:var(--bg);color:var(--ink);font-family:'Hanken Grotesk',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.top{position:sticky;top:0;z-index:10;background:rgba(11,11,13,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--l)}.ti{max-width:1400px;margin:0 auto;height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 28px}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;font-size:18px;letter-spacing:-.02em}.brand em{font-style:normal;color:var(--i3);font-weight:500;padding-left:10px;margin-left:2px;border-left:1px solid var(--l2)}
.tr{display:flex;gap:24px;align-items:center;font-size:14px;color:var(--i2)}.tb{display:inline-flex;align-items:center;height:34px;padding:0 14px;border-radius:6px;background:var(--o);color:#0B0B0D!important;font-weight:600;font-size:14px}.tr a:hover{color:var(--ink)}
.menu{all:unset;display:none;cursor:pointer;color:var(--i2);font-size:14px}
.lay{display:grid;grid-template-columns:260px minmax(0,1fr) 220px;max-width:1400px;margin:0 auto;min-height:calc(100vh - 64px)}
.side{position:sticky;top:64px;height:calc(100vh - 64px);overflow:auto;padding:28px 18px 40px 28px;border-right:1px solid var(--l)}
.side h4{font-family:'JetBrains Mono',monospace;font-weight:500;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--i3);margin:24px 0 8px 10px}.side h4:first-child{margin-top:0}
.side a{display:flex;justify-content:space-between;align-items:center;padding:6px 10px;border-radius:6px;font-size:14px;color:var(--i2)}.side a:hover{color:var(--ink);background:#121316}
.side a[aria-current]{color:var(--ink);background:#15161A;box-shadow:inset 2px 0 0 var(--o)}
.side a i{width:6px;height:6px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #5A5E66;flex:none}
main{padding:48px 56px 80px;min-width:0}
.band{height:56px;margin:-48px -56px 28px;background:url(BAND) left top/560px 56px repeat-x;opacity:.75;-webkit-mask:linear-gradient(90deg,#000,transparent 80%);mask:linear-gradient(90deg,#000,transparent 80%)}
.st{display:inline-flex;align-items:center;gap:8px;font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--i3)}
.st i{width:7px;height:7px;border-radius:2px}.s-ok i{background:#F5F5F0}.s-part i{background:linear-gradient(90deg,#F5F5F0 50%,#3A3F46 50%)}.s-plan i{box-shadow:inset 0 0 0 1.5px #94948C}
h1{font-size:44px;font-weight:500;letter-spacing:-.03em;line-height:1.08;margin:16px 0 0}
.lede{font-size:18px;color:var(--i2);line-height:1.55;margin:14px 0 36px;max-width:680px}
article{max-width:760px}
article h2{font-size:24px;font-weight:500;letter-spacing:-.02em;margin:48px 0 0;padding-top:28px;border-top:1px solid var(--l)}
article h3{font-size:18px;font-weight:500;margin:32px 0 0}
article h2 a:hover:after,article h3 a:hover:after{content:" #";color:var(--i3)}
article p,article li{font-size:16px;line-height:1.7;color:#D6D6CF}article p{margin:14px 0 0}
article ul,article ol{margin:14px 0 0;padding-left:22px}article li{margin:6px 0}article li::marker{color:var(--i3)}
article p a,article li a,article td a,.callout a{color:var(--o2);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
article strong{color:var(--ink);font-weight:600}
code{font-family:'JetBrains Mono',monospace;font-size:.86em;background:#15161A;border:1px solid var(--l);border-radius:4px;padding:1px 5px;color:#E8E8E1}
.code{position:relative;margin:18px 0 0;background:#0E0F11;border:1px solid var(--l);border-radius:8px}
.code pre{margin:0;padding:38px 18px 18px;overflow:auto}.code pre code{background:none;border:0;padding:0;font-size:13.5px;line-height:1.65;color:#E8E8E1}
.cl{position:absolute;left:16px;top:12px;font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--i3)}
.cp{all:unset;cursor:pointer;position:absolute;right:12px;top:8px;font-size:12px;color:var(--i3);padding:3px 8px;border-radius:4px}.cp:hover,.cp:focus-visible{color:var(--ink);background:#1A1B1F}
.tw{margin:18px 0 0;overflow-x:auto;border:1px solid var(--l);border-radius:8px}
table{width:100%;border-collapse:collapse;font-size:14px}th{text-align:left;font-weight:500;color:var(--ink);background:#111214;padding:12px 14px;border-bottom:1px solid var(--l)}
td{padding:11px 14px;border-bottom:1px solid #18191C;color:#D0D0C9;vertical-align:top;line-height:1.55}tr:last-child td{border-bottom:0}
.callout{margin:18px 0 0;padding:16px 18px;border-left:2px solid var(--o);background:#111214;border-radius:0 8px 8px 0;font-size:15px;line-height:1.65;color:#D6D6CF}
.pn{display:flex;justify-content:space-between;gap:16px;margin-top:64px;padding-top:24px;border-top:1px solid var(--l)}
.pn a{flex:1;padding:16px 18px;border:1px solid var(--l);border-radius:8px}.pn a:hover{border-color:var(--l2)}.pn a.n{text-align:right}
.pn small{display:block;font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--i3)}.pn b{display:block;font-weight:500;margin-top:6px}
.toc{position:sticky;top:64px;height:calc(100vh - 64px);overflow:auto;padding:48px 24px 40px 8px}.toc h4{font-family:'JetBrains Mono',monospace;font-weight:500;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--i3);margin:0 0 12px}
.toc a{display:block;font-size:13px;color:var(--i3);padding:5px 0}.toc a:hover{color:var(--ink)}
footer{border-top:1px solid var(--l)}.fi{max-width:1400px;margin:0 auto;padding:24px 28px;display:flex;justify-content:space-between;gap:16px;font-size:12.5px;color:#7C7C76}
@media(max-width:1199px){.lay{grid-template-columns:240px minmax(0,1fr)}.toc{display:none}}
@media(max-width:799px){.lay{grid-template-columns:1fr}.side{display:none;position:fixed;inset:64px 0 0 0;height:auto;background:var(--bg);z-index:9;border:0}.side.open{display:block}.menu{display:inline-block!important}.tr .hide{display:none}
main{padding:32px 20px 64px}.band{margin:-32px -20px 22px}h1{font-size:34px}.lede{font-size:16px}.fi{flex-direction:column}.ti{padding:0 20px}}
"""

def page(meta, prev, nxt, all_meta):
    rel = "" if meta["slug"] == "index" else "../"
    url = lambda s: rel + ("" if s == "index" else s + "/") or "./"
    body, toc = md(meta["body"])
    body = re.sub(r'href="/(?!/)([^"]*)"', lambda m: f'href="{rel}{m.group(1)}"' if m.group(1) else f'href="{rel or "./"}"', body)
    side = ""
    for g in GROUPS:
        items = [m for m in all_meta if m["group"] == g]
        side += f"<h4>{g}</h4>" + "".join(f'<a href="{url(m["slug"])}"{" aria-current=page" if m["slug"] == meta["slug"] else ""}>{html.escape(m["nav"])}{"<i title=Planned></i>" if m["status"] == "planned" else ""}</a>' for m in items)
    st, sc = STATUS[meta["status"]]
    tochtml = ("<h4>On this page</h4>" + "".join(f'<a href="#{s}">{html.escape(t)}</a>' for s, t in toc)) if toc else ""
    pn = '<nav class="pn" aria-label="Previous and next">' + (f'<a href="{url(prev["slug"])}"><small>Previous</small><b>{html.escape(prev["nav"])}</b></a>' if prev else "<span></span>") + (f'<a class="n" href="{url(nxt["slug"])}"><small>Next</small><b>{html.escape(nxt["nav"])}</b></a>' if nxt else "") + "</nav>"
    title = meta["title"] + (" · Solvaran Docs" if meta["slug"] != "index" else "")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(meta['desc'])}"><meta name="theme-color" content="#0B0B0D">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet"><link rel="stylesheet" href="{rel}docs.css"></head><body>
<header class="top"><div class="ti"><a class="brand" href="{url('index')}">{MARK.format(s=24)}Solvaran<em>Docs</em></a>
<div class="tr"><a class="hide" href="https://solvaran.com/">solvaran.com</a><a class="hide" href="https://solvaran.com/contact/">Contact</a><a class="tb hide" href="{url('quickstart')}">Quickstart</a><button class="menu" type="button" aria-expanded="false" aria-controls="side">Menu</button></div></div></header>
<div class="lay"><nav class="side" id="side" aria-label="Documentation">{side}</nav>
<main><div class="band" aria-hidden="true"></div><span class="st {sc}"><i></i>{st}</span>
<h1>{html.escape(meta['title'])}</h1><p class="lede">{html.escape(meta['desc'])}</p>
<article>{body}</article>{pn}</main>
<aside class="toc" aria-label="On this page">{tochtml}</aside></div>
<footer><div class="fi"><span>&copy; 2026 Solvaran · Pre-release documentation</span><span>Time is explicit. Unknown is an answer.</span></div></footer>
<script>document.querySelectorAll('.cp').forEach(function(b){{b.onclick=function(){{navigator.clipboard&&navigator.clipboard.writeText(b.parentNode.querySelector('code').innerText).then(function(){{b.textContent='Copied';setTimeout(function(){{b.textContent='Copy'}},1400)}})}}}});
var m=document.querySelector('.menu'),s=document.getElementById('side');m.onclick=function(){{var o=s.classList.toggle('open');m.setAttribute('aria-expanded',o)}};</script>
</body></html>"""

if __name__ == "__main__":
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    metas = [load(n) for n in ORDER]
    for i, m in enumerate(metas):
        d = OUT if m["slug"] == "index" else OUT / m["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(m, metas[i-1] if i else None, metas[i+1] if i + 1 < len(metas) else None, metas))
    (OUT / "docs.css").write_text(CSS.replace("BAND", "band-dots@2x.png"))
    shutil.copy(HERE.parent / "favicon.svg", OUT / "favicon.svg")
    shutil.copy(HERE / "assets/band-dots@2x.png", OUT / "band-dots@2x.png")
    (OUT / "404.html").write_text((OUT / "index.html").read_text())
    print("built", len(metas), "pages")
