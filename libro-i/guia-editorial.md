# Guía editorial

## Unidad y recorrido de lectura

Organiza el contenido como libro, parte, capítulo, sección y ficha. El capítulo presenta el problema y ofrece un mapa de decisiones. Cada ficha tiene un lugar principal y responde una pregunta concreta. Desde las disciplinas y la consulta práctica, enlaza a esa explicación y describe solo lo específico del caso.

Abre con una definición en español claro y desarrolla después la geometría, los mecanismos, los criterios de elección y los límites. Añade equivalentes en inglés y alemán cuando ayuden a identificar el elemento en envases y documentación.

## Identificadores y referencias

Usa `CASA-PP.CC` para capítulos y `CASA-PP.CC.NN` para fichas, con dos cifras por segmento. `CASA-04.48` identifica Tornillería. Asigna `NN` al incorporar cada ficha y conserva ese código si cambia el orden. Usa minúsculas en los anclajes HTML y enlaza con un texto que nombre el destino. Cuando el destino todavía sea un tema del índice, enlaza al capítulo previsto o indica su número en texto.

## Datos y fuentes

Expresa las medidas en unidades SI y separa el número de la unidad. Distingue dimensiones nominales, tolerancias, valores medidos y valores declarados. Para cada dato de un producto conserva fabricante, referencia, documento y condiciones. En una afirmación normativa registra país, edición, apartado y fecha de comprobación. Da prioridad a documentos originales y sitúa los enlaces cerca de la afirmación que sustentan. Identifica las reglas prácticas y los límites de su aplicación.

## Seguridad

Clasifica la intervención como doméstica básica, doméstica avanzada, especializada o profesional. Coloca el punto de parada antes del paso que genera el riesgo. En los procedimientos, exige identificar soporte, instalaciones ocultas y condiciones del entorno cuando corresponda. En una unión crítica, remite a la documentación del sistema y a quien pueda verificar el diseño.

## Ilustraciones y tablas

Cada figura debe responder una pregunta. Elige fotografía para identificar una pieza y corte o diagrama para mostrar el mecanismo. Incluye pie, texto alternativo y procedencia. Indica si el dibujo está a escala. Comprueba que las dimensiones, flechas y etiquetas concuerden con el texto. En una tabla, compara características medibles o decisiones equivalentes y deja claras las condiciones de cada fila.

## Revisión y publicación

1. Comprueba que el título, el número y los enlaces coincidan con el índice.
2. Lee el contenido como principiante y comprueba que cada recomendación se pueda justificar.
3. Revisa datos, compatibilidades, seguridad y referencias con la documentación aplicable.
4. Genera `docs/` desde el Markdown y comprueba la navegación.
5. Publica el incremento en `main` y verifica la página pública. Identifica como piloto cualquier capítulo que siga en elaboración.

## Plantillas

- [Capítulo](plantilla-capitulo.html)
- [Ficha de referencia](plantilla-ficha.html)
- [Procedimiento](plantilla-procedimiento.html)
- [Diagnóstico](plantilla-diagnostico.html)
