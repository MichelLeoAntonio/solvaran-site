#!/usr/bin/env python3
"""Turn the pricing design screen into the production page at /pricing/.
Paid plan buttons go to /contact/ (Request access) until the real /signup flow exists.
Run after build.py. Writes ../../pricing/ (page plus the images and stylesheet it uses)."""
import pathlib, shutil, re
HERE = pathlib.Path(__file__).parent
SRC, DST = HERE / "screens", HERE.parents[1] / "pricing"
DST.mkdir(exist_ok=True)
h = (SRC / "pricing.html").read_text()

def rep(a, b, n=None):
    global h
    c = h.count(a)
    assert c and (n is None or c == n), (a, c)
    h = h.replace(a, b)

rep("signup.html?plan=", "/contact/?plan=")
rep('<meta name="robots" content="noindex">', '''<meta name="robots" content="noindex,nofollow">
<meta name="description" content="Community is free to self-host. Managed Solvaran Cloud starts at $39 a month.">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#0B0B0D">
<meta property="og:type" content="website"><meta property="og:site_name" content="Solvaran"><meta property="og:title" content="Pricing · Solvaran"><meta property="og:description" content="Community is free to self-host. Managed Solvaran Cloud starts at $39 a month."><meta property="og:url" content="https://solvaran.com/pricing/"><meta property="og:image" content="https://solvaran.com/og/home.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">''', 1)
# footer: same destinations as the site's own footer
foot = {"Post-Fix Verification": "/post-fix-verification/", "Outcome Contracts": "/contracts/", "Verified Recovery": "/recovery/",
        "Historical Impact": "/impact/", "Outcome Graph": "/graph/", "Assurance": "/assurance/", "AI credits": "/solutions/",
        "Subscriptions": "/solutions/", "Digital fulfilment": "/solutions/", "Agent execution": "/solutions/",
        "Documentation": "https://docs.solvaran.com/", "CLI": "https://docs.solvaran.com/cli/", "TypeScript SDK": "https://docs.solvaran.com/sdk/",
        "MCP tools": "https://docs.solvaran.com/mcp/", "Packs": "/contracts/", "Contact": "/contact/", "Privacy": "/privacy/",
        "Terms": "/terms/", "Responsible disclosure": "/disclosure/"}
i = h.rfind('<footer class="bf">')
f = h[i:]
for k, v in foot.items():
    f = f.replace(f"<a>{k}</a>", f'<a href="{v}">{k}</a>')
f = f.replace('<a style="color:#F5F5F0">Pricing</a>', '<a href="/pricing/" style="color:#F5F5F0">Pricing</a>')
f = f.replace("<a>Refund policy</a>", "")
f = f.replace('<a class="brand" href="#">', '<a class="brand" href="/">')
f = f.replace('<a class="lt">Read the docs</a>', '<a class="lt" href="https://docs.solvaran.com/">Read the docs</a>')
f = f.replace('<a class="bs sm2">Synthetic demo</a>', '<a class="bs sm2" href="https://docs.solvaran.com/quickstart/">Synthetic demo</a>')
h = h[:i] + f
assert "signup.html" not in h
(DST / "index.html").write_text(h)
for a in sorted(set(re.findall(r"url\(([\w@.-]+\.png)\)", h + (SRC / "billing.css").read_text())) | {"billing.css"}):
    shutil.copy(SRC / a, DST / a)
print("wrote", DST, sorted(p.name for p in DST.iterdir()))
