"""Tiny dependency-free Markdown subset renderer for the docs site: headings, paragraphs, lists, tables, fenced code, inline code, bold, links."""
import html, re
def inline(s):
    out, parts = [], re.split(r"(`[^`]+`)", s)
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            out.append("<code>" + html.escape(p[1:-1]) + "</code>")
        else:
            t = html.escape(p, quote=False)
            t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
            t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
            out.append(t)
    return "".join(out)
def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
def md(src):
    lines, out, i, toc = src.strip("\n").split("\n"), [], 0, []
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            lang = l[3:].strip(); i += 1; buf = []
            while i < len(lines) and not lines[i].startswith("```"): buf.append(lines[i]); i += 1
            i += 1
            out.append(f'<div class="code"><span class="cl">{html.escape(lang or "text")}</span><button class="cp" type="button" aria-label="Copy code">Copy</button><pre><code>' + html.escape("\n".join(buf)) + "</code></pre></div>"); continue
        m = re.match(r"(#{2,3}) (.+)", l)
        if m:
            n, t = len(m.group(1)), m.group(2); s = slug(t)
            if n == 2: toc.append((s, t))
            out.append(f'<h{n} id="{s}"><a href="#{s}">{inline(t)}</a></h{n}>'); i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[2:]]
            out.append('<div class="tw"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>"); continue
        if re.match(r"(- |\d+\. )", l):
            ordered = bool(re.match(r"\d+\. ", l)); items = []
            while i < len(lines) and re.match(r"(- |\d+\. )", lines[i]): items.append(re.sub(r"^(- |\d+\. )", "", lines[i])); i += 1
            tag = "ol" if ordered else "ul"; out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>"); continue
        if l.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith("> "): buf.append(lines[i][2:]); i += 1
            out.append('<div class="callout">' + inline(" ".join(buf)) + "</div>"); continue
        if not l.strip(): i += 1; continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#{2,3} |```|\||- |\d+\. |> )", lines[i]): buf.append(lines[i]); i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out), toc
