# Bricodossier

Edición preliminar de lectura de la enciclopedia de bricolaje. El sitio reúne 142 de los 178 capítulos previstos, correspondientes a los volúmenes 01–12. Los textos tienen revisión técnica documental. La producción gráfica y la revisión final de publicación siguen en preparación.

- `sources/chapters/`: copias de lectura en Markdown. Los maestros editoriales se conservan en Google Drive.
- `sources/figures/`: ilustraciones del piloto disponibles.
- `sources/manifest.json`: capítulos, versiones y estados de las ilustraciones.
- `scripts/build.py`: generador estático sin dependencias externas.
- `docs/`: salida para GitHub Pages.

Regenera el sitio con `python3 scripts/build.py`. El generador comprueba los doce apartados de cada capítulo y coteja las figuras con el manifiesto. Las figuras pendientes se señalan en su posición. Los trabajos especializados requieren documentación aplicable y personal competente.
