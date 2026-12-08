#!/usr/bin/env python3
"""Build the static preview from versioned publication sources (stdlib only)."""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sources"
OUT = ROOT / "docs"
manifest = json.loads((SRC / "manifest.json").read_text(encoding="utf-8"))
escape = html.escape

def page(title, body, prefix=""):
    return ('<!doctype html><html lang="es"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)} · Bricodossier</title>'
            f'<link rel="stylesheet" href="{prefix}assets/css/site.css"></head>'
            f'<body><header><a href="{prefix}index.html">BRICODOSSIER</a></header>'
            f'<main>{body}</main><footer>Edición web preliminar · '
            'Los documentos maestros se conservan por separado.</footer></body></html>')

notice = '<p class="notice">Edición preliminar · Revisión técnica, bibliográfica y gráfica pendiente.</p>'
(OUT / "chapters").mkdir(parents=True, exist_ok=True)
(OUT / "assets/images").mkdir(parents=True, exist_ok=True)
volumes = {}
for ch in manifest["chapters"]:
    ident = ch["id"]
    assert re.fullmatch(r"\d{2}\.\d{2}", ident), ident
    text = (SRC / "chapters" / f"{ident}.md").read_text(encoding="utf-8")
    if "[[IMG:" in text:
        raise ValueError(f"{ident}: unresolved figure")
    used = []
    blocks = []
    toc = []
    for block in re.split(r"\n\s*\n", text.strip()):
        match = re.fullmatch(r"!\[(.*?)\]\(\.\./figures/([\w.-]+\.svg)\)", block)
        if match:
            caption, name = match.groups()
            if name not in ch["figures"]:
                raise ValueError(f"Undeclared figure: {name}")
            shutil.copyfile(SRC / "figures" / name, OUT / "assets/images" / name)
            used.append(name)
            blocks.append(f'<figure><img src="../assets/images/{name}" alt="{escape(caption)}" loading="lazy"><figcaption>{escape(caption)}</figcaption></figure>')
        elif block.startswith("# "):
            continue
        elif block.startswith("> "):
            continue
        elif block.startswith(("## ", "### ")):
            hashes, heading = block.split(" ", 1)
            level = len(hashes)
            anchor = f"sec-{len(toc)+1}"
            toc.append((level, anchor, heading))
            blocks.append(f'<h{level} id="{anchor}">{escape(heading)}</h{level}>')
        else:
            blocks.append(f"<p>{escape(block)}</p>")
    if sorted(used) != sorted(ch["figures"]):
        raise ValueError(f"{ident}: figure mismatch")
    nav = '<nav aria-label="Contenido"><details><summary>Contenido del capítulo</summary><ul>' + "".join(f'<li><a href="#{anchor}">{escape(heading)}</a></li>' for level, anchor, heading in toc if level == 2) + '</ul></details></nav>'
    body = f'<p><a href="../index.html">← Índice</a></p><h1>{escape(ch["title"])}</h1>{notice}{nav}' + "".join(blocks)
    (OUT / "chapters" / f"{ident}.html").write_text(page(ch["title"], body, "../"), encoding="utf-8")
    volumes.setdefault(ident[:2], []).append(ch)

index = '<h1>Enciclopedia práctica del bricolaje</h1>' + notice + '<p>Guía ilustrada para aprender desde cero.</p><label for="search">Buscar capítulo</label><input id="search" type="search" placeholder="Escribe un título o número">'
for vol, chapters in sorted(volumes.items()):
    index += f'<h2>Volumen {vol}</h2><ul>' + "".join(f'<li data-chapter><a href="chapters/{ch["id"]}.html">{escape(ch["title"])}</a></li>' for ch in chapters) + '</ul>'
index += '<script>document.getElementById("search").addEventListener("input",e=>{const q=e.target.value.toLocaleLowerCase();document.querySelectorAll("[data-chapter]").forEach(el=>{el.hidden=!el.textContent.toLocaleLowerCase().includes(q)})})</script>'
(OUT / "index.html").write_text(page("Enciclopedia práctica", index), encoding="utf-8")
print(f"Built {len(manifest['chapters'])} chapters")
