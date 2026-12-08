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
@media(max-width:1099px){nav.nl{display:none}.wrap,header.top{padding:0 28px}}
@media(max-width:599px){.wrap,header.top{padding:0 18px}.hr .si{display:none}footer.ft{flex-direction:column;gap:14px;padding:24px 18px}}
"""
HEAD = lambda title: f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{title} · Solvaran</title><link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="billing.css"></head><body>"""
TOP = f"""<header class="top"><a class="brand" href="#">{MARK.format(s=26)}Solvaran</a>
<nav class="nl"><a>Product</a><a>Solutions</a><a>Developers</a><a>Resources</a><a>Cloud</a><a style="color:#F5F5F0">Pricing</a></nav>
<div class="hr"><a class="si">Sign in</a><a class="bp sm" href="pricing.html">Get started</a></div></header>"""
CTOP = f"""<header class="top"><a class="brand" href="pricing.html">{MARK.format(s=26)}Solvaran</a>
<div class="hr"><span class="lab" style="letter-spacing:.14em">Secure checkout</span></div></header>"""
FOOT = """<footer class="ft"><span>Solvaran</span><div><a>Privacy</a><a>Terms</a><a>Refund policy</a><a>Security</a></div></footer></body></html>"""
usd = lambda v: f"${v:,.2f}".replace(".00","") if float(v).is_integer() else f"${v:,.2f}"

def pricing():
    cards = ""
    for p in PLANS:
        f = p.get("featured")
        cards += f"""<div class="card plan{' feat' if f else ''}">
<div class="band"></div>
<div class="pc">
 <div style="display:flex;justify-content:space-between;align-items:center"><h3>{p['name']}</h3></div>
 <div class="price"><span class="amt" data-m="{usd(p['m'])}" data-y="{usd(p['y'])}">{usd(p['m'])}</span><span class="per" data-m="per month" data-y="per year">per month</span></div>
 <div class="eq mono" data-m="or {usd(p['y'])} yearly, 2 months free" data-y="{usd(round(p['y']/12,2))} a month · you save {usd(p['m']*12-p['y'])}">or {usd(p['y'])} yearly, 2 months free</div>
 <a class="{'bp' if f else 'bs'} w100" href="checkout.html?plan={p['id']}" style="margin-top:26px">Choose {p['name']}</a>
 <div class="inc"><div class="lab" style="margin-bottom:14px">What's included</div>
  <div class="tbd"><i class="ph" style="width:82%"></i><i class="ph" style="width:64%"></i><i class="ph" style="width:74%"></i><i class="ph" style="width:56%"></i></div>
  <p class="note" style="margin:14px 0 0">Plan contents to be confirmed before launch.</p></div>
</div></div>"""
    html = HEAD("Pricing") + TOP + f"""
<style>
.ph-hero{{text-align:center;padding:88px 0 0}}
.ph-hero h1{{font-size:68px}}
.plans{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:56px;align-items:stretch}}
.plan .pc{{padding:6px 28px 30px}} .plan h3{{margin:0;font-size:20px;font-weight:600;letter-spacing:-.02em}}
.plan.feat{{border-color:#3A2A20;box-shadow:inset 0 2px 0 var(--o)}}
.price{{display:flex;align-items:baseline;gap:10px;margin-top:22px}} .amt{{font-size:44px;font-weight:500;letter-spacing:-.035em}} .per{{color:var(--i3);font-size:14px}}
.eq{{margin-top:8px;font-size:12px;color:var(--i3);letter-spacing:.02em;min-height:18px}}
.inc{{margin-top:28px;padding-top:22px;border-top:1px solid var(--l)}} .tbd{{display:grid;gap:12px}}
.mor{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:56px;border-top:1px solid var(--l);border-bottom:1px solid var(--l)}}
.mor div{{padding:22px 24px;border-left:1px solid var(--l);font-size:14px;color:var(--i2);line-height:1.55}} .mor div:first-child{{border-left:0;padding-left:0}}
.mor b{{display:block;color:var(--ink);font-weight:500;margin-bottom:4px}}
@media(max-width:1099px){{.ph-hero h1{{font-size:52px}} .plans{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 28px;margin:44px -28px 0;padding:0 28px;gap:16px}} .plan{{flex:0 0 340px;scroll-snap-align:start}} .mor{{grid-template-columns:1fr}} .mor div{{border-left:0;padding-left:0;border-top:1px solid var(--l)}} .mor div:first-child{{border-top:0}}}}
@media(max-width:599px){{.ph-hero{{padding-top:56px}} .ph-hero h1{{font-size:38px;white-space:normal}} .sub{{font-size:16px}} .plans{{margin:36px -18px 0;padding:0 18px;scroll-padding:0 18px}} .plan{{flex:0 0 300px}} .amt{{font-size:38px}}}}
</style>
<main class="wrap">
<section class="ph-hero"><span class="ebp"><i></i>PRICING</span>
<h1 class="h" style="margin-top:22px">Pick a plan.<br><span>Monthly or yearly.</span></h1>
<p class="sub">Prices in US dollars. Tax is added at checkout based on your location.</p>
<div style="margin-top:30px"><div class="seg" id="bill"><button aria-pressed="true" data-v="m">Monthly</button><button aria-pressed="false" data-v="y">Yearly <small>2 MONTHS FREE</small></button></div></div>
</section>
<section class="plans">{cards}</section>
<section class="mor">
<div><b>Secure payments by Dodo Payments</b>Dodo Payments is our merchant of record. It handles payment, tax and invoices.</div>
<div><b>Receipts and invoices</b>Dodo Payments emails a receipt with a downloadable invoice after every payment.</div>
<div><b>Yearly saves two months</b>A yearly plan costs ten times the monthly price, billed once a year.</div>
</section>
</main>
<script>document.querySelectorAll('#bill button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('#bill button').forEach(x=>x.setAttribute('aria-pressed',x===b));const v=b.dataset.v;
document.querySelectorAll('[data-m]').forEach(e=>e.textContent=e.dataset[v]);document.querySelectorAll('.plan a').forEach(a=>a.href=a.href.replace(/&cycle=.*/,'')+'&cycle='+v)}})</script>
""" + FOOT
    (OUT/"pricing.html").write_text(html)

def checkout():
    html = HEAD("Checkout") + CTOP + """
<style>
.co{display:grid;grid-template-columns:1fr 1fr;gap:56px;padding-top:40px;align-items:start}
.sum h1{font-size:40px}
.plan-line{display:flex;justify-content:space-between;align-items:center;margin-top:28px;padding:18px 20px;border:1px solid var(--l);border-radius:8px;background:var(--s2)}
.plan-line .nm{font-weight:600;font-size:17px}.plan-line .ds{color:var(--i3);font-size:13.5px;margin-top:3px}
.cyc{margin-top:16px}
.terms{margin-top:22px;padding:14px 16px;border-left:2px solid var(--o);background:#121316;border-radius:0 6px 6px 0;font-size:14px;color:var(--i2);line-height:1.55}
.frame{border:1px solid var(--l);border-radius:8px;background:#0d0d0d;overflow:hidden}
.fhd{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;border-bottom:1px dashed #2E333A}
.fbd{padding:22px 22px 8px}
.fld{margin-bottom:16px}.fld .ph{height:42px;border-radius:6px;background:#141518;border:1px solid #25282D;margin-top:8px}
.pm{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:6px 0 18px}.pm span{height:44px;border:1px solid #25282D;border-radius:6px;background:#141518;display:flex;align-items:center;padding:0 12px;font-size:13px;color:#94948C}
.ffoot{padding:14px 22px;border-top:1px solid #1E2024;font-size:11.5px;color:#6E6E68;display:flex;justify-content:space-between}
@media(max-width:1099px){.co{grid-template-columns:1fr;gap:36px;max-width:640px;margin:0 auto}}
@media(max-width:599px){.sum h1{font-size:30px}.co{padding-top:24px}.fhd .lab+.lab{display:none}.ffoot{flex-direction:column;gap:4px}}
</style>
<main class="wrap"><div class="co">
<section class="sum">
<a class="lab" href="pricing.html" style="display:inline-flex;gap:8px">&larr; All plans</a>
<h1 class="h" style="margin-top:18px">Subscribe to Pro.<br><span>Billed monthly.</span></h1>
<div class="plan-line"><div><div class="nm">Solvaran Pro</div><div class="ds">Monthly subscription · Halden Works</div></div><div class="mono" style="font-size:15px">$99.00</div></div>
<div class="cyc"><div class="seg"><button aria-pressed="true">Monthly</button><button aria-pressed="false">Yearly <small>SAVE $198</small></button></div></div>
<div style="margin-top:26px">
<div class="row"><span>Subtotal</span><b class="mono">$99.00</b></div>
<div class="row"><span>Tax <span class="lab" style="margin-left:6px;letter-spacing:.1em">VAT 21% · NL</span></span><b class="mono">$20.79</b></div>
<div class="row tot"><span>Due today</span><b class="mono">$119.79</b></div>
</div>
<div class="terms">Renews every month at <b style="color:#F5F5F0;font-weight:500">$119.79</b> including tax, starting 8 January 2027, until you cancel.</div>
<p class="note" style="margin-top:20px">Tax is calculated by Dodo Payments from your country and postal code and updates as you type. Dodo Payments is the merchant of record for this purchase. <a>Refund policy</a></p>
</section>
<section>
<div class="frame">
<div class="fhd"><span class="lab">Dodo Payments inline checkout</span><span class="lab" style="color:#6E6E68">Placeholder</span></div>
<div class="fbd">
<div class="fld"><span class="lab">Email</span><i class="ph"></i></div>
<div style="display:grid;grid-template-columns:1.4fr 1fr;gap:12px"><div class="fld"><span class="lab">Country</span><i class="ph"></i></div><div class="fld"><span class="lab">Postal code</span><i class="ph"></i></div></div>
<span class="lab">Payment method</span>
<div class="pm"><span>Card</span><span>PayPal</span><span>Apple Pay</span><span>Google Pay</span></div>
<div class="fld"><span class="lab">Card details</span><i class="ph"></i></div>
<button class="bp w100" style="margin:6px 0 16px">Subscribe · $119.79</button>
</div>
<div class="ffoot"><span>Dodo Payments footer: terms and privacy</span><span>Required, always shown</span></div>
</div>
<p class="note" style="margin-top:14px">This area is rendered by Dodo Payments inside the page. Fields and payment methods are Dodo's own and depend on the buyer's country. Shown here only as a layout guide.</p>
</section>
</div></main>""" + FOOT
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
    pricing(); checkout()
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
