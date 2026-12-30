# Láminas y slices del análisis de arquitectura .NET

Esta carpeta guarda el diseño de las piezas gráficas del documento [Análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md). Hay diseños en Markdown y, desde el 28/12, las primeras imágenes: el póster del conjunto (AR-P00) y los dieciséis slices del capítulo 1 (AR-S00 a AR-S15, en [`Capitulo-1/Laminas/`](Capitulo-1/Laminas/)). Desde el 29/12 está también la [presentación del capítulo 1](Capitulo-1/Presentacion-Capitulo-1.md): 32 láminas que intercalan los slices con el flujo de cada paso (AR-F01 a AR-F07) y con cómo queda el proyecto en cada paso (AR-R00 a AR-R07), con su [PDF](Capitulo-1/Presentacion-Capitulo-1.pdf) y su [PowerPoint](Capitulo-1/Presentacion-Capitulo-1.pptx). Las demás piezas se generan cuando el PO dé el visto bueno a su diseño.

## Cómo está ordenada esta carpeta

Una carpeta por capítulo, con todo lo que es de ese capítulo. Ordenada así desde el 30/12, por pedido del PO.

```
Slices/
├── LEEME.md                         este archivo
├── Revision-Comprension-Laminas.md  el veredicto de comprensión de cada lámina
├── Capitulos-2-a-5.md               el diseño preliminar de las piezas de los capítulos 2 a 5
├── Generadores/                     los guiones que generan y verifican todo
├── Capitulo-1/
│   ├── Laminas/                     AR-S00 a AR-S15: definición (.def.json), SVG y PNG
│   ├── Capitulo-1-Analisis.md       el diseño de las piezas del capítulo 1
│   ├── Presentacion-Capitulo-1.md   la presentación, lámina por lámina, con sus notas
│   ├── Presentacion-Capitulo-1.pdf
│   ├── Presentacion-Capitulo-1.pptx
│   ├── capturas/                    una imagen por lámina, la que muestran el .md y el .pptx
│   └── encabezado.md                el comienzo del .md (lo usa armar_presentacion_md.py)
├── Capitulo-2/ … Capitulo-5/        lo mismo, sin Laminas/
└── Poster/                          el póster del conjunto, AR-P00: diseño, definición, SVG y JPG
```

**Las fuentes de las presentaciones** (una página HTML por lámina, `deck.json` y `deck.css`) están en [`Design-Canvas/analisis-dotnet/presentaciones/`](../../../../Design-Canvas/analisis-dotnet/presentaciones/), en la raíz del repositorio, una carpeta por capítulo y una para el póster. Es el lugar común de lo que se hace con las herramientas de Claude atadas a una cuenta: así se puede volver a importar desde cualquier cuenta. Hasta el 30/12 estaban acá, en `Presentacion/fuente/`, `Presentacion-Capitulo-N/fuente/` y `Poster/fuente/`.

## 0. Para qué sirven

Los slices presentan cada tema y arman la estructura mental del recorrido. Por eso el documento y los slices van en sintonía:

- **Un slice de mapa abre el documento** y muestra el recorrido completo, de la necesidad al ORM, de menor a mayor densidad.
- **Cada capítulo abre con su slice de mapa**, que ubica el capítulo en el recorrido y muestra sus secciones.
- **Cada sección tiene su slice**, en el mismo orden. El índice de piezas y el índice del documento coinciden.
- **El recorrido es el de un ejercicio.** Quien lee recibe un problema y se pregunta por dónde empezar. El documento lo lleva paso a paso: enunciar la necesidad y los requisitos con la corriente elegida, elegir la arquitectura, armar el esqueleto del proyecto y trasladar los requisitos a clases y métodos. Los slices muestran en qué paso está.

## 1. Qué piezas hay

| Tipo | Código | Para qué sirve | Formato propuesto |
|---|---|---|---|
| Póster | `AR-Pnn` | Un capítulo entero en una sola hoja, para colgar o repasar | A3 vertical, 300 dpi (3508 × 4961 px) |
| Slice | `AR-Snn` | Una sola idea por imagen, para presentar o para insertar en el documento | 16:9, 1920 × 1080 px |
| Lámina de flujo | `AR-Fnn` | Un paso abierto: la cadena de pasos con el actual marcado y, al lado, sus productos, sus flechas y sus vueltas atrás (el diagrama «paso a paso» del documento) | 16:9, 1920 × 1080 px |
| Lámina de escena | `AR-Enn` | Un momento del ejercicio contado como escena breve, con diálogo y lo que va anotando el analista, antes de las láminas que lo formalizan. Las palabras de los personajes entre comillas son textuales del documento; la puesta en escena es Opinión | 16:9, 1920 × 1080 px |
| Lámina de proyecto | `AR-Rnn` | Cómo queda el proyecto después de un paso: el árbol del repositorio, con lo nuevo marcado, y un extracto del documento nuevo (Anexo D) | 16:9, 1920 × 1080 px |

- `AR` es el prefijo del documento (análisis de arquitectura). La numeración es secuencial y no se repite entre capítulos.
- Los slices de cada capítulo usan los números que reserva su diseño: AR-S00 a AR-S15 el capítulo 1, y desde AR-S20, AR-S30, AR-S40 y AR-S50 los capítulos 2 a 5 ([Capitulos-2-a-5.md](Capitulos-2-a-5.md)).
- Las láminas de flujo y de proyecto se numeran de corrido para todo el documento, en el orden de los pasos. En el capítulo 1, AR-F01 a AR-F07 son AN1 a AN7 (los Diagramas 2, 3, 4, 8, 9, 10 y 11), AR-R00 es el proyecto al nacer y AR-R01 a AR-R07, el proyecto después de cada paso (el Diagrama 47, el árbol del repositorio y los formularios del Anexo D). Los capítulos siguientes empiezan en AR-F08 y AR-R08. AR-R28, «El análisis en el tiempo», es del capítulo 1 aunque su número sea posterior: la sumó la mesa 2548. El orden de lectura es el de cada presentación.
- Corrección del 29/12: el PR #101 las había numerado como slices, AR-S16 a AR-S30, y esos códigos chocaban con los que el diseño de los capítulos 2 a 5 ya tenía reservados.
- `../Images/` guarda sólo las imágenes internas del documento (PO, 28/12): ahí se copia, con el mismo nombre, el slice que se inserte en el documento. Los pósteres y los slices que no se insertan quedan en `Slices/`.
- Formatos y tamaños son una propuesta: los decide el PO.

## 2. Reglas de contenido

1. **Todo texto sale del documento.** Cada pieza nombra la sección de la que sale. La pieza no agrega afirmaciones; si falta algo, se agrega primero al documento.
2. **Lo hipotético se marca.** Los ejemplos del caso del Excel y del ABM llevan la marca «(h)» o la leyenda de la pieza lo aclara.
3. **Las citas se acortan, no se cambian.** Una cita en inglés va textual, en cursiva, con su traducción debajo. Si no entra, se usa sólo la traducción con el número de referencia [n].
4. **Una idea por slice.** Si un slice necesita dos títulos, son dos slices.
5. **Máximo de texto:** 40 palabras por slice, sin contar las citas; 25 palabras por caja.

## 3. Lenguaje gráfico

Aplica `Knowledge-Estilo-ilustracion-Lamina.md` (conocimiento de la casa, en un repositorio privado), tipo **LD**: un diagrama vectorial sin geometría de pieza. Es la segunda aplicación a un LD; la primera fue la lámina LD-01 de la guía de capa de IA (`../../../IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/LEEME.md`), y de ella se toman los apartamientos ya declarados.

- Una sola tipografía sans-serif (DejaVu Sans, como LD-01).
- Un tono de gris por zona.
- Tres trazos: continuo para el flujo principal, a trazos para lo que gobierna o restringe, punteado para la vuelta atrás (validación, corrección).
- Cada parte lleva su número dentro de la caja, sin líneas guía.
- Rótulo al pie: código, título, versión del documento, fecha y SHA del documento fuente.

## 4. Apartamientos declarados

| # | Regla del conocimiento | Apartamiento | Motivo |
|---|---|---|---|
| A1 | §4: leyenda fija «≈: valor vigente del modelo…» | Leyenda propia: «Esquemática. Los ejemplos marcados (h) son hipotéticos. Fuente: la sección indicada del documento» | No hay medidas ni modelo físico. Es el mismo criterio de LD-01 |
| A2 | §2: sin cajas de texto | Se admiten cajas de texto breves y tablas | Las piezas explican conceptos; es la extensión que LD-01 ya hizo para las preguntas |
| A3 | §2: entre 3 y 8 cotas | Sin cotas | Un LD no tiene dimensiones |
| A4 | §5, pasos 1, 3 y 7 | No aplican; la fuente única es el documento, en un SHA fijo | Sin modelo 3D ni fotos |
| A5 | §3: gris por parte | Gris por zona | Igual que LD-01 |
| A6 | §3: gris único | El slice de Example Mapping usa los cuatro colores de las tarjetas (amarillo, azul, verde, rojo) | En esa técnica el color es el contenido: cada color es un tipo de tarjeta |
| A7 | §3: una sola tipografía (DejaVu Sans) | En la presentación, Public Sans para el texto y JetBrains Mono para los árboles del repositorio y los formularios | La presentación se diseñó con la herramienta de presentaciones de Claude, a pedido del PO (29/12). El monoespaciado distingue lo que es un archivo o un formulario |
| A8 | §3: gris por zona | En la presentación, un azul de acento para el paso en el que estás, lo que se agrega al repositorio y las flechas del recorrido | Marca dónde estás y qué es nuevo. Los grises por zona se mantienen |
| A9 | §3: gris por zona | En las láminas de proyecto, un ocre para lo que cambia (una versión nueva o un estado), siempre con su palabra («cambia», «versión 2») | Lo pidió la mesa 2548 (29/12): la carpeta crece y también cambia. El color nunca dice solo |

## 5. Cómo se genera (backstage)

1. **Diseño** (esta etapa): un Markdown por capítulo, con el póster y sus slices. Cada pieza tiene zonas, partes numeradas, conexiones y los textos exactos.
2. **Definición:** cuando el PO apruebe un diseño, se pasa a `AR-xnn.def.json`. Desde ahí, toda corrección se hace en el JSON; el SVG nunca se edita a mano.
3. **Composición:** un compositor en `Generadores/` lee la definición y escribe el SVG maestro. Se evaluará partir del compositor de LD-01.
4. **Exportación:** SVG a PNG (slices) o JPG con calidad 95 (pósteres).
5. **Verificación** (la generación falla si no pasa):
   - la numeración de partes es secuencial y coincide con las zonas;
   - toda conexión apunta a partes que existen;
   - todo texto tiene su sección de origen, y esa sección existe en el documento;
   - ninguna caja supera las 25 palabras ni un slice las 40;
   - los textos no se solapan;
   - el rótulo trae el SHA del documento.
6. **Revisión del PO** sobre la imagen. Si es un slice que se inserta en el documento, recién después se copia a `../Images/`; si no, queda en `Slices/`.

**Los slices (desde el 28/12).** Un solo compositor para todos, [`Generadores/slices.py`](Generadores/slices.py), lee cada `AR-Snn-….def.json` de [`Capitulo-1/Laminas/`](Capitulo-1/Laminas/) y escribe su SVG y su PNG de 1920 × 1080. La definición ubica cajas, flechas, tablas y textos en un lienzo de 320 × 180 unidades; el compositor pone el estilo del §3 y falla si un texto no entra en su caja. Cada elemento lleva su `fuente`: un fragmento textual del documento que lo respalda. El verificador, [`Generadores/verificar_slices.py`](Generadores/verificar_slices.py), suma a los controles de arriba estos tres:
- cada `fuente` está textual dentro de la sección de la pieza, o de la que el elemento declara;
- cada cita entre «» está textual en el documento;
- ningún slice pasa las 40 palabras ni una caja las 25, sin contar las citas, el título, la pregunta ni el pie. Un slice puede tener otro tope sólo si lo decide el PO, y su definición lo dice en `tope_motivo`. Así está AR-S00, desde el 28/12.

**Las presentaciones tienen otro criterio (desde el 29/12).** El tope de 40 palabras es de las slices de `Capitulo-1/`. Para las láminas de las presentaciones, el PO fijó: «no se trata de recortar en 40 palabras, se trata de que se entienda el concepto - es obvio que no puede 200 palabras, hay que afinar el criterio ahi». Queda así:

1. **Una idea por lámina, dicha en el título:** una oración, no un tema. Si la idea no entra en una oración, son dos láminas.
2. **Se entiende sola:** quien no leyó el documento puede decir la idea en una oración después de unos 30 segundos. Esta prueba manda: se hace con un lector en frío, un agente que sólo ve la captura.
3. **Un techo orientativo de unas 80 palabras visibles,** sin contar título, pregunta, pie, leyenda ni notas. Pasadas las 100, la lámina se parte o lo que explica pasa a las notas. Una caja de texto corrido, hasta unas 25 palabras; un rótulo de diagrama, de 1 a 5.
4. **Las láminas que muestran una pieza** (el árbol, una hoja llena, código) se miden por foco: sólo las líneas que llevan la idea, con lo nuevo resaltado.
5. **Lo que explica va a las notas** de quien presenta. Nada se pierde: se mueve.
6. **Si hay una relación, se dibuja.**

El veredicto de cada lámina, antes y después del retrabajo, está en [Revision-Comprension-Laminas.md](Revision-Comprension-Laminas.md).

Para regenerar, desde `Slices/`: `python3 Generadores/slices.py --png && python3 Generadores/verificar_slices.py` (con códigos, por ejemplo `AR-S04`, sólo esas piezas).

**La presentación (desde el 29/12).** El PO pidió diseñar las láminas con la herramienta de presentaciones de Claude, sumar el flujo de cada paso y mostrar cómo evoluciona el proyecto. La fuente está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/`](../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/): `deck.json` (el orden y las secciones), `deck.css` (el estilo común), `slides/` (una página HTML por lámina, con su comentario en `<aside>`) y `encabezado.md`. Los slices AR-S00 a AR-S15 se rediseñaron con los mismos textos de sus definiciones, que ya pasaron el verificador. Una corrección se hace en la presentación y en `fuente/`, y después se regenera todo. Desde `Slices/`:

```bash
D=../../../../Design-Canvas/analisis-dotnet/presentaciones   # las fuentes; N = 1 a 5
python3 Generadores/verificar_presentacion.py $D/capitulo-N ../Analisis-Arquitectura-Dot-NET-General.md ../Anexo-D-Formularios-Y-Repositorio.md Capitulo-1/Laminas
python3 Generadores/capturar_presentacion.py $D/capitulo-N Capitulo-N/capturas
python3 Generadores/armar_presentacion_md.py $D/capitulo-N capturas Capitulo-N/encabezado.md Capitulo-N/Presentacion-Capitulo-N.md
python3 Generadores/exportar_presentacion.py $D/capitulo-N Capitulo-N/Presentacion-Capitulo-N.pdf Capitulo-N/capturas Capitulo-N/Presentacion-Capitulo-N.pptx
```

El verificador falla si una cita entre «» no está textual en el documento o en el Anexo D, y avisa de cada texto que no encuentra ni ahí ni en las definiciones de los slices. Hoy avisa de los títulos de las láminas de proyecto y de los rótulos de cambio («cambia el estado»), que son propios. La captura y el PDF necesitan `chromium`; el PowerPoint, LibreOffice. `capturar_presentacion.py` también captura otros tamaños, según `"size"` en `deck.json`, a otra escala (`--escala`) y en JPG (`--jpg`); así sale el póster AR-P00 (§6 de su diseño). El PDF tiene el texto seleccionable. El PowerPoint lleva cada lámina como una imagen, idéntica a su captura: convertido desde el PDF, LibreOffice reemplaza las fuentes y los textos se pisan. La versión con texto editable sale de la herramienta de presentaciones, desde Compartir › Exportar.

La captura y el PDF no le piden nada a la red. Chromium, con `--virtual-time-budget`, espera cada pedido de red, y si la red no responde se cuelga sin error: pasó el 29/12 con una ruta IPv6 caída. Por eso las fuentes de Google se bajan con Python a una caché local ([`Generadores/fuentes_locales.py`](Generadores/fuentes_locales.py)) y chromium las recibe como archivos. Cada llamada usa sus propios perfiles de chromium y de LibreOffice y tiene un tiempo límite, así que varias capturas pueden correr a la vez.

**El documento en PDF (desde el 30/12).** El PO pidió tener el documento principal también en PDF: «exportame a pdf este documento `Analisis-Arquitectura-Dot-NET-General.md` asi tengo el markdown y el pdf». [`Generadores/exportar_documento_pdf.py`](Generadores/exportar_documento_pdf.py) lo arma como lo muestra GitHub:
- las anclas de los títulos son las de GitHub, así el índice y los enlaces internos andan dentro del PDF;
- los 46 diagramas Mermaid se dibujan con una versión fija de Mermaid, que se baja una vez a una caché local y se comprueba por su huella;
- los enlaces a otros archivos del repositorio pasan a su dirección en GitHub;
- si un diagrama no se puede dibujar, el guion falla y no escribe el PDF.

Se regenera con cada versión del documento, desde `Slices/`:

```bash
python3 Generadores/exportar_documento_pdf.py ../Analisis-Arquitectura-Dot-NET-General.md ../Analisis-Arquitectura-Dot-NET-General.pdf
```

## 6. Estado

| Archivo | Capítulos | Piezas | Estado |
|---|---|---|---|
| [Capitulo-1-Analisis.md](Capitulo-1/Capitulo-1-Analisis.md) | Introducción y capítulo 1 | AR-S00, AR-P01, AR-S01 a AR-S15 | Diseño v2.1, alineado con el documento v0.15. Imágenes v1 de AR-S00 a AR-S15 generadas el 28/12 contra el documento v0.21, en [`Capitulo-1/Laminas/`](Capitulo-1/Laminas/); esperan la revisión del PO. AR-P01 sigue en diseño. Falta sumar las piezas de la v0.16 a la v0.21: los mapas de cada paso, preparar el escenario, la carpeta, la grilla de interesados y los formularios. Alineada el 29/12 con el documento v0.23: la segunda renumeración de hojas y las correcciones de la revisión de calidad. |
| [Presentacion-Capitulo-1.md](Capitulo-1/Presentacion-Capitulo-1.md) | Introducción y capítulo 1 | La portada, AR-S00 a AR-S19 y AR-S19b, AR-F01 a AR-F07, AR-R00 a AR-R07, AR-R28 a AR-R31 y AR-E01 a AR-E03: 45 láminas (AR-S06b, partida de AR-S06) | v2 del 29/12, contra el documento v0.22: lo nuevo en azul y lo que cambia en ocre, y la carpeta en el tiempo (mesa 2548). Con PDF y PowerPoint; espera la revisión del PO. Alineada el 29/12 con el documento v0.23: la segunda renumeración de hojas y las correcciones de la revisión de calidad. Retrabajo de comprensión del 29/12: títulos que dicen la idea, siglas glosadas, árboles con foco y lo que explica a las notas; el veredicto, en [Revision-Comprension-Laminas.md](Revision-Comprension-Laminas.md). El 30/12, por pedido del PO, dos fotos más del proyecto: AR-R29, el plan del análisis con su diagrama de Gantt (después de AR-R00), y AR-R30, la carpeta completa al cerrar el análisis con la encuesta Q01 terminada (después de AR-R28). Ese mismo día, con la v0.25, AR-R31: la traza de un cambio, de la entrevista y la encuesta a la historia (E02 → Q01 → C1 → versión 2 → H7), con qué se agrega y qué se versiona (§1.7). Y, por pedido del PO, AR-E01 a AR-E03 después de AR-F01: la primera reunión con la gerente como una escena con diálogo, para ver cómo se forma la idea de lo que quiere y aparecen los interesados antes de la lámina que los define. Con la v0.26, AR-S16 a AR-S18 después de AR-S09: el mismo proyecto por los tres caminos, la carpeta de cada uno y del caso de uso a la historia; y, por Spec Kit, la franja de AR-S16, AR-S19 (qué absorbe el spec del análisis) y AR-S19b (cómo se llega al spec de una funcionalidad). |
| [Presentacion-Capitulo-2.md](Capitulo-2/Presentacion-Capitulo-2.md) | Capítulo 2 | La portada, AR-S00, AR-S20 a AR-S29, AR-F08 a AR-F10, AR-R08 a AR-R10 y AR-R27: 19 láminas | v1 del 29/12, alineada el mismo día con el documento v0.22 (números de hoja y pies), con PDF y PowerPoint; espera la revisión del PO. Alineada el 29/12 con el documento v0.23: la segunda renumeración de hojas y las correcciones de la revisión de calidad. Retrabajo de comprensión del 29/12: títulos que dicen la idea, siglas glosadas, árboles con foco y lo que explica a las notas; el veredicto, en [Revision-Comprension-Laminas.md](Revision-Comprension-Laminas.md). |
| [Presentacion-Capitulo-3.md](Capitulo-3/Presentacion-Capitulo-3.md) | Capítulo 3 | La portada, AR-S00, AR-S30 a AR-S39, AR-S60 a AR-S69, AR-S70 a AR-S85, AR-F11 a AR-F15 y AR-R11 a AR-R19: 53 láminas (AR-S30b, partida de AR-S30) | v2 del 29/12, contra el documento v0.24, con PDF y PowerPoint. Al abrir, el recorrido del código: adónde va cada cosa que definiste, por los dos caminos, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1 (AR-S70 a AR-S73). Antes de los pasos, las tres arquitecturas en tres árboles, cómo reconocerlas y el puerto a fondo (AR-S74 a AR-S79). Antes del cierre, Clean con rebanadas verticales (AR-S80 a AR-S85). Lo de la v1: cómo crece el proyecto (AR-R11 a AR-R19), las preguntas para crear las clases (AR-S65 a AR-S68) y los mapas conceptuales (AR-S60 a AR-S64). Las dieciséis láminas nuevas pasaron la prueba del lector en frío y se afinaron con su juez. Espera la revisión del PO. Retrabajo de comprensión del 29/12: títulos que dicen la idea, siglas glosadas, árboles con foco y lo que explica a las notas; el veredicto, en [Revision-Comprension-Laminas.md](Revision-Comprension-Laminas.md). |
| [Presentacion-Capitulo-4.md](Capitulo-4/Presentacion-Capitulo-4.md) | Capítulo 4 | La portada, AR-S00, AR-S40 a AR-S49, AR-F16, AR-R20 y AR-R21: 16 láminas (AR-S44b, partida de AR-S44) | v1 del 29/12, alineada el mismo día con el documento v0.22 (números de hoja y pies), con PDF y PowerPoint; espera la revisión del PO. Alineada el 29/12 con el documento v0.23: la segunda renumeración de hojas y las correcciones de la revisión de calidad. Retrabajo de comprensión del 29/12: títulos que dicen la idea, siglas glosadas, árboles con foco y lo que explica a las notas; el veredicto, en [Revision-Comprension-Laminas.md](Revision-Comprension-Laminas.md). |
| [Presentacion-Capitulo-5.md](Capitulo-5/Presentacion-Capitulo-5.md) | Capítulo 5 | La portada, AR-S00, AR-S50 a AR-S59, AR-F17 y AR-R23 a AR-R25: 18 láminas (AR-S53b y AR-S57b, partidas de AR-S53 y AR-S57) | v1 del 29/12, alineada el mismo día con el documento v0.22 (números de hoja y pies), con PDF y PowerPoint; espera la revisión del PO. Alineada el 29/12 con el documento v0.23: la segunda renumeración de hojas y las correcciones de la revisión de calidad. Retrabajo de comprensión del 29/12: títulos que dicen la idea, siglas glosadas, árboles con foco y lo que explica a las notas; el veredicto, en [Revision-Comprension-Laminas.md](Revision-Comprension-Laminas.md). |
| [Capitulo-3/Relato-Piloto.md](Capitulo-3/Relato-Piloto.md) | Capítulo 3, láminas 26 a 30 (el traslado, DI3) | El relato de cada lámina y, donde pasa del análisis al código, el ejemplo en dos columnas: la historia, el caso de uso o la regla a la izquierda, y la clase en C# a la derecha | Piloto del 30/12, pedido por el PO: un guion para quien estudia solo, que leído de corrido cuenta el tramo. Lo escribió un autor, lo revisaron un verificador y un lector en frío, y se corrigió. Espera la revisión del PO antes de extenderlo a las 141 láminas |
| [Capitulos-2-a-5.md](Capitulos-2-a-5.md) | 2 a 5 | AR-P02 a AR-P05 y sus slices | Diseño preliminar: se detalla cuando el capítulo 1 quede aprobado como modelo |
| [Poster-Del-Conjunto.md](Poster/Poster-Del-Conjunto.md) | Todo el documento | AR-P00, el póster del conjunto | Diseño v1, alineado con el documento v0.21. Imagen v2 del 29/12, rediseñada con la herramienta de presentaciones de Claude (fuente en [`Design-Canvas/analisis-dotnet/presentaciones/poster/`](../../../../Design-Canvas/analisis-dotnet/presentaciones/poster/), §6 del diseño); la v1, con su definición, su SVG y `Generadores/arp00.py`, queda como antecedente (§5). Alineada el mismo día con el documento v0.22 (números de hoja). Espera la revisión del PO. Alineada el 29/12 con el documento v0.23: la segunda renumeración de hojas y las correcciones de la revisión de calidad. |
