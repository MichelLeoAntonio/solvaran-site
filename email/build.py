#!/usr/bin/env python3
"""Solvaran email design system: one layout, one component set, one token file.

  src/tokens.json        design tokens (single source of truth)
  src/templates/*.json   template content as an ordered list of blocks, with {{variables}}
  data/*.json            synthetic preview data, one file per template
  dist/*.html            compiled templates with {{variables}} left in place
  previews/*.html        compiled templates filled with synthetic data

Run: python3 build.py
No dependencies. Nothing here sends email.
"""
import json, re, html, pathlib
ROOT = pathlib.Path(__file__).parent
T = json.loads((ROOT / "src/tokens.json").read_text())
B = T["color"]["brand"]
# The default scheme is written inline (works in every client); the other is a progressive @media layer.
DEFAULT = T.get("defaultScheme", "light")
L, D = (T["color"]["dark"], T["color"]["light"]) if DEFAULT == "dark" else (T["color"]["light"], T["color"]["dark"])
ALT = "light" if DEFAULT == "dark" else "dark"
SANS, MONO = T["font"]["sans"], T["font"]["mono"]
W = T["layout"]["width"]

def a(s):  # attribute-escape a font stack for inline style="..."
    return s.replace("'", "&#39;") if False else s.replace('"', "'")

# ---------- head: dark mode + responsive (progressive enhancement; inline styles carry the light design) ----------
def head(title, preheader):
    OGSC = ""
    if DEFAULT == "light":
        OGSC = (f"[data-ogsc] .sv-ink{{{{color:{D['ink']} !important}}}} [data-ogsc] .sv-body{{{{color:{D['body']} !important}}}}\n"
                f"[data-ogsc] .sv-muted{{{{color:{D['muted']} !important}}}} [data-ogsc] .sv-link{{{{color:{D['link']} !important}}}}\n"
                f"[data-ogsb] .sv-canvas{{{{background:{D['canvas']} !important}}}} [data-ogsb] .sv-card{{{{background:{D['surface']} !important}}}}\n"
                f"[data-ogsb] .sv-panel{{{{background:{D['panel']} !important}}}}").replace("{{","{").replace("}}","}")
    return f"""<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no,address=no,email=no,date=no,url=no">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>{title}</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript>
<style>table,td,div,p,a,span{{font-family:Segoe UI,Helvetica,Arial,sans-serif !important}}</style><![endif]-->
<!--[if !mso]><!--><link href="{T['font']['webfontCss']}" rel="stylesheet"><!--<![endif]-->
<style>
:root{{color-scheme:light dark;supported-color-schemes:light dark}}
body{{margin:0;padding:0;width:100%;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%}}
table{{border-collapse:collapse;mso-table-lspace:0;mso-table-rspace:0}}
img{{border:0;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic;display:block}}
a{{text-decoration:none}}
a[x-apple-data-detectors]{{color:inherit !important;text-decoration:none !important}}
.sv-btn:hover{{background:{B['orangeHover']} !important}}
@media (max-width:600px){{
  .sv-page{{padding:{T['space']['pageM']}px 8px !important}}
  .sv-pad{{padding-left:{T['space']['cardM']}px !important;padding-right:{T['space']['cardM']}px !important}}
  .sv-h1{{font-size:{T['type']['displayM']['size']}px !important;line-height:{T['type']['displayM']['line']}px !important}}
  .sv-btn-t{{width:100% !important}} .sv-btn{{display:block !important;text-align:center !important}}
  .sv-kv td{{display:block !important;width:auto !important}} .sv-kv .sv-k{{padding-bottom:2px !important}} .sv-kv .sv-v{{border-top:0 !important;padding-top:0 !important}}
  .sv-hide-m{{display:none !important}}
}}
@media (prefers-color-scheme:{ALT}){{
  .sv-canvas{{background:{D['canvas']} !important}}
  .sv-card{{background:{D['surface']} !important;border-color:{D['line']} !important}}
  .sv-panel{{background:{D['panel']} !important;border-color:{D['line']} !important}}
  .sv-line{{border-color:{D['line']} !important}}
  .sv-ink{{color:{D['ink']} !important}} .sv-body{{color:{D['body']} !important}}
  .sv-muted{{color:{D['muted']} !important}} .sv-subtle{{color:{D['subtle']} !important}}
  .sv-link{{color:{D['link']} !important}}
  .sv-pill{{background:{D['canvas']} !important;border-color:{D['lineStrong']} !important;color:{D['body']} !important}}
}}
/* Outlook.com / Outlook apps dark mode (only when the inline design is light) */
{OGSC}
</style>
</head>
"""

def preheader(text):
    pad = "&#8199;&#65279;&#847; " * 60
    return f'<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{L["canvas"]};opacity:0">{text}{pad}</div>'

# ---------- components ----------
def row(inner, pad_top=0, pad_bottom=0, cls="sv-pad", px=None):
    px = T["space"]["card"] if px is None else px
    return f'<tr><td class="{cls}" style="padding:{pad_top}px {px}px {pad_bottom}px {px}px">{inner}</td></tr>'

def header(eyebrow, asset):
    return row(f"""<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td style="vertical-align:middle"><table role="presentation" cellpadding="0" cellspacing="0"><tr>
<td style="padding-right:10px;vertical-align:middle"><img src="{asset}/mark-orange@2x.png" width="22" height="22" alt="" style="width:22px;height:22px"></td>
<td class="sv-ink" style="vertical-align:middle;font-family:{a(SANS)};font-size:18px;line-height:22px;font-weight:600;letter-spacing:-0.02em;color:{L['ink']}">Solvaran</td></tr></table></td>
<td align="right" style="vertical-align:middle">{pill(eyebrow)}</td></tr></table>""", 36, 0)

def pill(text):
    e = T["type"]["eyebrow"]
    return (f'<span class="sv-pill" style="display:inline-block;padding:6px 12px 6px 10px;border:1px solid {L["line"]};border-radius:999px;background:{L["panel"]};'
            f'font-family:{a(MONO)};font-size:{e["size"]}px;line-height:{e["line"]}px;font-weight:{e["weight"]};letter-spacing:{e["tracking"]};color:{L["body"]};text-transform:uppercase;white-space:nowrap">'
            f'<span style="display:inline-block;width:9px;height:6px;margin-right:8px;background:{B["orange"]};transform:skewX(-28deg);vertical-align:1px"></span>{text}</span>')

def eyebrow_mobile(text):  # shown above the headline when the header pill is hidden on phones
    e = T["type"]["eyebrow"]
    return f'<div class="sv-muted" style="font-family:{a(MONO)};font-size:{e["size"]}px;letter-spacing:{e["tracking"]};color:{L["muted"]};text-transform:uppercase;margin:0 0 14px">{text}</div>'

def heading(line1, line2=""):
    d = T["type"]["display"]
    second = f'<br><span class="sv-muted" style="color:{L["muted"]}">{line2}</span>' if line2 else ""
    return row(f'<h1 class="sv-h1 sv-ink" style="margin:0;font-family:{a(SANS)};font-size:{d["size"]}px;line-height:{d["line"]}px;font-weight:{d["weight"]};letter-spacing:{d["tracking"]};color:{L["ink"]}">{line1}{second}</h1>', 44, 0)

def para(text, top=20):
    b = T["type"]["body"]
    return row(f'<p class="sv-body" style="margin:0;font-family:{a(SANS)};font-size:{b["size"]}px;line-height:{b["line"]}px;color:{L["body"]}">{text}</p>', top, 0)

def button(label, href, top=32):
    bt = T["button"]; r = T["radius"]["button"]
    vml = (f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{href}" style="height:{bt["height"]}px;v-text-anchor:middle;width:220px" arcsize="14%" stroke="f" fillcolor="{B["orange"]}">'
           f'<w:anchorlock/><center style="color:{B["onOrange"]};font-family:Segoe UI,Arial,sans-serif;font-size:{bt["size"]}px;font-weight:600">{label}</center></v:roundrect><![endif]-->')
    btn = (f'<!--[if !mso]><!--><table role="presentation" class="sv-btn-t" cellpadding="0" cellspacing="0"><tr><td style="border-radius:{r}px;background:{B["orange"]}">'
           f'<a class="sv-btn" href="{href}" style="display:inline-block;padding:0 {bt["padX"]}px;height:{bt["height"]}px;line-height:{bt["height"]}px;border-radius:{r}px;background:{B["orange"]};'
           f'font-family:{a(SANS)};font-size:{bt["size"]}px;font-weight:{bt["weight"]};color:{B["onOrange"]};text-decoration:none;white-space:nowrap">{label}&nbsp;&nbsp;&rarr;</a></td></tr></table><!--<![endif]-->')
    return row(vml + btn, top, 0)

def details(rows, top=28):
    m = T["type"]["meta"]; rp = T["radius"]["panel"]
    trs = ""
    for i, (k, v) in enumerate(rows):
        bt = f"border-top:1px solid {L['line']};" if i else ""
        trs += (f'<tr><td class="sv-k sv-line sv-muted" width="38%" style="{bt}padding:11px 16px;font-family:{a(MONO)};font-size:{m["size"]-1}px;line-height:{m["line"]}px;letter-spacing:0.08em;text-transform:uppercase;color:{L["muted"]};vertical-align:top">{k}</td>'
                f'<td class="sv-v sv-line sv-ink" style="{bt}padding:11px 16px;font-family:{a(SANS)};font-size:14px;line-height:{m["line"]+2}px;color:{L["ink"]};vertical-align:top">{v}</td></tr>')
    return row(f'<table role="presentation" class="sv-panel sv-kv" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid {L["line"]};border-radius:{rp}px;background:{L["panel"]};border-collapse:separate">{trs}</table>', top, 0)

def steps(items, top=28):
    out = ""
    for i, (title, text) in enumerate(items, 1):
        bt = f"border-top:1px solid {L['line']};" if i > 1 else ""
        out += (f'<tr><td class="sv-line sv-link" width="44" style="{bt}padding:16px 0;vertical-align:top;font-family:{a(MONO)};font-size:12px;line-height:22px;letter-spacing:0.08em;color:{L["link"]}">0{i}</td>'
                f'<td class="sv-line" style="{bt}padding:16px 0;vertical-align:top"><div class="sv-ink" style="font-family:{a(SANS)};font-size:15px;line-height:22px;font-weight:600;color:{L["ink"]}">{title}</div>'
                f'<div class="sv-body" style="margin-top:2px;font-family:{a(SANS)};font-size:14px;line-height:22px;color:{L["body"]}">{text}</div></td></tr>')
    return row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" class="sv-line" style="border-top:1px solid {L["line"]};border-bottom:1px solid {L["line"]}">{out}</table>', top, 0)

def callout(title, text, top=28):
    rp = T["radius"]["panel"]
    return row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" class="sv-panel" style="background:{L["panel"]};border:1px solid {L["line"]};border-radius:{rp}px;border-collapse:separate"><tr>'
               f'<td width="3" style="background:{B["orange"]};border-radius:{rp}px 0 0 {rp}px;font-size:0;line-height:0">&nbsp;</td>'
               f'<td style="padding:16px 18px"><div class="sv-ink" style="font-family:{a(SANS)};font-size:14px;line-height:21px;font-weight:600;color:{L["ink"]}">{title}</div>'
               f'<div class="sv-body" style="margin-top:4px;font-family:{a(SANS)};font-size:14px;line-height:22px;color:{L["body"]}">{text}</div></td></tr></table>', top, 0)

def fallback(url, top=28):
    s = T["type"]["small"]
    return row(f'<p class="sv-muted" style="margin:0;font-family:{a(SANS)};font-size:{s["size"]}px;line-height:{s["line"]}px;color:{L["muted"]}">If the button doesn&rsquo;t work, paste this link into your browser:<br>'
               f'<a class="sv-link" href="{url}" style="font-family:{a(MONO)};font-size:12px;color:{L["link"]};word-break:break-all">{url}</a></p>', top, 0)

def small(text, top=24):
    s = T["type"]["small"]
    return row(f'<p class="sv-muted" style="margin:0;font-family:{a(SANS)};font-size:{s["size"]}px;line-height:{s["line"]}px;color:{L["muted"]}">{text}</p>', top, 0)

def signoff(top=28):
    return para("&mdash; The Solvaran team".replace("&mdash; ", ""), top)

def hero(asset, alt, file):
    r = T["radius"]["card"]
    return (f'<tr><td style="padding:0;border-radius:{r}px {r}px 0 0;overflow:hidden;font-size:0;line-height:0">'
            f'<img src="{asset}/{file}" width="{W}" alt="{alt}" style="width:100%;max-width:{W}px;height:auto;border-radius:{r}px {r}px 0 0"></td></tr>')

def footer(reason, asset):
    m = T["type"]["meta"]
    link = lambda t, h: f'<a class="sv-muted" href="{h}" style="color:{L["muted"]};text-decoration:underline">{t}</a>'
    return f"""<tr><td class="sv-pad" style="padding:28px {T['space']['card']}px 0 {T['space']['card']}px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td class="sv-line" style="border-top:1px solid {L['line']};font-size:0;line-height:0;height:1px">&nbsp;</td></tr></table></td></tr>
<tr><td class="sv-pad" style="padding:22px {T['space']['card']}px 40px {T['space']['card']}px">
<p class="sv-muted" style="margin:0;font-family:{a(SANS)};font-size:{m['size']}px;line-height:{m['line']+2}px;color:{L['muted']}">{reason}</p>
<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:18px"><tr><td style="padding-right:8px;vertical-align:middle"><img src="{asset}/mark-orange@2x.png" width="14" height="14" alt="" style="width:14px;height:14px"></td><td class="sv-muted" style="vertical-align:middle;font-family:{a(SANS)};font-size:13px;line-height:16px;font-weight:600;letter-spacing:-0.01em;color:{L['muted']}">Solvaran</td></tr></table>
<p class="sv-muted" style="margin:10px 0 0;font-family:{a(SANS)};font-size:{m['size']}px;line-height:{m['line']}px;color:{L['muted']}">{link('solvaran.com','https://solvaran.com/')} &nbsp;&middot;&nbsp; {link('Privacy','https://solvaran.com/privacy/')} &nbsp;&middot;&nbsp; {link('Security','https://solvaran.com/security/')}</p>
</td></tr>"""

def inline_classes(h):
    # template copy may use these two classes; give them their inline default styles here, not in templates
    h = h.replace('<span class="sv-muted">', f'<span class="sv-muted" style="color:{L["muted"]}">')
    h = h.replace('<span class="sv-mono">', f'<span class="sv-mono" style="font-family:{a(MONO)};font-size:13px">')
    return h

# ---------- layout ----------
def layout(t):
    asset = "{{asset_base_url}}"
    blocks = []
    if t.get("hero"): blocks.append(hero(asset, t["hero"], "hero-dome@2x.png"))
    else: blocks.append(hero(asset, "", "band-dots@2x.png"))
    blocks.append(header(t["eyebrow"], asset))
    for blk in t["blocks"]:
        k = blk["type"]
        if k == "heading": blocks.append(heading(blk["line1"], blk.get("line2", "")))
        elif k == "para": blocks.append(para(blk["text"], blk.get("top", 20)))
        elif k == "button": blocks.append(button(blk["label"], blk["href"]))
        elif k == "details": blocks.append(details(blk["rows"]))
        elif k == "steps": blocks.append(steps(blk["items"]))
        elif k == "callout": blocks.append(callout(blk["title"], blk["text"]))
        elif k == "fallback": blocks.append(fallback(blk["href"]))
        elif k == "small": blocks.append(small(blk["text"], blk.get("top", 24)))
        else: raise ValueError(k)
    blocks.append(footer(t["footer_reason"], asset))
    blocks = [inline_classes(b) for b in blocks]
    r = T["radius"]["card"]
    return (head(t["subject"], t["preheader"]) +
f"""<body class="sv-canvas" style="margin:0;padding:0;background:{L['canvas']}">
{preheader(t['preheader'])}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" class="sv-canvas" style="background:{L['canvas']}"><tr>
<td align="center" class="sv-page" style="padding:{T['space']['page']}px 16px">
<!--[if mso]><table role="presentation" width="{W}" cellpadding="0" cellspacing="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" class="sv-card" style="max-width:{W}px;background:{L['surface']};border:1px solid {L['line']};border-radius:{r}px;border-collapse:separate">
{''.join(blocks)}
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
""")

VAR = re.compile(r"\{\{\s*([a-z_]+)\s*\}\}")
def fill(s, data):
    def rep(m):
        k = m.group(1)
        if k not in data: raise KeyError(f"missing preview value: {k}")
        return html.escape(str(data[k]), quote=True)
    return VAR.sub(rep, s)

if __name__ == "__main__":
    names = []
    for f in sorted((ROOT / "src/templates").glob("*.json")):
        t = json.loads(f.read_text()); out = layout(t)
        (ROOT / "dist" / f"{f.stem}.html").write_text(out)
        data = json.loads((ROOT / "data" / f"{f.stem}.json").read_text())
        prev = fill(out, data)
        (ROOT / "previews" / f"{f.stem}.html").write_text(prev)
        # forced-dark copy for side-by-side previews only (real clients use the media query)
        (ROOT / "previews" / f"{f.stem}.{ALT}.html").write_text(prev.replace("@media (prefers-color-scheme:" + ALT + "){", "@media all{", 1))
        (ROOT / "dist" / f"{f.stem}.subject.txt").write_text(fill(t["subject"], data) + "\n")
        names.append(f.stem)
        vars_ = sorted(set(VAR.findall(out)))
        print(f"{f.stem}: {len(out)//1024} KB, variables: {', '.join(vars_)}")
