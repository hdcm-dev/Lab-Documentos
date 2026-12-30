# Presentación del capítulo 2: del *backlog* al incremento

Las láminas del capítulo 2 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 19 y cuentan dos cosas a la vez:

- **El tema.** Cada paso del proceso, PL1, PL2, y EN1 y EN2, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento (Diagramas 15 a 17), con la cadena del proceso a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (AR-S21 a AR-S24 y AR-S27). Los dos apartados, el *spec*, que se suma al camino (§2.4), y el otro camino iterativo, el Proceso Unificado (§2.5), van como ideas (AR-S25, AR-S26 y AR-S28).
- **Cómo evoluciona el proyecto.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve el documento nuevo: un extracto del formulario lleno del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md), de F21 a F23. La carpeta del análisis aparece resumida y la del proceso, `docs/proceso/`, crece. Otra lámina muestra lo que agrega Spec Kit si se le suma el *spec* al camino.

**Descargas:** [PDF](Presentacion-Capitulo-2.pdf) · [PowerPoint](Presentacion-Capitulo-2.pptx).

**Cómo se hizo.** Igual que la [presentación del capítulo 1](../Capitulo-1/Presentacion-Capitulo-1.md): las láminas se diseñaron con la herramienta de presentaciones de Claude, con el mismo estilo. Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-2/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-2/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| PL1 La lista de trabajo | 4 a 7 |
| PL2 El ciclo de trabajo | 8 a 11 |
| EN1 y EN2 Entregar y revisar | 12 a 14 |
| El *spec*, sumado al camino: GitHub Spec Kit | 15 a 17 |
| La bifurcación del Proceso Unificado | 18 |
| Qué entregás al capítulo 3 | 19 |
