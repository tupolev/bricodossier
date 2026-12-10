"""Genera la edición web de Libro I a partir de sus archivos Markdown."""

from html import escape
from pathlib import Path
import re

import markdown


ROOT = Path(__file__).resolve().parent
DOCS = ROOT.parent / "docs"


def render(source, destination):
    content = source.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", content, re.MULTILINE).group(1)
    body = markdown.markdown(content, extensions=["tables", "toc", "attr_list"])
    home = '<a href="index.html">Bricodossier · La casa</a>'
    destination.write_text(
        f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} · Bricodossier</title>
  <link rel="stylesheet" href="libro.css">
</head>
<body>
  <header>{home}</header>
  <main>
{body}
  </main>
</body>
</html>
""",
        encoding="utf-8",
    )


def main():
    pages = {
        "index.html": ROOT / "portada.md",
        "indice-maestro.html": ROOT / "indice-maestro.md",
        "manifiesto.html": ROOT / "manifiesto.md",
        "guia-editorial.html": ROOT / "guia-editorial.md",
    }
    for source in sorted((ROOT / "plantillas").glob("*.md")):
        pages[f"plantilla-{source.stem}.html"] = source
    for source in sorted((ROOT / "capitulos").glob("*.md")):
        pages[f"{source.stem}.html"] = source
    for destination, source in pages.items():
        render(source, DOCS / destination)


if __name__ == "__main__":
    main()
