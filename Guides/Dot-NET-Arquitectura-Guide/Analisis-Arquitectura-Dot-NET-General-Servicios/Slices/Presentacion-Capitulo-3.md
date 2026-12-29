# Presentación del capítulo 3: del requisito al código

Las láminas del capítulo 3 del [análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 52 y cuentan cuatro cosas a la vez:

- **El tema.** Al abrir, el recorrido del código: el mapa de lo que definiste a su lugar en la solución, los dos caminos (historias o casos de uso) que llegan a las mismas capas, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1 (AR-S71, AR-S72, AR-S70 y AR-S73). Antes de los pasos, los fundamentos: las tres arquitecturas, hexagonal, Onion y Clean, como tres árboles de la misma solución y con las señales para reconocerlas en un proyecto (AR-S74 y AR-S75); el puerto, por qué hace falta, qué es, sus dos lados y cómo se aplica (AR-S76, AR-S77, AR-S31 y AR-S78); la inyección y la inversión de dependencias (AR-S69); cuándo sobra un puerto (AR-S79), y la regla de dependencias (AR-S32). Después, cada paso del diseño y el código, de DI1 a IM4, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (los slices AR-S30 a AR-S39) y, en el traslado, las nuevas de los mapas y las preguntas (AR-S60 a AR-S68). Antes del cierre, Clean con rebanadas verticales (§3.9): el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa (AR-S80 a AR-S85).
- **Cómo queda el proyecto, y cómo se ve.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve: el formulario lleno del [Anexo D](../Anexo-D-Formularios-Y-Repositorio.md) o un fragmento textual del código del documento. Se ve crecer la solución: el esqueleto vacío, las clases ubicadas por el traslado, las pruebas, el núcleo y las aplicaciones (AR-R11 a AR-R19).
- **Las preguntas para crear las clases.** Un recorrido de preguntas, con el ejemplo de H1 al lado: la ficha de traslado campo por campo, dónde va cada regla, las preguntas de juicio y las preguntas de cada paso (AR-S65 a AR-S68).
- **Los mapas conceptuales.** Cómo se traduce cada elemento del análisis al código: la historia al caso de uso, el caso de uso a la clase, la regla al método, la palabra del negocio al nombre de la clase, el criterio a la prueba, el ASR al ADR y *boundary*, *control* y *entity* a Clean (AR-S33, AR-S35 a AR-S37 y AR-S60 a AR-S64).

**Descargas:** [PDF](Presentacion-Capitulo-3.pdf) · [PowerPoint](Presentacion-Capitulo-3.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Presentacion-Capitulo-3/fuente/`](Presentacion-Capitulo-3/fuente/). [`Generadores/capturar_presentacion.py`](Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento; las relaciones que el documento marca como Opinión, y las pocas que son lectura de la presentación, lo dicen en la leyenda. El estado y las reglas de las piezas están en el [LEEME](LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 8: la portada, el recorrido completo, el mapa del capítulo, el recorrido del código (el mapa, los dos caminos, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1) y el proyecto al llegar al diseño |
| Antes de los pasos | 9 a 17: las tres arquitecturas en tres árboles, cómo reconocerlas, el puerto (la necesidad, qué es, sus dos lados y cómo se aplica), la inyección y la inversión, cuándo hace falta un puerto y la regla de dependencias |
| DI1 Decidir la arquitectura | 18 a 20 |
| DI2 El esqueleto | 21 a 23 |
| DI3 El traslado | 24 a 36: los mapas, las preguntas y dónde vive cada clase |
| IM1 e IM2 Pruebas, dominio y casos de uso | 37 a 40 |
| IM4 Las aplicaciones | 41 a 43 |
| Un puente | 44: si venís del esquema entidad–DAO–servicio–controlador |
| Clean con rebanadas verticales | 45 a 50: el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa |
| Cierre | 51 y 52: qué preguntás en cada paso y qué entregás a los capítulos 4 y 5 |

## El recorrido completo, el mapa del capítulo 3, el recorrido del código (el mapa de las carpetas a la solución, los dos caminos, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1) y el proyecto al llegar al diseño

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 3](Presentacion-Capitulo-3/01-portada.png)

*Presentación de los slices del capítulo 3*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 3, del requisito al código: decidir la arquitectura, armar el esqueleto, trasladar historias, criterios y reglas a clases, y construir el núcleo con sus dos aplicaciones. En cada paso muestra cómo crece el proyecto, con mapas de cómo pasa cada elemento del análisis al código y con las preguntas que hay que hacerse.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](Presentacion-Capitulo-3/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El capítulo 3 está en la tercera zona, la de diseño y código: de DI1 a DI3, y las implementaciones IM1, IM2 e IM4. El despliegue (DI4) es el capítulo 4, y la persistencia (IM3), el 5.

### 3. Mapa del capítulo 3

![AR-S30 · capítulo 3](Presentacion-Capitulo-3/03-s30.png)

*AR-S30 · capítulo 3*

En este tramo cambiás de sombrero: diseñás y construís. Llegás con las carpetas del análisis y del proceso, y eso es lo que evita inventar. Al abrir, el recorrido del código: adónde va cada cosa que definiste y en qué orden se trabaja. Antes de los pasos, los fundamentos: la hexagonal, Onion y Clean, el puerto y la regla que ordena todo. Después, cinco pasos, de decidir la arquitectura a las aplicaciones; un puente para quien viene del esquema clásico, y otra forma de ordenar, con rebanadas verticales. El despliegue y la persistencia siguen en los capítulos 4 y 5.

### 4. Cada cosa que definiste tiene su lugar en la solución, y no todo va al código

![AR-S71 · capítulo 3 · el recorrido del código](Presentacion-Capitulo-3/04-s71.png)

*AR-S71 · capítulo 3 · el recorrido del código*

Acá empieza a existir el software: hasta ahora, todo fue carpeta. Trasladar es asignar responsabilidades: cada cosa va al lugar que tiene con qué cumplirla. Domain guarda lo que el negocio define; Application, lo que el sistema hace; Infrastructure, lo que necesita de afuera; tests, cómo se confirma; Api y Web, quién entra. Las reglas aparecen tres veces a propósito: cada una va con quien tiene los datos para cumplirla. R1, R2, R4 y R5, en la entidad Cliente; R3, en el caso de uso CargarCliente, por el puerto IClienteRepositorio; R6, en el host. Lo que necesita de afuera va a Infrastructure, detrás de un puerto. Y una parte no es código: los requisitos que pesan van a un ADR, lo que obliga a decidir; los interesados, el alcance o el acta dicen quién valida, qué queda afuera y contra qué versión se prueba. Dónde se decide, historia por historia: en la ficha de traslado (AR-S66).

### 5. Con historias o con casos de uso, el código llega a las mismas capas

![AR-S72 · capítulo 3 · el recorrido del código](Presentacion-Capitulo-3/05-s72.png)

*AR-S72 · capítulo 3 · el recorrido del código*

Con el camino cambia la hoja de la que sale cada pieza, no la pieza. Con historias, H1 es la clase CargarCliente y cada criterio es una prueba. Con casos de uso, CU-01 es esa misma clase: los pasos del escenario principal son las líneas del método, y las extensiones, las ramas y sus pruebas. Boundary, control y entity son las clases de análisis del Proceso Unificado: la que habla con el entorno, la que coordina un caso de uso y la que guarda la información con sus reglas. Los dos caminos convergen en el diseño, antes de la primera clase, y el ejercicio usa los dos a la vez. Con spec se llega al mismo destino por el plan. Es lo que dice §3.5: dos caminos de entrada y un solo destino, las capas de Clean.

### 6. Una vez, el ADR y el esqueleto; en cada ciclo, la misma cadena por historia

![AR-S70 · capítulo 3 · el recorrido del código](Presentacion-Capitulo-3/06-s70.png)

*AR-S70 · capítulo 3 · el recorrido del código*

El mapa dice adónde; esta lámina dice cuándo. Una vez por proyecto: el ADR-0001, que fija la estructura (DI1), y el esqueleto (DI2), que no es un sprint aparte: se arma con la rebanada delgada de H1. En cada ciclo: el plan (PL2) y, por cada historia o caso de uso, la misma cadena: la ficha de traslado (DI3), las pruebas primero (IM1), el dominio y el caso de uso (IM2), la persistencia (IM3) y el endpoint y el componente (IM4). Al final, entregar y revisar (EN1 y EN2), y la lista se ajusta (PL1). La lámina agrupa por frecuencia, no por fecha. Aparte, lo que no tiene frecuencia fija: otro ADR, para una decisión que no fija la estructura, como la cola de trabajos o la herencia de los recibos; el despliegue (DI4), una vez, cuando ya hay núcleo y aplicaciones que lo usan; y la vuelta al análisis, cuando la carpeta no responde. La ficha de traslado es la hoja donde se decide adónde va cada pieza (AR-S66).

### 7. El ciclo 1 empieza por el plan y el ADR; después, H1 atraviesa todas las capas

![AR-S73 · capítulo 3 · el recorrido del código](Presentacion-Capitulo-3/07-s73.png)

*AR-S73 · capítulo 3 · el recorrido del código*

Cómo se empieza, con las carpetas en la mano: cada paso abre una hoja y deja algo en el repositorio. El plan del ciclo 1 (31/3) sale de la lista de trabajo, con H1 y H4 primeras. El ADR-0001 (1/4) sale del requisito de las dos aplicaciones que comparten clientes y reglas. El esqueleto es la primera tarea de H1 en el plan, no un ciclo aparte. La ficha de traslado decide adónde va cada pieza de H1. Las pruebas de E1 a E4 se escriben primero y fallan. La entidad valida R1 y R2, y pasan E3 y E4; el caso de uso verifica R3 por un puerto, y pasan E2 y E1. Después, el repositorio y las aplicaciones. Con casos de uso cambian cuatro pasos: el plan es el de la iteración, se parte de CU-01 y de sus clases de análisis, hay una prueba por escenario y el método sigue los pasos del escenario principal.

### 8. El proyecto al llegar al diseño

![AR-R11 · Anexo D](Presentacion-Capitulo-3/08-r11.png)

*AR-R11 · Anexo D*

Al empezar el diseño, el repositorio tiene la carpeta del análisis y la del proceso: la lista de trabajo y el plan del primer ciclo. Todavía no hay código: la solución y sus proyectos se crean en este capítulo. El plan del ciclo 1 ya nombra lo que viene: crear la solución, las pruebas de E1 a E4 que fallan, la entidad Cliente con R1 y R2, el caso de uso CargarCliente con su puerto, el endpoint sólo para administración y el componente Clientes.razor.

## Antes de los pasos: las tres arquitecturas (hexagonal, Onion y Clean) y cómo reconocerlas, el puerto (por qué hace falta, qué es y cómo se aplica), la inversión de dependencias, cuándo sobra un puerto y la regla de dependencias

### 9. En los tres árboles, la interfaz del repositorio queda adentro

![AR-S74 · §3.1 · los tres árboles](Presentacion-Capitulo-3/09-s74.png)

*AR-S74 · §3.1 · los tres árboles*

La misma solución del ejercicio, ordenada bajo cada arquitectura; cambia dónde cae cada pieza y cómo se llama lo que la contiene. En la hexagonal hay un solo adentro, la aplicación, con sus puertos de los dos lados: el de entrada, ICargarCliente, y el de salida, IClienteRepositorio; afuera, los adaptadores primarios (la API, la web y la prueba), que la manejan, y los secundarios (el repositorio con EF Core y el falso en memoria), que ella maneja. En Onion, el application core tiene capas concéntricas: el Domain Model en el centro y, en la primera capa alrededor, las repository interfaces; Infrastructure, la UI y las pruebas quedan afuera. En Clean, los círculos tienen nombre: las entidades en Domain, los casos de uso y sus puertos en Application, los adaptadores en Infrastructure y en los hosts. En las tres, IClienteRepositorio está siempre adentro, y ClienteRepositorio, siempre afuera. Ninguno de los autores prescribe carpetas: los árboles son ilustrativos.

### 10. Lo que decide son las referencias, no los nombres

![AR-S75 · §3.1 · cómo reconocerla](Presentacion-Capitulo-3/10-s75.png)

*AR-S75 · §3.1 · cómo reconocerla*

Los nombres ayudan, pero se mezclan: hay soluciones Clean con una carpeta Ports y esquemas en capas con un proyecto Core. Lo que decide es hacia dónde apuntan las referencias. En la hexagonal, en Onion y en Clean, el proyecto de datos referencia al de las reglas, y la interfaz del repositorio vive adentro: en Ports, en Core o en Application. En el esquema en capas, las referencias bajan de la UI a la BLL y de la BLL a la DAL, y la interfaz, si la hay, vive en la DAL, al lado de su implementación. La prueba rápida: abrí el .csproj del proyecto que tiene las reglas; si referencia al proyecto de datos, o si Domain referencia a EF Core, es el esquema en capas, se llame como se llame. Si sólo Application referencia a EF Core, sin un puerto de repositorio, es una variante de Clean, como la plantilla de Taylor, y tiene su precio: lo cuenta §3.9.

### 11. Sin puerto, las reglas quedan atadas a la base

![AR-S76 · §3.1 · la necesidad del puerto](Presentacion-Capitulo-3/11-s76.png)

*AR-S76 · §3.1 · la necesidad del puerto*

Antes del nombre, la necesidad. Si CargarCliente recibe el AppDbContext y verifica R3 con una consulta de EF Core, funciona, pero se rompen tres cosas. Application tiene que referenciar a Infrastructure, y la flecha sale hacia afuera, contra la regla de dependencias. Para probar R3 hace falta una base: la prueba de E2 ya no puede usar un repositorio en memoria. Y si mañana cambia la base, o los clientes los da otro sistema, hay que reescribir el caso de uso, que es donde vive la regla. Cockburn ve el mismo problema en la pantalla y en la base, y le encuentra una sola causa: el entrelazado entre la lógica del negocio y la interacción con lo de afuera.

### 12. Un puerto, varios adaptadores

![AR-S77 · §3.1 · qué es un puerto](Presentacion-Capitulo-3/12-s77.png)

*AR-S77 · §3.1 · qué es un puerto*

El nombre viene de los puertos de una computadora: cualquier dispositivo que respete el protocolo se puede enchufar. Un puerto es el borde del núcleo, en el idioma de la aplicación; el de salida es una conversación con un propósito, escrita como interfaz: IClienteRepositorio es la conversación consultar y guardar clientes, y sus métodos salen de lo que necesita el caso de uso, no de lo que sabe hacer la base. Del otro lado se enchufan los adaptadores: ClienteRepositorio, con EF Core; RepositorioEnMemoria, en las pruebas; y mañana otro, si cambia la base. CargarCliente no sabe cuál le tocó.

### 13. Los dos lados del hexágono en el ABM

![AR-S31 · §3.1 · Diagrama 18](Presentacion-Capitulo-3/13-s31.png)

*AR-S31 · §3.1 · Diagrama 18*

La idea central de §3.1 es el puerto: el borde del núcleo, escrito en su idioma. Del lado que maneja están el endpoint, el componente y la prueba, los adaptadores de entrada, que llaman a los casos de uso: el puerto de entrada, lo que la aplicación ofrece. Del lado manejado, ClienteRepositorio, el adaptador de salida con EF Core, cumple IClienteRepositorio: el puerto de salida, lo que la aplicación necesita, que define Application.

### 14. Del puerto al adaptador, a la inyección y a la prueba

![AR-S78 · §3.1 · cómo se aplica](Presentacion-Capitulo-3/14-s78.png)

*AR-S78 · §3.1 · cómo se aplica*

El puerto se aplica en cuatro pasos, y el quinto es la ganancia. Primero lo define quien lo necesita, Application, con los métodos que pide el caso de uso. Después lo implementa un adaptador de afuera, ClienteRepositorio en Infrastructure, que para eso referencia a Application. Tercero, se conecta en un solo lugar: el Program.cs de cada host llama a AddInfraestructura, que vive en Infrastructure y registra la implementación con AddScoped; es el composition root, y CargarCliente recibe el puerto por el constructor sin saber cuál le tocó. Cuarto, la prueba de E2 le pasa otro adaptador, un falso en memoria, y prueba la regla sin base. Si mañana cambia la base, se escribe otro adaptador y se cambia una línea del registro: las reglas y sus pruebas no se tocan. Es el mismo camino del ejemplo de Cockburn.

### 15. La misma inyección, con la interfaz en dos lugares

![AR-S69 · §3.1 · Diagrama 19](Presentacion-Capitulo-3/15-s69.png)

*AR-S69 · §3.1 · Diagrama 19*

Inyección de dependencias no es lo mismo que inversión de dependencias: en el esquema en capas también se inyectaba el DAO. La diferencia está en dónde vive la interfaz. Con la interfaz en la DAL, el servicio sigue referenciando a la DAL para compilar; con la interfaz en Application, la referencia se da vuelta y Application no sabe que existe una base. Schuchert lo resume: la DI es el cableado, la IoC es la dirección y el DIP es la forma.

### 16. Un puerto, sólo donde hay algo afuera que cambia

![AR-S79 · §3.1 · cuándo hace falta un puerto](Presentacion-Capitulo-3/16-s79.png)

*AR-S79 · §3.1 · cuándo hace falta un puerto*

Cada puerto es una pieza más, así que no se pone en todos lados. Hace falta donde hay algo afuera que cambia o que querés reemplazar en una prueba: la base, un servidor de correo, otro sistema. Para lo de adentro no hace falta: CargarCliente crea el Cliente con new, sin interfaz. Y si las reglas son pocas y cada una vive en un solo lugar, alcanza el esquema en capas, como dice §3.8. Lo que sobra es la interfaz por las dudas, como un ICliente para la entidad, que nadie más va a cumplir. El mismo Palermo dice que su propuesta no es apropiada para sitios web chicos.

### 17. La regla que ordena todo

![AR-S32 · §3.2 · Diagrama 20](Presentacion-Capitulo-3/17-s32.png)

*AR-S32 · §3.2 · Diagrama 20*

Clean Architecture se sostiene en una sola regla: las dependencias del código apuntan hacia adentro, hacia las reglas del negocio. En el ABM, en el centro están Cliente y sus reglas; alrededor, los casos de uso; después, los adaptadores, como los endpoints, los componentes y el repositorio; y afuera, ASP.NET Core, Blazor, EF Core y SQL Server. Martin la llama Dependency Rule.

## DI1 Decidir la arquitectura (ADR): el flujo, la cadena historia → ASR → ADR y lo que deja en el proyecto

### 18. DI1 · Decidir la arquitectura (ADR)

![AR-F11 · §3.3 · Diagrama 21](Presentacion-Capitulo-3/18-f11.png)

*AR-F11 · §3.3 · Diagrama 21*

Primer paso del diseño: decidir la arquitectura y dejarla escrita con su porqué. Se parte de los requisitos que pesan en la arquitectura, que el análisis separó en el paso 6; se ven las opciones con sus consecuencias, se decide, y queda un ADR por decisión. No todas se toman al principio: una decisión nueva que aparece más adelante también se registra. Cada ADR va al esqueleto, que pone en práctica el ADR-0001, y a la lista de trabajo si pide o precisa un ítem técnico.

### 19. El orden es historia → ASR → ADR

![AR-S33 · §3.3](Presentacion-Capitulo-3/19-s33.png)

*AR-S33 · §3.3*

El ASR no es un documento que se escribe después del ADR: es un requisito que ya existe, muchas veces un criterio de la historia, y que se reconoce como significativo para la arquitectura. Ese reconocimiento dispara la decisión, y el ADR la registra. En el ejercicio hay dos cadenas: el volumen de la planilla lleva a la cola de trabajos del ADR-0002, y las dos aplicaciones que comparten clientes y reglas llevan a Clean Architecture, el ADR-0001, que el esqueleto pone en práctica.

### 20. El proyecto después de decidir la arquitectura

![AR-R12 · §3.3 · Anexo D](Presentacion-Capitulo-3/20-r12.png)

*AR-R12 · §3.3 · Anexo D*

Decidir la arquitectura deja la carpeta docs/decisiones con su primer ADR, el 0001, en la hoja 38 del 1/4. Tiene la forma de Nygard: el estado, el contexto con las fuerzas en juego, la decisión y todas sus consecuencias, no sólo las positivas. Lo pide el requisito de las dos aplicaciones que comparten clientes y reglas, y deja abierto cómo se reparten los hosts, que es el ADR-0004 del capítulo 4.

## DI2 El esqueleto: los proyectos, sus referencias y la solución vacía

### 21. DI2 · El esqueleto del proyecto

![AR-F12 · §3.4 · Diagrama 22](Presentacion-Capitulo-3/21-f12.png)

*AR-F12 · §3.4 · Diagrama 22*

Segundo paso: el esqueleto. Con la arquitectura decidida, se arma la estructura del código: qué proyectos tiene la solución, quién referencia a quién y dónde se arma todo al arrancar. Lo que queda es la solución creada en el repositorio, vacía pero con la forma correcta. Si al armarla aparece una duda que el ADR no responde, se vuelve al paso anterior; si no, va al traslado y a las pruebas.

### 22. Referencias entre proyectos

![AR-S34 · §3.4 · Diagrama 23](Presentacion-Capitulo-3/22-s34.png)

*AR-S34 · §3.4 · Diagrama 23*

La solución Distribuidora.sln tiene cinco proyectos, y las referencias apuntan hacia adentro: los hosts conocen a Application; Application, a Domain; Domain no conoce a nadie. Infrastructure también apunta a Application, porque implementa sus puertos. El host sí referencia a Infrastructure, pero sólo en el composition root, que en .NET es Program.cs.

### 23. El proyecto después del esqueleto

![AR-R13 · §3.4 · Anexo D](Presentacion-Capitulo-3/23-r13.png)

*AR-R13 · §3.4 · Anexo D*

El esqueleto agrega la solución y sus cinco proyectos, al lado de las carpetas docs del análisis y del proceso. Cada proyecto tiene su papel: Domain, las entidades y las reglas de toda la empresa; Application, los casos de uso, los puertos y los DTO; Infrastructure, EF Core y los repositorios; Api y Web, los dos hosts. Todavía no hay clases: la solución compila vacía, y el paso está listo cuando las referencias apuntan hacia adentro.

## DI3 El traslado: los mapas de cada elemento del análisis al código, las preguntas para crear las clases y dónde vive cada clase

### 24. DI3 · El traslado: de los requisitos a clases

![AR-F13 · §3.5 · Diagrama 24](Presentacion-Capitulo-3/24-f13.png)

*AR-F13 · §3.5 · Diagrama 24*

Tercer paso, la pregunta central del documento: cómo pasa lo que escribiste en el análisis a clases, métodos y pruebas. Trasladar es asignar responsabilidades: decidir qué clase sabe qué y qué clase hace qué. Cada regla va a la clase que tiene los datos, cada historia o caso de uso a un caso de uso del código y cada criterio a una prueba; todo queda en una ficha de traslado por historia. Si la carpeta no responde algo, se vuelve al análisis a preguntar: no se inventa.

### 25. Trasladar es asignar responsabilidades

![AR-S60 · §3.5](Presentacion-Capitulo-3/25-s60.png)

*AR-S60 · §3.5*

El mapa del traslado, de un vistazo. A la izquierda, lo que tiene la carpeta del análisis; a la derecha, dónde termina en la solución. Cada historia, o cada caso de uso si seguiste el Proceso Unificado, es una clase de caso de uso en Application. Cada regla vive una sola vez, en la entidad, salvo la que necesita ver a otros objetos, que va al caso de uso a través de un puerto. La autorización, R6, va en el host (AR-S63). El glosario le da el nombre a la entidad, cada criterio es una prueba y el ASR obliga a una decisión de arquitectura, que queda en un ADR.

### 26. Cada pieza de lo que escribiste tiene un destino

![AR-S35 · §3.5](Presentacion-Capitulo-3/26-s35.png)

*AR-S35 · §3.5*

La tabla central del traslado, con la historia H1. La historia va a Application como el caso de uso CargarCliente; sus datos, a las propiedades de Cliente y a los campos del comando; y el «para que pueda pedir por internet» no va al código: es el valor, que justifica la historia y su lugar en el backlog. Cada criterio es una prueba, las reglas de la entidad van a Domain, la del DNI único al caso de uso con la ayuda de la base, la autorización al host y el ASR de H5 a la cola de trabajos del ADR-0002.

### 27. La historia H1, ¿en qué clase termina?

![AR-S61 · §3.5 · §3.6](Presentacion-Capitulo-3/27-s61.png)

*AR-S61 · §3.5 · §3.6*

La oración de la historia se parte y cada parte va a su lugar. «Quiero cargar un cliente nuevo» es el caso de uso CargarCliente, una clase de Application con su método EjecutarAsync. Los datos, el DNI, el nombre, el teléfono y el email, son los campos del comando CargarClienteComando y las propiedades de la entidad Cliente. El «para que pueda pedir por internet» no va al código: es el valor, que justifica la historia y su lugar en el backlog.

### 28. Cada regla, a la clase que tiene los datos

![AR-S63 · §3.5 · §3.6](Presentacion-Capitulo-3/28-s63.png)

*AR-S63 · §3.5 · §3.6*

Cada regla va con quien tiene los datos para cumplirla. R1, R2, R4 y R5 las puede cumplir Cliente con sus propios datos: son las validaciones del constructor, la guarda de Modificar y el método DarDeBaja. R3, el DNI único, necesita ver a los demás clientes: la verifica el caso de uso por el puerto, y la base la refuerza con un índice único por si llegan dos cargas al mismo tiempo. R6, la autorización, va en el host, porque así la resuelve ASP.NET Core.

### 29. De las palabras del negocio a las del sistema

![AR-S64 · §1.2 · §3.5](Presentacion-Capitulo-3/29-s64.png)

*AR-S64 · §1.2 · §3.5*

Las palabras del negocio llegan al código por la tabla de traducción del análisis, que dice de dónde sale cada palabra del sistema y qué deja abierto. Cliente se queda con su nombre: en el código la entidad se llama Cliente. El cliente activo es el que no está dado de baja, algo que confirma contabilidad. El comprobante con impuesto es el recibo, ReciboCompra y sus subtipos. Y usuario no es cliente: es la cuenta para entrar, otra cosa. Evans propone un solo lenguaje, tomado del negocio, para todos, incluido el código.

### 30. Las clases de análisis en la carga de un cliente

![AR-S36 · §3.5 · Diagrama 25](Presentacion-Capitulo-3/30-s36.png)

*AR-S36 · §3.5 · Diagrama 25*

El camino del Proceso Unificado reparte el caso de uso entre clases de análisis. La boundary modela la interacción con el entorno: el formulario de carga para el administrador, el endpoint para otro sistema. La control coordina un solo caso de uso, CargarCliente. La entity guarda la información y su comportamiento: Cliente, con sus reglas. La equivalencia con Clean es casi directa: la boundary es el host, la control es el caso de uso y la entity es la entidad de Domain.

### 31. El camino del Proceso Unificado

![AR-S62 · §3.5 · §3.6](Presentacion-Capitulo-3/31-s62.png)

*AR-S62 · §3.5 · §3.6*

Si escribiste casos de uso, cada caso de uso termina siendo una clase, CargarCliente, y sus pasos son las sentencias de su método. El paso 2 lo cumple la entidad al construirse; el paso 3 pregunta por el puerto si el DNI ya existe, y la extensión 3a es la excepción con el mismo mensaje; el paso 4 guarda y el paso 5 devuelve el id para que el host arme la confirmación. Larman lo dice así: los mensajes de un diagrama de interacción se vuelven las sentencias de los métodos.

### 32. Si una regla la puede verificar la entidad sola, ¿dónde va?

![AR-S67 · §3.5](Presentacion-Capitulo-3/32-s67.png)

*AR-S67 · §3.5*

La pregunta que decide dónde vive una regla es qué clase tiene la información para cumplirla. Si la clase la puede cumplir con sus propios datos, va en la clase: R1, R2, R4 y R5 en Cliente. Si necesita ver a otros objetos, va en quien los coordina, el caso de uso, a través de un puerto: R3 en CargarCliente, con un índice único en la base. La autorización puede ir en el host o en el caso de uso; acá va en el host. Que R3 se verifique en el caso de uso no la hace menos regla del negocio.

### 33. Preguntas de juicio

![AR-S68 · §3.5](Presentacion-Capitulo-3/33-s68.png)

*AR-S68 · §3.5*

Cuatro preguntas que avisan que el traslado no va bien. Un criterio que no se puede probar todavía es una intención, y vuelve al capítulo 1. Una clase con veinte métodos junta varios casos de uso: es el ClienteService de siempre. Una pantalla no es una clase del núcleo, sino una boundary del host. Y una palabra que nadie definió, como cliente activo, no se define en el código: se busca en la carpeta, y si no está, vuelve al análisis.

### 34. La ficha de traslado de cada historia

![AR-S66 · §3.5 · Anexo D](Presentacion-Capitulo-3/34-s66.png)

*AR-S66 · §3.5 · Anexo D*

La ficha de traslado se llena antes de programar, de arriba abajo, y cada campo responde una pregunta. De qué hoja sale la historia; a qué clase va lo que escribiste, que es el caso de uso, y qué entidades toca; qué clase tiene la información para cumplir cada regla; cómo se prueba cada criterio; qué puertos hacen falta y qué ADR la afecta. El último campo es lo que la carpeta no responde: eso vuelve al análisis a preguntar, no se inventa. Para H1 no quedó ninguna pregunta abierta.

### 35. El proyecto después del traslado

![AR-R14 · §3.5 · Anexo D](Presentacion-Capitulo-3/35-r14.png)

*AR-R14 · §3.5 · Anexo D*

El traslado deja una ficha por historia en docs/diseno/traslado, antes de programar. La del ejemplo es la de H8, el recibo con impuesto, hoja 42 del 28/4, en el ciclo 3: por eso el repositorio ya tiene las pruebas, el despliegue y el código de los ciclos anteriores. La ficha dice el caso de uso, las entidades, qué método cumple cada regla, qué prueba cumple cada criterio, los puertos y el ADR que la afecta.

### 36. Dónde vive cada clase

![AR-R15 · §3.4 · §3.5](Presentacion-Capitulo-3/36-r15.png)

*AR-R15 · §3.4 · §3.5*

Así se ve la solución con las clases del ABM de clientes, cada una en su proyecto; el traslado de H1 ubica las suyas, y las demás historias siguen el mismo camino. En Domain, la entidad Cliente y la excepción de las reglas. En Application, un caso de uso por historia, el puerto IClienteRepositorio, el comando y el DTO. En Infrastructure, el contexto de EF Core y el repositorio que cumple el puerto. En los hosts, los endpoints y el componente Clientes.razor, con su Program.cs. Y aparte, las pruebas de la entidad y del caso de uso.

## IM1 e IM2 Pruebas, dominio y casos de uso: del criterio a la prueba y el núcleo en el repositorio

### 37. IM1 e IM2 · Pruebas, dominio y casos de uso

![AR-F14 · §3.6 · Diagrama 26](Presentacion-Capitulo-3/37-f14.png)

*AR-F14 · §3.6 · Diagrama 26*

Cuarto bloque: se construye desde la prueba. De la ficha de traslado sale una prueba por criterio, que primero falla; después, el código mínimo que la hace pasar, en las entidades y los casos de uso; y con las pruebas en verde, se mejora el código. Lo que queda es el núcleo, funcionando y probado. Si un criterio es vago y no se puede probar, se vuelve al análisis: el criterio está mal escrito.

### 38. E2 como prueba

![AR-S37 · §3.6](Presentacion-Capitulo-3/38-s37.png)

*AR-S37 · §3.6*

Los criterios Dado, Cuando, Entonces se vuelven pruebas casi sin traducción: el Dado prepara el estado, el Cuando ejecuta lo que se especifica y el Entonces verifica el resultado. Es el patrón Arrange, Act, Assert. En E2, el Dado es un repositorio falso en memoria con una carga previa del DNI; el Cuando, la segunda carga con el mismo DNI; y el Entonces, que se espere la excepción de la regla. En el código, el Assert envuelve al Act en una sola sentencia.

### 39. El proyecto después de las pruebas

![AR-R16 · §3.6 · Anexo D](Presentacion-Capitulo-3/39-r16.png)

*AR-R16 · §3.6 · Anexo D*

Primero la prueba: el 1/4, en el ciclo 1, aparecen la carpeta docs/diseno/pruebas, con el plan de pruebas de H1 en la hoja 39, y la carpeta tests del código. El plan dice qué prueba cumple cada criterio, de E1 a E4, y en qué orden: primero fallan; después, el código mínimo que las hace pasar. La prueba de E3 prueba la entidad sola, sin base y sin host.

### 40. El proyecto después del dominio y los casos de uso

![AR-R17 · §3.6 · Anexo D](Presentacion-Capitulo-3/40-r17.png)

*AR-R17 · §3.6 · Anexo D*

Con las pruebas que fallan, se escribe el código mínimo que las hace pasar: la entidad Cliente, que protege sus reglas, en Domain; el puerto y un caso de uso por clase en Application, cada uno con su caso de uso o su historia del análisis en un comentario; y el repositorio que implementa el puerto con EF Core en Infrastructure. Application no sabe nada de EF Core, de HTTP ni de Blazor. Lo que queda es el núcleo, funcionando y probado.

## IM4 Las aplicaciones: dos hosts sobre el mismo núcleo

### 41. IM4 · Las aplicaciones: API y administración

![AR-F15 · §3.7 · Diagrama 27](Presentacion-Capitulo-3/41-f15.png)

*AR-F15 · §3.7 · Diagrama 27*

Último paso del capítulo: el núcleo funciona, pero nadie lo usa todavía. Este paso construye las aplicaciones que lo usan: una API, para otros programas, y la herramienta de administración en Blazor, para las personas. Las dos comparten el mismo núcleo; sólo cambia el adaptador de entrada. Lo construido, usable de punta a punta, se muestra en la revisión del ciclo, y el capítulo 4 decide cómo se despliegan las dos aplicaciones.

### 42. Mismas capas, dos hosts

![AR-S38 · §3.7 · Diagrama 28](Presentacion-Capitulo-3/42-s38.png)

*AR-S38 · §3.7 · Diagrama 28*

El recorrido de la carga de un cliente por las capas, desde la API: el endpoint traduce el POST en un comando y llama al caso de uso; el caso de uso crea el Cliente, que valida R1 y R2, pregunta al repositorio por el DNI para R3 y lo agrega; el repositorio habla con la base. El caso de uso devuelve el id y el endpoint responde 201 Created. Entre la API y Blazor sólo cambia el adaptador de entrada: el componente hace el mismo trabajo que el endpoint.

### 43. El proyecto después de las aplicaciones

![AR-R18 · §3.7](Presentacion-Capitulo-3/43-r18.png)

*AR-R18 · §3.7*

Las aplicaciones completan lo que el esqueleto dejó sin contenido en los hosts: los endpoints y el composition root en el Program.cs de cada uno, y agregan el componente Clientes.razor. El endpoint y el componente hacen el mismo trabajo: arman el comando, llaman a CargarCliente y muestran el resultado o el mensaje de la regla. Ninguno tiene reglas propias: la autorización de R6 se aplica en el borde, y los errores de E2 a E4 llegan como ReglaDeNegocioException desde el núcleo.

## Un puente: si venís del esquema entidad–DAO–servicio–controlador

### 44. Cada pieza del esquema clásico y su lugar en Clean

![AR-S39 · §3.8 · Diagramas 29 y 30](Presentacion-Capitulo-3/44-s39.png)

*AR-S39 · §3.8 · Diagramas 29 y 30*

Un puente para quien programa con el esquema clásico. Las piezas son casi las mismas; cambia hacia dónde apuntan las dependencias. La entidad deja de ser una fila: sus datos y sus reglas van a Domain, y las anotaciones del ORM, al mapeo en Infrastructure. El DAO se parte en dos: la interfaz, el puerto en Application, y la implementación, en Infrastructure. El servicio deja sus reglas de una sola entidad en Domain y queda como caso de uso, que orquesta y verifica R3. El controlador pasa a ser el endpoint del host, que recibe un comando.

## Clean con rebanadas verticales: el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa

### 45. El mismo cambio, por tipo de archivo y por rebanadas

![AR-S80 · §3.9](Presentacion-Capitulo-3/45-s80.png)

*AR-S80 · §3.9*

Por qué existen las rebanadas. Si ordenás sólo por tipo de archivo, un cambio chico, como cargar un cliente, deja una pieza en cada capa: el endpoint en Program.cs, el caso de uso en Application, la entidad en Domain y el repositorio en Infrastructure. Bogard lo describe así: cuando agrega o cambia una funcionalidad, toca muchas capas distintas. Con rebanadas, lo propio de cada caso de uso, su endpoint y su caso de uso, queda junto, en carpetas con su nombre, y la entidad y la infraestructura siguen compartidas abajo. Su regla: minimizar el acoplamiento entre rebanadas y maximizarlo dentro de una rebanada.

### 46. Clean fija los proyectos; las rebanadas ordenan sus carpetas

![AR-S81 · §3.9 · §3.2](Presentacion-Capitulo-3/46-s81.png)

*AR-S81 · §3.9 · §3.2*

Cómo se combinan: es el dibujo de AR-S80 con los anillos de Clean alrededor. Clean pone los anillos: los proyectos, quién referencia a quién y la regla de que las dependencias apuntan hacia adentro. Las rebanadas ordenan lo de adentro: en Application, una carpeta por caso de uso, con su comando, su DTO si lo tiene y su caso de uso; y, si querés, también en los hosts, con su endpoint. Lo que comparten las rebanadas lo sigue poniendo Clean: la entidad Cliente con sus reglas, en Domain; el puerto IClienteRepositorio, en la carpeta de la funcionalidad; y ClienteRepositorio, en Infrastructure, que lo implementa. El árbol entero está en AR-S82, y el puerto que se queda, en AR-S85.

### 47. Por rebanadas, H1 vive en tres carpetas con el mismo nombre

![AR-S82 · §3.9](Presentacion-Capitulo-3/47-s82.png)

*AR-S82 · §3.9*

Así queda el ejercicio con Clean y rebanadas. Los proyectos son los mismos de §3.4, con las mismas referencias. Lo que cambia es adentro: Application tiene la carpeta de la funcionalidad, Clientes, con el puerto que usan las tres rebanadas, y una carpeta por caso de uso: CargarCliente para H1, ListarClientes para H4 y DarDeBajaCliente para H3. En Api, cada rebanada tiene su endpoint, y Program.cs se queda con el grupo y el permiso, la regla R6. Las pruebas siguen la misma forma, con el repositorio en memoria en la carpeta de la funcionalidad. H1 vive en tres carpetas con el mismo nombre: así se la encuentra en cada proyecto. Si otra funcionalidad usa el puerto, como EmitirRecibo en el capítulo 5, el puerto pasa a una carpeta compartida de Application.

### 48. Cada historia, o cada caso de uso, da una rebanada

![AR-S83 · §3.9 · §3.5](Presentacion-Capitulo-3/48-s83.png)

*AR-S83 · §3.9 · §3.5*

Cada historia del análisis, o cada caso de uso si seguiste el Proceso Unificado, da una rebanada: es el traslado de §3.5, con una carpeta como destino. El reparto es el de la ficha de traslado; lo nuevo es qué queda dentro de la rebanada y qué fuera. Dentro: H1 va a Clientes/CargarCliente; la regla que mira a otros, R3, el DNI repetido, queda en CargarCliente, por el puerto; y los criterios son sus pruebas, aunque E3 y E4, que prueban reglas de la entidad, van a ClienteTests. Fuera: R1 y R2 viven en la entidad, en Domain, y R6, quién puede, en el host. La ficha de traslado, F25, es el plano de la rebanada: su línea Caso de uso es la carpeta.

### 49. Una regla compartida no se copia: va adonde están sus datos

![AR-S84 · §3.9 · §3.5](Presentacion-Capitulo-3/49-s84.png)

*AR-S84 · §3.9 · §3.5*

La primera tensión de combinar Clean con rebanadas: ¿dónde va una regla que comparten varias rebanadas? No se copia en cada una, y una rebanada no llama a otra: va adonde están sus datos, como en §3.5. R2, el nombre obligatorio, vale en la carga, H1, y en la modificación, H2, y Cliente la cumple con sus datos: vive una sola vez, en la entidad. R3, el DNI único, también vale en las dos, pero tiene que mirar a los demás clientes: va al caso de uso, por el puerto. R6, quién puede, vale de H1 a H4 y va al host. Steve Smith lo dice así en su plantilla de un solo proyecto: las rebanadas no dependen unas de otras, y lo que comparten pertenece al dominio. Lo que comparten en el ejercicio: Cliente y sus reglas, en Domain; el puerto, en la carpeta Clientes; ClienteRepositorio, en Infrastructure. Si R2 aparece en dos rebanadas, volviste al servicio gordo de §3.8, partido en carpetas.

### 50. Saltear el repositorio cuesta probar contra una base real

![AR-S85 · §3.9 · §3.6](Presentacion-Capitulo-3/50-s85.png)

*AR-S85 · §3.9 · §3.6*

La segunda tensión: ¿una rebanada puede saltear una capa? La plantilla de Jason Taylor no tiene repositorio, y su ADR anota el costo: las pruebas funcionales tienen que correr contra una base real. Es la consecuencia del primer error típico de §3.1, la regla que vuelve a depender de la base, pero elegida a sabiendas y anotada; el mismo ADR aclara que, si se combina Clean con DDD, el repositorio vuelve a ser la elección. En el ejercicio, el puerto IClienteRepositorio se queda, porque es lo que deja probar R3 con un repositorio en memoria, sin base (§3.6). Y un límite que pone Bogard: si el equipo no se da cuenta de cuándo un servicio hace demasiado y hay que llevar la lógica al dominio, este estilo probablemente no sea para él.

## Qué preguntás en cada paso y qué entregás a los capítulos 4 y 5

### 51. Qué preguntás

![AR-S65 · §3.3 a §3.7](Presentacion-Capitulo-3/51-s65.png)

*AR-S65 · §3.3 a §3.7*

Cada paso del capítulo tiene sus preguntas, y todas apuntan a no inventar. Al decidir la arquitectura, qué requisito pide cada decisión. Al armar el esqueleto, si un proyecto puede conocer a otro y si el nombre dice de qué negocio se trata. Al trasladar, de qué hoja sale cada cosa, qué clase tiene la información para cumplir cada regla y cómo se prueba cada criterio. Al probar, qué criterio prueba cada prueba y si falló antes del código. Y con las aplicaciones, si quien la va a usar puede hacerlo sin ayuda.

### 52. Qué entregás a los capítulos 4 y 5

![AR-R19 · capítulo 3 · Anexo D](Presentacion-Capitulo-3/52-r19.png)

*AR-R19 · capítulo 3 · Anexo D*

Al cerrar el capítulo, el repositorio tiene la solución con sus cinco proyectos y las pruebas, las decisiones de arquitectura y la carpeta del diseño. Eso es lo que se entrega: los ADR 0001 y 0002 con la lista de los pendientes, el esqueleto, la tabla de traslado de cada historia, el núcleo con sus pruebas y dos hosts sobre el mismo núcleo. El capítulo 4 decide si los hosts se quedan así, y el capítulo 5 mapea las entidades a la base.
