"""Pricing page and the prelaunch signup state, rendered from commercial/catalog.json (the single commercial source)."""
import json, pathlib, html as H
ROOT = pathlib.Path(__file__).resolve().parents[2]
CAT = json.loads((ROOT / "commercial" / "catalog.json").read_text())

def money(v):
    return f"${v:,.0f}" if float(v).is_integer() else f"${v:,.2f}"

CSS = """
.lab{font-family:inherit;font-size:13px;letter-spacing:0;text-transform:none;color:var(--i3)}
.seg small{font-family:inherit;font-size:12.5px;letter-spacing:0;color:var(--o2);font-weight:500}
h1,h2,.lead,.sub,.fine,.cmpnote{text-wrap:balance}
.sec{padding-top:150px;text-align:center}.sec h2{font-size:46px;font-weight:500;letter-spacing:-.03em;line-height:1.08;margin:22px 0 0}
.sec .lead{color:var(--i2);font-size:17px;line-height:1.55;max-width:560px;margin:16px auto 0}
.ph-plans{text-align:center;padding-top:24px}.tg{display:flex;flex-direction:column;align-items:center;gap:16px}.tgl{margin:0;color:var(--i3);font-size:14px}.ph-hero .sub{max-width:560px;margin-left:auto;margin-right:auto}
.win,.plan{background:#121316;border:1px solid #24272C;border-radius:10px;overflow:hidden;position:relative;text-align:left}
.wh{display:flex;justify-content:space-between;align-items:center;height:46px;padding:0 20px;border-bottom:1px solid #1F2226}
.wn{display:flex;align-items:center;gap:9px;font-size:14px;font-weight:500}.sq{width:7px;height:7px;border-radius:2px;background:#3A3F46;flex:none}
.pick{color:var(--o2)}
/* community band */
.comm{margin-top:64px}.comm .band{height:56px;background-size:520px 56px}
.comm .cb,.ent .eb,.intel .ib{display:grid;grid-template-columns:1fr 1fr;gap:56px;padding:6px 36px 36px}
.comm h3{font-size:30px;font-weight:500;letter-spacing:-.025em;margin:0;line-height:1.15}
.comm .cp{display:flex;align-items:baseline;gap:10px;margin-top:18px}.comm .cp b{font-size:44px;font-weight:500;letter-spacing:-.04em;line-height:1}.comm .cp span{color:var(--i3);font-size:15px}
.comm p{color:var(--i2);font-size:15px;line-height:1.6;margin:16px 0 0;max-width:440px}
.comm .acts{display:flex;gap:10px;margin-top:26px;flex-wrap:wrap}
.btn-off{opacity:.55;cursor:default}
.note2{font-size:12.5px;color:var(--i3);margin-top:16px}
.ticks{list-style:none;margin:0;padding:0;display:grid;gap:14px;font-size:14.5px;color:var(--ink)}.ticks li{display:flex;gap:12px;align-items:flex-start;line-height:1.4}.ticks svg{flex:none;margin-top:3px}
.comm .ticks{grid-template-columns:1fr 1fr;column-gap:28px;align-content:center;padding-top:30px}
/* plans */
.plans{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:20px;position:relative;z-index:1}
.plan{display:flex;flex-direction:column}.plan.feat .sq{background:var(--o)}.plan.feat{border-color:#3B2A1F}
.plan .band{height:56px;background-size:520px 56px}
.pc{padding:2px 26px 28px;display:flex;flex-direction:column;flex:1}
.tag{color:var(--i2);font-size:14.5px;line-height:1.5;margin:0 0 22px;min-height:44px}
.price{display:flex;align-items:baseline;gap:8px}.amt{font-size:52px;font-weight:500;letter-spacing:-.04em;line-height:1;transition:opacity .2s}.per{color:var(--i3);font-size:15px}
.eq{margin-top:12px;font-size:13.5px;color:var(--i3);min-height:20px}.eq b{color:var(--ink);font-weight:500}
.plan .cta{margin-top:26px}
.plan .ticks{margin-top:26px;padding-top:22px;border-top:1px solid #1F2226}
.fine{margin-top:22px;font-size:13px;color:var(--i3);text-align:center;line-height:1.6}
.hz{height:300px;width:100vw;margin:-58px 0 0 calc(50% - 50vw);background:url(dome@2x.png) center bottom/1440px 300px no-repeat;pointer-events:none;-webkit-mask:linear-gradient(transparent,#000 30%,#000 88%,transparent);mask:linear-gradient(transparent,#000 30%,#000 88%,transparent)}
/* enterprise */
.win.ent{margin-top:-30px;z-index:1}.ent .eb{grid-template-columns:1fr 1.25fr;padding-top:32px}
.ent h3,.intel h3{font-size:28px;font-weight:500;letter-spacing:-.025em;line-height:1.18;margin:0;max-width:440px}
.ent .ep{font-size:15px;color:var(--i2);margin-top:14px}.ent .acts{margin-top:24px}
.ent .ticks{grid-template-columns:1fr 1fr;column-gap:28px;align-content:start;padding-top:8px}
/* compare */
.legend{display:flex;flex-wrap:wrap;gap:12px 28px;justify-content:center;margin-top:30px;font-size:14px;color:var(--i2)}.legend>span{display:inline-flex;align-items:center;gap:10px}.legend .ic{width:16px;height:16px;display:inline-grid;place-items:center;flex:none}
.cmp{margin-top:36px;overflow:visible}
.cmp table{width:100%;border-collapse:separate;border-spacing:0;font-size:14px}
.cmp thead th{position:sticky;top:0;z-index:3;background:#121316;text-align:left;padding:20px 18px 18px;border-bottom:1px solid #24272C;vertical-align:bottom;font-weight:500}
.cmp thead th:first-child{width:36%;border-top-left-radius:10px}.cmp thead th:last-child{border-top-right-radius:10px}
.tn{display:block;font-size:16px}.tp{display:block;font-size:13px;color:var(--i3);margin-top:6px;font-weight:400}
.cmp td,.cmp tbody th{padding:13px 18px;border-bottom:1px solid #1A1C20;text-align:left;font-weight:400;vertical-align:middle}
.cmp tbody th{color:var(--i2)}
.cmp .gh th{padding:0;border-bottom:1px solid #24272C}
.gbtn{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:flex;align-items:center;justify-content:space-between;padding:26px 18px 12px;font-size:14px;font-weight:600;letter-spacing:-.005em;color:var(--ink)}
.gbtn:focus-visible{outline:2px solid var(--o2);outline-offset:-2px}
.gbtn svg{transition:transform .2s}.gbtn[aria-expanded=false] svg{transform:rotate(-90deg)}
tbody.closed tr:not(.gh){display:none}
.cell{display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--ink)}
.cell.m{color:var(--i3)}.cell.pl{color:var(--i3)}
.cell .pd{width:6px;height:6px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #94948C}
.cell .gd{width:7px;height:7px;border-radius:2px;background:var(--o)}
.dash{color:#4A4F57}
.tip{all:unset;cursor:help;position:relative;display:inline-grid;place-items:center;width:16px;height:16px;border-radius:50%;margin-left:6px;vertical-align:-3px;color:#6E6E68}
.tip:focus-visible{outline:2px solid var(--o2)}
.tip [role=tooltip]{position:absolute;left:50%;bottom:calc(100% + 8px);transform:translateX(-50%);width:260px;padding:10px 12px;background:#1C1E22;border:1px solid #2E333A;border-radius:6px;font-family:'Hanken Grotesk',sans-serif;font-size:12.5px;line-height:1.5;color:var(--i2);opacity:0;visibility:hidden;transition:opacity .15s;z-index:5;pointer-events:none;text-align:left}
.tip:hover [role=tooltip],.tip:focus [role=tooltip]{opacity:1;visibility:visible}
.cmp tfoot td{padding:18px;border-top:1px solid #24272C}.cmp tfoot a{height:38px;font-size:14px;width:100%}
.pick-plan,.cmp-cta{display:none}
.cmpnote{margin:16px 0 0;font-size:13px;color:var(--i3);text-align:center;line-height:1.6}
/* intelligence + billing */
.bento{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:56px;text-align:left}
.win{display:flex;flex-direction:column}.win .frag{flex:1;padding:8px 26px 0;min-height:230px;display:flex;align-items:center;justify-content:center}.win .band{flex:none}
.win .cap{padding:26px 28px 28px}.win .cap b{display:block;font-size:18px;font-weight:500;letter-spacing:-.01em}.win .cap span{display:block;color:var(--i3);font-size:14.5px;margin-top:8px;line-height:1.5}
.win.intel{margin-top:56px}.intel .ib{grid-template-columns:1fr 1fr;padding-top:10px}
.intel p{color:var(--i2);font-size:15px;line-height:1.6;margin:16px 0 0;max-width:440px}.intel .ticks{margin-top:26px}.ih{font-size:14px;font-weight:500;color:var(--ink);margin:0 0 6px}
.chips{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:0 28px;align-content:start}.chips li{display:flex;align-items:center;gap:12px;padding:13px 0;border-bottom:1px solid #1F2226;font-size:14.5px;color:var(--ink)}.ring{width:7px;height:7px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #94948C;flex:none}
.models{margin-top:30px;padding-top:22px;border-top:1px solid #1F2226}.models div{display:flex;justify-content:space-between;gap:16px;padding:7px 0;font-size:14px;color:var(--i2)}.models b{font-weight:500;color:var(--ink)}
.rc,.ml{width:100%;max-width:380px;background:#0E0F11;border:1px solid #24272C;border-radius:8px}
.rc .rh{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;border-bottom:1px solid #1F2226;font-size:13px}
.rc .rr{display:flex;justify-content:space-between;padding:11px 18px;font-size:13px;color:var(--i2);border-bottom:1px solid #191B1E}.rc .rr b{font-weight:500;color:var(--ink)}.rc .rr.t{border-bottom:0;color:var(--ink)}
.yr{width:100%;max-width:400px}.yr .bar{display:grid;grid-template-columns:repeat(12,1fr);gap:4px;margin-top:10px}.yr .bar i{height:30px;border-radius:3px;background:#2A2D33}
.yr .bar.y i{background:#C03D00}.yr .bar.y i:nth-child(n+11){background:transparent;box-shadow:inset 0 0 0 1px #FF5500}
.yr .yl{display:flex;justify-content:space-between;font-size:12.5px;color:var(--i3);margin-top:20px}.yr .yl b{color:var(--ink);font-weight:500}
.ml .mr{display:flex;gap:12px;align-items:center;padding:13px 16px;border-bottom:1px solid #191B1E;font-size:13px}.ml .mr:last-child{border-bottom:0}
.ml .av{width:26px;height:26px;border-radius:6px;background:#1C1E22;display:grid;place-items:center;flex:none}
.ml .mr div{flex:1;min-width:0}.ml .mr div b{display:block;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ml .mr div span{color:var(--i3);font-size:12px}.ml .d{font-size:11.5px;color:var(--i3)}.ml .dim{opacity:.5}
/* faq */
.faq{max-width:820px;margin:48px auto 0;text-align:left;border-top:1px solid #1F2226}
.faq details{border-bottom:1px solid #1F2226}.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:22px 0;font-size:17px}
.faq summary::-webkit-details-marker{display:none}.faq details[open] .pm{transform:rotate(45deg)}.pm{transition:transform .2s;flex:none}
.faq p{margin:-6px 0 22px;color:var(--i2);font-size:15.5px;line-height:1.6;max-width:660px}
.close{text-align:center;padding-top:170px}.close h2{font-size:76px;font-weight:500;letter-spacing:-.035em;line-height:1.02;margin:24px 0 0}
.close .acts{display:flex;gap:12px;justify-content:center;margin-top:36px}.close .hz{margin-top:20px}
.bf{max-width:1200px;margin:0 auto 40px;border:1px solid #23262B;border-radius:14px;background:#101113;padding:52px 56px 26px;position:relative}
.bfi{display:flex;justify-content:space-between;gap:40px}.bfl p{color:var(--i3);font-size:14.5px;line-height:1.6;margin:18px 0 0}
.bfb{display:flex;gap:10px;margin-top:26px}.lt{display:inline-flex;align-items:center;height:38px;padding:0 16px;border-radius:6px;background:#EDEDE6;color:#0B0B0D;font-size:14px;font-weight:500}.sm2{height:38px;font-size:14px;padding:0 16px}
.bfc{display:grid;grid-template-columns:repeat(5,auto);gap:46px}.bfc div{display:flex;flex-direction:column;gap:14px;font-size:13.5px;color:var(--i3)}.bfc b{color:var(--ink);font-weight:500;font-size:13.5px;margin-bottom:4px}
.bfx{display:flex;justify-content:space-between;gap:20px;border-top:1px solid #1F2226;margin-top:56px;padding-top:22px;font-size:12.5px;color:#7C7C76}
@media(max-width:1099px){
 .close h2{font-size:58px}.sec h2{font-size:38px}
 .comm .cb,.ent .eb,.intel .ib{grid-template-columns:1fr;gap:28px}.comm .ticks{padding-top:0}
 .plans{grid-template-columns:1fr;max-width:560px;margin-left:auto;margin-right:auto;gap:16px}.tag{min-height:0}
 .hz{margin-top:-46px;height:240px;background-size:1150px 240px}.ent{margin-top:-20px}
 .bento{grid-template-columns:1fr}
 .cmp thead th{top:0}.cmp td,.cmp tbody th{padding:12px 12px}.cmp thead th{padding:18px 12px 16px}.cmp tfoot td{padding:14px 10px}
 .bf{margin:0 28px 28px;padding:40px 36px 22px}.bfi{flex-direction:column}.bfc{grid-template-columns:repeat(3,1fr);gap:30px}
}
@media(max-width:599px){
 .close h2{font-size:40px}.sub{font-size:16px}.sec{padding-top:110px}.sec h2{font-size:31px}
 .comm .cb,.ent .eb,.intel .ib{padding:4px 20px 24px}.ent .eb{padding-top:24px}.comm h3,.ent h3,.intel h3{font-size:25px}.comm .ticks,.ent .ticks,.chips{grid-template-columns:1fr}.legend{display:grid;grid-template-columns:auto auto;justify-content:center;gap:12px 28px;font-size:13.5px}
 .comm .acts{flex-direction:column}.comm .acts>*{width:100%}.models div{flex-direction:column;gap:2px}.models span{font-size:13px;color:var(--i3)}
 .amt{font-size:46px}.pc{padding:2px 22px 24px}
 .hz{margin-top:-30px;height:190px;background:url(dome-m@2x.png) center bottom/780px 190px no-repeat}
 .cmp{margin-top:28px;overflow:visible}.cmp thead{display:none}.cmp tfoot{display:none}
 .cmp td,.cmp tbody th{padding:13px 16px}.cmp tbody th{width:62%}
 .cmp td{display:none}.cmp[data-col="1"] td:nth-child(2),.cmp[data-col="2"] td:nth-child(3),.cmp[data-col="3"] td:nth-child(4),.cmp[data-col="4"] td:nth-child(5){display:table-cell}
 .gbtn{padding:24px 16px 12px}
 .cmp tbody th{position:relative}.tip{position:static}.tip [role=tooltip]{left:12px;right:12px;width:auto;transform:none;bottom:calc(100% - 4px)}
 .pick-plan{display:flex;position:sticky;top:0;z-index:4;background:#121316;border-bottom:1px solid #24272C;padding:10px;gap:4px;border-radius:10px 10px 0 0}
 .pick-plan button{all:unset;flex:1;text-align:center;height:36px;border-radius:6px;font-size:14px;color:var(--i3);cursor:pointer}
 .pick-plan button[aria-pressed=true]{background:#1F2125;color:var(--ink);box-shadow:inset 0 0 0 1px #2E333A}
 .pick-plan button:focus-visible{outline:2px solid var(--o2)}
 .cmp-cta{display:flex!important;padding:16px;border-top:1px solid #24272C}.cmp-cta a{width:100%}
 .win .frag{padding:4px 18px 0;min-height:200px}.win .cap{padding:22px 20px 24px}
 .faq summary{font-size:16px;padding:20px 0}
 .close{padding-top:120px}.close .acts{flex-direction:column;align-items:stretch;max-width:320px;margin-left:auto;margin-right:auto}
 .bf{margin:0 12px 12px;padding:32px 22px 20px}.bfc{grid-template-columns:1fr 1fr}.bfx{flex-direction:column}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""

INFO = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><path d="M12 11v6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="7.6" r="1.2" fill="currentColor"/></svg>'
CHEV = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 9l6 6 6-6" stroke="#94948C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def cell(v, tick):
    S = CAT["states"]
    if v in ("no", "na"):
        return f'<span class="dash" aria-label="{S[v]}">&ndash;</span>'
    if v == "planned":
        return f'<span class="cell pl"><i class="pd" aria-hidden="true"></i>Planned</span>'
    if v == "gated":
        return f'<span class="cell" title="{S[v]}"><i class="gd" aria-hidden="true"></i>Gated</span>'
    if v in ("inc",):
        return f'<span class="cell" aria-label="Included">{tick}</span>'
    if v in S:
        return f'<span class="cell">{tick if v in ("self","managed","basic","adv") else ""}{S[v]}</span>'
    return f'<span class="cell mono" style="font-size:13px">{H.escape(v)}</span>'


import re as _re
SITE_HERO_CSS_IDX = (2, 4, 9, 10, 11)
MOBILE_LIFT = 90

def site_hero(href_start, plans):
    """The site's own hero (eyebrow, two-line h1, CTAs, product window, dot field), taken from the
    exported Developers page at each breakpoint and given pricing content. Keeps one design source."""
    out, css = [], []
    rows = [("Community", "$0", "$0", "SELF-HOSTED", False)] + [
        (p["name"], f"{money(p['monthly'])} / month", f"{money(p['yearly'] / 12)} / month", "OUR PICK" if p.get("pick") else "MANAGED", p.get("pick")) for p in plans]
    for v in "dtm":
        src = (ROOT / "developers" / f"_{v}.html").read_text()
        src = _re.sub(r' data-dc-tpl="\d+"', "", src)
        if v == "d":
            st = _re.findall(r"<style[^>]*>(.*?)</style>", src, _re.S)
            uniq = []
            [uniq.append(x) for x in st if x not in uniq]
            css = [uniq[i] for i in SITE_HERO_CSS_IDX]
        a = src.find("<section"); b = src.find("</section>", a) + 10
        h = src[a:b]
        def rep(x, y, n=1):
            nonlocal h
            assert h.count(x) == n, (v, x, h.count(x)); h = h.replace(x, y)
        rep('aria-label="Post-Fix Verification"', 'aria-label="Pricing"')
        rep(">DEVELOPERS<", ">PRICING<")
        rep("Every answer,<br>", "Self-host for free.<br>")
        rep("from your own tools.", "Or let us run it.")
        rep("Query every obligation from the CLI, a typed SDK, or your agent over MCP.", "Community is free on your own infrastructure. Managed Cloud starts at $39 a month.")
        rep('href="#a"', f'href="{href_start}"'); rep("Run the synthetic demo", "Get started free")
        rep('href="#b"', 'href="#compare"'); rep("Read the docs", "Compare plans")
        rep(">Example project<", ">Plans<"); rep(">LOCAL<", ">USD<")
        for old, new in (("CLI", rows[0][0]), ("SDK", rows[1][0]), ("MCP", rows[2][0]), ("Dashboard", rows[3][0])):
            rep(f">{old}</span>", f">{new}</span>")
        vals = list(_re.finditer(r'(<span class="m" style="font-size: [\d.]+px; color: )rgb\([\d, ]+\)(; overflow-wrap: anywhere; text-align: left;">)([^<]*)(</span><span class="m"[^>]*>)([A-Z]+)(</span>)', h))
        assert len(vals) == 4, (v, len(vals))
        for m, (name, vm, vy, tag, pick) in reversed(list(zip(vals, rows))):
            col = "rgb(255, 138, 76)" if pick else "rgb(242, 242, 236)"
            dm = f' data-m="{vm}" data-y="{vy}"' if vm != vy else ""
            seg = f'{m.group(1)}{col}{m.group(2)[:-1]}"{dm}>{vm}{m.group(4)}{tag}{m.group(6)}'
            seg = seg.replace('text-align: left;""', 'text-align: left;"')
            h = h[:m.start()] + seg + h[m.end():]
        if v == "m":  # phone: tighter rhythm so the dot field sits above the fold (MOBILE_LIFT px higher)
            rep("padding-top: 26px", "padding-top: 12px")
            rep("display: grid; gap: 8px; width: 100%;", "display: grid; grid-template-columns: 1.15fr 1fr; gap: 8px; width: 100%;")
            rep("padding: 9px 16px", "padding: 7px 16px", 4)
            rep("margin-top: 22px", "margin-top: 18px", 2)
            rep("height: 832px", f"height: {832 - MOBILE_LIFT}px")
        out.append(f'<div class="hv hv-{v}" data-base="{dict(d=1440, t=834, m=390)[v]}">{h}</div>')
    style = "<style>" + "\n".join(css) + """
.hv{display:none;justify-content:center;overflow:hidden}.hv .s{flex:none}
.hv-m .dz,.hv-m .dzw{animation:none!important}
.hv-m .bgimg{inset:auto 0 auto 0!important;top:-MLIFTpx!important;height:832px!important}
@media(min-width:1100px){.hv-d{display:flex}}@media(min-width:600px) and (max-width:1099px){.hv-t{display:flex}}@media(max-width:599px){.hv-m{display:flex}}
</style>"""
    js = """<script>(function(){function fit(){document.querySelectorAll('.hv').forEach(function(h){var b=+h.dataset.base,s=h.firstElementChild;var z=Math.min(innerWidth/b,b==1440?1:9);s.style.zoom=z})}fit();addEventListener('resize',fit)})();</script>"""
    return style.replace("MLIFT", str(MOBILE_LIFT)) + "".join(out) + js

def render(g):
    HEAD, TOP, MARK, TICK, PLUS, EB, BIGFOOT, OUT = (g[k] for k in ("HEAD","TOP","MARK","TICK","PLUS","EB","BIGFOOT","OUT"))
    C, P, E = CAT["community"], CAT["plans"], CAT["enterprise"]
    signup = CAT["links"]["signup"].replace("/signup", "signup.html")  # preview only; production destination is /signup
    tl = lambda items: "".join(f"<li>{TICK}<span>{H.escape(t)}</span></li>" for t in items)

    comm = f"""<div class="win comm"><div class="wh"><span class="wn"><i class="sq" style="background:#EDEDE6"></i>{C['name']}</span><span class="lab">{C['label']}</span></div>
<div class="band"></div><div class="cb"><div>
<h3>{C['headline']}</h3>
<div class="cp"><b>$0</b><span>self-hosted</span></div>
<p>{C['description']}</p>
<div class="acts"><a class="bp" href="{C['cta']['href']}">{C['cta']['label']} &rarr;</a><span class="bs btn-off" aria-disabled="true" title="{C['cta2']['pending']}">{C['cta2']['label']}</span></div>
<div class="note2">{C['cta2']['pending']}. {C['note']}</div>
</div><ul class="ticks">{tl(C['highlights'])}</ul></div></div>"""

    cards = ""
    for n, p in enumerate(P, 1):
        eff = p["yearly"] / 12
        save = p["monthly"] * 12 - p["yearly"]
        lab = '<span class="lab pick">Our pick</span>' if p.get("pick") else ""
        cards += f"""<article class="plan{' feat' if p.get('pick') else ''}">
<div class="wh"><span class="wn"><i class="sq"></i>{p['name']}</span>{lab}</div><div class="band"></div>
<div class="pc"><p class="tag">{p['tagline']}</p>
<div class="price"><span class="amt" data-m="{money(p['monthly'])}" data-y="{money(eff)}">{money(p['monthly'])}</span><span class="per">/ month</span></div>
<div class="eq" data-m="or {money(p['yearly'])} billed yearly, two months free" data-y="&lt;b&gt;{money(p['yearly'])}&lt;/b&gt; billed once a year. You save {money(save)}.">or {money(p['yearly'])} billed yearly, two months free</div>
<a class="{'bp' if p.get('pick') else 'bs'} w100 cta" data-plan="{p['id']}" href="{signup.format(plan=p['id'], interval='monthly')}">Choose {p['name']}</a>
<ul class="ticks">{tl(p['highlights'])}</ul></div></article>"""

    ent = f"""<div class="win ent"><div class="wh"><span class="wn"><i class="sq" style="background:#EDEDE6"></i>Enterprise</span><span class="lab">{E['price']}</span></div><div class="eb"><div><h3>{E['headline']}</h3>
<p class="ep">Private deployment, custom capacity and governance, scoped with you.</p><div class="acts"><a class="bs" href="{E['cta']['href']}">{E['cta']['label']} &rarr;</a></div>
<div class="note2">{E['note']}</div></div><ul class="ticks">{tl(E['highlights'])}</ul></div></div>"""

    cols = ["community"] + [p["id"] for p in P]
    names = {"community": ("Community", "$0 · self-hosted", "$0 · self-hosted")}
    for p in P:
        names[p["id"]] = (p["name"], f"{money(p['monthly'])} / month", f"{money(p['yearly'])} / year")
    thead = "".join(f'<th scope="col"><span class="tn">{names[c][0]}</span><span class="tp" data-m="{names[c][1]}" data-y="{names[c][2]}">{names[c][1]}</span></th>' for c in cols)
    bodies = ""
    for gi, grp in enumerate(CAT["categories"]):
        rows = ""
        for f in grp["features"]:
            tid = f"t-{f['id']}"
            rows += f'<tr><th scope="row">{H.escape(f["name"])}<button class="tip" type="button" aria-describedby="{tid}" aria-label="About {H.escape(f["name"])}">{INFO}<span role="tooltip" id="{tid}">{H.escape(f["tip"])}</span></button></th>' + "".join(f"<td>{cell(f[c], TICK)}</td>" for c in cols) + "</tr>"
        bodies += f'<tbody id="g-{grp["id"]}"><tr class="gh"><th colspan="5"><button class="gbtn" type="button" aria-expanded="true" aria-controls="g-{grp["id"]}">{grp["name"]}{CHEV}</button></th></tr>{rows}</tbody>'
    tfoot = '<td></td><td><a class="bs" href="' + C["cta"]["href"] + '">Get started free</a></td>' + "".join(f'<td><a class="{"bp" if p.get("pick") else "bs"}" data-plan="{p["id"]}" href="{signup.format(plan=p["id"], interval="monthly")}">Choose {p["name"]}</a></td>' for p in P)
    legend = (f'<span><i class="ic">{TICK}</i>Included</span><span><i class="ic"><i class="ring"></i></i>Planned</span>'
              f'<span><i class="ic"><i style="width:7px;height:7px;border-radius:2px;background:#FF5500"></i></i>Gated</span><span><i class="ic dash">&ndash;</i>Not included</span>')
    picker = '<div class="pick-plan" role="group" aria-label="Plan to compare">' + "".join(f'<button type="button" aria-pressed="{str(i==2).lower()}" data-c="{i+1}">{names[c][0]}</button>' for i, c in enumerate(cols)) + '</div>'

    I = CAT["intelligence"]
    faq = "".join(f'<details{" open" if i == 0 else ""}><summary>{H.escape(x["q"])}{PLUS}</summary><p>{H.escape(x["a"])}</p></details>' for i, x in enumerate(CAT["faq"]))

    body = HEAD("Pricing") + "<style>" + CSS + "</style>" + site_hero(C['cta']['href'], P) + f"""
<main class="wrap">
<section class="ph-plans">
<div class="tg"><p class="tgl">Prices in US dollars. Tax is added at checkout.</p><div class="seg" id="bill" role="group" aria-label="Billing interval"><button type="button" aria-pressed="true" data-v="m">Monthly</button><button type="button" aria-pressed="false" data-v="y">Yearly <small>2 months free</small></button></div></div>
{comm}
<div class="plans">{cards}</div>
<p class="fine">Solvaran Cloud is in development and opens at launch. Allowances are provisional and the same on monthly and yearly billing.<br>No unlimited processing and no surprise overage charges.</p>
<div class="hz" aria-hidden="true"></div>
{ent}
</section>

<section class="sec" id="compare">{EB("COMPARE PLANS")}
<h2>Every capability, side by side.</h2>
<p class="lead">The same deterministic engine in every column. Cloud adds operation, history, collaboration and governance.</p>
<div class="legend">{legend}</div>
<div class="win cmp" data-col="3">{picker}<div class="cmpw"><table>
<caption class="sr" style="position:absolute;left:-9999px">Feature comparison of Community, Founder, Pro and Business</caption>
<thead><tr><th scope="col"><span class="lab">Capability</span></th>{thead}</tr></thead>
{bodies}
<tfoot><tr>{tfoot}</tr></tfoot></table></div><div class="cmp-cta"><a class="bp" id="cmpcta" data-plan="pro" href="{signup.format(plan='pro', interval='monthly')}">Choose Pro</a></div></div>
<p class="cmpnote">Included means self-hosted or managed. Gated means it needs supported integrations and production safety acceptance first. Community marks what the current pre-release build supports, and Cloud columns are target entitlements at launch. {CAT['allowancesNote']}</p>
</section>

<section class="sec">{EB("SOLVARAN INTELLIGENCE")}
<h2>Optional. Never decisive.</h2>
<p class="lead">Planned, optional and off by default. Model assistance can suggest. The deterministic engine and the recorded evidence decide.</p>
<div class="win intel"><div class="wh"><span class="wn"><i class="sq" style="background:var(--o)"></i>Solvaran Intelligence</span><span class="lab">Planned</span></div><div class="band"></div><div class="ib"><div><h3>Advice on top of evidence.</h3>
<p>Help with discovery, contracts and investigation, when you switch it on.</p>
<ul class="ticks">{tl(I['rules'])}</ul>
<div class="models"><p class="ih">Approved models</p>{''.join(f'<div><b>{H.escape(m.split(" via ")[0].split(" for ")[0])}</b><span>{H.escape(("via " + m.split(" via ")[1]) if " via " in m else ("for " + m.split(" for ")[1]) if " for " in m else "")}</span></div>' for m in I['models'])}</div></div>
<div><p class="ih">What it will help with</p><ul class="chips">{''.join(f'<li><i class="ring" aria-hidden="true"></i>{H.escape(x)}</li>' for x in I['capabilities'])}</ul></div></div></div>
</section>

<section class="sec">{EB("BILLING")}
<h2>Billing that stays out of the way.</h2>
<div class="bento">
 <div class="win"><div class="band"></div><div class="frag"><div class="rc">
  <div class="rh"><span class="wn"><i class="sq" style="background:var(--o)"></i>Order summary</span><span class="lab">USD</span></div>
  <div class="rr"><span>Solvaran Pro, monthly</span><b class="mono">$99.00</b></div>
  <div class="rr"><span>VAT 21%, Netherlands</span><b class="mono">$20.79</b></div>
  <div class="rr t"><span>Due today</span><b class="mono">$119.79</b></div></div></div>
  <div class="cap"><b>Tax worked out at checkout</b><span>Dodo Payments is our merchant of record. It calculates sales tax or VAT for where you are, before you pay.</span></div></div>
 <div class="win"><div class="band"></div><div class="frag"><div class="yr">
  <div class="lab">Monthly, 12 payments</div><div class="bar">{'<i></i>'*12}</div>
  <div class="lab" style="margin-top:18px">Yearly, 1 payment</div><div class="bar y">{'<i></i>'*12}</div>
  <div class="yl"><span>Pro yearly <b class="mono">$990</b></span><span>vs <b class="mono">$1,188</b> monthly</span></div></div></div>
  <div class="cap"><b>Yearly saves two months</b><span>Pay ten months up front and get twelve. Allowances still reset monthly.</span></div></div>
 <div class="win"><div class="band"></div><div class="frag"><div class="ml">
  <div class="mr"><span class="av">{MARK.format(s=14)}</span><div><b>Your receipt from Solvaran</b><span>Dodo Payments · Invoice attached</span></div><span class="d">Today</span></div>
  <div class="mr dim"><span class="av">{MARK.format(s=14)}</span><div><b>Your receipt from Solvaran</b><span>Dodo Payments · Invoice attached</span></div><span class="d">8 Nov</span></div>
  <div class="mr dim"><span class="av">{MARK.format(s=14)}</span><div><b>Your receipt from Solvaran</b><span>Dodo Payments · Invoice attached</span></div><span class="d">8 Oct</span></div></div></div>
  <div class="cap"><b>A receipt for every payment</b><span>Each payment sends a receipt with a downloadable invoice.</span></div></div>
</div></section>

<section class="sec">{EB("FAQ")}
<h2>Common questions.</h2>
<div class="faq">{faq}</div>
</section>

<section class="close">{EB("PRICING")}
<h2>Know what<br><span style="color:#6E6E68">actually happened.</span></h2>
<div class="acts"><a class="bp" href="{C['cta']['href']}">Get started free &rarr;</a><a class="bs" href="#compare">Compare plans</a></div>
<div class="hz" aria-hidden="true"></div>
</section>
</main>
<script>
(function(){{var S={json.dumps(signup)};
function setI(v){{document.querySelectorAll('#bill button').forEach(function(x){{x.setAttribute('aria-pressed',x.dataset.v===v)}});
 document.querySelectorAll('[data-m]').forEach(function(e){{var t=e.dataset[v];if(e.classList.contains('eq'))e.innerHTML=t;else e.textContent=t}});
 document.querySelectorAll('a[data-plan]').forEach(function(a){{a.href=S.replace('{{plan}}',a.dataset.plan).replace('{{interval}}',v==='y'?'yearly':'monthly')}});
 try{{history.replaceState(null,'',v==='y'?'?interval=yearly':location.pathname)}}catch(e){{}}}}
document.querySelectorAll('#bill button').forEach(function(b){{b.onclick=function(){{setI(b.dataset.v)}}}});
if(new URLSearchParams(location.search).get('interval')==='yearly')setI('y');
var cm=document.querySelector('.cmp'),cc=document.getElementById('cmpcta'),cols={json.dumps(cols)},cn={json.dumps({c: names[c][0] for c in cols})};
document.querySelectorAll('.pick-plan button').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.pick-plan button').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});cm.dataset.col=b.dataset.c;var c=cols[b.dataset.c-1];
 if(c==='community'){{cc.removeAttribute('data-plan');cc.href={json.dumps(C['cta']['href'])};cc.textContent='Get started free'}}else{{cc.dataset.plan=c;cc.textContent='Choose '+cn[c];setI(document.querySelector('#bill [aria-pressed=true]').dataset.v)}}}}}});
document.querySelectorAll('.gbtn').forEach(function(b){{b.onclick=function(){{var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',!o);document.getElementById(b.getAttribute('aria-controls')).classList.toggle('closed',o)}}}});
}})();
</script>
""" + BIGFOOT
    (OUT / "pricing.html").write_text(body)

    # prelaunch signup state: preserves plan and interval, explains what happens at launch
    plans = {p["id"]: p for p in P}
    sbody = HEAD("Sign up") + TOP + "<style>" + CSS + """
.su{max-width:560px;margin:0 auto;padding:96px 0 0;text-align:center}.su h1{font-size:52px}
.su .win{margin-top:40px}.su .rows{padding:6px 24px 8px}.su .row{font-size:14px}.su .row:first-child{border-top:0}
.steps{list-style:none;margin:0;padding:18px 24px 24px;border-top:1px solid #1F2226;display:grid;gap:12px;font-size:14px;color:var(--i2);counter-reset:s}
.steps li{display:flex;gap:12px;align-items:center}.steps li:before{counter-increment:s;content:counter(s);font-family:'JetBrains Mono',monospace;font-size:11px;color:#FF8A4C;width:22px;height:22px;border:1px solid #2E333A;border-radius:6px;display:grid;place-items:center;flex:none}
.su .acts{display:flex;gap:10px;justify-content:center;margin-top:28px;flex-wrap:wrap}
@media(max-width:599px){.su{padding-top:56px}.su h1{font-size:36px}}
</style>""" + f"""
<main class="wrap"><section class="su">{EB("SOLVARAN CLOUD")}
<h1 class="h" style="margin-top:22px">Cloud opens at launch.<br><span>Your choice is saved.</span></h1>
<p class="sub">Sign-up is not open yet, and nothing is charged. Community is available to self-host today.</p>
<div class="win"><div class="wh"><span class="wn"><i class="sq" style="background:var(--o)"></i>Your selection</span><span class="lab">Prelaunch</span></div>
<div class="rows"><div class="row"><span>Plan</span><b id="sp">Pro</b></div><div class="row"><span>Billing</span><b id="si">Monthly</b></div><div class="row"><span>Price</span><b class="mono" id="sa">$99 / month</b></div></div>
<ol class="steps"><li>Sign in with GitHub</li><li>Set up your workspace</li><li>Activate your subscription</li><li>Open your Cloud dashboard</li></ol></div>
<div class="acts"><a class="bp" href="{C['cta']['href']}">Start with Community &rarr;</a><a class="bs" href="mailto:hello@solvaran.com?subject=Solvaran%20Cloud%20launch">Email us</a><a class="bs" href="pricing.html">Back to pricing</a></div>
</section></main>
<script>(function(){{var P={json.dumps({k: dict(name=v['name'], m=v['monthly'], y=v['yearly']) for k, v in plans.items()})};
var q=new URLSearchParams(location.search),p=P[q.get('plan')]?q.get('plan'):'pro',i=q.get('interval')==='yearly'?'yearly':'monthly',x=P[p];
document.getElementById('sp').textContent=x.name;document.getElementById('si').textContent=i==='yearly'?'Yearly, two months free':'Monthly';
document.getElementById('sa').textContent=i==='yearly'?'$'+x.y.toLocaleString('en-US')+' / year':'$'+x.m+' / month';}})();</script>
""" + BIGFOOT
    (OUT / "signup.html").write_text(sbody)
