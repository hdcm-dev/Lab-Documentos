# Design-Canvas · Análisis de arquitectura .NET

Las fuentes de las presentaciones del [Análisis de arquitectura .NET](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Analisis-Arquitectura-Dot-NET-General.md): una carpeta por presentación, con los archivos tal cual los publica la herramienta de presentaciones de Claude (el tipo Slides). Cada carpeta tiene:
- `deck.json`, con el orden y las secciones;
- `deck.css`, con el estilo común;
- `slides/`, con una página HTML por lámina. Las notas de quien presenta van dentro de cada lámina, en `<aside>`.

| Carpeta | Presentación | Lo generado (capturas, .md, PDF y PowerPoint) |
|---|---|---|
| [presentaciones/capitulo-1](presentaciones/capitulo-1/) | De la conversación con el cliente al código: capítulo 1 (45 láminas; la copia de la cuenta A tiene 34, hasta que se vuelva a subir) | [Slices/Capitulo-1](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/Capitulo-1/Presentacion-Capitulo-1.md) |
| [presentaciones/capitulo-2](presentaciones/capitulo-2/) | De la conversación con el cliente al código: capítulo 2 (19 láminas) | [Slices/Capitulo-2](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/Capitulo-2/Presentacion-Capitulo-2.md) |
| [presentaciones/capitulo-3](presentaciones/capitulo-3/) | De la conversación con el cliente al código: capítulo 3 (53 láminas) | [Slices/Capitulo-3](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/Capitulo-3/Presentacion-Capitulo-3.md) |
| [presentaciones/capitulo-4](presentaciones/capitulo-4/) | De la conversación con el cliente al código: capítulo 4 (16 láminas) | [Slices/Capitulo-4](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/Capitulo-4/Presentacion-Capitulo-4.md) |
| [presentaciones/capitulo-5](presentaciones/capitulo-5/) | De la conversación con el cliente al código: capítulo 5 (18 láminas) | [Slices/Capitulo-5](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/Capitulo-5/Presentacion-Capitulo-5.md) |
| [presentaciones/poster](presentaciones/poster/) | Póster del conjunto (AR-P00), una lámina A3 vertical | [Slices/Poster](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/Poster/Poster-Del-Conjunto.md) |

Cómo se verifican y se regeneran, desde `Slices/`, está en su [LEEME](../../Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/LEEME.md).

## Las cuentas

- **Cuenta A:** las seis presentaciones, con los enlaces de [`enlaces.json`](enlaces.json), en la versión del 30/12 a la mañana (la v0.24 del documento). Ese día se compararon, archivo por archivo, contra estas carpetas: los 153 archivos tenían la misma huella sha256. La base de cada presentación no tiene notas ni piezas, el almacén no tiene imágenes y no hay comentarios: nada vive sólo en la nube. Desde entonces el repositorio avanzó, así que la copia de la cuenta A está atrás hasta que se vuelva a subir.
- **Cuenta B:** las seis presentaciones, creadas el 31/12 desde el tipo Slides de esa cuenta con la v0.27 del documento, con los enlaces de [`enlaces.json`](enlaces.json). Después de subirlas se listaron, y los 164 archivos tienen la misma huella sha256 que estas carpetas. El capítulo 5 se actualizó en el mismo lugar el 31/12 con la v0.28 (s59 y r23, el ejemplo 2 de la migración): se publicaron sólo esos dos archivos y el listado posterior volvió a coincidir con la carpeta.
- **Cuando el repositorio avanza** (por ejemplo, la v0.25 del documento), la copia de la cuenta A queda atrás hasta que se vuelve a subir. Lo que decide si una copia está al día son las huellas, no la versión ni la fecha: la versión cambia también cuando se actualiza la herramienta.
- El capítulo 3 tuvo un primer intento, incompleto, en otra presentación. Se borró el 30/12; la vigente es la de `enlaces.json`.

## Cómo se importa en otra cuenta

1. Se crea una presentación nueva desde el tipo Slides de esa cuenta, con el título de `enlaces.json`.
2. Se publican en ella los archivos de la carpeta, cada uno como `project/<ruta>`, en una sola llamada: el índice es `project/deck.json`.
3. Se lista la presentación y se comparan las huellas de `project/` con `enlaces.json`. Si coinciden, se anota la cuenta nueva, con su enlace y su versión.

Para actualizar una copia que ya existe, se lista primero: si alguna huella difiere de `enlaces.json`, alguien la cambió en la nube, y eso se baja y se fusiona antes de subir. Después se publica sólo lo que cambió.
