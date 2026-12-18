#!/usr/bin/env python3
"""Build the HTML reader and skill references 01–05 from the BCEF Markdown.

Zero external dependencies (Python 3.8+ standard library only).
Usage:
    python3 docs/build.py
    python3 docs/build.py input.md [output.html]  # HTML only
"""

from __future__ import annotations

from pathlib import Path
import random
import html
import re
import sys


CSS = """
    :root {
      --paper:#fcfbf7; --ink:#182f33; --muted:#516567; --line:#d5dfda;
      --accent:#11665c; --wash:#e5f1ec; --warn:#f9eed5; --bar:68px;
      font:16px/1.65 system-ui,sans-serif;
      scroll-padding-top:calc(var(--bar) + 20px);
    }
    @media screen {
      :root[data-theme=dark] {
        color-scheme:dark;
        --paper:#102327; --ink:#edf3ed; --muted:#b2c3be; --line:#345055;
        --accent:#8dddc9; --wash:#1b393a; --warn:#403625;
      }
    }
    * { box-sizing:border-box }
    body { margin:0; color:var(--ink); background:var(--paper) }
    a { color:var(--accent); text-underline-offset:4px }
    button,input { font:inherit; color:inherit; border:0; background:none }
    button { cursor:pointer }
    svg { fill:none; stroke:currentColor; stroke-width:1.7; stroke-linecap:round; stroke-linejoin:round }
    :focus-visible { outline:3px solid #c18230; outline-offset:3px }
    .skip { position:fixed; top:-100px; background:var(--paper); z-index:4 }
    .skip:focus { top:8px }
    .wide { width:min(89%,1180px); margin:auto }
    .topbar { position:sticky; top:0; z-index:3; background:var(--paper); border-bottom:1px solid var(--line) }
    .bar,.bar a,.bar button,.actions,.actions a,.field { display:flex; align-items:center; gap:9px }
    .bar { height:calc(var(--bar) - 1px); font-size:.88rem; font-weight:550 }
    .bar a,.bar button,.actions a,nav a { text-decoration:none; color:inherit }
    .bar a,.bar button { padding:10px; border-radius:6px }
    .bar .brand { margin-right:auto; padding:0; font:bold 27px Georgia,serif; letter-spacing:.04em }
    .brand svg { color:var(--accent) }
    .bar :is(a,button):hover,nav a:hover { color:var(--accent); background:var(--wash) }
    #theme { border:1px solid var(--line); border-radius:50% }
    #theme[aria-pressed=true] svg:first-child,#theme[aria-pressed=false] svg:last-child,#menu { display:none }
    #progress { position:absolute; inset:auto 0 -1px; height:3px; background:#cb984b; transform-origin:left }
    .hero { background:radial-gradient(ellipse at 76% 55%,#15494b,transparent 55%),#092a32; color:#fffcf1; overflow:hidden }
    .cover { position:relative; isolation:isolate; padding:48px 0 }
    .sky { position:absolute; z-index:-1; stroke:none; width:63%; right:-10%; height:100%; top:0 }
    .eyebrow,.toc-group-title,.part-label,.meta { text-transform:uppercase; font-size:.74rem; font-weight:700; letter-spacing:.11em }
    .eyebrow { color:#efca8b }
    h1,h2,.part-title { font-family:Georgia,'Times New Roman',serif; font-weight:normal; text-wrap:balance; margin:0; letter-spacing:-.03em; line-height:1.06 }
    h1 { font-size:clamp(3rem,5.1vw,4.6rem); margin:16px 0 18px }
    .cover p { max-width:min(53%,510px); color:#d4e3df; font-size:1.08rem; margin:0 0 26px; line-height:1.55 }
    .actions { gap:24px; font-weight:600; font-size:.94rem }
    .actions a { padding:12px 0 }
    .actions a:first-child { background:#f3ce90; color:#102d30; padding:12px 19px; border-radius:7px }
    .actions a:hover { text-decoration:underline }
    .layout { display:grid; grid-template-columns:27% minmax(0,1fr); gap:6%; padding-bottom:80px }
    nav { position:sticky; top:var(--bar); align-self:start; max-height:calc(100dvh - var(--bar)); overflow:auto; padding:0 22px 30px 0; border-right:1px solid var(--line); scrollbar-width:thin; scrollbar-color:var(--line) transparent }
    .filter { background:var(--paper); padding:34px 0 10px; position:sticky; top:0 }
    label { font-size:1.16rem; font-weight:650 }
    .field { margin-top:12px; padding:8px 12px; color:var(--muted); border:1px solid var(--line); border-radius:7px }
    input { min-width:0; flex:1; font-size:1rem }
    input::placeholder { color:var(--muted) }
    .toc-group-title { margin:16px 0 6px; color:var(--muted); font-size:.69rem }
    nav ul { list-style:none; padding:0; margin:0 }
    nav a { display:flex; padding:8px 10px; gap:12px; border-radius:5px; font-size:.91rem; line-height:1.45 }
    .toc-num { color:var(--muted); font-variant-numeric:tabular-nums }
    nav [aria-current] { background:var(--wash); color:var(--accent); font-weight:650; box-shadow:inset 3px 0 var(--accent) }
    article { padding:40px 0; font-size:1.08rem; line-height:1.75; overflow-wrap:anywhere }
    .meta,.part-label { color:var(--accent) }
    .meta span { border-left:1px solid var(--line); margin-left:10px; padding-left:14px }
    h2 { font-size:clamp(2rem,3.2vw,3rem); margin:12px 0 24px; line-height:1.14 }
    h3 { margin:32px 0 10px; line-height:1.35; color:var(--accent) }
    section { margin-bottom:46px }
    section + section { padding-top:28px; border-top:1px solid var(--line) }
    .part-banner { border-top:3px solid var(--accent); padding:18px 0 }
    .part-title { display:block; font-size:1.8rem; margin:6px 0 }
    article li { margin-bottom:10px }
    article li::marker { color:var(--accent); font-weight:bold }
    .callout,.card { background:var(--wash); border-radius:0 9px 9px 0; padding:18px 24px; border-left:4px solid var(--accent); margin:20px 0 }
    .callout p { margin:0 }
    .callout-warn { background:var(--warn); border-color:#ca923d }
    .table-wrap,.math-block,pre { overflow:auto; margin:24px 0 }
    .math-block { text-align:center; padding:10px; background:var(--wash) }
    table { width:100%; min-width:560px; border-collapse:collapse; font-size:.91rem; line-height:1.55 }
    th,td { text-align:left; vertical-align:top; border:1px solid var(--line); padding:12px }
    th,.badge { background:var(--wash); color:var(--accent); font-weight:700 }
    .badge { padding:3px 6px }
    @media(max-width:900px) {
      #menu { display:flex }
      .layout { display:block }
      nav { display:none; position:fixed; left:0; width:min(90%,370px); padding:0 20px 36px; background:var(--paper); z-index:2; box-shadow:0 15px 40px #0003; overscroll-behavior:contain }
      nav.open { display:block }
      .filter { padding-top:16px }
      .sky { right:-14% }
    }
    @media(max-width:700px) {
      :root { --bar:60px }
      .wide { width:91% }
      .bar { gap:2px }
      .bar .brand { font-size:21px; gap:5px }
      .brand svg { width:29px }
      .bar span,#menu svg { display:none }
      .bar a,.bar button { padding:9px 7px }
      .cover { padding:34px 0 }
      .eyebrow { font-size:.62rem; letter-spacing:.08em }
      .sky { right:-34%; width:94%; opacity:.23 }
      h1 { font-size:clamp(1.85rem,8.7vw,3rem) }
      .cover p { max-width:95%; font-size:1rem }
      .actions { gap:14px; font-size:.85rem; flex-wrap:wrap }
      .actions a:first-child { padding:11px 12px }
      article { padding-top:26px; font-size:1rem }
      .callout,.card { padding:14px 16px }
      .meta { font-size:.65rem }
    }
    @media(max-width:360px) {
      .actions svg { display:none }
      .actions { gap:10px }
    }
    @media print {
      :root { font-size:10pt }
      .topbar,nav,nav.open,.sky,.actions,.skip,article>a { display:none }
      .wide { width:100% }
      .layout { display:block }
      .hero,.hero p,.eyebrow { color:black; background:white }
      .cover,article { padding:0 }
      h1 { font-size:30pt }
      h2,h3,.part-banner { break-after:avoid }
      tr,.callout { break-inside:avoid }
      table { min-width:0; font-size:9pt }
      .table-wrap,.math-block { overflow:visible }
      .math-block { font-size:9pt }
    }
"""

JS = """
    const root = document.documentElement;
    const theme = document.querySelector('#theme');
    function applyTheme(mode) {
      root.dataset.theme = mode;
      theme.setAttribute('aria-pressed', mode === 'dark');
    }
    try { applyTheme(localStorage.getItem('bcef-theme') || 'light'); } catch {}
    theme.onclick = () => {
      applyTheme(root.dataset.theme === 'dark' ? 'light' : 'dark');
      try { localStorage.setItem('bcef-theme', root.dataset.theme); } catch {}
    };

    const nav = document.querySelector('#sidebar');
    const menu = document.querySelector('#menu');
    const input = document.querySelector('#search');
    const links = [...nav.querySelectorAll('a')];
    const sections = links.map(link => document.querySelector(link.hash));
    const index = sections.map(section => section.textContent.toLowerCase());
    function setMenu(open) {
      nav.classList.toggle('open', open);
      menu.setAttribute('aria-expanded', open);
      if (open) input.focus({preventScroll: true});
    }
    menu.onclick = () => setMenu(!nav.classList.contains('open'));
    document.addEventListener('click', e => {
      if (!menu.contains(e.target) && (!nav.contains(e.target) || e.target.closest('a'))) setMenu(false);
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && nav.classList.contains('open') && !input.value) {
        setMenu(false);
        menu.focus();
      }
    });
    input.oninput = () => {
      const term = input.value.toLowerCase().trim();
      let count = 0;
      links.forEach((link, i) => {
        const match = index[i].includes(term) || link.querySelector('.toc-num').textContent.startsWith(term);
        link.parentElement.hidden = !match;
        if (match) count++;
      });
      nav.querySelectorAll('ul').forEach(list => {
        list.previousElementSibling.hidden = list.hidden = !list.querySelector('li:not([hidden])');
      });
      document.querySelector('#status').textContent = term ? count + (count === 1 ? ' result' : ' results') : '';
      nav.scrollTop = 0;
    };
    input.onkeydown = e => {
      if (e.key === "Enter") nav.querySelector('li:not([hidden]) a')?.click();
    };

    const progress = document.querySelector('#progress');
    let current;
    function trackReading() {
      const end = root.scrollHeight - innerHeight;
      progress.style.transform = 'scaleX(' + (end > 0 ? scrollY / end : 0) + ')';
      let i = 0;
      while (i + 1 < sections.length && sections[i + 1].getBoundingClientRect().top <= 110) i++;
      if (scrollY >= end - 1) i = links.length - 1;
      if (links[i] === current) return;
      current?.removeAttribute('aria-current');
      current = links[i];
      current.setAttribute('aria-current', 'location');
      if (!input.value && !nav.matches(':hover') && nav.clientHeight) {
        const y = current.getBoundingClientRect().top - nav.getBoundingClientRect().top;
        if (y < input.parentElement.parentElement.offsetHeight || y + current.offsetHeight > nav.clientHeight) nav.scrollTop += y - nav.clientHeight / 2;
      }
    }
    addEventListener('scroll', trackReading, {passive: true});
    addEventListener('resize', trackReading);
    addEventListener('load', trackReading);
    trackReading();
"""


def icon(path):
    return f'<svg width="19" height="19" viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg>'


def sky_chart():
    """Decorative celestial grid. Keep generated markup stable across builds."""
    rng = random.Random(23)
    stars = "".join(
        f'<circle cx="{rng.randrange(-340, 400)}" cy="{rng.randrange(-210, 210)}" r="{rng.choice([.5, .8, 1, 1.4])}"/>'
        for _ in range(118)
    )
    meridians = "".join(f'<ellipse rx="{r}" ry="124"/>' for r in (32, 62, 88, 107, 120))
    ticks = "".join(f'<path transform="rotate({i})" d="M0 -164v{9 if i % 30 == 0 else 4}"/>' for i in range(0, 360, 3))
    return f"""<svg class="sky" viewBox="-340 -210 740 420" aria-hidden="true">
      <defs>
        <radialGradient id="sphere" cx=".22" cy=".16" r=".85">
          <stop stop-color="#387e79"/><stop offset="1" stop-color="#092c34"/>
        </radialGradient>
        <path id="star" d="M0-17Q1-1 12 0Q1 1 0 17Q-1 1-12 0Q-1-1 0-17"/>
      </defs>
      <g fill="#dbe9d9">{stars}</g>
      <g stroke="#99cbc0" stroke-width=".75" opacity=".6">
        <circle r="200" stroke-dasharray="2 6"/><circle r="167"/>{ticks}
        <path d="M-340 0H400M0-210V210M-240-150 240 150" stroke-dasharray="5 6"/>
      </g>
      <g transform="rotate(-23)" stroke="#f7cd83">
        <ellipse rx="265" ry="58"/>
        <g stroke="#93cfc1" stroke-width=".8">
          <circle r="124" fill="url(#sphere)"/>
          <g opacity=".65">{meridians}
            <path d="M0-124V124M-124 0H124M-120-31H120M-120 31H120M-107-62H107M-107 62H107M-88-87H88M-88 87H88M-62-107H62M-62 107H62"/>
          </g>
        </g>
        <path d="M0-195V195" stroke-dasharray="4 4"/>
        <path d="M-265 0a265 58 0 0 0 530 0" stroke-width="1.7"/>
        <circle cx="-192" cy="40" r="6" fill="#ffda91"/>
        <circle cx="226" cy="30" r="4" fill="#ffda91"/>
      </g>
      <g fill="#ffda91"><use href="#star" x="-180" y="-98"/><use href="#star" x="189" y="62"/>
        <use href="#star" transform="translate(0 -167) scale(.7)"/></g>
    </svg>"""


def parse_frontmatter(text: str):
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            return meta, text[end + 5:].lstrip("\n")
    return meta, text


def release_label(version: str) -> str:
    match = re.fullmatch(r"(\d{4})(\d{2})(\d{2})-phase(\d+)(?:-.+)?", version)
    if not match:
        return version
    year, month, day, phase = match.groups()
    return f"Phase {phase} ({year}-{month}-{day})"


# Reference 06 is a separate fallacy catalog, not a section of the specification.
REFERENCE_GROUPS = (
    ("01_foundations", "Foundations", 0, 5),
    ("02_epistemic_engine", "Epistemic engine", 6, 9),
    ("03_procedures_and_governance", "Procedures and governance", 10, 19),
    ("04_cosmology_and_long_timescales", "Cosmology and long-timescale models", 20, 22),
    ("05_worked_examples", "Worked examples", 23, 23),
)


def build_references(md_path: Path, directory: Path) -> None:
    """Copy each section once. Section zero is the introduction."""
    meta, body = parse_frontmatter(md_path.read_text(encoding="utf-8"))
    sections = []
    for block in re.split(r"(?m)(?=^## )", body)[1:]:
        heading = block.splitlines()[0]
        if heading.startswith("## Part "):
            continue
        expected = f"## {len(sections)}. " if sections else "## Introduction"
        if not heading.startswith(expected):
            raise ValueError(f"Expected {expected!r}, got {heading!r}")
        sections.append(re.sub(r"\n---\s*\Z", "", block).strip())

    if len(sections) - 1 != REFERENCE_GROUPS[-1][3] or str(len(sections) - 1) != meta["sections"]:
        raise ValueError("Check the section count in the source and REFERENCE_GROUPS")

    directory.mkdir(parents=True, exist_ok=True)
    label = release_label(meta["version"])
    for slug, title, start, end in REFERENCE_GROUPS:
        content = "\n\n".join(sections[start:end + 1])
        path = directory / f"bcef_reference_{slug}.md"
        path.write_text(
            f"# BCEF reference {slug[:2]} — {title}\n\n{label}\n\n{content}\n",
            encoding="utf-8",
        )
        print(f"Built {path}")


def render_inline(text: str, is_table_first_col: bool = False) -> str:
    # Protect inline math $...$ and inline code `...` before escaping HTML
    tokens = []

    def stash(html_str: str) -> str:
        idx = len(tokens)
        tokens.append(html_str)
        return f"\x00TOK{idx}\x00"

    def repl_math(m):
        return stash(r"\(" + html.escape(m.group(1), quote=False) + r"\)")

    def repl_code(m):
        val = m.group(1)
        if is_table_first_col and re.fullmatch(r"C[1-5]", val):
            return stash(f'<span class="badge">{html.escape(val)}</span>')
        return stash(f"<code>{html.escape(val)}</code>")

    text = re.sub(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", repl_math, text)
    text = re.sub(r"`([^`]+)`", repl_code, text)
    text = html.escape(text, quote=False)
    if is_table_first_col:
        text = re.sub(r"^(C[1-5])(?= )", r'<span class="badge">\1</span>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)

    for idx, val in enumerate(tokens):
        text = text.replace(f"\x00TOK{idx}\x00", val)
    return text


def render_blocks(lines: list[str]) -> str:
    out = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped or stripped == "---":
            i += 1
            continue

        # Display math block $$ ... $$
        if stripped == "$$":
            i += 1
            math_lines = []
            while i < n and lines[i].strip() != "$$":
                math_lines.append(lines[i])
                i += 1
            i += 1
            expr = "\n".join(math_lines).strip()
            out.append(f'<div class="math-block">\\[ {html.escape(expr, quote=False)} \\]</div>')
            continue

        # Headings h3 / h4
        if stripped.startswith("### "):
            out.append(f"<h3>{render_inline(stripped[4:].strip())}</h3>")
            i += 1
            continue
        if stripped.startswith("#### "):
            out.append(f"<h4>{render_inline(stripped[5:].strip())}</h4>")
            i += 1
            continue

        # Blockquote / Callout / Card
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            first = q_lines[0] if q_lines else ""
            if first.startswith("[!CARD] "):
                q_lines[0] = first[8:]
                inner_html = render_blocks(q_lines)
                out.append(f'<div class="card">\n{inner_html}\n</div>')
            elif first.startswith("[!DEF] "):
                q_lines[0] = first[7:]
                ps = "".join(f"<p>{render_inline(l)}</p>" for l in q_lines if l.strip())
                out.append(f'<div class="callout callout-def">{ps}</div>')
            elif first.startswith("[!WARN] "):
                q_lines[0] = first[8:]
                ps = "".join(f"<p>{render_inline(l)}</p>" for l in q_lines if l.strip())
                out.append(f'<div class="callout callout-warn">{ps}</div>')
            elif first.startswith("[!NOTE] "):
                q_lines[0] = first[8:]
                ps = "".join(f"<p>{render_inline(l)}</p>" for l in q_lines if l.strip())
                out.append(f'<div class="callout">{ps}</div>')
            else:
                ps = "".join(f"<p>{render_inline(l)}</p>" for l in q_lines if l.strip())
                out.append(f"<blockquote>{ps}</blockquote>")
            continue

        # Markdown table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s\-:|]+\|$", lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            thead = "".join(f"<th>{render_inline(h)}</th>" for h in headers)
            tbody_rows = []
            for row in rows:
                tds = "".join(
                    f"<td>{render_inline(cell, is_table_first_col=(idx == 0))}</td>"
                    for idx, cell in enumerate(row)
                )
                tbody_rows.append(f"<tr>{tds}</tr>")
            out.append(
                '<div class="table-wrap"><table>'
                f"<thead><tr>{thead}</tr></thead>"
                f"<tbody>{''.join(tbody_rows)}</tbody>"
                "</table></div>"
            )
            continue

        # Unordered list
        if stripped.startswith("- "):
            items = []
            while i < n and lines[i].strip().startswith("- "):
                items.append(f"<li>{render_inline(lines[i].strip()[2:].strip())}</li>")
                i += 1
            out.append("<ul>\n" + "\n".join(items) + "\n</ul>")
            continue

        # Ordered list (numeric or uppercase letter)
        m_ol = re.match(r"^(\d+|[A-Z])\.\s+(.*)", stripped)
        if m_ol:
            ol_attr = ' type="A"' if m_ol.group(1).isalpha() else ""
            items = []
            while i < n:
                m_it = re.match(r"^(\d+|[A-Z])\.\s+(.*)", lines[i].strip())
                if not m_it:
                    break
                items.append(f"<li>{render_inline(m_it.group(2).strip())}</li>")
                i += 1
            out.append(f"<ol{ol_attr}>\n" + "\n".join(items) + "\n</ol>")
            continue

        # Paragraph
        p_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt == "$$"
                or nxt.startswith("#")
                or nxt.startswith(">")
                or nxt.startswith("- ")
                or nxt.startswith("|")
                or re.match(r"^(\d+|[A-Z])\.\s+", nxt)
            ):
                break
            p_lines.append(nxt)
            i += 1
        out.append(f"<p>{render_inline(' '.join(p_lines))}</p>")

    return "\n".join(out)


def build(md_path: Path, out_path: Path) -> None:
    raw = md_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)

    title = meta.get("title", "Biblical Creation Epistemic Framework (BCEF)")
    version = meta.get("version", "")
    timezone = meta.get("timezone", "UTC-08:00")
    sec_count = meta.get("sections", "23")
    desc = meta.get("description", "")

    # Remove H1 title line if present
    body_lines = body.splitlines()
    h1_title = "Biblical Creation Epistemic Framework"
    if body_lines and body_lines[0].startswith("# "):
        h1_title = body_lines[0][2:].strip()
        body_lines = body_lines[1:]

    # Split into parts and sections by H2
    toc_groups = [{"title": "Overview", "items": []}]
    article_chunks = []

    current_sec_id = None
    current_sec_heading = None
    current_sec_lines = []

    def flush_section():
        nonlocal current_sec_id, current_sec_heading, current_sec_lines
        if current_sec_id is not None:
            inner = render_blocks(current_sec_lines)
            article_chunks.append(
                f'<section id="{current_sec_id}">\n'
                f"<h2>{render_inline(current_sec_heading)}</h2>\n"
                f"{inner}\n"
                "</section>"
            )
            current_sec_id = None
            current_sec_heading = None
            current_sec_lines = []

    for line in body_lines:
        stripped = line.strip()
        if stripped.startswith("## "):
            heading = stripped[3:].strip()
            m_part = re.match(r"^(Part [IVX]+):\s*(.+)$", heading)
            if m_part:
                flush_section()
                p_label, p_title = m_part.group(1), m_part.group(2)
                toc_groups.append({"title": f"{p_label}: {p_title}", "items": []})
                article_chunks.append(
                    '<div class="part-banner">'
                    f'<span class="part-label">{html.escape(p_label)}</span>'
                    f'<span class="part-title">{html.escape(p_title)}</span>'
                    "</div>"
                )
            else:
                flush_section()
                if heading.lower() == "introduction":
                    current_sec_id = "introduction"
                    toc_num, toc_label = "00", "Introduction"
                else:
                    m_num = re.match(r"^(\d+)\.\s*(.+)$", heading)
                    if m_num:
                        num = int(m_num.group(1))
                        current_sec_id = f"s{num}"
                        toc_num = f"{num:02d}"
                        toc_label = m_num.group(2)
                    else:
                        slug = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
                        current_sec_id = slug
                        toc_num, toc_label = "", heading
                current_sec_heading = heading
                toc_groups[-1]["items"].append((current_sec_id, toc_num, toc_label))
        else:
            current_sec_lines.append(line)

    flush_section()

    # Build sidebar TOC HTML
    toc_html_parts = []
    for grp in toc_groups:
        if not grp["items"]:
            continue
        toc_html_parts.append(f'<div class="toc-group-title">{html.escape(grp["title"])}</div>')
        lis = []
        for sid, num, label in grp["items"]:
            lis.append(
                f'<li><a href="#{sid}"><span class="toc-num">{html.escape(num)}</span>'
                f"{html.escape(label)}</a></li>"
            )
        toc_html_parts.append('<ul class="toc-list">\n' + "\n".join(lis) + "\n</ul>")

    tag_label = release_label(version)

    final_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}" />

  <!-- KaTeX for mathematical notation -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"
    onload="renderMathInElement(document.body, {{
      delimiters: [
        {{left: '\\\\[', right: '\\\\]', display: true}},
        {{left: '\\\\(', right: '\\\\)', display: false}}
      ],
      throwOnError: false
    }});"></script>

  <style>
{CSS}
  </style>
</head>
<body id="top">
  <a class="skip" href="#introduction">Skip to introduction</a>
  <header class="topbar">
    <div class="wide bar">
      <a class="brand" href="#top" aria-label="BCEF home">
        <svg viewBox="0 0 40 36" width="40" height="36" aria-hidden="true">
          <path d="M2 10q10 0 18 7 8-7 18-7v19q-10 0-18 5-8-5-18-5zM20 17v17M6 6q6 1 9 4M34 6q-6 1-9 4"/>
          <path d="M20 1v12m-4-8h8"/>
        </svg>BCEF
      </a>
      <button id="menu" aria-controls="sidebar" aria-expanded="false">{icon("M3 6h18M3 12h18M3 18h18")}Contents</button>
      <a href="biblical-creation-epistemic-framework.md" download aria-label="Download Markdown" title="Download Markdown">{icon("M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5")}<span>Markdown</span></a>
      <button onclick="window.print()" aria-label="Print or save as PDF" title="Print or save as PDF">{icon("M6 8V3h12v5M6 17H3V8h18v9h-3M6 14h12v7H6zM17 11h1")}<span>Print / PDF</span></button>
      <button id="theme" aria-label="Dark mode" aria-pressed="false" title="Toggle dark mode">{icon("M21 13A9 9 0 0 1 11 3a9 9 0 1 0 10 10Z")}{icon("M16 12a4 4 0 1 1-8 0 4 4 0 1 1 8 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1")}</button>
    </div>
    <div id="progress"></div>
  </header>
  <main>
    <div class="hero">
      <div class="wide cover">
        {sky_chart()}
        <div class="eyebrow">Scripture, observation, and inference</div>
        <h1>{html.escape(h1_title).replace(" Epistemic", "<br>Epistemic")}</h1>
        <p>Start with Scripture. Evaluate each claim independently and preserve reliable evidence, whatever the authors conclude.</p>
        <div class="actions">
          <a href="#s15">Evaluate a claim {icon("M4 12h16m-6-6 6 6-6 6")}</a>
          <a href="#s23">Worked examples {icon("M5 19 19 5M6 5h13v13")}</a>
        </div>
      </div>
    </div>
    <div class="wide layout">
      <nav id="sidebar" aria-label="Table of contents">
        <div class="filter">
          <label for="search">Contents</label>
          <div class="field">{icon("M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0m-2 5 6 6")}
            <input type="search" id="search" placeholder="Find a section" aria-label="Search section titles and text">
          </div>
          <small id="status" role="status"></small>
        </div>
        {"".join(toc_html_parts)}
      </nav>
      <article>
        <div class="meta" title="{html.escape(version)} ({html.escape(timezone)})">{html.escape(tag_label)} <span>{html.escape(sec_count)} sections</span></div>
        {"".join(article_chunks)}
        <a href="#top">Back to top ↑</a>
      </article>
    </div>
  </main>
  <script>
{JS}
  </script>
</body>
</html>
"""
    out_path.write_text(final_html, encoding="utf-8")
    print(f"Built {out_path} ({len(final_html.encode('utf-8'))} bytes) from {md_path}")


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else base_dir / "biblical-creation-epistemic-framework.md"
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else base_dir / "index.html"
    if len(sys.argv) == 1:
        build_references(src, base_dir.parent / "skills" / "bcef" / "references")
    build(src, dst)
