# AR-P00 · El póster del conjunto — diseño

Diseño v1, alineado con el documento v0.27 (las hojas de la carpeta, con la numeración del índice F2); la imagen v2 (§6) está alineada con el v0.22. Es la pieza que va antes de los pósteres de cada capítulo: quien la mire tiene que entender de un vistazo todo el recorrido y cómo se relacionan sus conceptos. La pidió el PO el 27/12: «construí, en base al análisis estructural de todo el documento, un póster de todo el conjunto; quien lo vea debería lograr una comprensión visual de todo el conjunto y de cómo se relaciona de forma conceptual». Las reglas, el lenguaje gráfico y el backstage son los del [LEEME](../LEEME.md). El 28/12 el PO pidió la imagen («dale con la imagen del póster»); está generada y espera su revisión (§5).

## 1. El análisis estructural del documento

Lo que el póster tiene que mostrar sale de cinco hilos que atraviesan el documento entero.

| Hilo | Qué es | Dónde está en el documento |
|---|---|---|
| **El viaje** | El lector llega a una organización con un pedido y sale con una pieza de software andando. Cinco tramos, uno por capítulo, y en cada uno cambia el sombrero: analista, organizador del trabajo, diseñador y constructor | §I.4 y la apertura de cada capítulo |
| **Los pasos** | Diecinueve pasos agrupados en zonas: análisis (AN1 a AN7), proceso (PL1, PL2, EN1, EN2), diseño (DI1 a DI4) e implementación (IM1 a IM4) | Diagrama 1 y los mapas de cada paso |
| **La cadena de conceptos** | De la necesidad al código: necesidad → requisito → regla e historia → decisión (ADR) → clase y método → tabla y migración. Cada eslabón sale del anterior y lo traza | §1.2, §1.4, §1.5, §3.3, §3.5 y el capítulo 5 |
| **La carpeta** | Cada paso deja hojas escritas, numeradas y fechadas, que el paso siguiente usa: de la carátula (2/3) a la ficha de migración (10/5). En el repositorio, `docs/` al lado de `src/` | §1.1 «En el campo», el Anexo D y los «En el campo» de cada paso |
| **Las ideas que sostienen todo** | El sistema es el del negocio y lo informático es un medio; un usuario no es un cliente; lo que no se sabe se pregunta, no se supone; cada excepción tiene quien decide; iterar sin conversación es el método del clavo ardiente | §I.2, §1.1, §1.2 y los «casos difíciles» |

**Las relaciones que el póster no puede perder** (**Opinión**: es la lectura estructural de quien diseña la pieza):

1. **Hacia adelante,** cada paso entrega un producto concreto: la carpeta del análisis, la lista de trabajo, el plan del ciclo, el ADR, la ficha de traslado, el núcleo probado, la ficha de migración.
2. **Hacia atrás,** hay cuatro vueltas que hacen al método:
   - repreguntar en el análisis (de cualquier paso al paso 1);
   - la revisión del ciclo, que ajusta la lista;
   - la carpeta que no responde y obliga a volver a preguntar en el diseño;
   - el cambio que rompe y obliga a coordinar el despliegue: va del despliegue a la migración, como la flecha punteada del Diagrama 41.
3. **De lado,** el idioma: el negocio habla de clientes y comprobantes; el sistema traduce, con una tabla, a cuentas de usuario, permisos y recibos; el código vuelve al idioma del negocio (`Cliente`).
4. **De arriba hacia abajo,** la densidad: cada paso se lee en capas (de qué se trata, preparar, lo esencial, más a fondo, casos difíciles, en el campo, repaso).

## 2. El mapa conceptual, para revisar antes de dibujar

Es el esqueleto del póster en Mermaid. Sirve para discutir qué va y cómo se conecta; la imagen final lo redibuja con el lenguaje gráfico del LEEME.

```mermaid
flowchart TB
    PED(["El pedido: «quiero mejorar la administración de las planillas»"]) --> Z1

    subgraph Z1["1. Análisis: escuchar y escribir (capítulo 1)"]
        direction TB
        N["Necesidad<br/>(lo que el negocio necesita)"] --> RQ["Requisito<br/>(lo que tiene que cumplir, y en qué condiciones)"]
        RQ --> HI["Historias y criterios"]
        RQ --> RG["Reglas del negocio"]
        RQ --> AS["Requisitos que pesan<br/>en la arquitectura"]
        HI --> VA["Validación: lo aprobado,<br/>fechado (baseline)"]
        RG --> VA
        AS --> VA
    end

    subgraph Z2["2. Proceso: organizar el trabajo (capítulo 2)"]
        direction TB
        LT["La lista de trabajo,<br/>una sola y ordenada"] --> CI["El ciclo: objetivo,<br/>ítems y tareas"]
        CI --> RV["La revisión, con lo<br/>construido andando"]
    end

    subgraph Z3["3. Diseño y código (capítulo 3)"]
        direction TB
        AD["Decisión registrada (ADR)"] --> ES["El esqueleto"]
        ES --> TR["El traslado: cada pieza<br/>del análisis a su clase"]
        TR --> PR["Primero la prueba,<br/>después el código"]
        PR --> AP["Las aplicaciones,<br/>sobre el mismo núcleo"]
    end

    subgraph Z45["4 y 5. Despliegue y persistencia"]
        direction TB
        DE["Cómo se reparten las aplicaciones<br/>y qué contrato las une"] --> BD["La base, al día con el modelo:<br/>mapeo y migraciones"]
    end

    VA --> LT
    CI --> AD
    AS --> AD
    AP --> DE
    BD --> RV

    RV -.->|"la lista se ajusta"| LT
    RV -.->|"una necesidad nueva"| N
    TR -.->|"la carpeta no responde:<br/>volver a preguntar"| N
    DE -.->|"un cambio que rompe"| BD

    CAR[("La carpeta: hojas numeradas y fechadas,<br/>de la carátula a la ficha de migración")]
    Z1 -.- CAR
    Z2 -.- CAR
    Z3 -.- CAR
    Z45 -.- CAR
```

## 3. El diseño de la pieza

- **Formato:** A3 vertical, como los pósteres de capítulo (LEEME, §1). Se lee de arriba hacia abajo y, adentro de cada zona, de izquierda a derecha.
- **Encabezado:** «De la conversación al código: un viaje en cinco tramos». Debajo, en una línea: «El sistema es el del negocio; lo informático es un medio».
- **Leyenda:** «Esquemática. Los ejemplos son del ejercicio, hipotético. Fuente: el documento, v0.27». Los tres trazos del LEEME: continuo, el flujo hacia adelante; a trazos, lo que gobierna (las ideas transversales); punteado, las vueltas atrás.

| Zona | Qué muestra | Partes numeradas (máximo 25 palabras cada una) |
|---|---|---|
| Z0, la banda superior | El viaje y el protagonista | 1 El pedido entra arriba a la izquierda. 2 Cinco sombreros en fila: escuchar, organizar, diseñar, construir, guardar |
| Z1, Análisis | La cadena de la necesidad al requisito y la validación | 3 Necesidad. 4 Requisito con condiciones («¿y si no?»). 5 Historias con criterios. 6 Reglas. 7 Requisitos que pesan en la arquitectura. 8 Validación: el *baseline* |
| Z2, Proceso | Una lista, ciclos cortos y la revisión | 9 La lista de trabajo, una sola. 10 El ciclo, con su objetivo. 11 La revisión, con lo construido andando |
| Z3, Diseño y código | De la decisión al núcleo probado | 12 El ADR. 13 El esqueleto. 14 El traslado, con la carpeta abierta. 15 Primero la prueba. 16 Dos aplicaciones, un núcleo |
| Z4, Despliegue y persistencia | El contrato y la base | 17 ¿Qué contrato une a las aplicaciones: la base o la API? 18 Migraciones en dos tiempos, con respaldo |
| Z5, la columna lateral | La carpeta, de punta a punta | 19 Las hojas, de la carátula (2/3) a la ficha de migración (10/5), cada una al lado de la zona donde nace |
| Z6, la banda inferior | Las ideas que sostienen todo, a trazos sobre todas las zonas | 20 Usuario no es cliente. 21 Lo que no se sabe se pregunta. 22 Cada excepción tiene quien decide. 23 El clavo ardiente: iterar sin conversación |

- **Las vueltas atrás,** punteadas y con rótulo: de la revisión a la lista; de la revisión a la necesidad; del traslado a la necesidad; del despliegue a la base.
- **El idioma,** en el borde derecho de Z1 a Z3: «cliente» arriba (el negocio), «cuenta de usuario» en el medio (la traducción del sistema) y `Cliente` abajo (el código).
- **Rótulo al pie:** AR-P00, «El póster del conjunto», v1, la fecha y el SHA del documento fuente.

## 4. Qué tiene que poder hacer quien lo mira

Es la prueba del póster, para la revisión del PO y de la mesa del guión (notas, §18.5):

1. Decir en qué tramo del viaje está un producto cualquiera, por ejemplo la ficha de traslado.
2. Seguir con el dedo la cadena de la necesidad al código.
3. Señalar las cuatro vueltas atrás y por qué existen.
4. Explicar por qué «usuario» y «cliente» están en lugares distintos.
5. Ubicar en la columna de la carpeta la hoja que nace en cada zona.

## 5. La imagen, v1 (28/12/2026), reemplazada por la v2

> Desde el 29/12 el JPG es la v2 (§6). Lo de esta sección queda como antecedente. **`arp00.py --jpg` vuelve a escribir la v1 sobre el JPG**: no se corre, salvo para volver a ella.

- **Archivos:** [`AR-P00-poster-del-conjunto.jpg`](AR-P00-poster-del-conjunto.jpg) (A3 vertical, 3508 × 4961 px, 300 dpi, calidad 95) y su SVG maestro, [`AR-P00-poster-del-conjunto.svg`](AR-P00-poster-del-conjunto.svg).
- **Definición:** [`AR-P00-poster-del-conjunto.def.json`](AR-P00-poster-del-conjunto.def.json). Tiene las 23 partes, cada una con la sección del documento de la que sale; las zonas; las hojas de la carpeta con su número y su fecha; el idioma; las 25 conexiones, y la leyenda y el rótulo. Toda corrección se hace ahí: el SVG nunca se edita a mano.
- **La v1 no se actualiza:** quedó como antecedente. Su vuelta V4 sigue yendo de la migración al despliegue (de la parte 18 a la 17); la dirección vigente es la de la v2, del despliegue a la migración (§6).
- **Compositor:** [`Generadores/arp00.py`](../Generadores/arp00.py). Parte del de la lámina LD-01 y fija sólo la geometría y el estilo; el rótulo lleva el hash del documento fuente. La exportación usa Inkscape y Pillow en lugar de cairosvg.
- **Verificador:** [`Generadores/verificar_arp00.py`](../Generadores/verificar_arp00.py). Sale con error si falla alguna de estas cosas:
  - el tamaño;
  - una sola tipografía;
  - la numeración secuencial y por zonas;
  - las conexiones a partes que existen;
  - 25 palabras o menos por caja;
  - que cada sección de origen exista;
  - que cada cita entre «» esté textual en el documento;
  - que cada hoja de la carpeta esté en el documento con su número y su fecha;
  - que los textos no se solapen y queden dentro de su caja;
  - que el rótulo traiga el hash actual del documento.

  Las líneas que cruzan un texto salen como aviso. La v1 pasó con 0 fallas y 0 avisos.
- **Regeneración** (desde `Slices/`): `python3 Generadores/arp00.py --jpg && python3 Generadores/verificar_arp00.py`. Si el documento cambia, el hash del rótulo deja de coincidir y el verificador lo marca: hay que regenerar.
- **Dónde queda:** en `Slices/`. El póster no se inserta en el documento, y `Images/` guarda sólo las imágenes internas del documento (PO, 28/12).
- **Pendiente:** la revisión del PO sobre la imagen (LEEME, §5, paso 6).

## 6. La imagen, v2 (29/12/2026)

El PO pidió el 29/12: «el poster este AR-P00-poster-del-conjunto.jpg lo podes rediseñar con las herramientas de claude y actualizarlo». La v2 se diseñó con la herramienta de presentaciones de Claude, como una sola lámina vertical, con el lenguaje de la [presentación del capítulo 1](../Capitulo-1/Presentacion-Capitulo-1.md): Public Sans, grises por zona y el azul de acento.

- **Archivo:** [`AR-P00-poster-del-conjunto.jpg`](AR-P00-poster-del-conjunto.jpg). Es A3 vertical, de 3508 × 4961 px, a 300 dpi y con calidad 95.
- **Fuente:** [`Design-Canvas/analisis-dotnet/presentaciones/poster/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/poster/). Tiene `deck.json` (con `"size": "99:140"`, la proporción del A3, de 1080 × 1527), `deck.css` (el del capítulo 1, con las clases `pz-` al final) y `slides/poster.html`.
- **Qué muestra, de arriba hacia abajo:**
  - el viaje en cinco tramos, con el sombrero de cada uno;
  - los pasos de cada capítulo;
  - la cadena de conceptos, en azul, al lado del paso donde nace cada eslabón;
  - la carpeta, con la hoja, la fecha y el nombre de lo que deja cada paso;
  - las vueltas atrás, punteadas, con su motivo y su destino; entre ellas, la del despliegue a la migración (de DI4 a IM3, como en el Diagrama 41);
  - el idioma de lado;
  - las ideas que sostienen todo, a trazos: son lo que gobierna.
- **Lo que quedó afuera por espacio:**
  - la relación «de arriba hacia abajo» (las capas de cada paso);
  - la flecha AN6 → DI1 del Diagrama 1. La cadena ya lleva del análisis a la decisión (ADR).
- **Verificación:** `verificar_presentacion.py` con el documento, el Anexo D y este diseño da 0 fallas y 0 avisos.
- **Regeneración** (desde `Slices/`):

```bash
D=../../../../Design-Canvas/analisis-dotnet/presentaciones
python3 Generadores/verificar_presentacion.py $D/poster ../Analisis-Arquitectura-Dot-NET-General.md ../Anexo-D-Formularios-Y-Repositorio.md Poster/Poster-Del-Conjunto.md
python3 Generadores/capturar_presentacion.py $D/poster Poster --escala=3.24857 --jpg && mv Poster/01-poster.jpg Poster/AR-P00-poster-del-conjunto.jpg
```
