# Presentación del capítulo 4: despliegue, núcleo compartido o backend con API

Las láminas del capítulo 4 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 16 y cuentan dos cosas a la vez:

- **El tema.** El capítulo es un solo paso, DI4: la decisión de despliegue. El mapa del capítulo (AR-S40) lo ubica en el recorrido. El paso abre con su lámina de flujo (AR-F16): el diagrama Mermaid «paso a paso» del documento, el Diagrama 31, con la zona de diseño y código del Diagrama 1 a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (AR-S41 a AR-S49), del planteo en una línea a las preguntas abiertas.
- **Cómo evoluciona el proyecto.** Al cerrar la decisión, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve la lista de control del despliegue: un extracto del formulario lleno F27 del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md). La última muestra lo que entrega el capítulo: el ADR-0004, en estado *proposed*.

**Descargas:** [PDF](Presentacion-Capitulo-4.pdf) · [PowerPoint](Presentacion-Capitulo-4.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude, con el estilo de la [presentación del capítulo 1](../Capitulo-1/Presentacion-Capitulo-1.md). Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-4/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-4/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento, y §4.7 es opinión del documento. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| DI4 La decisión de despliegue: el flujo y lo esencial | 4 y 5 |
| Más a fondo: el análisis original, de §4.1 a §4.8 (la línea de §4.1 se adelanta en la lámina 5) | 6 a 14 |
| Cerrar la decisión: el proyecto y qué entregás | 15 y 16 |
