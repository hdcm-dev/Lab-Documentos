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

## El recorrido completo y el mapa del capítulo 4

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 4](capturas/01-portada.png)

*Presentación de los slices del capítulo 4*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 4, el despliegue: un solo paso, DI4, sus ideas y lo que deja en el proyecto.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](capturas/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo. En este, las láminas que siguen abren DI4, el despliegue, que sale de DI1 en la zona de diseño y código.

### 3. El capítulo 4 es un solo paso: decidir cómo se despliega

![AR-S40 · capítulo 4](capturas/03-s40.png)

*AR-S40 · capítulo 4*

El capítulo 4 es un solo paso, DI4: la decisión de despliegue, es decir, cómo se reparten las aplicaciones en las máquinas. Se llega del capítulo 3, con el núcleo Clean funcionando y dos hosts que lo comparten, y del capítulo 1, con el requisito de las dos aplicaciones que comparten clientes y reglas, que pesa en la arquitectura: es un ASR, un requisito arquitectónicamente significativo, con un efecto medible sobre la arquitectura (§1.6). Se sale con la decisión registrada como ADR-0004, el registro de una decisión de arquitectura, con el contrato entre las partes y su versionado. El paso se lee en tres partes: al empezar, de qué se trata, el mapa, preparar el escenario y lo esencial, que adelanta la línea de §4.1; más a fondo, el análisis original de §4.1 a §4.8; y al final, los casos difíciles, la reunión en el campo y el repaso.

## DI4 La decisión de despliegue: el flujo del paso y lo esencial

### 4. DI4: de lo que comparten las aplicaciones al ADR-0004

![AR-F16 · capítulo 4 · Diagrama 31](capturas/04-f16.png)

*AR-F16 · capítulo 4 · Diagrama 31*

El paso del despliegue, el único del capítulo, sale de DI1 en la zona de diseño y código; los demás pasos del riel ya los nombra AR-S00. Entra el capítulo 3, con el núcleo y dos aplicaciones (el ADR-0001). Se parte de lo que comparten las aplicaciones, los clientes y las reglas, que viene del paso 6 del análisis; se pasa a las tres opciones, A, B y C, y al contrato que une a las piezas y cómo se cambia sin romper. El producto es el ADR-0004, con la decisión o sus preguntas abiertas; la flecha punteada es la vuelta: las preguntas abiertas se responden con el negocio y con quien mantiene el servidor. Las fichas con borde lleno son la entrada y la salida. Después sigue el capítulo 5, la persistencia.

### 5. El planteo en una línea

![AR-S46 · §4.1](capturas/05-s46.png)

*AR-S46 · §4.1*

El planteo cabe en una línea: desplegar es decidir cómo se reparten las aplicaciones en las máquinas, y la pregunta de fondo es qué contrato las une. En A, el contrato es el esquema de la base, más la versión de las DLL de cada host: un cambio en una tabla que rompe obliga a coordinar el despliegue de las dos aplicaciones. En B, el contrato es la API HTTP, más los mensajes de SignalR: cada aplicación se actualiza por su lado, pero la API hay que versionarla.

## Más a fondo: el análisis original, de §4.1 a §4.8 (la línea de §4.1 se adelanta en la lámina 5)

### 6. Ni A ni B son microservicios

![AR-S47 · §4.2](capturas/06-s47.png)

*AR-S47 · §4.2*

La regla que decide es la del microservicio: cada servicio es dueño de sus datos. Si varios servicios acceden a los mismos datos, cada cambio de esquema obliga a actualizarlos a todos en forma coordinada. A no la cumple, porque comparte la base entre varios hosts; B tampoco, porque tiene un solo backend. Por eso ninguno de los dos esquemas es de microservicios: conviene llamarlos por lo que son. A es varios hosts sobre un núcleo y una base compartidos, y B, un backend único con varios clientes de presentación. Los otros términos de la tabla de §4.2: Clean Architecture organiza el código en capas concéntricas y no dice cómo se despliega, así que los dos esquemas pueden usarla; un monolito es una sola unidad de despliegue; un monolito distribuido son varios servicios que, de todos modos, hay que desplegar juntos; y un monolito modular es un solo despliegue dividido en módulos con límites claros, que es la opción C de AR-S45. La tabla define también el BFF (Backend for Frontend): un backend por cada experiencia de usuario o tipo de cliente.

### 7. Los dos esquemas

![AR-S41 · §4.3 · Diagramas 32 y 33](capturas/07-s41.png)

*AR-S41 · §4.3 · Diagramas 32 y 33*

Los dos esquemas del planteo. En A, cada host, Portal, Admin y Landing, lleva su propia copia compilada del núcleo, y las tres aplicaciones usan un mismo esquema de la base; cada copia puede quedar en una versión distinta. En B, un solo backend, con Clean Architecture adentro, expone la API HTTP y el hub de SignalR; las vistas y la futura app móvil lo consumen por HTTP, y la base tiene un solo dueño. eShopOnWeb, de Microsoft, es un híbrido de los dos.

### 8. A cuesta menos al empezar; B aísla los cambios, las reglas y la base

![AR-S48 · §4.4](capturas/08-s48.png)

*AR-S48 · §4.4*

La síntesis del contraste: A cuesta menos al empezar, porque la vista llama al servicio de aplicación en el mismo proceso; B cuesta más al principio: DTO de transporte (los objetos que sólo transportan datos entre la vista y la API), cliente HTTP, autenticación entre vista y API y versionado. A cambio, en B un cambio de esquema que rompe lo ve sólo el backend, mientras la API no rompa; las reglas tienen una sola copia; la API ya sirve a un cliente nuevo, y sólo el backend toca la base. En A, un cambio que rompe lo ven los tres hosts y hay que coordinar el despliegue; cada host lleva su copia de las reglas, y si los hosts quedan desfasados conviven dos versiones de la misma regla. Las otras cinco dimensiones de §4.4: el contrato entre piezas, que ya vimos en AR-S46 (en A, el esquema de la base y la versión de las DLL, las bibliotecas compiladas de cada host; en B, la API HTTP y los mensajes del hub); el versionado y el tiempo real, que siguen en §4.5; y dos que favorecen a A: la latencia (en A, una llamada dentro del proceso; en B, un salto de red más por operación) y el desarrollo local (en B hay más piezas que levantar: backend, vistas y base).

### 9. No todo cambio rompe

![AR-S42 · §4.5.1 · Diagrama 34](capturas/09-s42.png)

*AR-S42 · §4.5.1 · Diagrama 34*

La premisa «un cambio de esquema me obliga a desplegar todo» es cierta sólo para los cambios que rompen. Con expand/contract, primero se agrega lo nuevo sin quitar lo viejo, por ejemplo una columna que admite nulos; después se despliegan los hosts de a uno, y al final se quita lo viejo cuando ya nadie lo usa. Las migraciones tienen un solo dueño: un proyecto o un job aparte, no los tres hosts.

### 10. Un cambio del backend obliga a las vistas sólo si rompe

![AR-S43 · §4.5.2 · Diagrama 35](capturas/10-s43.png)

*AR-S43 · §4.5.2 · Diagrama 35*

En B, un cambio del backend obliga a las vistas sólo si rompe el contrato de la API. Agregar campos o métodos es compatible dentro de la misma versión mayor; quitar algo no lo es, y renombrar equivale a quitar y agregar (Google AIP-180), y la versión mayor va al principio de la ruta, /v1/ o /v2/ (AIP-185). Si sólo agrega, como el email, se queda en /v1, y una vista que todavía no conoce el campo nuevo sigue funcionando: System.Text.Json ignora las propiedades que su clase no tiene. El teléfono que pasa de número a texto rompe a toda vista que espera un número. Hay dos salidas: seguir en /v1 con un campo nuevo, telefonoTexto, que es un cambio aditivo, y dejar telefono como estaba, marcado como obsoleto; es el expand/contract aplicado al JSON. O publicar /v2 en paralelo, pasar los clientes y retirar /v1 cuando ya no tenga clientes.

### 11. En B, el hub vive en el backend, al lado de la API

![AR-S44 · §4.5.3 · Diagramas 36 y 37](capturas/11-s44.png)

*AR-S44 · §4.5.3 · Diagramas 36 y 37*

En B, el hub vive en el backend, al lado de la API. Cómo llega un evento a la pantalla depende del tipo de vista. Una SPA, una app Blazor WebAssembly o una página MVC o Razor Pages con JS se conectan directo al hub del backend, por WebSocket. Con Blazor Interactive Server, el navegador ya está conectado por SignalR a su propio host de vistas: esa conexión es el circuito. Para que un evento del backend llegue, el host de vistas se conecta como cliente .NET al hub del backend y reenvía a sus circuitos; o los dos se suscriben a un bus común, como Redis pub/sub o RabbitMQ. En opinión del documento, así quedan dos saltos SignalR hasta el usuario: backend → host de vistas y host de vistas → navegador. Funciona, pero es el caso en que B más cuesta. Adentro del backend, también en opinión del documento, el servicio de aplicación publica por una interfaz propia, por ejemplo INotificador, que la capa web o de infraestructura implementa con IHubContext: así se respeta la regla de dependencias.

### 12. En A y en B, el tiempo real pide un canal compartido

![AR-S44b · §4.5.3 · Diagramas 37 y 38](capturas/12-s44b.png)

*AR-S44b · §4.5.3 · Diagramas 37 y 38*

En opinión del documento, el tiempo real entre aplicaciones separadas pide un canal compartido en los dos esquemas. En A, si el Admin cambia algo que el Portal tiene que mostrar en vivo, son procesos distintos y también necesitan un canal entre ellos: el Admin publica en un canal compartido, como Redis pub/sub o RabbitMQ; el canal entrega al suscriptor del Portal, y el hub del Portal actualiza el navegador del usuario. En B ese canal es el hub del backend: el Admin llama a la API por HTTP, la API avisa al hub, y el hub manda el evento al Portal, que actualiza la pantalla del usuario. Esa necesidad sólo desaparece si todo vive en un mismo proceso: es la opción C, la de la lámina siguiente.

### 13. B se justifica con alguna de tres condiciones; si no, alcanza C

![AR-S45 · §4.7 · Diagramas 39 y 40](capturas/13-s45.png)

*AR-S45 · §4.7 · Diagramas 39 y 40*

Es la opinión del documento. B cobra un precio fijo: DTO, cliente HTTP, autenticación entre vista y API, y dos saltos SignalR si las vistas son Blazor Server. Ese precio se justifica si se cumple al menos una de tres condiciones: un cliente que no sea la web propia, por ejemplo una app móvil; vistas que tengan que escalar o desplegarse por separado; o un proceso que toca la base y debe quedar fuera del público. Si hoy no se cumple ninguna, alcanza la opción C: un solo host, un monolito modular, es decir, un solo despliegue dividido en módulos con límites claros. Portal, Admin y Landing son áreas del mismo host, el hub corre en el mismo proceso y el núcleo, Domain, Application e Infrastructure, llega a la base por EF Core. Es lo que anunciaba la lámina anterior: el canal compartido desaparece porque todo vive en un mismo proceso. Si los módulos respetan la regla de dependencias desde el principio, cuando aparezca alguna de las tres se puede pasar a B extrayendo la API.

### 14. Faltan seis datos: el ADR-0004 queda proposed (propuesto)

![AR-S49 · §4.8](capturas/14-s49.png)

*AR-S49 · §4.8*

Para cerrar la decisión faltan seis datos, y mientras falten el ADR-0004 queda proposed, propuesto: los interesados todavía no lo acordaron. Un ADR también registra lo que falta saber. Cada pregunta cambia algo distinto. La 1, si habrá una app móvil u otro cliente fuera de la web propia, y para cuándo, elige entre B y C: es la primera condición de §4.7. La 2, si todas las vistas van a ser Blazor Interactive Server, es decir, renderizadas en el servidor, cambia el costo de SignalR en B: los dos saltos del Diagrama 37. La 3, qué eventos en tiempo real hacen falta y entre quiénes, por ejemplo Admin → Portal o backend → usuario, dice si hace falta un canal compartido (§4.5.3). La 4, cuántas instancias tendrá cada pieza: con más de una hacen falta sticky sessions y backplane. La 5, uno o varios equipos: con un equipo chico, en opinión del documento, partir el sistema en muchas unidades de despliegue suele costar más de lo que aporta (§4.5.5). La 6, si el Admin tiene que quedar aislado en la red, separado de lo público, se trata como un requisito de seguridad y va a la hoja de los requisitos que pesan en la arquitectura; no obliga a B, porque en C el mismo artefacto se puede desplegar dos veces con distinta configuración (§4.7, punto 4). Las preguntas se responden con el negocio y con quien mantiene el servidor.

## Cerrar la decisión de despliegue: lo que deja en el proyecto y qué entregás

### 15. Con tres respuestas, la opción C gana terreno

![AR-R20 · Anexo D](capturas/15-r20.png)

*AR-R20 · Anexo D*

En la distribuidora, el paso ocurre en una reunión con quien mantiene el servidor, un técnico externo que la distribuidora contrata por horas, y con la gerente. Después de la reunión, el repositorio suma dos archivos: la lista de control del despliegue, docs/despliegue.md, armada con el formulario F27, y el ADR-0004, en docs/decisiones/0004-como-se-despliega.md, que se escribe con el F24. La lista es la hoja 41, del 20/4 (ciclo 2), y guarda las respuestas y quién las dio: con quién (quien mantiene el servidor y la gerente), qué aguanta el servidor (un servidor; dos aplicaciones andando, sí; dos bases, no), cuándo actualizar (los domingos a la mañana, con aviso) y el respaldo (uno por noche, de la base entera). De las seis preguntas de §4.8 se respondieron tres: no habrá app móvil por ahora, una instancia por aplicación y el Admin no hace falta aislarlo en la red interna. Faltan la 2, la 3 y la 5. El ADR-0004 sigue proposed y, con estas respuestas, la opción C gana terreno. El ADR-0003 queda reservado: se escribe con H8, más tarde.

### 16. Entregás el ADR-0004, todavía abierto (proposed)

![AR-R21 · capítulo 4, Qué entregás](capturas/16-r21.png)

*AR-R21 · capítulo 4, Qué entregás*

Lo que entrega el capítulo es el ADR-0004, en estado proposed: propuesto, todavía sin acordar. Un ADR, el registro de una decisión de arquitectura, deja escrita una decisión que pesa en el sistema: su contexto, la decisión y sus consecuencias; los campos en inglés son los de la plantilla, Status, Context, Decision y Consequences. La decisión no se cierra todavía, porque depende de las preguntas de §4.8, pero el ADR deja escrito lo que ya se sabe. El contexto: dos aplicaciones comparten clientes y reglas, y más adelante se suma una página pública de novedades (el ASR de §1.6); el núcleo Clean ya existe (ADR-0001); y las respuestas del 20/4, en la hoja 41: el servidor aguanta dos aplicaciones andando, no dos bases; no habrá app móvil por ahora; una instancia por aplicación; el Admin no hace falta aislarlo en la red interna. La decisión está pendiente: se decide al responder las preguntas 2, 3 y 5 de §4.8. La 1 ya tiene respuesta, así que C gana terreno, y pasa a B si aparece un cliente externo. Las consecuencias de cada opción: en A, un cambio de esquema que rompe obliga a coordinar despliegues (§4.5.1); en B, hay un contrato que versionar y una autenticación entre vista y API (§4.5.2 y §4.5.4); C es lo más simple, mientras no aparezca un cliente externo. El ADR va a docs/decisiones/0004-como-se-despliega.md, y de él depende el capítulo 5, que guarda los datos según cómo se despliegue.
