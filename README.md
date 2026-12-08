# Bricodossier

Edición web preliminar de una enciclopedia ilustrada de bricolaje. Los documentos maestros editoriales se conservan en Google Drive; este repositorio contiene exclusivamente copias de publicación.

- `sources/chapters/`: Markdown de publicación.
- `sources/figures/`: originales SVG de publicación.
- `sources/manifest.json`: capítulos y figuras declarados.
- `scripts/build.py`: generador estático sin dependencias externas.
- `docs/`: salida de GitHub Pages.

Para regenerar: `python3 scripts/build.py`. El generador comprueba que las figuras declaradas se usan y existen. La edición piloto no ha completado la revisión técnica, gráfica ni bibliográfica. No editar HTML generado como fuente editorial.
