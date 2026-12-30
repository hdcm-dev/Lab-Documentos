# Presentación del capítulo 5: persistencia con Entity Framework Core

Las láminas del capítulo 5 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 18 y cuentan dos cosas a la vez:

- **El tema.** El capítulo es un solo paso, el IM3. Abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento (Diagrama 41), con la cadena del paso a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas, de §5.1 a §5.9 (AR-S51 a AR-S59, con AR-S53b y AR-S57b; AR-S50 es el mapa del capítulo).
- **Cómo evoluciona el proyecto.** Al cerrar el paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve la ficha de migración: el formulario lleno F28 del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md). Otra muestra la carpeta de las migraciones en el código, con un fragmento de la migración del documento, y la última, qué se entrega.

**Descargas:** [PDF](Presentacion-Capitulo-5.pdf) · [PowerPoint](Presentacion-Capitulo-5.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude, con el estilo de la [presentación del capítulo 1](../Capitulo-1/Presentacion-Capitulo-1.md). Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-5/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-5/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos y las reglas fiscales, inventadas, como en el documento; el código es ilustrativo y no se compiló. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| IM3 La persistencia | 4: el flujo del paso |
| El mapeo (§5.1 a §5.5) | 5 a 10 |
| Del modelo al SQL (§5.6 a §5.9) | 11 a 15 |
| Cerrar la persistencia | 16 a 18: el proyecto después de IM3, la carpeta de las migraciones (ilustrativa) y qué entregás |
