# Presentación del capítulo 1: de la necesidad al requisito

Las láminas del capítulo 1 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 34 y cuentan dos cosas a la vez:

- **El tema.** Cada paso del análisis, de AN1 a AN7, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (los slices AR-S02 a AR-S15).
- **Cómo evoluciona el proyecto.** Después de cada paso, una lámina muestra el repositorio, con lo nuevo en azul y lo que cambia en ocre, y cómo se ve el documento nuevo: un extracto del formulario lleno del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md). La primera muestra el proyecto al nacer, y la última del análisis, la carpeta en el tiempo, hoja por hoja.

**Descargas:** [PDF](Presentacion-Capitulo-1.pdf) · [PowerPoint](Presentacion-Capitulo-1.pptx).

**Los demás capítulos:** [capítulo 2](../Capitulo-2/Presentacion-Capitulo-2.md) · [capítulo 3](../Capitulo-3/Presentacion-Capitulo-3.md) · [capítulo 4](../Capitulo-4/Presentacion-Capitulo-4.md) · [capítulo 5](../Capitulo-5/Presentacion-Capitulo-5.md) · y el [póster del conjunto](../Poster/AR-P00-poster-del-conjunto.jpg).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 4: la portada, el recorrido completo, el mapa del capítulo y el proyecto al nacer |
| AN1 Escuchar | 5 a 8 |
| AN2 Separar necesidad, solución y requisito | 9 a 14 |
| AN3 Elegir el camino | 15 a 19 |
| AN4 Escribir | 20 a 23 |
| AN5 Reglas del negocio | 24 a 26 |
| AN6 Requisitos que pesan en la arquitectura | 27 a 29 |
| AN7 Validar con el cliente | 30 a 33 |
| Del negocio al software | 34 |
