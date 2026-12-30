# Presentación del capítulo 3: del requisito al código

Las láminas del capítulo 3 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 53 y cuentan cuatro cosas a la vez:

- **El tema.** Al abrir, el recorrido del código: el mapa de lo que definiste a su lugar en la solución, las dos entradas (historias o casos de uso) que llegan a las mismas capas, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1 (AR-S71, AR-S72, AR-S70 y AR-S73). Antes de los pasos, los fundamentos: las tres arquitecturas, hexagonal, Onion y Clean, como tres árboles de la misma solución y con las señales para reconocerlas en un proyecto (AR-S74 y AR-S75); el puerto, por qué hace falta, qué es, sus dos lados y cómo se aplica (AR-S76, AR-S77, AR-S31 y AR-S78); la inyección y la inversión de dependencias (AR-S69); cuándo sobra un puerto (AR-S79), y la regla de dependencias (AR-S32). Después, cada paso del diseño y el código, de DI1 a IM4, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (los slices AR-S30 a AR-S39) y, en el traslado, las nuevas de los mapas y las preguntas (AR-S60 a AR-S68). Antes del cierre, Clean con rebanadas verticales (§3.9): el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa (AR-S80 a AR-S85).
- **Cómo queda el proyecto, y cómo se ve.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve: el formulario lleno del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md) o un fragmento textual del código del documento. Se ve crecer la solución: el esqueleto vacío, las clases ubicadas por el traslado, las pruebas, el núcleo y las aplicaciones (AR-R11 a AR-R19).
- **Las preguntas para crear las clases.** Un recorrido de preguntas, con el ejemplo de H1 al lado: la ficha de traslado campo por campo, dónde va cada regla, las preguntas de juicio y las preguntas de cada paso (AR-S65 a AR-S68).
- **Los mapas conceptuales.** Cómo se traduce cada elemento del análisis al código: la historia al caso de uso, el caso de uso a la clase, la regla al método, la palabra del negocio al nombre de la clase, el criterio a la prueba, el ASR al ADR y *boundary*, *control* y *entity* a Clean (AR-S33, AR-S35 a AR-S37 y AR-S60 a AR-S64).

**Descargas:** [PDF](Presentacion-Capitulo-3.pdf) · [PowerPoint](Presentacion-Capitulo-3.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-3/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-3/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento; las relaciones que el documento marca como Opinión, y las pocas que son lectura de la presentación, lo dicen en la leyenda. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 9: la portada, el recorrido completo, el mapa del capítulo, el recorrido del código (el mapa, las dos entradas, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1) y el proyecto al llegar al diseño |
| Antes de los pasos | 10 a 18: las tres arquitecturas en tres árboles, cómo reconocerlas, el puerto (la necesidad, qué es, sus dos lados y cómo se aplica), la inyección y la inversión, cuándo hace falta un puerto y la regla de dependencias |
| DI1 Decidir la arquitectura | 19 a 21 |
| DI2 El esqueleto | 22 a 24 |
| DI3 El traslado | 25 a 37: los mapas, las preguntas y dónde vive cada clase |
| IM1 e IM2 Pruebas, dominio y casos de uso | 38 a 41 |
| IM4 Las aplicaciones | 42 a 44 |
| Un puente | 45: si venís del esquema entidad–DAO–servicio–controlador |
| Clean con rebanadas verticales | 46 a 51: el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa |
| Cierre | 52 y 53: qué preguntás en cada paso y qué entregás a los capítulos 4 y 5 |

## El recorrido completo, el mapa del capítulo 3, el recorrido del código (el mapa de las carpetas a la solución, las dos entradas, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1) y el proyecto al llegar al diseño

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 3](capturas/01-portada.png)

*Presentación de los slices del capítulo 3*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 3, del requisito al código: decidir la arquitectura, armar el esqueleto, trasladar historias, criterios y reglas a clases, y construir el núcleo con sus dos aplicaciones. En cada paso muestra cómo crece el proyecto, con mapas de cómo pasa cada elemento del análisis al código y con las preguntas que hay que hacerse.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](capturas/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El capítulo 3 está en la tercera zona, la de diseño y código: de DI1 a DI3, y las implementaciones IM1, IM2 e IM4. El despliegue (DI4) es el capítulo 4, y la persistencia (IM3), el 5.

### 3. Del análisis al núcleo funcionando, en cinco pasos

![AR-S30 · capítulo 3](capturas/03-s30.png)

*AR-S30 · capítulo 3*

En este tramo cambiás de sombrero: diseñás y construís. Llegás con las carpetas del análisis (capítulo 1, con sus requisitos que pesan en la arquitectura) y del proceso (capítulo 2), y eso es lo que evita inventar. Al abrir, el recorrido del código: adónde va cada cosa que definiste y en qué orden se trabaja. Antes de los pasos, los fundamentos: reconocer la hexagonal, Onion y Clean en un proyecto, entender el puerto (por qué hace falta y cómo se aplica) y la regla que ordena todo. Después, cinco pasos: DI1, decidir la arquitectura y dejarla registrada en un ADR; DI2, armar los proyectos de la solución y sus referencias; DI3, llevar historias, criterios y reglas a clases, métodos y pruebas; IM1 e IM2, escribir primero la prueba de cada criterio, y después el código que la hace pasar; IM4, construir la API y la herramienta de administración sobre el mismo núcleo. Al final, un puente para quien viene del esquema entidad–DAO–servicio–controlador, y otra forma de ordenar, con Clean y rebanadas verticales: una carpeta por caso de uso. El capítulo 4 decide cómo se despliega; el capítulo 5, cómo se guarda. Esta lámina es la zona de diseño y código de AR-S00, ampliada.

### 4. Cada pieza del ejercicio se nombra con un código corto

![AR-S30b · capítulo 3](capturas/04-s30b.png)

*AR-S30b · capítulo 3*

Antes de los pasos, los códigos que van a aparecer. El documento los usa para nombrar cada pieza sin repetirla entera; cada uno se presenta donde nace, y esta tabla sirve para buscarlo si lo olvidaste. DI e IM son los pasos del mapa: diseño e implementación (AN, PL y EN son análisis, planificación y entrega). H1 a H8 son las historias del ejercicio; E1 a E4, los criterios de aceptación de la carga de un cliente, H1; CU-01, su caso de uso; R1 a R6, las reglas del negocio de los clientes; P1, P2…, las preguntas abiertas; F0 a F29, los formularios para imprimir del Anexo D, y ADR-0001 a ADR-0004, las decisiones de arquitectura registradas. Los recibos (H8) tienen sus propios códigos: RF1 a RF6 para las reglas y EF1 a EF4 para los criterios. Toda hoja de la carpeta lleva número y fecha, nada se borra y el índice manda.

### 5. Cada cosa que definiste tiene su lugar en la solución, y no todo va al código

![AR-S71 · capítulo 3 · el recorrido del código](capturas/05-s71.png)

*AR-S71 · capítulo 3 · el recorrido del código*

Acá empieza a existir el software: hasta ahora, todo fue carpeta. Trasladar es asignar responsabilidades: cada cosa va al lugar que tiene con qué cumplirla. Domain guarda lo que el negocio define; Application, lo que el sistema hace; Infrastructure, lo que necesita de afuera; tests, cómo se confirma; Api y Web, quién entra. Las reglas aparecen tres veces a propósito: cada una va con quien tiene los datos para cumplirla. R1, R2, R4 y R5, en la entidad Cliente; R3, en el caso de uso CargarCliente, por el puerto IClienteRepositorio; R6, en el host. Lo que necesita de afuera va a Infrastructure, detrás de un puerto. Y una parte no es código: los requisitos que pesan van a un ADR, lo que obliga a decidir; los interesados, el alcance o el acta dicen quién valida, qué queda afuera y contra qué versión se prueba. Dónde se decide, historia por historia: en la ficha de traslado (AR-S66).

### 6. Con historias o con casos de uso, el código llega a las mismas capas

![AR-S72 · capítulo 3 · el recorrido del código](capturas/06-s72.png)

*AR-S72 · capítulo 3 · el recorrido del código*

Con la entrada cambia la hoja de la que sale cada pieza, no la pieza. Con historias, H1 es la clase CargarCliente y cada criterio es una prueba. Con casos de uso, CU-01 es esa misma clase: los pasos del escenario principal son las líneas del método, y las extensiones, las ramas y sus pruebas. Boundary, control y entity son las clases de análisis del Proceso Unificado: la que habla con el entorno, la que coordina un caso de uso y la que guarda la información con sus reglas. Las dos entradas convergen en el diseño, antes de la primera clase, y el ejercicio usa los dos a la vez. Con spec se llega al mismo destino por el plan. Es lo que dice §3.5: dos entradas y un solo destino, las capas de Clean.

### 7. Una vez, el ADR y el esqueleto; en cada ciclo, la misma cadena por historia

![AR-S70 · capítulo 3 · el recorrido del código](capturas/07-s70.png)

*AR-S70 · capítulo 3 · el recorrido del código*

El mapa dice adónde; esta lámina dice cuándo. Una vez por proyecto: el ADR-0001, que fija la estructura (DI1), y el esqueleto (DI2), que no es un sprint aparte: se arma con la rebanada delgada de H1. En cada ciclo: el plan (PL2) y, por cada historia o caso de uso, la misma cadena: la ficha de traslado (DI3), las pruebas primero (IM1), el dominio y el caso de uso (IM2), la persistencia (IM3) y el endpoint y el componente (IM4). Al final, entregar y revisar (EN1 y EN2), y la lista se ajusta (PL1). La lámina agrupa por frecuencia, no por fecha. Aparte, lo que no tiene frecuencia fija: otro ADR, para una decisión que no fija la estructura, como la cola de trabajos o la herencia de los recibos; el despliegue (DI4), una vez, cuando ya hay núcleo y aplicaciones que lo usan; y la vuelta al análisis, cuando la carpeta no responde. La ficha de traslado es la hoja donde se decide adónde va cada pieza (AR-S66).

### 8. El ciclo 1 empieza por el plan y el ADR; después, H1 atraviesa todas las capas

![AR-S73 · capítulo 3 · el recorrido del código](capturas/08-s73.png)

*AR-S73 · capítulo 3 · el recorrido del código*

Cómo se empieza, con las carpetas en la mano: cada paso abre una hoja y deja algo en el repositorio. El plan del ciclo 1 (31/3) sale de la lista de trabajo, con H1 y H4 primeras. El ADR-0001 (1/4) sale del requisito de las dos aplicaciones que comparten clientes y reglas. El esqueleto es la primera tarea de H1 en el plan, no un ciclo aparte. La ficha de traslado decide adónde va cada pieza de H1. Las pruebas de E1 a E4 se escriben primero y fallan. La entidad valida R1 y R2, y pasan E3 y E4; el caso de uso verifica R3 por un puerto, y pasan E2 y E1. Después, el repositorio y las aplicaciones. Con casos de uso cambian cuatro pasos: el plan es el de la iteración, se parte de CU-01 y de sus clases de análisis, hay una prueba por escenario y el método sigue los pasos del escenario principal.

### 9. Llegás con documentos y un plan; el código todavía no existe

![AR-R11 · Anexo D](capturas/09-r11.png)

*AR-R11 · Anexo D*

Al empezar el diseño, el repositorio tiene la carpeta del análisis y la del proceso: la lista de trabajo (backlog.md, formulario F21) y el plan del primer ciclo (sprints/sprint-01.md, formulario F22, hoja 37 del 31/3); también el README.md (F0), el glosario y las plantillas. Todavía no hay código: la solución y sus proyectos (Distribuidora.sln y src/) se crean en este capítulo, en el esqueleto (§3.4). El plan del ciclo 1 ya nombra lo que viene, paso por paso: crear la solución con los proyectos que fije el ADR-0001 (DI2, §3.3 y §3.4), las pruebas de E1 a E4 que fallan (IM1, §3.6), la entidad Cliente con R1 y R2 y la carga de un cliente (CargarCliente), con el acceso a los clientes por el puerto que fije el ADR-0001 (IM2), el endpoint sólo para administración y el componente Clientes.razor (IM4). El plan completo también tiene el repositorio con EF Core e índice único por DNI, y su migración (capítulo 5), y la historia H4, ver la lista de clientes: el caso de uso ListarClientes y su prueba, y el endpoint GET /api/v1/clientes.

## Antes de los pasos: las tres arquitecturas (hexagonal, Onion y Clean) y cómo reconocerlas, el puerto (por qué hace falta, qué es y cómo se aplica), la inversión de dependencias, cuándo sobra un puerto y la regla de dependencias

### 10. En los tres árboles, la interfaz del repositorio queda adentro

![AR-S74 · §3.1 · los tres árboles](capturas/10-s74.png)

*AR-S74 · §3.1 · los tres árboles*

La misma solución del ejercicio, ordenada bajo cada arquitectura; cambia dónde cae cada pieza y cómo se llama lo que la contiene. En la hexagonal hay un solo adentro, la aplicación, con sus puertos de los dos lados: el de entrada, ICargarCliente, y el de salida, IClienteRepositorio; afuera, los adaptadores primarios (la API, la web y la prueba), que la manejan, y los secundarios (el repositorio con EF Core y el falso en memoria), que ella maneja. En Onion, el application core tiene capas concéntricas: el Domain Model en el centro y, en la primera capa alrededor, las repository interfaces; Infrastructure, la UI y las pruebas quedan afuera. En Clean, los círculos tienen nombre: las entidades en Domain, los casos de uso y sus puertos en Application, los adaptadores en Infrastructure y en los hosts. En las tres, IClienteRepositorio está siempre adentro, y ClienteRepositorio, siempre afuera. Ninguno de los autores prescribe carpetas: los árboles son ilustrativos.

### 11. Lo que decide son las referencias, no los nombres

![AR-S75 · §3.1 · cómo reconocerla](capturas/11-s75.png)

*AR-S75 · §3.1 · cómo reconocerla*

Los nombres ayudan, pero se mezclan: hay soluciones Clean con una carpeta Ports y esquemas en capas con un proyecto Core. Lo que decide es hacia dónde apuntan las referencias. En la hexagonal, en Onion y en Clean, el proyecto de datos referencia al de las reglas, y la interfaz del repositorio vive adentro: en Ports, en Core o en Application. En el esquema en capas, las referencias bajan de la UI a la BLL y de la BLL a la DAL, y la interfaz, si la hay, vive en la DAL, al lado de su implementación. La prueba rápida: abrí el .csproj del proyecto que tiene las reglas; si referencia al proyecto de datos, o si Domain referencia a EF Core, es el esquema en capas, se llame como se llame. Si sólo Application referencia a EF Core, sin un puerto de repositorio, es una variante de Clean, como la plantilla de Taylor, y tiene su precio: lo cuenta §3.9.

### 12. Sin puerto, las reglas quedan atadas a la base

![AR-S76 · §3.1 · la necesidad del puerto](capturas/12-s76.png)

*AR-S76 · §3.1 · la necesidad del puerto*

Antes del nombre, la necesidad. Si CargarCliente recibe el AppDbContext y verifica R3 con una consulta de EF Core, funciona, pero se rompen tres cosas. Application tiene que referenciar a Infrastructure, y la flecha sale hacia afuera, contra la regla de dependencias. Para probar R3 hace falta una base: la prueba de E2 ya no puede usar un repositorio en memoria. Y si mañana cambia la base, o los clientes los da otro sistema, hay que reescribir el caso de uso, que es donde vive la regla. Cockburn ve el mismo problema en la pantalla y en la base, y le encuentra una sola causa: el entrelazado entre la lógica del negocio y la interacción con lo de afuera.

### 13. Un puerto, varios adaptadores

![AR-S77 · §3.1 · qué es un puerto](capturas/13-s77.png)

*AR-S77 · §3.1 · qué es un puerto*

El nombre viene de los puertos de una computadora: cualquier dispositivo que respete el protocolo se puede enchufar. Un puerto es el borde del núcleo, en el idioma de la aplicación; el de salida es una conversación con un propósito, escrita como interfaz: IClienteRepositorio es la conversación consultar y guardar clientes, y sus métodos salen de lo que necesita el caso de uso, no de lo que sabe hacer la base. Del otro lado se enchufan los adaptadores: ClienteRepositorio, con EF Core; RepositorioEnMemoria, en las pruebas; y mañana otro, si cambia la base. CargarCliente no sabe cuál le tocó.

### 14. El puerto es el borde del núcleo; los adaptadores, afuera

![AR-S31 · §3.1 · Diagrama 18](capturas/14-s31.png)

*AR-S31 · §3.1 · Diagrama 18*

La idea central de §3.1 es el puerto: el borde del núcleo, escrito en su idioma. Del lado que maneja están el endpoint, el componente y la prueba, los adaptadores de entrada, que llaman a los casos de uso: el puerto de entrada, lo que la aplicación ofrece. Del lado manejado, ClienteRepositorio, el adaptador de salida con EF Core, cumple IClienteRepositorio: el puerto de salida, lo que la aplicación necesita, que define Application. Un puerto es el borde del núcleo, escrito en su idioma: el de entrada es lo que la aplicación ofrece (en §3.6, la clase del caso de uso); el de salida, lo que necesita de afuera (una interfaz, como IClienteRepositorio). Los adaptadores están afuera: los de entrada lo llaman (Api, Web, la prueba) y los de salida lo cumplen (ClienteRepositorio, con EF Core). En el vocabulario de Cockburn, que llamó a este patrón hexagonal, el lado que maneja es el driving y el manejado, el driven.

### 15. Del puerto al adaptador, a la inyección y a la prueba

![AR-S78 · §3.1 · cómo se aplica](capturas/15-s78.png)

*AR-S78 · §3.1 · cómo se aplica*

El puerto se aplica en cuatro pasos, y el quinto es la ganancia. Primero lo define quien lo necesita, Application, con los métodos que pide el caso de uso. Después lo implementa un adaptador de afuera, ClienteRepositorio en Infrastructure, que para eso referencia a Application. Tercero, se conecta en un solo lugar: el Program.cs de cada host llama a AddInfraestructura, que vive en Infrastructure y registra la implementación con AddScoped; es el composition root, y CargarCliente recibe el puerto por el constructor sin saber cuál le tocó. Cuarto, la prueba de E2 le pasa otro adaptador, un falso en memoria, y prueba la regla sin base. Si mañana cambia la base, se escribe otro adaptador y se cambia una línea del registro: las reglas y sus pruebas no se tocan. Es el mismo camino del ejemplo de Cockburn.

### 16. Inyectar no es invertir: cuenta dónde vive la interfaz

![AR-S69 · §3.1 · Diagrama 19](capturas/16-s69.png)

*AR-S69 · §3.1 · Diagrama 19*

Inyección de dependencias no es lo mismo que inversión de dependencias: en el esquema en capas también se inyectaba el DAO con un contenedor. La BLL es la capa de la lógica de negocio; la DAL, la del acceso a datos. La diferencia está en dónde vive la interfaz. Con la interfaz en la DAL, la inyección desacopla en tiempo de ejecución, pero el proyecto del servicio sigue referenciando a la DAL para compilar: la flecha gruesa va de la BLL a la DAL. Con la interfaz en Application, la referencia se da vuelta: la DAL (Infrastructure) conoce a Application, y Application no sabe que existe una base. Mirá la flecha gruesa: en la fila de abajo va al revés. Schuchert lo resume: «la DI es el cableado, la IoC es la dirección y el DIP es la forma.» La DI (inyección de dependencias) es el cableado: el registro en Program.cs; la IoC (inversión del control), la dirección: ASP.NET Core llama al endpoint cuando llega el POST; el DIP (principio de inversión de dependencias), la forma: los métodos de IClienteRepositorio salen de lo que necesita CargarCliente, no de lo que ofrece EF Core.

### 17. Un puerto, sólo donde hay algo afuera que cambia

![AR-S79 · §3.1 · cuándo hace falta un puerto](capturas/17-s79.png)

*AR-S79 · §3.1 · cuándo hace falta un puerto*

Cada puerto es una pieza más, así que no se pone en todos lados. Hace falta donde hay algo afuera que cambia o que querés reemplazar en una prueba: la base, un servidor de correo, otro sistema. Para lo de adentro no hace falta: CargarCliente crea el Cliente con new, sin interfaz. Y si las reglas son pocas y cada una vive en un solo lugar, alcanza el esquema en capas, como dice §3.8. Lo que sobra es la interfaz por las dudas, como un ICliente para la entidad, que nadie más va a cumplir. El mismo Palermo dice que su propuesta no es apropiada para sitios web chicos.

### 18. Las dependencias apuntan hacia adentro

![AR-S32 · §3.2 · Diagrama 20](capturas/18-s32.png)

*AR-S32 · §3.2 · Diagrama 20*

Clean Architecture se sostiene en una sola regla: las dependencias del código apuntan hacia adentro, hacia las reglas del negocio. El código de adentro (el dominio y los casos de uso) no conoce al de afuera (la base, la API, las pantallas); el de afuera sí conoce al de adentro: eso dibujan las tres flechas. En el ABM, en el centro están Cliente y sus reglas; alrededor, los casos de uso; después, los adaptadores, como los endpoints, los componentes y el repositorio; y afuera, ASP.NET Core, Blazor, EF Core y SQL Server. Robert C. Martin la llama Dependency Rule, la regla de dependencias: «Nada de un inner circle puede saber absolutamente nada de algo de un outer circle.» Es decir, nada de un círculo de adentro puede saber nada de uno de afuera.

## DI1 Decidir la arquitectura (ADR): el flujo, la cadena historia → ASR → ADR y lo que deja en el proyecto

### 19. Cada decisión sale de un requisito y queda escrita en un ADR

![AR-F11 · §3.3 · Diagrama 21](capturas/19-f11.png)

*AR-F11 · §3.3 · Diagrama 21*

Primer paso del diseño: decidir la arquitectura y dejarla escrita con su porqué. Se parte de los requisitos que pesan en la arquitectura, que el análisis separó en el paso 6; se ven las opciones con sus consecuencias, se decide, y queda un ADR por decisión: el registro de una decisión de arquitectura, con su contexto, la decisión y sus consecuencias. No todas se toman al principio: una decisión nueva que aparece más adelante, en IM1 e IM2, también se registra (la punteada vuelve a las opciones). Cada ADR va al esqueleto (DI2, §3.4), que pone en práctica el ADR-0001, y a la lista de trabajo (PL1) si la decisión pide o precisa un ítem técnico.

### 20. El orden es historia → ASR → ADR

![AR-S33 · §3.3](capturas/20-s33.png)

*AR-S33 · §3.3*

El ASR (Architecturally Significant Requirement) es un requisito con un efecto medible sobre la arquitectura y la calidad del sistema (§1.6). El ADR es el registro de una decisión de arquitectura. El ASR no es un documento que se escribe después del ADR: es un requisito que ya existe, muchas veces un criterio de la historia, y que se reconoce como significativo para la arquitectura. Ese reconocimiento dispara la decisión, y el ADR la registra. En el ejemplo, el criterio de la planilla del mes dice «hasta 50 000 filas en menos de 10 segundos; si son más, en segundo plano»; la decisión es «generar el archivo con una cola de trabajos y avisarle a quien la pidió cuando esté lista», y la cola de trabajos de ADR-0002 va a Infrastructure, detrás de un puerto. En el ejercicio hay otra cadena: las dos aplicaciones que comparten clientes y reglas (hoja 32) son un ASR, llevan a Clean Architecture (Domain, Application, Infrastructure y hosts), la registra el ADR-0001, Clean Architecture para el portal, y va al esqueleto (§3.4), que lo pone en práctica.

### 21. Decidir deja un ADR, con sus consecuencias buenas y malas

![AR-R12 · §3.3 · Anexo D](capturas/21-r12.png)

*AR-R12 · §3.3 · Anexo D*

Decidir la arquitectura deja la carpeta docs/decisiones con su primer ADR, el 0001, en la hoja 38 del 1/4. Tiene la forma de Nygard: el estado, el contexto con las fuerzas en juego, la decisión y todas sus consecuencias, no sólo las positivas. Lo pide el requisito de las dos aplicaciones que comparten clientes y reglas, y deja abierto cómo se reparten los hosts, que es el ADR-0004 del capítulo 4. Los campos del ejemplo van en inglés, como en la plantilla de Nygard; el formulario F24 los trae en castellano: estado, lo pide, contexto, opciones, decisión y consecuencias. El contexto completo dice también qué reglas comparten (R1 a R6, RF1 a RF6) y que más adelante se suma una página pública; lo pide la hoja 32. Las consecuencias negativas están resaltadas: un ADR las escribe también.

## DI2 El esqueleto: los proyectos, sus referencias y la solución vacía

### 22. Primero los proyectos y sus referencias; las clases, después

![AR-F12 · §3.4 · Diagrama 22](capturas/22-f12.png)

*AR-F12 · §3.4 · Diagrama 22*

Segundo paso: el esqueleto. Con la arquitectura decidida, se arma la estructura del código: qué proyectos tiene la solución, quién referencia a quién y dónde se arma todo al arrancar. Los hosts son las aplicaciones, Api y Web: reciben el pedido y llaman al núcleo. La solución es Distribuidora.sln, con sus cinco proyectos. Lo que queda es la solución creada en el repositorio, vacía pero con la forma correcta. Si al armarla aparece una duda que el ADR no responde, se vuelve al paso anterior (solución → DI1); si no, va al traslado (§3.5, DI3), que decide qué clase va en cada proyecto, y a las pruebas (§3.6, IM1 e IM2).

### 23. Todo apunta hacia adentro; a Infrastructure, sólo Program.cs

![AR-S34 · §3.4 · Diagrama 23](capturas/23-s34.png)

*AR-S34 · §3.4 · Diagrama 23*

La solución Distribuidora.sln tiene cinco proyectos, y las referencias apuntan hacia adentro: los hosts conocen a Application; Application, a Domain; Domain no conoce a nadie. Infrastructure también apunta a Application, porque implementa sus puertos. El host sí referencia a Infrastructure, pero sólo en el composition root, el lugar donde se arma todo al arrancar, que en .NET es Program.cs: las dos punteadas.

### 24. El esqueleto deja cinco proyectos vacíos que ya compilan

![AR-R13 · §3.4 · Anexo D](capturas/24-r13.png)

*AR-R13 · §3.4 · Anexo D*

El esqueleto agrega la solución, Distribuidora.sln, y sus cinco proyectos en src/, al lado de las carpetas docs del análisis, del proceso y de las decisiones (también quedan el README.md y las plantillas). Cada proyecto tiene su papel: Domain, las entidades y las reglas de toda la empresa; Application, los casos de uso, los puertos (interfaces) y los DTO, los objetos que llevan datos de una capa a otra; Infrastructure, EF Core: el DbContext, que es la puerta de EF Core a la base, las migraciones y los repositorios; Api y Web, los dos hosts: la API REST y Blazor Interactive Server. Lo que dejás es la solución creada en el repositorio, vacía pero con la forma correcta. Todavía no hay clases: la solución compila vacía, y el paso está listo cuando las referencias apuntan hacia adentro.

## DI3 El traslado: los mapas de cada elemento del análisis al código, las preguntas para crear las clases y dónde vive cada clase

### 25. El traslado reparte el análisis en clases y pruebas

![AR-F13 · §3.5 · Diagrama 24](capturas/25-f13.png)

*AR-F13 · §3.5 · Diagrama 24*

Tercer paso, la pregunta central del documento: cómo pasa lo que escribiste en el análisis a clases, métodos y pruebas. Trasladar es asignar responsabilidades: decidir qué clase sabe qué y qué clase hace qué. La carpeta se reparte: cada regla va a la clase que tiene los datos, cada historia o caso de uso a un caso de uso del código y cada criterio a una prueba; todo queda en una ficha de traslado por historia. Si la carpeta no responde algo, se vuelve al análisis a preguntar: no se inventa (ficha → análisis). La ficha pasa a las pruebas y al código (§3.6, IM1 e IM2), que la siguen pieza por pieza.

### 26. Trasladar es asignar responsabilidades

![AR-S60 · §3.5](capturas/26-s60.png)

*AR-S60 · §3.5*

El mapa del traslado, de un vistazo. A la izquierda, lo que tiene la carpeta del análisis; a la derecha, dónde termina en la solución. Cada historia, o cada caso de uso si seguiste el Proceso Unificado, es una clase de caso de uso en Application. Cada regla vive una sola vez, en la entidad (R1, R2, R4 y R5, en Cliente), salvo la que necesita ver a otros objetos, R3, el DNI repetido, que va al caso de uso a través de un puerto. En el ejemplo, la historia es H1; el caso de uso, CU-01; las reglas, R1 a R5; la palabra del glosario, cliente; los criterios, E1 a E4, y el ASR, el volumen de H5. La autorización, R6, va en el host (AR-S63). El glosario le da el nombre a la entidad, cada criterio es una prueba y el ASR obliga a una decisión de arquitectura, que queda en un ADR.

### 27. Cada pieza de lo que escribiste tiene un destino

![AR-S35 · §3.5](capturas/27-s35.png)

*AR-S35 · §3.5*

La tabla central del traslado, con la historia H1. La historia va a Application como el caso de uso CargarCliente; sus datos, a las propiedades de Cliente y a los campos del comando; y el «para que pueda pedir por internet» no va al código: es el valor, que justifica la historia y su lugar en el backlog. Cada criterio es una prueba, las reglas de la entidad van a Domain, la del DNI único al caso de uso con la ayuda de la base, la autorización al host y el ASR de H5 a la cola de trabajos del ADR-0002. Qué forma toma cada parte: H1, el caso de uso CargarCliente, con EjecutarAsync(CargarClienteComando); sus datos, las propiedades de Cliente y los campos de CargarClienteComando; el «para qué», el valor, que justifica la historia y su lugar en el backlog; E1, una prueba que carga a Ana y verifica que queda activa; E2, CargarClienteTests.Dni_repetido_se_rechaza; E3 y E4, ClienteTests.Dni_con_letras_se_rechaza y la del nombre vacío; R1 y R2, las validaciones del constructor de Cliente; R3, CargarCliente pregunta por el puerto IClienteRepositorio.ExisteDniAsync, y la base suma un índice único; R4, el método Cliente.DarDeBaja(); R5, la guarda al principio de Cliente.Modificar(...); R6, la política de autorización del endpoint o del componente; el ASR de H5, la cola de trabajos de ADR-0002, detrás de un puerto. Las láminas que siguen muestran esas formas en el código.

### 28. La acción y los datos van al código; el para qué, no

![AR-S61 · §3.5 · §3.6](capturas/28-s61.png)

*AR-S61 · §3.5 · §3.6*

La oración de la historia se parte y cada parte va a su lugar. «Quiero cargar un cliente nuevo» es el caso de uso CargarCliente, una clase de Application con su método EjecutarAsync. Los datos, el DNI, el nombre, el teléfono y el email, son los campos del comando CargarClienteComando y las propiedades de la entidad Cliente. El «para que pueda pedir por internet» no va al código: es el valor, que justifica la historia y su lugar en el backlog. La tabla de traslado no le da un destino propio a «Como persona de administración»: quién puede cargar lo dice la regla R6, que va al host. En el código, lo que importa son los nombres resaltados; el resto es la forma de C#: un constructor primario, un record y propiedades que sólo la entidad puede cambiar.

### 29. La regla va a la clase que tiene la información para cumplirla

![AR-S67 · §3.5](capturas/29-s67.png)

*AR-S67 · §3.5*

La pregunta que decide dónde vive una regla es qué clase tiene la información para cumplirla. Si la clase la puede cumplir con sus propios datos, va en la clase: R1, R2, R4 y R5 en Cliente. Si necesita ver a otros objetos, va en quien los coordina, el caso de uso, a través de un puerto: R3 en CargarCliente, con un índice único en la base. La autorización puede ir en el host o en el caso de uso; acá va en el host. Que R3 se verifique en el caso de uso no la hace menos regla del negocio: es la pregunta de juicio de §1.5, «¿deja de ser de toda la empresa?», y la respuesta es no; sigue siendo del negocio, lo que cambia es cómo se la verifica en el código. Information Expert es el patrón de GRASP detrás de la primera rama: cumple una responsabilidad la clase que tiene la información para cumplirla.

### 30. Así quedan las seis reglas en el código

![AR-S63 · §3.5 · §3.6](capturas/30-s63.png)

*AR-S63 · §3.5 · §3.6*

Cada regla va con quien tiene los datos para cumplirla. R1, R2, R4 y R5 las puede cumplir Cliente con sus propios datos: son las validaciones del constructor, la guarda de Modificar y el método DarDeBaja. R3, el DNI único, necesita ver a los demás clientes: la verifica el caso de uso por el puerto, y la base la refuerza con un índice único por si llegan dos cargas al mismo tiempo. R6, la autorización, va en el host, porque así la resuelve ASP.NET Core.

### 31. Las clases se llaman con las palabras del negocio

![AR-S64 · §1.2 · §3.5](capturas/31-s64.png)

*AR-S64 · §1.2 · §3.5*

Las palabras del negocio llegan al código por la tabla de traducción del análisis, que dice de dónde sale cada palabra del sistema y qué deja abierto. Cliente se queda con su nombre: en el código la entidad se llama Cliente. El cliente activo es el que no está dado de baja, algo que confirma contabilidad. El comprobante con impuesto es el recibo, ReciboCompra y sus subtipos. Y usuario no es cliente: es la cuenta para entrar, otra cosa. Un cliente pasa a ser usuario sólo si entra al sistema: son dos cosas distintas, no dos nombres de la misma cosa. Evans va más lejos: propone un solo lenguaje, tomado del negocio, para todos, incluido el código. La definición de cliente activo la confirma contabilidad: es la pregunta abierta P3.

### 32. Boundary, control y entity ya son host, caso de uso y entidad

![AR-S36 · §3.5 · Diagrama 25](capturas/32-s36.png)

*AR-S36 · §3.5 · Diagrama 25*

La entrada de los casos de uso (Proceso Unificado) reparte el caso de uso entre clases de análisis: boundary, control y entity, los estereotipos de la línea de Jacobson (BCE); Martin cita esta propuesta como una de las fuentes de Clean. La boundary modela la interacción con el entorno: el formulario de carga para el administrador, el endpoint para otro sistema. La control coordina un solo caso de uso, CargarCliente. La entity guarda la información y su comportamiento: Cliente, con sus reglas. Las dos boundaries cambian según quién llega; la control y la entity son las mismas. La equivalencia con Clean es casi directa: la boundary es el host, la control es el caso de uso y la entity es la entidad de Domain. Si venís del esquema clásico: la boundary era la vista; la control, un método del service, y la entity, la entidad plana (el puente de §3.8, AR-S39).

### 33. Cada paso del caso de uso es una línea del método

![AR-S62 · §3.5 · §3.6](capturas/33-s62.png)

*AR-S62 · §3.5 · §3.6*

La entrada de los casos de uso (Proceso Unificado): si escribiste casos de uso, cada caso de uso termina siendo una clase, CargarCliente, y sus pasos son las sentencias de su método. El paso 2 lo cumple la entidad al construirse; el paso 3 pregunta por el puerto si el DNI ya existe, y la extensión 3a es la excepción con el mismo mensaje; el paso 4 guarda y el paso 5 devuelve el id para que el host arme la confirmación. La extensión 3a va debajo del paso 3, que es el que la provoca, y corresponde a la excepción con el mismo mensaje. El paso 1 no tiene línea propia: lo hace el host, que arma el comando. Las líneas en gris son la firma del método. Larman lo dice así: «la secuencia de mensajes de un interaction diagram se traduce en una serie de sentencias en las definiciones de los métodos.» Es decir, los mensajes de un diagrama de interacción se vuelven las sentencias de los métodos. Ojo con la palabra: Martin llama use cases a las clases de Application; acá, el caso de uso CargarCliente es esa clase, y CU-01 sigue siendo el relato de Jacobson, que la clase realiza.

### 34. Lo que la carpeta no responde se pregunta, no se inventa

![AR-S68 · §3.5](capturas/34-s68.png)

*AR-S68 · §3.5*

Cuatro preguntas que avisan que el traslado no va bien. Si un criterio no se puede convertir en prueba, no es un criterio: es una intención, y vuelve al capítulo 1 (§1.4). Si el traslado da una clase con veinte métodos, es la señal de que la clase junta responsabilidades de varios casos de uso: es el ClienteService de siempre, el servicio del esquema en capas que hace de todo. Si la historia nombra una pantalla, la pantalla no es una clase del núcleo: es una boundary, un adaptador del host; el núcleo no sabe de pantallas. Y una palabra que nadie definió, como cliente «activo», no se define en el código: se busca en la carpeta (la pregunta abierta P3, la tabla de traducción), y si no está, la pregunta vuelve al análisis.

### 35. En la ficha de traslado, cada campo responde una pregunta

![AR-S66 · §3.5 · Anexo D](capturas/35-s66.png)

*AR-S66 · §3.5 · Anexo D*

La ficha de traslado se llena antes de programar, de arriba abajo, y cada campo responde una pregunta. De qué hoja sale la historia; a qué clase va lo que escribiste, que es el caso de uso, y qué entidades toca; qué clase tiene la información para cumplir cada regla; cómo se prueba cada criterio; qué puertos hacen falta y qué ADR la afecta. El último campo es lo que la carpeta no responde: eso vuelve al análisis a preguntar, no se inventa. Para H1 no quedó ninguna pregunta abierta. Entidades, puertos y ADR no tienen una pregunta propia en el documento; el ADR queda en blanco en el formulario (ADR-____). La historia H1 sale de la hoja 27 de la carpeta y de la ficha de requisito n.º 2 (hoja 22).

### 36. El traslado deja una ficha por historia, antes de programar

![AR-R14 · §3.5 · Anexo D](capturas/36-r14.png)

*AR-R14 · §3.5 · Anexo D*

El traslado deja una ficha por historia en la carpeta del diseño, docs/diseno/traslado, antes de programar. En el ciclo 1, la de H1: se abre con la hoja de H1 (hoja 27), la lista de reglas (hoja 30) y el glosario, y dice adónde va cada pieza; la lámina anterior la recorre campo por campo. El ejemplo lleno de F25 en el documento es otra historia, de otro momento: la ficha de H8, emitir recibo con impuesto, hoja 42 del 28/4, en el ciclo 3, cuando el repositorio ya tiene las pruebas, el despliegue y el código de los ciclos anteriores. Dice: caso de uso EmitirRecibo (Application), con RF6, sólo a un cliente mayorista se le emiten recibos mayoristas; entidades ReciboCompra (abstracta), ReciboMinorista y ReciboMayorista (Domain); reglas → métodos: RF1 y RF2, CalcularImpuesto() en cada subtipo; RF3, la validación de CodigoImportacion en ReciboMayorista; RF4, la validación del importe en ReciboCompra; RF5, el impuesto se calcula y se guarda al emitir; criterios → pruebas: EF1 a EF4, una prueba por criterio, sobre las entidades; puertos: IReciboRepositorio (Application) y su adaptador (Infrastructure); ADR: ADR-0003, la herencia en la base (§5.4). Lo único que agrega H8 es eso: la ficha puede pedir un ADR nuevo. RF son las reglas de facturación y EF los criterios de los recibos.

### 37. Cada clase de H1, en su proyecto, todavía sin código

![AR-R15 · §3.4 · §3.5](capturas/37-r15.png)

*AR-R15 · §3.4 · §3.5*

Así se ve la solución con las clases del ABM de clientes, cada una en su proyecto; el traslado de H1 ubica las suyas, y las demás historias siguen el mismo camino. En Domain, la entidad Cliente y la excepción de las reglas. En Application, un caso de uso por historia, el puerto IClienteRepositorio, el comando y el DTO. En Infrastructure, el contexto de EF Core y el repositorio que cumple el puerto. En los hosts, los endpoints y el componente Clientes.razor, con su Program.cs. Y aparte, las pruebas de la entidad y del caso de uso. Con borde azul, las clases que nombraron las láminas del traslado de H1; punteadas, las que vienen de otras historias (DarDeBajaCliente, ListarClientes y ClienteDto, el objeto que lleva los datos de la lista), el contexto de EF Core (AppDbContext, la puerta a la base) y los Program.cs de cada host, donde se arma todo al arrancar. Las flechas son las referencias entre proyectos: quién conoce a quién.

## IM1 e IM2 Pruebas, dominio y casos de uso: del criterio a la prueba y el núcleo en el repositorio

### 38. Primero la prueba, que falla; después, el código mínimo

![AR-F14 · §3.6 · Diagrama 26](capturas/38-f14.png)

*AR-F14 · §3.6 · Diagrama 26*

Cuarto bloque: se construye desde la prueba. Es TDD (Test-Driven Development): escribir una prueba para la próxima porción de funcionalidad, escribir el código hasta que pase y después mejorar la estructura. De la ficha de traslado sale una prueba por criterio, que primero falla; después, el código mínimo que la hace pasar, en las entidades y los casos de uso; y con las pruebas en verde, se mejora el código. Lo que queda es el núcleo, funcionando y probado, que pasa a las aplicaciones (§3.7, IM4), que lo usan. Si un criterio es vago y no se puede probar, se vuelve al análisis: el criterio está mal escrito (la punteada, 2 → análisis). El núcleo también sigue a la persistencia (IM3), que empieza con el repositorio de §3.6 y sigue en el capítulo 5.

### 39. Dado, Cuando, Entonces se vuelven Arrange, Act, Assert

![AR-S37 · §3.6](capturas/39-s37.png)

*AR-S37 · §3.6*

Los criterios Dado, Cuando, Entonces se vuelven pruebas casi sin traducción: el Dado prepara el estado, el Cuando ejecuta lo que se especifica y el Entonces verifica el resultado. Es el patrón Arrange, Act, Assert. En E2, el Dado es un repositorio falso en memoria con una carga previa del DNI; el Cuando, la segunda carga con el mismo DNI; y el Entonces, que se espere la excepción de la regla. En el código, el Assert envuelve al Act en una sola sentencia. El mensaje «El DNI ya está registrado.» lo arma el caso de uso; esta prueba no lo compara, y se le podría agregar.

### 40. Cada criterio, una prueba; ninguna necesita levantar un host

![AR-R16 · §3.6 · Anexo D](capturas/40-r16.png)

*AR-R16 · §3.6 · Anexo D*

Primero la prueba: el 1/4, en el ciclo 1, aparecen la carpeta docs/diseno/pruebas, con el plan de pruebas de H1 (formulario F26, hoja 39), y la carpeta tests del código, con ClienteTests y CargarClienteTests. Lo demás del repositorio (la solución, src/, el análisis, el proceso y las decisiones) ya estaba. El plan dice qué prueba cumple cada criterio, de E1 a E4, y en qué orden: primero fallan; después, el código mínimo que las hace pasar. Cada criterio prueba una regla: E2, el DNI repetido, prueba R3; E3, el DNI con letras, R1; E4, el nombre vacío, R2. Cada criterio de aceptación termina en una prueba, y ninguna necesita levantar un host. La prueba de E3 construye la entidad sola, sin base y sin host: es el método Dni_con_letras_se_rechaza de ClienteTests, marcada con [Fact].

### 41. El núcleo ya tiene código; Application no sabe de la base

![AR-R17 · §3.6 · Anexo D](capturas/41-r17.png)

*AR-R17 · §3.6 · Anexo D*

Con las pruebas que fallan, se escribe el código mínimo que las hace pasar: la entidad Cliente, que protege sus reglas, en Domain; el puerto y un caso de uso por clase en Application, cada uno con su caso de uso o su historia del análisis en un comentario; y el repositorio que implementa el puerto con EF Core en Infrastructure. Application no sabe nada de EF Core, de HTTP ni de Blazor: lo único que necesita de afuera es IClienteRepositorio, que recibe por el constructor. Lo que queda es el núcleo, funcionando y probado. En el ABM completo, Cliente también tiene Modificar(string nombre, string? telefono, string? email), y Application, DarDeBajaCliente, el caso de uso de H3, dar de baja a un cliente.

## IM4 Las aplicaciones: dos hosts sobre el mismo núcleo

### 42. El mismo núcleo sirve a otros programas y a las personas

![AR-F15 · §3.7 · Diagrama 27](capturas/42-f15.png)

*AR-F15 · §3.7 · Diagrama 27*

Último paso del capítulo: el núcleo funciona, pero nadie lo usa todavía. Este paso construye las aplicaciones que lo usan: una API, para otros programas, y la herramienta de administración, para las personas. La API es REST: el host traduce HTTP a comandos y resultados a respuestas HTTP. La herramienta de administración es una web hecha con Blazor (Blazor Interactive Server). Las dos comparten el mismo núcleo; sólo cambia el adaptador de entrada. Lo construido, usable de punta a punta, se muestra en la revisión del ciclo (§2.3; en el mapa, EN1 y EN2), y el capítulo 4 decide cómo se despliegan las dos aplicaciones (DI4).

### 43. Venga de la API o de la web, el caso de uso hace lo mismo

![AR-S38 · §3.7 · Diagrama 28](capturas/43-s38.png)

*AR-S38 · §3.7 · Diagrama 28*

El recorrido de la carga de un cliente por las capas, desde la API: el endpoint traduce el POST en un comando y llama al caso de uso; el caso de uso crea el Cliente, que valida R1 y R2, pregunta al repositorio por el DNI para R3 y lo agrega; el repositorio habla con la base. El caso de uso devuelve el id y el endpoint responde 201 Created. Entre la API y Blazor sólo cambia el adaptador de entrada: el componente hace el mismo trabajo que el endpoint.

### 44. El endpoint y el componente hacen el mismo trabajo

![AR-R18 · §3.7](capturas/44-r18.png)

*AR-R18 · §3.7*

Las aplicaciones completan lo que el esqueleto dejó sin contenido en los hosts: los endpoints y el composition root en el Program.cs de cada uno, y agregan el componente Clientes.razor. El endpoint y el componente hacen el mismo trabajo: arman el comando, llaman a CargarCliente y muestran el resultado o el mensaje de la regla; las líneas del mismo color se corresponden. Ninguno tiene reglas propias: la autorización de R6 se aplica en el borde, y los errores llegan como ReglaDeNegocioException desde el núcleo. En el código del documento, la respuesta Created corresponde a E1, la carga válida, y el catch a E2, E3 y E4, los rechazos. El Diagrama 47 no le pone fecha a IM4; las rutas completas son Distribuidora.Api/Program.cs y Distribuidora.Web/Components/Pages/Clientes.razor.

## Un puente: si venís del esquema entidad–DAO–servicio–controlador

### 45. En capas todo apunta a la base; en Clean, a Domain

![AR-S39 · §3.8 · Diagramas 29 y 30](capturas/45-s39.png)

*AR-S39 · §3.8 · Diagramas 29 y 30*

Un puente para quien programa con el esquema clásico. Las piezas son casi las mismas; cambia hacia dónde apuntan las dependencias: en el esquema en capas, todo termina apuntando a la base; en Clean, todo apunta a Domain, y la base queda en el borde, detrás de Infrastructure. La entidad (en Java, un POJO, un objeto simple con datos) deja de ser una fila: sus datos y sus reglas van a Domain, y las anotaciones del ORM, la herramienta que lleva los objetos a la base, van al mapeo en Infrastructure, que en EF Core se escribe con Fluent API. El servicio deja sus reglas de una sola entidad en Domain y queda como caso de uso, que orquesta y verifica R3. El DAO se parte en dos: la interfaz, el puerto en Application, y la implementación, en Infrastructure. El controlador pasa a ser el endpoint del host, que recibe un comando.

## Clean con rebanadas verticales: el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa

### 46. El mismo cambio, por tipo de archivo y por rebanadas

![AR-S80 · §3.9](capturas/46-s80.png)

*AR-S80 · §3.9*

Por qué existen las rebanadas. Si ordenás sólo por tipo de archivo, un cambio chico, como cargar un cliente, deja una pieza en cada capa: el endpoint en Program.cs, el caso de uso en Application, la entidad en Domain y el repositorio en Infrastructure. Bogard lo describe así: cuando agrega o cambia una funcionalidad, toca muchas capas distintas. Con rebanadas, lo propio de cada caso de uso, su endpoint y su caso de uso, queda junto y con su nombre: el caso de uso, en su carpeta de Application; el endpoint, en su archivo de Api/Clientes; y la entidad y la infraestructura siguen compartidas abajo. Su regla: minimizar el acoplamiento entre rebanadas y maximizarlo dentro de una rebanada.

### 47. Clean fija los proyectos; las rebanadas ordenan sus carpetas

![AR-S81 · §3.9 · §3.2](capturas/47-s81.png)

*AR-S81 · §3.9 · §3.2*

Cómo se combinan, puesto como grilla: son las mismas tres columnas de AR-S80, ahora cruzadas con los proyectos. Las filas son lo que fija Clean: los proyectos, Api y Web, Application, Domain e Infrastructure, los mismos de §3.4, con las mismas referencias y la regla de que las dependencias apuntan hacia adentro (§3.2). Las columnas son las tres rebanadas de clientes: CargarCliente para H1, ListarClientes para H4 y DarDeBajaCliente para H3. Las rebanadas ordenan lo de adentro: en Application, dentro de la carpeta de la funcionalidad, Clientes/, una carpeta por caso de uso, con su comando, su DTO si lo tiene y su caso de uso; y, si querés, también en los hosts: en Api/Clientes/, un endpoint por caso de uso. En Domain y en Infrastructure ninguna rebanada tiene carpeta, porque lo que comparten lo sigue poniendo Clean: la entidad Cliente con sus reglas, en Domain; el puerto IClienteRepositorio, en la carpeta de la funcionalidad de Application, porque lo usan las tres; y ClienteRepositorio, en Infrastructure, que lo implementa. En Api, Program.cs se queda con el grupo y el permiso, la regla R6; en Web, Clientes.razor junta las tres rebanadas y se queda donde está. El árbol entero está en AR-S82, y el puerto que se queda, en AR-S85. Es el árbol de la derecha de §3.9 (AR-S82) puesto en grilla, y la tabla de cómo se combina con Clean. En Domain e Infrastructure ninguna rebanada tiene carpeta propia: lo que comparten va en la franja de abajo.

### 48. Por rebanadas, H1 lleva el mismo nombre en tres lugares

![AR-S82 · §3.9](capturas/48-s82.png)

*AR-S82 · §3.9*

Así queda el ejercicio con Clean y rebanadas. Los proyectos son los mismos de §3.4, con las mismas referencias. Lo que cambia es adentro: Application tiene la carpeta de la funcionalidad, Clientes, con el puerto que usan las tres rebanadas, y una carpeta por caso de uso: CargarCliente para H1, ListarClientes para H4 y DarDeBajaCliente para H3. En Api, cada rebanada tiene su endpoint, y Program.cs se queda con el grupo y el permiso, la regla R6. Las pruebas siguen la misma forma, con el repositorio en memoria en la carpeta de la funcionalidad. H1 lleva el mismo nombre en tres lugares, la carpeta CargarCliente en Application, el archivo CargarClienteEndpoint.cs en Api/Clientes y la carpeta CargarCliente de su prueba en tests: así se la encuentra en cada proyecto. Si otra funcionalidad usa el puerto, como EmitirRecibo en el capítulo 5, el puerto pasa a una carpeta compartida de Application.

### 49. Cada historia, o cada caso de uso, da una rebanada

![AR-S83 · §3.9 · §3.5](capturas/49-s83.png)

*AR-S83 · §3.9 · §3.5*

Cada historia del análisis, o cada caso de uso si seguiste el Proceso Unificado, da una rebanada: es el traslado de §3.5, con una carpeta como destino. El reparto es el de la ficha de traslado; lo nuevo es qué queda dentro de la rebanada y qué fuera. Dentro: H1 va a Clientes/CargarCliente; la regla que mira a otros, R3, el DNI repetido, queda en CargarCliente, por el puerto; y los criterios son sus pruebas, aunque E3 y E4, que prueban reglas de la entidad, van a ClienteTests. Fuera: R1 y R2 viven en la entidad, en Domain, y R6, quién puede, en el host. La ficha de traslado, F25, es el plano de la rebanada: su línea Caso de uso es la carpeta.

### 50. Una regla compartida no se copia: va adonde están sus datos

![AR-S84 · §3.9 · §3.5](capturas/50-s84.png)

*AR-S84 · §3.9 · §3.5*

La primera tensión de combinar Clean con rebanadas: ¿dónde va una regla que comparten varias rebanadas? No se copia en cada una, y una rebanada no llama a otra: va adonde están sus datos, como en §3.5. R2, el nombre obligatorio, vale en la carga, H1, y en la modificación, H2, y Cliente la cumple con sus datos: vive una sola vez, en la entidad. R3, el DNI único, también vale en las dos, pero tiene que mirar a los demás clientes: va al caso de uso, por el puerto. R6, quién puede, vale de H1 a H4 y va al host. Steve Smith lo dice así en su plantilla de un solo proyecto: las rebanadas no dependen unas de otras, y lo que comparten pertenece al dominio. Lo que comparten en el ejercicio: Cliente y sus reglas, en Domain; el puerto, en la carpeta Clientes; ClienteRepositorio, en Infrastructure. Si R2 aparece en dos rebanadas, volviste al servicio gordo de §3.8, partido en carpetas.

### 51. Saltear el repositorio cuesta probar contra una base real

![AR-S85 · §3.9 · §3.6](capturas/51-s85.png)

*AR-S85 · §3.9 · §3.6*

La segunda tensión: ¿una rebanada puede saltear una capa? La plantilla de Jason Taylor no tiene repositorio, y su ADR anota el costo: las pruebas funcionales tienen que correr contra una base real. Es la consecuencia del primer error típico de §3.1, la regla que vuelve a depender de la base, pero elegida a sabiendas y anotada; el mismo ADR aclara que, si se combina Clean con DDD, el repositorio vuelve a ser la elección. En el ejercicio, el puerto IClienteRepositorio se queda, porque es lo que deja probar R3 con un repositorio en memoria, sin base (§3.6). Y un límite que pone Bogard: si el equipo no se da cuenta de cuándo un servicio hace demasiado y hay que llevar la lógica al dominio, este estilo probablemente no sea para él.

## Qué preguntás en cada paso y qué entregás a los capítulos 4 y 5

### 52. Cada paso tiene sus preguntas, y todas apuntan a no inventar

![AR-S65 · §3.3 a §3.7](capturas/52-s65.png)

*AR-S65 · §3.3 a §3.7*

Cada paso del capítulo tiene sus preguntas, y todas apuntan a no inventar. Al decidir la arquitectura, qué requisito pide cada decisión. Al armar el esqueleto, si un proyecto puede conocer a otro y si el nombre dice de qué negocio se trata. Al trasladar, de qué hoja sale cada cosa, qué clase tiene la información para cumplir cada regla y cómo se prueba cada criterio. Al probar, qué criterio prueba cada prueba y si falló antes del código. Y con las aplicaciones, si quien la va a usar puede hacerlo sin ayuda.

### 53. El capítulo 3 entrega seis cosas, cada una en su carpeta

![AR-R19 · capítulo 3 · Anexo D](capturas/53-r19.png)

*AR-R19 · capítulo 3 · Anexo D*

Al cerrar el capítulo, el repositorio tiene la solución con sus cinco proyectos y las pruebas, las decisiones de arquitectura y la carpeta del diseño. Eso es lo que se entrega: los ADR 0001 y 0002 con la lista de los pendientes, el esqueleto, la tabla de traslado de cada historia, el núcleo con sus pruebas y dos hosts sobre el mismo núcleo. El capítulo 4 decide si los hosts se quedan así, y el capítulo 5 mapea las entidades a la base: Cliente, Rol, Domicilio y ReciboCompra. En el repositorio quedan, además, los ADR 0001-clean-architecture.md y 0002-cola-de-trabajos.md, el plan de pruebas en docs/diseno/pruebas y las carpetas del análisis y del proceso.
