#!/usr/bin/env python3
"""Build docs/index.html from docs/biblical-creation-epistemic-framework.md.

Zero external dependencies (Python 3.8+ standard library only).
Usage:
    python3 docs/build.py
"""

from pathlib import Path
import html
import re
import sys


CSS = """    :root {
      --bg: #ffffff;
      --bg-subtle: #f8fafc;
      --bg-callout: #f1f5f9;
      --border: #e2e8f0;
      --border-strong: #cbd5e1;
      --text: #0f172a;
      --text-muted: #475569;
      --text-faint: #64748b;
      --accent: #1d4ed8;
      --accent-soft: #eff6ff;
      --accent-border: #93c5fd;
      --part-bg: #0f172a;
      --part-text: #f8fafc;
      --code-bg: #f1f5f9;
      --sidebar-w: 280px;
      --header-h: 58px;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, "Helvetica Neue", Arial, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }

    [data-theme="dark"] {
      --bg: #0b1120;
      --bg-subtle: #111827;
      --bg-callout: #1e293b;
      --border: #1e293b;
      --border-strong: #334155;
      --text: #e2e8f0;
      --text-muted: #94a3b8;
      --text-faint: #64748b;
      --accent: #60a5fa;
      --accent-soft: #172554;
      --accent-border: #1e40af;
      --part-bg: #1e293b;
      --part-text: #f8fafc;
      --code-bg: #1e293b;
    }

    *, *::before, *::after { box-sizing: border-box; }

    html {
      scroll-behavior: smooth;
      scroll-padding-top: calc(var(--header-h) + 24px);
    }

    body {
      margin: 0;
      background: var(--bg);
      color: var(--text);
      font-family: var(--font-sans);
      font-size: 16px;
      line-height: 1.68;
      -webkit-font-smoothing: antialiased;
    }

    .topbar {
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      height: var(--header-h);
      background: var(--bg);
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 20px;
      z-index: 100;
    }

    .topbar-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand {
      font-weight: 700;
      font-size: 0.95rem;
      letter-spacing: 0.02em;
      color: var(--text);
      text-decoration: none;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-tag {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 600;
      padding: 2px 7px;
      border-radius: 4px;
      background: var(--accent-soft);
      color: var(--accent);
      border: 1px solid var(--accent-border);
    }

    .topbar-actions {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .btn {
      background: var(--bg-subtle);
      color: var(--text);
      border: 1px solid var(--border-strong);
      border-radius: 6px;
      padding: 6px 11px;
      font-size: 0.8rem;
      font-weight: 500;
      cursor: pointer;
      font-family: var(--font-sans);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      transition: border-color 0.15s, background 0.15s;
    }

    .btn:hover {
      border-color: var(--accent);
      color: var(--accent);
    }

    .menu-toggle { display: none; }

    .layout {
      display: flex;
      padding-top: var(--header-h);
      min-height: 100vh;
    }

    .sidebar {
      position: fixed;
      top: var(--header-h);
      bottom: 0;
      left: 0;
      width: var(--sidebar-w);
      background: var(--bg-subtle);
      border-right: 1px solid var(--border);
      overflow-y: auto;
      padding: 20px 16px 40px;
      z-index: 90;
    }

    .toc-group-title {
      font-size: 0.7rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-faint);
      margin: 18px 0 6px 8px;
    }

    .toc-group-title:first-child { margin-top: 0; }

    .toc-list {
      list-style: none;
      margin: 0;
      padding: 0;
    }

    .toc-list a {
      display: flex;
      gap: 8px;
      padding: 5px 8px;
      border-radius: 5px;
      text-decoration: none;
      color: var(--text-muted);
      font-size: 0.84rem;
      line-height: 1.35;
      transition: background 0.12s, color 0.12s;
    }

    .toc-list a:hover {
      background: var(--bg-callout);
      color: var(--text);
    }

    .toc-list a.active {
      background: var(--accent-soft);
      color: var(--accent);
      font-weight: 600;
    }

    .toc-num {
      font-family: var(--font-mono);
      font-size: 0.75rem;
      color: var(--text-faint);
      min-width: 22px;
      padding-top: 1px;
    }

    .toc-list a.active .toc-num { color: var(--accent); }

    .content {
      margin-left: var(--sidebar-w);
      flex: 1;
      padding: 40px 48px 96px;
      max-width: calc(var(--sidebar-w) + 880px);
    }

    .doc-inner {
      max-width: 760px;
      margin: 0 auto;
    }

    .hero {
      padding-bottom: 24px;
      border-bottom: 1px solid var(--border);
      margin-bottom: 32px;
    }

    .eyebrow {
      font-family: var(--font-mono);
      font-size: 0.78rem;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent);
      margin-bottom: 10px;
    }

    .hero h1 {
      font-size: 2.3rem;
      line-height: 1.18;
      letter-spacing: -0.02em;
      margin: 0 0 14px;
    }

    .meta-row {
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
      font-family: var(--font-mono);
      font-size: 0.78rem;
      color: var(--text-faint);
    }

    .part-banner {
      margin: 52px 0 24px;
      padding: 14px 18px;
      background: var(--part-bg);
      color: var(--part-text);
      border-radius: 8px;
      display: flex;
      align-items: baseline;
      gap: 12px;
    }

    .part-label {
      font-family: var(--font-mono);
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      opacity: 0.75;
    }

    .part-title {
      font-size: 1.15rem;
      font-weight: 700;
      margin: 0;
    }

    h2 {
      font-size: 1.5rem;
      line-height: 1.3;
      margin: 40px 0 14px;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--border);
      letter-spacing: -0.015em;
    }

    h3 {
      font-size: 1.12rem;
      line-height: 1.35;
      margin: 26px 0 10px;
      color: var(--text);
    }

    h4 {
      font-size: 0.96rem;
      line-height: 1.4;
      margin: 20px 0 8px;
      color: var(--text-muted);
    }

    p { margin: 0 0 14px; }

    ul, ol {
      margin: 0 0 16px;
      padding-left: 24px;
    }

    li { margin-bottom: 6px; }

    blockquote, .callout {
      margin: 18px 0;
      padding: 14px 18px;
      background: var(--bg-callout);
      border-left: 4px solid var(--accent);
      border-radius: 0 6px 6px 0;
    }

    blockquote p:last-child, .callout p:last-child { margin-bottom: 0; }

    .callout-def {
      background: var(--accent-soft);
      border-left: 4px solid var(--accent);
    }

    .callout-warn {
      border-left-color: #d97706;
    }

    .math-block {
      overflow-x: auto;
      padding: 10px 0;
      margin: 14px 0;
      text-align: center;
    }

    .table-wrap {
      overflow-x: auto;
      margin: 18px 0;
      border: 1px solid var(--border);
      border-radius: 8px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.9rem;
    }

    th, td {
      text-align: left;
      padding: 10px 14px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }

    th {
      background: var(--bg-subtle);
      font-weight: 600;
      font-size: 0.8rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--text-muted);
    }

    tr:last-child td { border-bottom: none; }

    .badge {
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 0.78rem;
      font-weight: 700;
      padding: 2px 7px;
      border-radius: 4px;
      background: var(--accent-soft);
      color: var(--accent);
      border: 1px solid var(--accent-border);
      vertical-align: middle;
      margin-right: 6px;
    }

    .card {
      border: 1px solid var(--border);
      background: var(--bg-subtle);
      border-radius: 8px;
      padding: 14px 16px;
      margin: 16px 0;
    }

    .card p:last-child, .card ul:last-child { margin-bottom: 0; }

    code {
      font-family: var(--font-mono);
      font-size: 0.86em;
      background: var(--code-bg);
      padding: 1px 5px;
      border-radius: 4px;
    }

    @media (max-width: 980px) {
      .menu-toggle { display: inline-block; }
      .sidebar {
        transform: translateX(-100%);
        transition: transform 0.2s ease;
        box-shadow: 4px 0 24px rgba(0, 0, 0, 0.15);
      }
      .sidebar.open { transform: translateX(0); }
      .content {
        margin-left: 0;
        padding: 28px 20px 72px;
        max-width: 100%;
      }
      .hero h1 { font-size: 1.85rem; }
    }

    @media print {
      .topbar, .sidebar { display: none !important; }
      .layout { padding-top: 0; }
      .content { margin-left: 0; padding: 0; max-width: 100%; }
      .doc-inner { max-width: 100%; }
      body { font-size: 11pt; color: #000; background: #fff; }
      .part-banner { background: #eee; color: #000; border: 1px solid #999; break-after: avoid; }
      h2, h3 { break-after: avoid; }
      .card, blockquote, .table-wrap { break-inside: avoid; }
    }"""


JS = """    const htmlEl = document.documentElement;
    const themeBtn = document.getElementById('themeToggle');
    const savedTheme = localStorage.getItem('bcef-theme');
    if (savedTheme) {
      htmlEl.setAttribute('data-theme', savedTheme);
      themeBtn.textContent = savedTheme === 'dark' ? 'Light mode' : 'Dark mode';
    }
    themeBtn.addEventListener('click', () => {
      const next = htmlEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      htmlEl.setAttribute('data-theme', next);
      localStorage.setItem('bcef-theme', next);
      themeBtn.textContent = next === 'dark' ? 'Light mode' : 'Dark mode';
    });

    const sidebar = document.getElementById('sidebar');
    const menuBtn = document.getElementById('menuToggle');
    menuBtn.addEventListener('click', () => sidebar.classList.toggle('open'));
    sidebar.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => sidebar.classList.remove('open'));
    });

    const sections = Array.from(document.querySelectorAll('main section[id]'));
    const tocLinks = Array.from(document.querySelectorAll('.toc-list a'));
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const id = entry.target.getAttribute('id');
          tocLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + id));
        }
      });
    }, { rootMargin: '-80px 0px -70% 0px', threshold: 0 });
    sections.forEach(sec => observer.observe(sec));"""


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
    version = meta.get("version", "20261123-phase2-ste80")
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

    tag_short = version.split("-")[0]
    if len(tag_short) == 8 and tag_short.isdigit():
        tag_label = f"Phase 2 ({tag_short[:4]}-{tag_short[4:6]}-{tag_short[6:]})"
    else:
        tag_label = version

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
<body>

  <header class="topbar">
    <div class="topbar-left">
      <button class="btn menu-toggle" id="menuToggle" aria-label="Toggle contents">Contents</button>
      <a class="brand" href="#top">
        <span>BCEF</span>
        <span class="brand-tag">{html.escape(tag_label)}</span>
      </a>
    </div>
    <div class="topbar-actions">
      <a class="btn" href="biblical-creation-epistemic-framework.md" download>Markdown</a>
      <button class="btn" id="themeToggle" aria-label="Toggle color theme">Dark mode</button>
      <button class="btn" onclick="window.print()">Print / PDF</button>
    </div>
  </header>

  <div class="layout" id="top">
    <nav class="sidebar" id="sidebar" aria-label="Table of contents">
      {"".join(toc_html_parts)}
    </nav>

    <main class="content">
      <article class="doc-inner">

        <header class="hero">
          <div class="eyebrow">Scripture, observation, and inference</div>
          <h1>{html.escape(h1_title)}</h1>
          <div class="meta-row">
            <span>Version: {html.escape(version)}</span>
            <span>Timezone: {html.escape(timezone)}</span>
            <span>Sections: {html.escape(sec_count)}</span>
          </div>
        </header>

        {"".join(article_chunks)}

      </article>
    </main>
  </div>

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
    build(src, dst)
