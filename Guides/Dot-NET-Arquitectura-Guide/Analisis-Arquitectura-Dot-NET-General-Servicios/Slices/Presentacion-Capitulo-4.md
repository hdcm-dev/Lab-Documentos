# Presentación del capítulo 4: despliegue, núcleo compartido o backend con API

Las láminas del capítulo 4 del [análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 15 y cuentan dos cosas a la vez:

- **El tema.** El capítulo es un solo paso, DI4: la decisión de despliegue. El mapa del capítulo (AR-S40) lo ubica en el recorrido. El paso abre con su lámina de flujo (AR-F16): el diagrama Mermaid «paso a paso» del documento, el Diagrama 31, con la zona de diseño y código del Diagrama 1 a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (AR-S41 a AR-S49), del planteo en una línea a las preguntas abiertas.
- **Cómo evoluciona el proyecto.** Al cerrar la decisión, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve la lista de control del despliegue: un extracto del formulario lleno F27 del [Anexo D](../Anexo-D-Formularios-Y-Repositorio.md). La última muestra lo que entrega el capítulo: el ADR-0004, en estado *proposed*.

**Descargas:** [PDF](Presentacion-Capitulo-4.pdf) · [PowerPoint](Presentacion-Capitulo-4.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude, con el estilo de la [presentación del capítulo 1](Presentacion.md). Su fuente, una página HTML por lámina, está en [`Presentacion-Capitulo-4/fuente/`](Presentacion-Capitulo-4/fuente/). [`Generadores/capturar_presentacion.py`](Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento, y §4.7 es opinión del documento. El estado y las reglas de las piezas están en el [LEEME](LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| DI4 La decisión de despliegue: el flujo y lo esencial | 4 y 5 |
| Más a fondo: el análisis original, de §4.2 a §4.8 | 6 a 13 |
| Cerrar la decisión: el proyecto y qué entregás | 14 y 15 |

## El recorrido completo y el mapa del capítulo 4

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 4](Presentacion-Capitulo-4/01-portada.png)

*Presentación de los slices del capítulo 4*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 4, el despliegue: un solo paso, DI4, sus ideas y lo que deja en el proyecto.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](Presentacion-Capitulo-4/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo. En este, las láminas que siguen abren DI4, el despliegue, que sale de DI1 en la zona de diseño y código.

### 3. Mapa del capítulo 4

![AR-S40 · capítulo 4](Presentacion-Capitulo-4/03-s40.png)

*AR-S40 · capítulo 4*

El capítulo 4 es un solo paso, DI4: la decisión de despliegue. Se llega del capítulo 3, con el núcleo Clean y dos hosts que lo comparten, y del requisito de las dos aplicaciones que marcó el capítulo 1. El paso se lee en tres partes: al empezar, lo esencial; más a fondo, el análisis original de §4.1 a §4.8; y al final, los casos difíciles y la reunión. Se sale con el ADR-0004, con el contrato entre las partes y su versionado.

## DI4 La decisión de despliegue: el flujo del paso y lo esencial

### 4. DI4 · La decisión de despliegue

![AR-F16 · capítulo 4 · Diagrama 31](Presentacion-Capitulo-4/04-f16.png)

*AR-F16 · capítulo 4 · Diagrama 31*

El paso del despliegue, el único del capítulo, sale de DI1 en la zona de diseño y código. Se parte de lo que comparten las aplicaciones, los clientes y las reglas; se pasa a las tres opciones, A, B y C, y al contrato que une a las piezas y cómo se cambia sin romper. El producto es el ADR-0004, con la decisión o sus preguntas abiertas, que se responden con el negocio y con quien mantiene el servidor. Después sigue el capítulo 5, la persistencia.

### 5. El planteo en una línea

![AR-S46 · §4.1](Presentacion-Capitulo-4/05-s46.png)

*AR-S46 · §4.1*

El planteo cabe en una línea: desplegar es decidir cómo se reparten las aplicaciones en las máquinas, y la pregunta de fondo es qué contrato las une. En A, el contrato es el esquema de la base, más la versión de las DLL de cada host: un cambio en una tabla que rompe obliga a coordinar el despliegue de las dos aplicaciones. En B, el contrato es la API HTTP, más los mensajes de SignalR: cada aplicación se actualiza por su lado, pero la API hay que versionarla.

## Más a fondo: el análisis original, de §4.2 a §4.8

### 6. Términos, para no mezclarlos

![AR-S47 · §4.2](Presentacion-Capitulo-4/06-s47.png)

*AR-S47 · §4.2*

Antes de comparar, los nombres. Clean Architecture organiza el código y no dice cómo se despliega. Un microservicio es dueño de sus datos; un monolito distribuido son servicios que igual hay que desplegar juntos; un monolito modular es un solo despliegue con módulos de límites claros. Por eso ninguno de los dos esquemas es de microservicios: A es varios hosts sobre un núcleo y una base compartidos, y B, un backend único con varios clientes de presentación.

### 7. Los dos esquemas

![AR-S41 · §4.3 · Diagramas 32 y 33](Presentacion-Capitulo-4/07-s41.png)

*AR-S41 · §4.3 · Diagramas 32 y 33*

Los dos esquemas del planteo. En A, cada host, Portal, Admin y Landing, lleva su propia copia compilada del núcleo, y las tres aplicaciones usan un mismo esquema de la base; cada copia puede quedar en una versión distinta. En B, un solo backend, con Clean Architecture adentro, expone la API HTTP y el hub de SignalR; las vistas y la futura app móvil lo consumen por HTTP, y la base tiene un solo dueño. eShopOnWeb, de Microsoft, es un híbrido de los dos.

### 8. Contraste

![AR-S48 · §4.4](Presentacion-Capitulo-4/08-s48.png)

*AR-S48 · §4.4*

El contraste, dimensión por dimensión. En A, el contrato es el esquema de la base y la versión de las DLL, y un cambio que rompe lo ven los tres hosts; en B, el contrato es la API y los mensajes del hub, y un cambio de esquema lo ve sólo el backend, mientras la API no rompa. A cuesta menos al empezar, porque la vista llama al servicio en el mismo proceso; en B, la API ya existe para un cliente nuevo y sólo el backend toca la base.

### 9. No todo cambio rompe

![AR-S42 · §4.5.1 · Diagrama 34](Presentacion-Capitulo-4/09-s42.png)

*AR-S42 · §4.5.1 · Diagrama 34*

La premisa «un cambio de esquema me obliga a desplegar todo» es cierta sólo para los cambios que rompen. Con expand/contract, primero se agrega lo nuevo sin quitar lo viejo, por ejemplo una columna que admite nulos; después se despliegan los hosts de a uno, y al final se quita lo viejo cuando ya nadie lo usa. Las migraciones tienen un solo dueño: un proyecto o un job aparte, no los tres hosts.

### 10. ¿El cambio de la API rompe?

![AR-S43 · §4.5.2 · Diagrama 35](Presentacion-Capitulo-4/10-s43.png)

*AR-S43 · §4.5.2 · Diagrama 35*

En B, un cambio del backend obliga a las vistas sólo si rompe el contrato de la API. Si sólo agrega, como el email, se queda en la misma versión mayor, /v1, y una vista que todavía no conoce el campo nuevo sigue funcionando. Si quita o renombra algo, rompe, y también rompe el teléfono que pasa de número a texto. Para eso hay dos salidas: seguir en /v1 con un campo nuevo, o publicar /v2 en paralelo, pasar los clientes y retirar /v1.

### 11. Dónde encaja SignalR

![AR-S44 · §4.5.3 · Diagramas 36 a 38](Presentacion-Capitulo-4/11-s44.png)

*AR-S44 · §4.5.3 · Diagramas 36 a 38*

En B, el hub vive en el backend, al lado de la API, y, en opinión del documento, la capa de aplicación publica por una interfaz propia, por ejemplo INotificador. Una SPA o una página MVC se conectan directo al hub; un host de vistas Blazor Server puede recibir el evento como cliente .NET y reenviarlo a sus circuitos, y así quedan dos saltos SignalR hasta el usuario. En A pasa algo equivalente: el Admin y el Portal son procesos distintos y también necesitan un canal compartido, como Redis pub/sub o RabbitMQ. El tiempo real entre aplicaciones separadas pide un canal compartido en los dos esquemas.

### 12. ¿B o C?

![AR-S45 · §4.7 · Diagramas 39 y 40](Presentacion-Capitulo-4/12-s45.png)

*AR-S45 · §4.7 · Diagramas 39 y 40*

Es la opinión del documento. B cobra un precio fijo, y se justifica si se cumple al menos una de tres condiciones: un cliente que no sea la web propia, vistas que tengan que escalar o desplegarse por separado, o un proceso que toca la base y debe quedar fuera del público. Si hoy no se cumple ninguna, alcanza la opción C: un solo host, un monolito modular con Portal, Admin y Landing como áreas y el hub en el mismo proceso. Si los módulos respetan la regla de dependencias desde el principio, cuando aparezca alguna de las tres se puede pasar a B extrayendo la API.

### 13. Preguntas abiertas

![AR-S49 · §4.8](Presentacion-Capitulo-4/13-s49.png)

*AR-S49 · §4.8*

Lo que falta saber para cerrar la decisión: si habrá una app móvil u otro cliente, si todas las vistas van a ser Blazor Interactive Server, qué eventos en tiempo real hacen falta, cuántas instancias tendrá cada pieza, si hay uno o varios equipos y si el Admin tiene que quedar aislado en la red. Las preguntas abiertas se responden con el negocio y con quien mantiene el servidor. Mientras falten datos, el ADR-0004 queda proposed: un ADR también registra lo que falta saber.

## Cerrar la decisión de despliegue: lo que deja en el proyecto y qué entregás

### 14. El proyecto después del despliegue

![AR-R20 · Anexo D](Presentacion-Capitulo-4/14-r20.png)

*AR-R20 · Anexo D*

Después de la reunión de despliegue, el proyecto suma dos archivos: la lista de control del despliegue, despliegue.md, armada con el F27, y el ADR-0004, en docs/decisiones/. La lista guarda las respuestas de quien mantiene el servidor y de la gerente, y quién las dio. Faltan las preguntas 2, 3 y 5 de §4.8; el ADR-0004 sigue proposed y, con estas respuestas, la opción C gana terreno.

### 15. Qué entregás

![AR-R21 · capítulo 4, Qué entregás](Presentacion-Capitulo-4/15-r21.png)

*AR-R21 · capítulo 4, Qué entregás*

Lo que entrega el capítulo: el ADR-0004, en estado proposed. La decisión no se cierra todavía, porque depende de las preguntas de §4.8, pero el ADR deja escrito lo que ya se sabe: el contexto, con las respuestas del 20/4, las tres opciones y la decisión pendiente; las consecuencias de cada opción siguen en el documento. Va a docs/decisiones/, y de él depende el capítulo 5, que guarda los datos según cómo se despliegue.
