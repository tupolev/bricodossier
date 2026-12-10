#!/usr/bin/env python3
"""Build the static reading edition from the versioned publication sources."""
import html
import json
import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sources"
OUT = ROOT / "docs"
ESC = html.escape
NOTICE = (
    '<p class="notice"><strong>Edición preliminar de lectura.</strong> '
    'Texto con revisión técnica documental. Las ilustraciones y la revisión final '
    'de publicación siguen en preparación. Los trabajos especializados requieren '
    'las instrucciones del fabricante y personal competente.</p>'
)
ID_PATTERN = re.compile(r"[0-9]{2}\.[0-9]{2}")
URL_PATTERN = re.compile(r"https?://[^\s<>]+")


def page(title, body, prefix=""):
    return ('<!doctype html>\n<html lang="es"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{ESC(title)} · Bricodossier</title>'
            f'<link rel="stylesheet" href="{prefix}assets/css/site.css"></head>'
            f'<body><header><a href="{prefix}index.html">BRICODOSSIER</a></header>'
            f'<main id="contenido">{body}</main>'
            '<footer>Bricodossier · Edición preliminar de lectura</footer></body></html>\n')


def link_text(paragraph):
    parts = []
    pos = 0
    for match in URL_PATTERN.finditer(paragraph):
        url = match.group().rstrip(".,;:)")
        parts.append(ESC(paragraph[pos:match.start()]))
        if urlsplit(url).hostname:
            parts.append(f'<a href="{ESC(url)}">{ESC(url)}</a>')
        else:
            parts.append(ESC(url))
        pos = match.start() + len(url)
    parts.append(ESC(paragraph[pos:]))
    return "".join(parts)


def render_chapter(chapter, neighbors):
    ident = chapter["id"]
    source = (SRC / "chapters" / f"{ident}.md").read_text(encoding="utf-8")
    expanded = chapter["status"] == "expanded"
    used, pending, sections, blocks = [], [], [], []
    for block in re.split(r"\n[ \t]*\n", source.strip()):
        image = re.fullmatch(r"!\[(.*?)\]\(\.\./figures/([\w.-]+\.svg)\)", block)
        placeholder = re.fullmatch(r"\[\[IMG:([0-9]{2}\.[0-9]{2}-F[0-9]{2})\]\]\n(.+)", block)
        if image:
            caption, name = image.groups()
            if name not in chapter["figures"] or not name.startswith(ident + "-"):
                raise ValueError(f"{ident}: undeclared image {name}")
            shutil.copyfile(SRC / "figures" / name, OUT / "assets/images" / name)
            used.append(name)
            blocks.append(
                f'<figure><img src="../assets/images/{ESC(name)}" alt="{ESC(caption)}" '
                f'loading="lazy"><figcaption>{ESC(caption)}</figcaption></figure>')
        elif placeholder:
            reference, caption = placeholder.groups()
            if not reference.startswith(ident + "-"):
                raise ValueError(f"{ident}: mismatched figure {reference}")
            pending.append(reference)
            if expanded:
                continue
            blocks.append(
                f'<p class="figure-pending">{ESC(caption)} '
                '<span>Ilustración pendiente.</span></p>')
        elif "[[IMG:" in block:
            raise ValueError(f"{ident}: malformed figure marker")
        elif block.startswith(("# ", "> ")):
            continue
        elif block.startswith("## "):
            heading = block[3:]
            anchor = f"sec-{len(sections) + 1}"
            sections.append((anchor, heading))
            blocks.append(f'<h2 id="{anchor}">{ESC(heading)}</h2>')
        elif block.startswith("### "):
            blocks.append(f"<h3>{ESC(block[4:])}</h3>")
        else:
            blocks.append(f"<p>{link_text(block)}</p>")
    if sorted(used) != sorted(chapter["figures"]) or sorted(pending) != sorted(chapter["pending_figures"]):
        raise ValueError(f"{ident}: figure lists do not match")
    if len(sections) != 12:
        raise ValueError(f"{ident}: expected twelve sections, got {len(sections)}")
    toc = "".join(f'<li><a href="#{anchor}">{ESC(heading)}</a></li>' for anchor, heading in sections)
    adjacent = "".join(f'<a href="{other["id"]}.html">{ESC(label)} · {ESC(other["title"])}</a>'
                       for label, other in neighbors if other)
    artwork_status = "Ilustraciones en preparación." if pending else "Ilustraciones disponibles."
    notice = (f'<p class="notice"><strong>Texto ampliado.</strong> {artwork_status}</p>'
              if expanded else NOTICE)
    body = (f'<p><a href="../index.html">← Índice</a></p><h1>{ESC(chapter["title"])}</h1>'
            f'<p class="version">{ESC(chapter["volume"])} · Maestro v{ESC(chapter["version"])}</p>'
            f'{notice}<nav aria-label="Contenido"><details><summary>Contenido del capítulo</summary>'
            f'<ol class="contents">{toc}</ol></details></nav>{"".join(blocks)}'
            f'<nav class="adjacent" aria-label="Capítulos contiguos">{adjacent}</nav>')
    return page(chapter["title"], body, "../")


def render_index(volumes, chapter_count, total_chapters, figures, pending, date):
    expanded = [chapter for rows in volumes.values() for chapter in rows
                if chapter["status"] == "expanded"]
    expanded_links = "".join(
        f'<li><a href="chapters/{chapter["id"]}.html">{ESC(chapter["title"])}</a></li>'
        for chapter in expanded
    )
    parts = [
        "<h1>Enciclopedia práctica del bricolaje</h1>",
        '<p class="notice"><strong>Edición en desarrollo.</strong> El catálogo reúne borradores '
        'breves. Los capítulos con texto ampliado figuran aquí a medida que se revisan.</p>',
        f'<section aria-labelledby="expanded-title"><h2 id="expanded-title">Texto ampliado</h2>'
        f"<ul>{expanded_links}</ul></section>" if expanded_links else "",
        f"<p>{chapter_count} de {total_chapters} capítulos disponibles · "
        f"{figures} ilustraciones disponibles y {pending} por completar en esta edición · "
        f"Actualización: {ESC(date)}.</p>",
        '<label for="search">Buscar capítulo</label><input id="search" type="search" '
        'placeholder="Título o número"><p id="no-results" role="status" hidden>'
        'No hay capítulos que coincidan.</p>',
    ]
    volumes_nav = "".join(f'<li><a href="#vol-{number}">{number} · {ESC(rows[0]["volume"])}</a></li>'
                          for number, rows in volumes.items())
    parts.append(f'<nav aria-label="Volúmenes"><ul class="volumes">{volumes_nav}</ul></nav>')
    for number, rows in volumes.items():
        chapter_links = "".join(
            f'<li data-chapter><a href="chapters/{ch["id"]}.html">{ESC(ch["title"])}</a></li>'
            for ch in rows
        )
        parts.append(f'<section data-volume id="vol-{number}"><h2>{number} · '
                     f'{ESC(rows[0]["volume"])}</h2><ul>{chapter_links}</ul></section>')
    parts.append(r"""<script>
const search = document.getElementById("search");
const chapters = Array.from(document.querySelectorAll("[data-chapter]"));
const volumes = Array.from(document.querySelectorAll("[data-volume]"));
const normalize = text => text.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLocaleLowerCase();
search.addEventListener("input", () => {
    const query = normalize(search.value.trim());
    for (const chapter of chapters) chapter.hidden = !normalize(chapter.textContent).includes(query);
    for (const volume of volumes) volume.hidden = !volume.querySelector("[data-chapter]:not([hidden])");
    document.getElementById("no-results").hidden = chapters.some(chapter => !chapter.hidden);
});
</script>""")
    return page("Enciclopedia práctica", "".join(parts))


def main():
    manifest = json.loads((SRC / "manifest.json").read_text(encoding="utf-8"))
    chapters = manifest["chapters"]
    ids = [chapter["id"] for chapter in chapters]
    if ids != sorted(set(ids)) or not all(ID_PATTERN.fullmatch(ident) for ident in ids):
        raise ValueError("Chapter identifiers must be valid, unique and ordered")
    figure_ids = []
    for chapter in chapters:
        figure_ids.extend(Path(name).stem for name in chapter["figures"])
        figure_ids.extend(chapter["pending_figures"])
    if len(figure_ids) != len(set(figure_ids)):
        raise ValueError("Figure references must be unique")
    (OUT / "chapters").mkdir(parents=True, exist_ok=True)
    (OUT / "assets/images").mkdir(parents=True, exist_ok=True)
    volumes = {}
    for i, chapter in enumerate(chapters):
        neighbors = [("Anterior", chapters[i - 1] if i else None),
                     ("Siguiente", chapters[i + 1] if i + 1 < len(chapters) else None)]
        result = render_chapter(chapter, neighbors)
        (OUT / "chapters" / f'{chapter["id"]}.html').write_text(result, encoding="utf-8")
        volumes.setdefault(chapter["id"][:2], []).append(chapter)
    present = sum(len(chapter["figures"]) for chapter in chapters)
    index = render_index(volumes, len(chapters), manifest["total_chapters"],
                         present, len(figure_ids) - present, manifest["date"])
    (OUT / "index.html").write_text(index, encoding="utf-8")
    print(f"Built {len(chapters)} chapters and {present} published figures")


if __name__ == "__main__":
    main()
