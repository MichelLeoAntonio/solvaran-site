#!/usr/bin/env python3
"""Billing design screens (design only, synthetic data). Pricing, inline checkout, post-payment states.
Nothing here talks to Dodo Payments or any backend. The checkout frame is a placeholder for Dodo's inline frame."""
import pathlib
OUT = pathlib.Path(__file__).parent / "screens"
MARK = '<svg width="{s}" height="{s}" viewBox="0 0 64 64" aria-hidden="true"><path fill="#FF5500" d="M21 3 H60 L52 18 H31 L28 24 H47 L28 61 H4 L12 46 H33 L36 40 H17 Z"/></svg>'
PLANS = [  # prices from the founder brief; contents not yet defined, so cards show placeholders
  dict(id="founder", name="Founder", m=39, y=390),
  dict(id="pro", name="Pro", m=99, y=990, featured=True),
  dict(id="business", name="Business", m=249, y=2490),
]
CSS = r"""
:root{--bg:#0B0B0D;--s1:#111214;--s2:#141518;--s3:#1A1B1F;--l:#23262B;--l2:#2E333A;--ink:#F5F5F0;--i2:#B4B4AC;--i3:#94948C;--o:#FF5500;--o2:#FF8A4C}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);font-family:'Hanken Grotesk',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.mono{font-family:'JetBrains Mono',ui-monospace,monospace}
.wrap{max-width:1200px;margin:0 auto;padding:0 40px}
header.top{height:68px;display:flex;align-items:center;justify-content:space-between;max-width:1360px;margin:0 auto;padding:0 40px}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;font-size:19px;letter-spacing:-.02em}
nav.nl{display:flex;gap:34px;color:#B4B4AC;font-size:14px;font-weight:500}
.hr{display:flex;gap:22px;align-items:center;font-size:14px;color:#B4B4AC;font-weight:500}
.bp{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:44px;padding:0 20px;font-size:15px;font-weight:600;background:var(--o);color:#0B0B0D;border-radius:6px;border:0;cursor:pointer;font-family:inherit}
.bp.sm{height:36px;padding:0 14px;font-size:14px}
.bs{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:44px;padding:0 18px;font-size:15px;font-weight:500;color:var(--ink);border:1px solid #3A4048;border-radius:6px;background:transparent;font-family:inherit;cursor:pointer}
.w100{width:100%}
.ebp{display:inline-flex;align-items:center;gap:10px;height:30px;padding:0 14px 0 12px;border-radius:999px;background:#111214;border:1px solid #2A2F36;font-family:'JetBrains Mono',monospace;font-size:10.5px;font-weight:500;letter-spacing:.16em;color:#C9C9C1;white-space:nowrap}
.ebp i{display:inline-block;width:11px;height:8px;background:var(--o);transform:skewX(-28deg)}
h1.h{font-weight:500;letter-spacing:-.035em;line-height:1.02;margin:0}
h1.h span,h2 span{color:#6E6E68}
.sub{color:var(--i2);font-size:18px;line-height:1.55;margin:18px 0 0}
.lab{font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--i3)}
.card{background:linear-gradient(180deg,#141518,#0F1013);border:1px solid var(--l);border-radius:8px;position:relative;overflow:hidden}
.band{height:64px;background:url(band-dots@2x.png) center top/560px 64px repeat-x;opacity:.9}
.row{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:12px 0;border-top:1px solid var(--l);font-size:14px;color:var(--i2)}
.row b{font-weight:500;color:var(--ink)}
.row.tot{font-size:16px;color:var(--ink)}.row.tot b{font-size:20px;font-weight:600;letter-spacing:-.01em}
.ph{display:block;height:10px;border-radius:3px;background:#1E2024}
.seg{display:inline-flex;padding:4px;border:1px solid var(--l2);border-radius:8px;background:var(--s1);gap:4px}
.seg button{all:unset;cursor:pointer;height:34px;padding:0 16px;border-radius:6px;font-size:14px;color:var(--i3);display:inline-flex;align-items:center;gap:8px}
.seg button[aria-pressed=true]{background:#1F2125;color:var(--ink);box-shadow:inset 0 0 0 1px #2E333A}
.seg small{font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.12em;color:var(--o2)}
footer.ft{border-top:1px solid var(--l);margin-top:96px;padding:28px 40px;display:flex;justify-content:space-between;color:var(--i3);font-size:13px;max-width:1360px;margin-left:auto;margin-right:auto}
footer.ft div{display:flex;gap:22px}
.note{font-size:12.5px;color:var(--i3);line-height:1.6}
.note a{text-decoration:underline;text-underline-offset:2px}
.mb{all:unset;display:none;width:42px;height:42px;border:1px solid #2E333A;border-radius:8px;place-items:center;cursor:pointer}
@media(max-width:1099px){nav.nl{display:none}.wrap,header.top{padding:0 28px}}
@media(max-width:599px){.wrap,header.top{padding:0 18px}.hr .rq{display:none}.mb{display:grid}footer.ft{flex-direction:column;gap:14px;padding:24px 18px}}
"""
HEAD = lambda title: f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{title} · Solvaran</title><link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="billing.css"></head><body>"""
TOP = f"""<header class="top"><a class="brand" href="#">{MARK.format(s=26)}Solvaran</a>
<nav class="nl"><a>Product</a><a>Solutions</a><a>Developers</a><a>Resources</a><a>Cloud</a><a style="color:#F5F5F0">Pricing</a></nav>
<div class="hr"><a class="si">Sign in</a><a class="bp sm rq" href="#">Request access</a><button class="mb" type="button" aria-label="Open menu"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="#F5F5F0" stroke-width="1.8" stroke-linecap="round"/></svg></button></div></header>"""
CTOP = f"""<header class="top"><a class="brand" href="pricing.html">{MARK.format(s=26)}Solvaran</a>
<div class="hr"><span class="lab" style="letter-spacing:.14em">Secure checkout</span></div></header>"""
FOOT = """<footer class="ft"><span>Solvaran</span><div><a>Privacy</a><a>Terms</a><a>Refund policy</a><a>Security</a></div></footer></body></html>"""
usd = lambda v: f"${v:,.2f}".replace(".00","") if float(v).is_integer() else f"${v:,.2f}"

TICK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" stroke="#FF8A4C" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS = '<svg class="pm" width="14" height="14" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 5v14M5 12h14" stroke="#94948C" stroke-width="1.8" stroke-linecap="round"/></svg>'
EB = lambda t: f'<span class="ebp"><i></i>{t}</span>'
BIGFOOT = f"""<footer class="bf"><div class="bfi">
<div class="bfl"><a class="brand" href="#">{MARK.format(s=26)}Solvaran</a><p>Business outcome infrastructure.<br>Evidence before assertion.</p>
<div class="bfb"><a class="lt">Read the docs</a><a class="bs sm2">Synthetic demo</a></div></div>
<div class="bfc"><div><b>Product</b><a>Post-Fix Verification</a><a>Outcome Contracts</a><a>Verified Recovery</a><a>Historical Impact</a><a>Outcome Graph</a><a>Assurance</a></div>
<div><b>Solutions</b><a>AI credits</a><a>Subscriptions</a><a>Digital fulfilment</a><a>Agent execution</a></div>
<div><b>Developers</b><a>Documentation</a><a>CLI</a><a>TypeScript SDK</a><a>MCP tools</a><a>Packs</a></div>
<div><b>Company</b><a>About</a><a>Changelog</a><a style="color:#F5F5F0">Pricing</a><a>Careers</a><a>Contact</a></div>
<div><b>Legal</b><a>Privacy</a><a>Terms</a><a>Refund policy</a><a>Responsible disclosure</a></div></div>
</div><div class="bfx"><span>&copy; 2026 Solvaran &nbsp;·&nbsp; Private alpha &nbsp;·&nbsp; All product data on this site is synthetic</span><span>Time is explicit. Unknown is an answer.</span></div></footer></body></html>"""

def pricing():
    slots = [78, 62, 70, 54, 66, 48]
    cards = ""
    for n, p in enumerate(PLANS, 1):
        f = p.get("featured")
        rows = "".join(f'<li>{TICK}<i class="ph" style="width:{w - (n-1)*4}%"></i></li>' for w in slots[: 4 + n - 1])
        cards += f"""<article class="plan{' feat' if f else ''}">
<div class="wh"><span class="wn"><i class="sq"></i>{p['name']}</span>{'<span class="lab pick">Our pick</span>' if f else f'<span class="lab">Plan 0{n}</span>'}</div>
<div class="band"></div>
<div class="pc">
 <div class="price"><span class="amt" data-m="{usd(p['m'])}" data-y="{usd(p['y'])}">{usd(p['m'])}</span><span class="per" data-m="/ month" data-y="/ year">/ month</span></div>
 <div class="eq" data-m="or {usd(p['y'])} a year, two months free" data-y="{usd(round(p['y']/12,2))} a month, you save {usd(p['m']*12-p['y'])}">or {usd(p['y'])} a year, two months free</div>
 <a class="{'bp' if f else 'bs'} w100" href="checkout.html?plan={p['id']}" style="margin-top:28px">Choose {p['name']}{' &rarr;' if f else ''}</a>
 <ul class="fl">{rows}</ul>
</div></article>"""

    # comparison: groups and rows are placeholders until plan contents are approved
    groups = [("Group one", 4), ("Group two", 3), ("Group three", 3)]
    trs = ""
    for g, k in groups:
        trs += f'<tr class="gr"><th colspan="4"><span class="lab">{g}</span></th></tr>'
        for r in range(k):
            w = [46, 58, 38, 52][r % 4]
            cells = "".join(f'<td>{TICK if (c >= 2 - (r % 3) // 2 or r == 0) else "<span class=dash>&ndash;</span>"}</td>' for c in range(3))
            trs += f'<tr><th><i class="ph" style="width:{w}%"></i></th>{cells}</tr>'
    thead = "".join(f'<th><span class="tn">{p["name"]}</span><span class="tp mono" data-m="{usd(p["m"])} / mo" data-y="{usd(p["y"])} / yr">{usd(p["m"])} / mo</span></th>' for p in PLANS)

    faq = [
      ("Which currency are prices in?", "All prices are in US dollars. Sales tax or VAT is added at checkout based on where you are, and shown before you pay."),
      ("Who processes the payment?", "Dodo Payments is our merchant of record. It takes the payment, calculates tax and issues your invoice."),
      ("How does yearly billing work?", "A yearly plan is billed once a year at ten times the monthly price, so two months are free."),
      ("Where do I find my invoice?", "After every payment Dodo Payments emails a receipt with a downloadable invoice to the address you used at checkout."),
      ("Which payment methods can I use?", "Cards and wallets such as Apple Pay and Google Pay. The methods shown at checkout depend on your location and device."),
    ]
    faqh = "".join(f'<details{" open" if i == 0 else ""}><summary>{q}{PLUS}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(faq))

    html = HEAD("Pricing") + TOP + f"""
<style>
.sec{{padding-top:150px;text-align:center}} .sec h2{{font-size:46px;font-weight:500;letter-spacing:-.03em;line-height:1.08;margin:22px 0 0}}
.ph-hero{{text-align:center;padding:96px 0 0}} .ph-hero h1{{font-size:76px}}
.ph-hero .sub{{max-width:520px;margin-left:auto;margin-right:auto}}
.plans{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:64px;position:relative;z-index:1;text-align:left}}
.plan,.win{{background:#121316;border:1px solid #24272C;border-radius:10px;overflow:hidden;position:relative}}
.wh{{display:flex;justify-content:space-between;align-items:center;height:46px;padding:0 20px;border-bottom:1px solid #1F2226}}
.wn{{display:flex;align-items:center;gap:9px;font-size:14px;font-weight:500}} .sq{{width:7px;height:7px;border-radius:2px;background:#3A3F46}}
.plan.feat .sq{{background:var(--o)}} .pick{{color:var(--o2)}} .plan.feat{{border-color:#3B2A1F}}
.plan .band{{height:56px;background-size:520px 56px}}
.pc{{padding:4px 26px 28px}}
.price{{display:flex;align-items:baseline;gap:8px}} .amt{{font-size:52px;font-weight:500;letter-spacing:-.04em;line-height:1}} .per{{color:var(--i3);font-size:15px}}
.eq{{margin-top:12px;font-size:13.5px;color:var(--i3)}}
.fl{{list-style:none;margin:28px 0 0;padding:22px 0 0;border-top:1px solid #1F2226;display:grid;gap:15px}} .fl li{{display:flex;align-items:center;gap:12px}} .fl .ph{{height:9px;background:#1F2125}}
.hz{{height:300px;width:100vw;margin:-58px 0 0 calc(50% - 50vw);background:url(dome@2x.png) center bottom/1440px 300px no-repeat;pointer-events:none;-webkit-mask:linear-gradient(transparent,#000 30%,#000 88%,transparent);mask:linear-gradient(transparent,#000 30%,#000 88%,transparent)}}
.tbd{{margin-top:18px;font-size:13px;color:var(--i3);text-align:center}}
/* compare */
.cmp{{margin-top:56px;text-align:left}} .cmp table{{width:100%;border-collapse:collapse;font-size:14px}}
.cmp thead th{{position:sticky;top:0;background:#121316;text-align:left;padding:22px 20px 20px;border-bottom:1px solid #24272C;vertical-align:bottom;font-weight:500}}
.cmp thead th:first-child{{width:34%}} .tn{{display:block;font-size:15px}} .tp{{display:block;font-size:12px;color:var(--i3);margin-top:6px;letter-spacing:.02em}}
.cmp td,.cmp tbody th{{padding:15px 20px;border-bottom:1px solid #1C1E22;text-align:left;font-weight:400}}
.cmp tbody th .ph{{height:9px;background:#1F2125}} .cmp tr.gr th{{padding:26px 20px 10px;border-bottom:1px solid #24272C}}
.cmp tbody tr:last-child td,.cmp tbody tr:last-child th{{border-bottom:0}} .dash{{color:#4A4F57}}
.cmp tfoot td{{padding:20px;border-top:1px solid #24272C}} .cmp tfoot .bs,.cmp tfoot .bp{{height:38px;font-size:14px;width:100%}}
.cmpw{{overflow-x:auto}}
/* billing bento */
.bento{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:56px;text-align:left}}
.win .frag{{padding:8px 26px 0;min-height:230px;display:flex;align-items:center;justify-content:center}}
.win .cap{{padding:26px 28px 28px}} .win .cap b{{display:block;font-size:18px;font-weight:500;letter-spacing:-.01em}} .win .cap span{{display:block;color:var(--i3);font-size:14.5px;margin-top:8px;line-height:1.5}}
.win{{display:flex;flex-direction:column}} .win .frag{{flex:1}} .win .band{{flex:none}}
.rc{{width:100%;max-width:380px;background:#0E0F11;border:1px solid #24272C;border-radius:8px}}
.rc .rh{{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;border-bottom:1px solid #1F2226;font-size:13px}}
.rc .rr{{display:flex;justify-content:space-between;padding:11px 18px;font-size:13px;color:var(--i2);border-bottom:1px solid #191B1E}} .rc .rr b{{font-weight:500;color:var(--ink)}}
.rc .rr.t{{border-bottom:0;color:var(--ink)}} .rc .rr.t b{{font-size:15px}}
.yr{{width:100%;max-width:400px}} .yr .bar{{display:grid;grid-template-columns:repeat(12,1fr);gap:4px;margin-top:10px}} .yr .bar i{{height:30px;border-radius:3px;background:#2A2D33}}
.yr .bar.y i{{background:#C03D00}} .yr .bar.y i:nth-child(n+11){{background:transparent;box-shadow:inset 0 0 0 1px #FF5500}}
.yr .yl{{display:flex;justify-content:space-between;font-size:12.5px;color:var(--i3);margin-top:20px}} .yr .yl b{{color:var(--ink);font-weight:500}}
.ml{{width:100%;max-width:400px;background:#0E0F11;border:1px solid #24272C;border-radius:8px}}
.ml .mr{{display:flex;gap:12px;align-items:center;padding:13px 16px;border-bottom:1px solid #191B1E;font-size:13px}} .ml .mr:last-child{{border-bottom:0}}
.ml .av{{width:26px;height:26px;border-radius:6px;background:#1C1E22;display:grid;place-items:center;flex:none}}
.ml .mr div{{flex:1;min-width:0}} .ml .mr div b{{display:block;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}} .ml .mr div span{{color:var(--i3);font-size:12px}}
.ml .mr .d{{font-size:11.5px;color:var(--i3)}} .ml .mr.dim{{opacity:.5}}
/* faq */
.faq{{max-width:820px;margin:48px auto 0;text-align:left;border-top:1px solid #1F2226}}
.faq details{{border-bottom:1px solid #1F2226}} .faq summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:24px 0;font-size:17px}}
.faq summary::-webkit-details-marker{{display:none}} .faq details[open] .pm{{transform:rotate(45deg)}} .pm{{transition:transform .2s;flex:none}}
.faq p{{margin:-6px 0 24px;color:var(--i2);font-size:15.5px;line-height:1.6;max-width:640px}}
/* closing */
.close{{text-align:center;padding-top:170px}} .close h2{{font-size:76px;font-weight:500;letter-spacing:-.035em;line-height:1.02;margin:24px 0 0}}
.close .acts{{display:flex;gap:12px;justify-content:center;margin-top:36px}}
.close .hz{{margin-top:20px}}
/* big footer */
.bf{{max-width:1200px;margin:0 auto 40px;border:1px solid #23262B;border-radius:14px;background:#101113;padding:52px 56px 26px;position:relative}}
.bf:before{{content:"";position:absolute;left:30%;right:30%;top:-1px;height:1px;background:linear-gradient(90deg,transparent,#FF5500,transparent);opacity:.5}}
.bfi{{display:flex;justify-content:space-between;gap:40px}} .bfl p{{color:var(--i3);font-size:14.5px;line-height:1.6;margin:18px 0 0}}
.bfb{{display:flex;gap:10px;margin-top:26px}} .lt{{display:inline-flex;align-items:center;height:38px;padding:0 16px;border-radius:6px;background:#EDEDE6;color:#0B0B0D;font-size:14px;font-weight:500}} .sm2{{height:38px;font-size:14px;padding:0 16px}}
.bfc{{display:grid;grid-template-columns:repeat(5,auto);gap:46px}} .bfc div{{display:flex;flex-direction:column;gap:14px;font-size:13.5px;color:var(--i3)}} .bfc b{{color:var(--ink);font-weight:500;font-size:13.5px;margin-bottom:4px}}
.bfx{{display:flex;justify-content:space-between;gap:20px;border-top:1px solid #1F2226;margin-top:56px;padding-top:22px;font-size:12.5px;color:#7C7C76}}
@media(max-width:1099px){{
 .ph-hero h1,.close h2{{font-size:58px}} .sec h2{{font-size:38px}}
 .plans{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 28px;margin:48px -28px 0;padding:0 28px 4px;gap:16px}} .plan{{flex:0 0 330px;scroll-snap-align:start}}
 .hz{{margin-top:-46px;height:240px;background-size:1150px 240px}}
 .bento{{grid-template-columns:1fr}} .cmp tfoot{{display:none}}
 .bf{{margin:0 28px 28px;padding:40px 36px 22px}} .bfi{{flex-direction:column}} .bfc{{grid-template-columns:repeat(3,1fr);gap:30px}}
}}
@media(max-width:599px){{
 .ph-hero{{padding-top:60px}} .ph-hero h1,.close h2{{font-size:40px}} .sub{{font-size:16px}} .sec{{padding-top:110px}} .sec h2{{font-size:31px}}
 .plans{{margin:40px -18px 0;padding:0 18px 4px;scroll-padding:0 18px}} .plan{{flex:0 0 296px}} .amt{{font-size:44px}} .pc{{padding:4px 22px 24px}}
 .hz{{margin-top:-30px;height:190px;background:url(dome-m@2x.png) center bottom/780px 190px no-repeat}}
 .cmpw{{margin:0 -18px;padding:0 18px}} .cmp table{{min-width:560px}} .cmp thead th:first-child,.cmp tbody th{{position:sticky;left:0;background:#121316;z-index:1}}
 .win .frag{{padding:4px 18px 0;min-height:200px}} .cmp tfoot{{display:none}} .win .cap{{padding:22px 20px 24px}}
 .faq summary{{font-size:16px;padding:20px 0}}
 .close{{padding-top:120px}} .close .acts{{flex-direction:column;align-items:stretch;max-width:320px;margin-left:auto;margin-right:auto}}
 .bf{{margin:0 12px 12px;padding:32px 22px 20px}} .bfc{{grid-template-columns:1fr 1fr}} .bfx{{flex-direction:column}}
}}
</style>
<main class="wrap">
<section class="ph-hero">{EB("PRICING")}
<h1 class="h" style="margin-top:24px">Start where you are.<br><span>Grow when you need to.</span></h1>
<p class="sub">Three plans, priced in US dollars. Tax is added at checkout based on where you are.</p>
<div style="margin-top:34px"><div class="seg" id="bill"><button aria-pressed="true" data-v="m">Monthly</button><button aria-pressed="false" data-v="y">Yearly <small>2 MONTHS FREE</small></button></div></div>
<div class="plans">{cards}</div>
<div class="hz" aria-hidden="true"></div>
</section>

<section class="sec">{EB("COMPARE PLANS")}
<h2>Every plan, side by side.</h2>
<div class="win cmp"><div class="cmpw"><table>
<thead><tr><th><span class="lab">Features</span></th>{thead}</tr></thead>
<tbody>{trs}</tbody>
<tfoot><tr><td></td>{''.join(f'<td><a class="{"bp" if p.get("featured") else "bs"}" href="checkout.html?plan={p["id"]}">Choose {p["name"]}</a></td>' for p in PLANS)}</tr></tfoot>
</table></div></div>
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
  <div class="cap"><b>Yearly saves two months</b><span>Pay ten months up front and get twelve.</span></div></div>
 <div class="win"><div class="band"></div><div class="frag"><div class="ml">
  <div class="mr"><span class="av">{MARK.format(s=14)}</span><div><b>Your receipt from Solvaran</b><span>Dodo Payments · Invoice attached</span></div><span class="d">Today</span></div>
  <div class="mr dim"><span class="av">{MARK.format(s=14)}</span><div><b>Your receipt from Solvaran</b><span>Dodo Payments · Invoice attached</span></div><span class="d">8 Nov</span></div>
  <div class="mr dim"><span class="av">{MARK.format(s=14)}</span><div><b>Your receipt from Solvaran</b><span>Dodo Payments · Invoice attached</span></div><span class="d">8 Oct</span></div></div></div>
  <div class="cap"><b>A receipt for every payment</b><span>Each payment sends a receipt with a downloadable invoice.</span></div></div>
</div>
</section>

<section class="sec">{EB("FAQ")}
<h2>Common questions.</h2>
<div class="faq">{faqh}</div>
</section>

<section class="close">{EB("PRICING")}
<h2>Know what<br><span style="color:#6E6E68">actually happened.</span></h2>
<div class="acts"><a class="bp" href="checkout.html?plan=pro">Choose a plan &rarr;</a><a class="bs">Talk to us</a></div>
<div class="hz" aria-hidden="true"></div>
</section>
</main>
<script>document.querySelectorAll('#bill button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('#bill button').forEach(x=>x.setAttribute('aria-pressed',x===b));const v=b.dataset.v;
document.querySelectorAll('[data-m]').forEach(e=>e.textContent=e.dataset[v]);document.querySelectorAll('a[href^="checkout.html?plan"]').forEach(a=>a.href=a.getAttribute('href').replace(/&cycle=.*/,'')+'&cycle='+v)}})</script>
""" + BIGFOOT
    (OUT/"pricing.html").write_text(html)

def checkout():
    html = HEAD("Checkout") + f"""<header class="top"><a class="brand" href="pricing.html">{MARK.format(s=26)}Solvaran</a>
<a class="hr" href="pricing.html" style="color:#B4B4AC">&larr;&nbsp; Back to pricing</a></header>""" + """
<style>
body{background:#0B0B0D}
.stage{position:relative;overflow:hidden;padding-bottom:250px}
.horizon{position:absolute;left:50%;bottom:0;width:1440px;height:240px;transform:translateX(-50%);background:url(horizon@2x.png) center bottom/1440px 240px no-repeat;pointer-events:none}
.co{display:grid;grid-template-columns:1fr 1fr;gap:28px;max-width:1080px;margin:0 auto;padding-top:56px;position:relative;z-index:1;align-items:start}
.intro{grid-column:1/-1;text-align:center;margin-bottom:28px}
.intro h1{font-size:52px}
.win{background:linear-gradient(180deg,#141518,#0F1013);border:1px solid var(--l);border-radius:8px;overflow:hidden}
.win .in{padding:4px 32px 30px}
.pl{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}
.pl h2{margin:0;font-size:22px;font-weight:600;letter-spacing:-.02em}
.pl .d{color:var(--i3);font-size:14px;margin-top:4px}
.pl .p{font-size:22px;font-weight:500;letter-spacing:-.02em;text-align:right}.pl .p small{display:block;font-size:13px;color:var(--i3);font-weight:400;letter-spacing:0;margin-top:2px}
.cyc{margin:24px 0 8px}.cyc .seg{width:100%}.cyc .seg button{flex:1;justify-content:center}
.sum{margin-top:18px}
.sum .row{font-size:15px}.sum .row b{font-family:'JetBrains Mono',monospace;font-size:14px}
.sum .tot{padding-top:16px}.sum .tot span{font-size:16px;color:var(--ink);font-weight:500}.sum .tot b{font-size:26px!important;font-family:'Hanken Grotesk'!important;font-weight:500!important;letter-spacing:-.02em}
.renew{margin:14px 0 0;color:var(--i2);font-size:14px;line-height:1.6}
.renew b{color:var(--ink);font-weight:500}
.fine{margin-top:22px;padding-top:18px;border-top:1px solid var(--l);font-size:13px;color:var(--i3);line-height:1.6}
.fine a{text-decoration:underline;text-underline-offset:2px}
/* Dodo inline frame (rendered by Dodo; drawn here at its real size and position) */
.dodo{background:#0d0d0d}
.dodo .in{padding:28px 28px 6px}
.f{margin-bottom:16px}.f label{display:block;font-size:13px;color:var(--i2);margin-bottom:7px}
.f .ip{height:44px;border-radius:6px;background:#141518;border:1px solid #25282D;display:flex;align-items:center;padding:0 14px;font-size:14px;color:#6E6E68}
.f .ip.fill{color:var(--ink)}
.two{display:grid;grid-template-columns:1.5fr 1fr;gap:12px}
.pm{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:2px 0 16px}
.pm span{height:44px;border:1px solid #25282D;border-radius:6px;background:#141518;display:flex;align-items:center;justify-content:center;gap:8px;font-size:13px;color:var(--i2)}.pm span svg{flex:none}.brands{display:flex;gap:10px;align-items:center;color:#B4B4AC}
.pm span.on{border-color:#F5F5F0;color:var(--ink)}
.dfoot{display:flex;justify-content:center;gap:16px;padding:14px 0 18px;font-size:12px;color:#6E6E68}
.secure{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:16px;font-size:13px;color:var(--i3);white-space:nowrap}
@media(max-width:1099px){.co{grid-template-columns:1fr;max-width:600px}.intro h1{font-size:44px}.horizon{width:1100px;height:184px;background-size:1100px 184px}}
@media(max-width:599px){.co{padding-top:32px;gap:18px}.intro{margin-bottom:12px}.intro h1{font-size:32px}.win .in{padding:2px 20px 24px}.dodo .in{padding:22px 20px 4px}.pm{grid-template-columns:1fr 1fr}.stage{padding-bottom:190px}.horizon{width:780px;height:150px;background-image:url(horizon-m@2x.png);background-size:780px 150px}}
</style>
<main class="stage"><div class="wrap"><div class="co">
<div class="intro"><span class="ebp"><i></i>CHECKOUT</span>
<h1 class="h" style="margin-top:20px">Subscribe to Pro.<br><span>Billed monthly.</span></h1></div>

<section class="win"><div class="band"></div><div class="in">
<div class="pl"><div><h2>Solvaran Pro</h2><div class="d">For the Halden Works workspace</div></div><div class="p">$99<small>per month</small></div></div>
<div class="cyc"><div class="seg"><button aria-pressed="true">Monthly</button><button aria-pressed="false">Yearly <small>SAVE $198</small></button></div></div>
<div class="sum">
<div class="row"><span>Subtotal</span><b>$99.00</b></div>
<div class="row"><span>VAT (21%, Netherlands)</span><b>$20.79</b></div>
<div class="row tot"><span>Due today</span><b>$119.79</b></div>
</div>
<p class="renew">Renews monthly at <b>$119.79</b> including tax, from 8 January 2027, until you cancel.</p>
<p class="fine">Tax is calculated by Dodo Payments from your country and postal code. Dodo Payments is the merchant of record for this purchase and emails your receipt and invoice. <a>Refund policy</a></p>
</div></section>

<section><div class="win dodo"><div class="in">
<div class="f"><label>Email</label><div class="ip fill">maya@halden.example</div></div>
<div class="two"><div class="f"><label>Country</label><div class="ip fill">Netherlands</div></div><div class="f"><label>Postal code</label><div class="ip fill">3011 AB</div></div></div>
<div class="f" style="margin-bottom:8px"><label>Payment method</label></div>
<div class="pm"><span class="on"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>Card</span><span><svg viewBox="0 0 24 24" height="16" width="16" fill="currentColor" style="opacity:1" aria-hidden="true"><path d="M15.607 4.653H8.941L6.645 19.251H1.82L4.862 0h7.995c3.754 0 6.375 2.294 6.473 5.513-.648-.478-2.105-.86-3.722-.86m6.57 5.546c0 3.41-3.01 6.853-6.958 6.853h-2.493L11.595 24H6.74l1.845-11.538h3.592c4.208 0 7.346-3.634 7.153-6.949a5.24 5.24 0 0 1 2.848 4.686M9.653 5.546h6.408c.907 0 1.942.222 2.363.541-.195 2.741-2.655 5.483-6.441 5.483H8.714Z"/></svg>PayPal</span><span aria-label="Apple Pay"><svg viewBox="0 0 24 24" height="34" width="34" fill="currentColor" style="opacity:1" aria-hidden="true"><path d="M2.15 4.318a42.16 42.16 0 0 0-.454.003c-.15.005-.303.013-.452.04a1.44 1.44 0 0 0-1.06.772c-.07.138-.114.278-.14.43-.028.148-.037.3-.04.45A10.2 10.2 0 0 0 0 6.222v11.557c0 .07.002.138.003.207.004.15.013.303.04.452.027.15.072.291.142.429a1.436 1.436 0 0 0 .63.63c.138.07.278.115.43.142.148.027.3.036.45.04l.208.003h20.194l.207-.003c.15-.004.303-.013.452-.04.15-.027.291-.071.428-.141a1.432 1.432 0 0 0 .631-.631c.07-.138.115-.278.141-.43.027-.148.036-.3.04-.45.002-.07.003-.138.003-.208l.001-.246V6.221c0-.07-.002-.138-.004-.207a2.995 2.995 0 0 0-.04-.452 1.446 1.446 0 0 0-1.2-1.201 3.022 3.022 0 0 0-.452-.04 10.448 10.448 0 0 0-.453-.003zm0 .512h19.942c.066 0 .131.002.197.003.115.004.25.01.375.032.109.02.2.05.287.094a.927.927 0 0 1 .407.407.997.997 0 0 1 .094.288c.022.123.028.258.031.374.002.065.003.13.003.197v11.552c0 .065 0 .13-.003.196-.003.115-.009.25-.032.375a.927.927 0 0 1-.5.693 1.002 1.002 0 0 1-.286.094 2.598 2.598 0 0 1-.373.032l-.2.003H1.906c-.066 0-.133-.002-.196-.003a2.61 2.61 0 0 1-.375-.032c-.109-.02-.2-.05-.288-.094a.918.918 0 0 1-.406-.407 1.006 1.006 0 0 1-.094-.288 2.531 2.531 0 0 1-.032-.373 9.588 9.588 0 0 1-.002-.197V6.224c0-.065 0-.131.002-.197.004-.114.01-.248.032-.375.02-.108.05-.199.094-.287a.925.925 0 0 1 .407-.406 1.03 1.03 0 0 1 .287-.094c.125-.022.26-.029.375-.032.065-.002.131-.002.196-.003zm4.71 3.7c-.3.016-.668.199-.88.456-.191.22-.36.58-.316.918.338.03.675-.169.888-.418.205-.258.345-.603.308-.955zm2.207.42v5.493h.852v-1.877h1.18c1.078 0 1.835-.739 1.835-1.812 0-1.07-.742-1.805-1.808-1.805zm.852.719h.982c.739 0 1.161.396 1.161 1.089 0 .692-.422 1.092-1.164 1.092h-.979zm-3.154.3c-.45.01-.83.28-1.05.28-.235 0-.593-.264-.981-.257a1.446 1.446 0 0 0-1.23.747c-.527.908-.139 2.255.374 2.995.249.366.549.769.944.754.373-.014.52-.242.973-.242.454 0 .586.242.98.235.41-.007.667-.366.915-.733.286-.417.403-.82.41-.841-.007-.008-.79-.308-.797-1.209-.008-.754.615-1.113.644-1.135-.352-.52-.9-.578-1.09-.593a1.123 1.123 0 0 0-.092-.002zm8.204.397c-.99 0-1.606.533-1.652 1.256h.777c.072-.358.369-.586.845-.586.502 0 .803.266.803.711v.309l-1.097.064c-.951.054-1.488.484-1.488 1.184 0 .72.548 1.207 1.332 1.207.526 0 1.032-.281 1.264-.727h.019v.659h.788v-2.76c0-.803-.62-1.317-1.591-1.317zm1.94.072l1.446 4.009c0 .003-.073.24-.073.247-.125.41-.33.571-.711.571-.069 0-.206 0-.267-.015v.666c.06.011.267.019.335.019.83 0 1.226-.312 1.568-1.283l1.5-4.214h-.868l-1.012 3.259h-.015l-1.013-3.26zm-1.167 2.189v.316c0 .521-.45.917-1.024.917-.442 0-.731-.228-.731-.579 0-.342.278-.56.769-.593z"/></svg></span><span aria-label="Google Pay"><svg viewBox="0 0 24 24" height="34" width="34" fill="currentColor" style="opacity:1" aria-hidden="true"><path d="M3.963 7.235A3.963 3.963 0 00.422 9.419a3.963 3.963 0 000 3.559 3.963 3.963 0 003.541 2.184c1.07 0 1.97-.352 2.627-.957.748-.69 1.18-1.71 1.18-2.916a4.722 4.722 0 00-.07-.806H3.964v1.526h2.14a1.835 1.835 0 01-.79 1.205c-.356.241-.814.379-1.35.379-1.034 0-1.911-.697-2.225-1.636a2.375 2.375 0 010-1.517c.314-.94 1.191-1.636 2.225-1.636a2.152 2.152 0 011.52.594l1.132-1.13a3.808 3.808 0 00-2.652-1.033zm6.501.55v6.9h.886V11.89h1.465c.603 0 1.11-.196 1.522-.588a1.911 1.911 0 00.635-1.464 1.92 1.92 0 00-.635-1.456 2.125 2.125 0 00-1.522-.598zm2.427.85a1.156 1.156 0 01.823.365 1.176 1.176 0 010 1.686 1.171 1.171 0 01-.877.357H11.35V8.635h1.487a1.156 1.156 0 01.054 0zm4.124 1.175c-.842 0-1.477.308-1.907.925l.781.491c.288-.417.68-.626 1.175-.626a1.255 1.255 0 01.856.323 1.009 1.009 0 01.366.785v.202c-.34-.193-.774-.289-1.3-.289-.617 0-1.11.145-1.479.434-.37.288-.554.677-.554 1.165a1.476 1.476 0 00.525 1.156c.35.308.785.463 1.305.463.61 0 1.098-.27 1.465-.81h.038v.655h.848v-2.909c0-.61-.19-1.09-.568-1.44-.38-.35-.896-.525-1.551-.525zm2.263.154l1.946 4.422-1.098 2.38h.915L24 9.963h-.965l-1.368 3.391h-.02l-1.406-3.39zm-2.146 2.368c.494 0 .88.11 1.156.33 0 .372-.147.696-.44.973a1.413 1.413 0 01-.997.414 1.081 1.081 0 01-.69-.232.708.708 0 01-.293-.578c0-.257.12-.47.363-.647.24-.173.54-.26.9-.26Z"/></svg></span></div>
<div class="f"><label>Card number</label><div class="ip" style="justify-content:space-between">1234 1234 1234 1234<span class="brands"><svg viewBox="0 0 24 24" height="22" width="22" fill="currentColor" style="opacity:0.75" aria-hidden="true"><path d="M9.112 8.262L5.97 15.758H3.92L2.374 9.775c-.094-.368-.175-.503-.461-.658C1.447 8.864.677 8.627 0 8.479l.046-.217h3.3a.904.904 0 01.894.764l.817 4.338 2.018-5.102zm8.033 5.049c.008-1.979-2.736-2.088-2.717-2.972.006-.269.262-.555.822-.628a3.66 3.66 0 011.913.336l.34-1.59a5.207 5.207 0 00-1.814-.333c-1.917 0-3.266 1.02-3.278 2.479-.012 1.079.963 1.68 1.698 2.04.756.367 1.01.603 1.006.931-.005.504-.602.725-1.16.734-.975.015-1.54-.263-1.992-.473l-.351 1.642c.453.208 1.289.39 2.156.398 2.037 0 3.37-1.006 3.377-2.564m5.061 2.447H24l-1.565-7.496h-1.656a.883.883 0 00-.826.55l-2.909 6.946h2.036l.405-1.12h2.488zm-2.163-2.656l1.02-2.815.588 2.815zm-8.16-4.84l-1.603 7.496H8.34l1.605-7.496z"/></svg><svg viewBox="0 0 24 24" height="20" width="20" fill="currentColor" style="opacity:0.75" aria-hidden="true"><path d="M11.343 18.031c.058.049.12.098.181.146-1.177.783-2.59 1.238-4.107 1.238C3.32 19.416 0 16.096 0 12c0-4.095 3.32-7.416 7.416-7.416 1.518 0 2.931.456 4.105 1.238-.06.051-.12.098-.165.15C9.6 7.489 8.595 9.688 8.595 12c0 2.311 1.001 4.51 2.748 6.031zm5.241-13.447c-1.52 0-2.931.456-4.105 1.238.06.051.12.098.165.15C14.4 7.489 15.405 9.688 15.405 12c0 2.31-1.001 4.507-2.748 6.031-.058.049-.12.098-.181.146 1.177.783 2.588 1.238 4.107 1.238C20.68 19.416 24 16.096 24 12c0-4.094-3.32-7.416-7.416-7.416zM12 6.174c-.096.075-.189.15-.28.231C10.156 7.764 9.169 9.765 9.169 12c0 2.236.987 4.236 2.551 5.595.09.08.185.158.28.232.096-.074.189-.152.28-.232 1.563-1.359 2.551-3.359 2.551-5.595 0-2.235-.987-4.236-2.551-5.595-.09-.08-.184-.156-.28-.231z"/></svg> </span></div></div>
<div class="two"><div class="f"><label>Expiry</label><div class="ip">MM / YY</div></div><div class="f"><label>CVC</label><div class="ip">CVC</div></div></div>
<button class="bp w100" style="margin:8px 0 4px">Subscribe &middot; $119.79</button>
<div class="dfoot"><span>Powered by Dodo Payments</span><span>Terms</span><span>Privacy</span></div>
</div></div>

</section>
</div></div><div class="horizon"></div></main><style>footer.ft{margin-top:0}</style>""" + FOOT
    (OUT/"checkout.html").write_text(html)

def state(fn, title, eyebrow, l1, l2, body, glyph, rows, actions, aside):
    rws = "".join(f'<div class="row"><span>{k}</span><b>{v}</b></div>' for k, v in rows)
    html = HEAD(title) + CTOP + f"""
<style>
.st{{max-width:620px;margin:56px auto 0}}
.st .card .in{{padding:8px 36px 34px}}
.gl{{width:44px;height:44px;border-radius:999px;display:flex;align-items:center;justify-content:center;border:1px solid var(--l2);background:#0F1013;margin-top:-6px}}
.st h1{{font-size:40px;margin-top:22px}} .st p.b{{color:var(--i2);font-size:16px;line-height:1.6;margin:16px 0 0}}
.acts{{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap}}
.spin{{animation:sp 1.1s linear infinite;transform-origin:50% 50%}} @keyframes sp{{to{{transform:rotate(360deg)}}}}
@media(max-width:599px){{.st{{margin-top:28px}} .st .card .in{{padding:6px 22px 26px}} .st h1{{font-size:27px}} .acts a{{width:100%}}}}
</style>
<main class="wrap"><div class="st"><div class="card"><div class="band"></div><div class="in">
<div class="gl">{glyph}</div>
<div style="margin-top:22px"><span class="ebp"><i></i>{eyebrow}</span></div>
<h1 class="h">{l1}<br><span>{l2}</span></h1>
<p class="b">{body}</p>
<div style="margin-top:24px">{rws}</div>
<div class="acts">{actions}</div>
</div></div>
<p class="note" style="margin-top:18px;text-align:center">{aside}</p>
</div></main>""" + FOOT
    (OUT/fn).write_text(html)

CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M5 12.5l4.2 4.2L19 7" stroke="#F5F5F0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SPIN = '<svg class="spin" width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#2E333A" stroke-width="2"/><path d="M12 4a8 8 0 0 1 8 8" stroke="#F5F5F0" stroke-width="2" stroke-linecap="round"/></svg>'
BANG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 7v6" stroke="#FF5500" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="17" r="1.3" fill="#FF5500"/></svg>'

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); (OUT/"billing.css").write_text(CSS)
    import pricing_page; pricing_page.render(globals()); checkout()
    state("success.html", "Payment received", "PAYMENT RECEIVED", "You're on Pro.", "Welcome aboard, Maya.",
          "Your subscription is active and your workspace has been upgraded. Dodo Payments has emailed your receipt to maya@halden.example.",
          CHECK, [("Plan", "Solvaran Pro · monthly"), ("Workspace", "Halden Works"), ("Paid today", '<span class="mono">$119.79</span>'), ("Next renewal", "8 January 2027")],
          '<a class="bp" href="#">Open your workspace &rarr;</a><a class="bs" href="#">Invite your team</a>',
          "Need your invoice later? It's in the receipt email from Dodo Payments.")
    state("processing.html", "Confirming payment", "CONFIRMING", "Confirming your payment.", "This page updates by itself.",
          "Your payment is being confirmed with your bank. Some methods take longer than others. You can close this page; we'll email you as soon as your plan is active.",
          SPIN, [("Plan", "Solvaran Pro · monthly"), ("Amount", '<span class="mono">$119.79</span>'), ("Reference", '<span class="mono">pay_7Q4K2MXD</span>')],
          '<a class="bs" href="#">Back to Solvaran</a>',
          "Don't pay again while this is in progress.")
    state("failed.html", "Payment didn't go through", "PAYMENT FAILED", "Payment didn't go through.", "You haven't been subscribed.",
          "Your bank declined the payment. Try again with the same card, or use another payment method. Nothing changes on your workspace until a payment succeeds.",
          BANG, [("Plan", "Solvaran Pro · monthly"), ("Amount", '<span class="mono">$119.79</span>'), ("Reason", "Declined by the card issuer")],
          '<a class="bp" href="checkout.html">Try again &rarr;</a><a class="bs" href="pricing.html">Change plan</a>',
          "Still stuck? Write to hello@solvaran.com.")
    print("built", sorted(p.name for p in OUT.iterdir()))
