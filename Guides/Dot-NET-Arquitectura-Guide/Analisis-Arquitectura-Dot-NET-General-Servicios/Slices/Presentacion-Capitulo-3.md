# Presentación del capítulo 3: del requisito al código

Las láminas del capítulo 3 del [análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 36 y cuentan cuatro cosas a la vez:

- **El tema.** Antes de los pasos, los fundamentos: de las capas a Clean, el puerto, la inversión de dependencias y la regla de dependencias (AR-S31, AR-S69 y AR-S32). Después, cada paso del diseño y el código, de DI1 a IM4, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (los slices AR-S30 a AR-S39) y, en el traslado, las nuevas de los mapas y las preguntas (AR-S60 a AR-S68).
- **Cómo queda el proyecto, y cómo se ve.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve: el formulario lleno del [Anexo D](../Anexo-D-Formularios-Y-Repositorio.md) o un fragmento textual del código del documento. Se ve crecer la solución: el esqueleto vacío, las clases ubicadas por el traslado, las pruebas, el núcleo y las aplicaciones (AR-R11 a AR-R19).
- **Las preguntas para crear las clases.** Un recorrido de preguntas, con el ejemplo de H1 al lado: la ficha de traslado campo por campo, dónde va cada regla, las preguntas de juicio y las preguntas de cada paso (AR-S65 a AR-S68).
- **Los mapas conceptuales.** Cómo se traduce cada elemento del análisis al código: la historia al caso de uso, el caso de uso a la clase, la regla al método, la palabra del negocio al nombre de la clase, el criterio a la prueba, el ASR al ADR y *boundary*, *control* y *entity* a Clean (AR-S33, AR-S35 a AR-S37 y AR-S60 a AR-S64).

**Descargas:** [PDF](Presentacion-Capitulo-3.pdf) · [PowerPoint](Presentacion-Capitulo-3.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Presentacion-Capitulo-3/fuente/`](Presentacion-Capitulo-3/fuente/). [`Generadores/capturar_presentacion.py`](Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento; las relaciones que el documento marca como Opinión, y las pocas que son lectura de la presentación, lo dicen en la leyenda. El estado y las reglas de las piezas están en el [LEEME](LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 4: la portada, el recorrido completo, el mapa del capítulo y el proyecto al llegar al diseño |
| Antes de los pasos | 5 a 7: el puerto, la inyección y la inversión, y la regla de dependencias |
| DI1 Decidir la arquitectura | 8 a 10 |
| DI2 El esqueleto | 11 a 13 |
| DI3 El traslado | 14 a 26: los mapas, las preguntas y dónde vive cada clase |
| IM1 e IM2 Pruebas, dominio y casos de uso | 27 a 30 |
| IM4 Las aplicaciones | 31 a 33 |
| Un puente | 34: si venís del esquema entidad–DAO–servicio–controlador |
| Cierre | 35 y 36: qué preguntás en cada paso y qué entregás a los capítulos 4 y 5 |

## El recorrido completo, el mapa del capítulo 3 y el proyecto al llegar al diseño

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

En este tramo cambiás de sombrero: diseñás y construís. Llegás con las carpetas del análisis y del proceso, y eso es lo que evita inventar. Antes de los pasos, dos fundamentos: de las capas a Clean y la regla de dependencias. Después, cinco pasos, de decidir la arquitectura a las aplicaciones, y un puente para quien viene del esquema clásico. El despliegue y la persistencia quedan para los capítulos 4 y 5.

### 4. El proyecto al llegar al diseño

![AR-R11 · Anexo D](Presentacion-Capitulo-3/04-r11.png)

*AR-R11 · Anexo D*

Al empezar el diseño, el repositorio tiene la carpeta del análisis y la del proceso: la lista de trabajo y el plan del primer ciclo. Todavía no hay código: la solución y sus proyectos se crean en este capítulo. El plan del ciclo 1 ya nombra lo que viene: crear la solución, las pruebas de E1 a E4 que fallan, la entidad Cliente con R1 y R2, el caso de uso CargarCliente con su puerto, el endpoint sólo para administración y el componente Clientes.razor.

## Antes de los pasos: de las capas a Clean, el puerto y la regla de dependencias

### 5. Los dos lados del hexágono en el ABM

![AR-S31 · §3.1 · Diagrama 18](Presentacion-Capitulo-3/05-s31.png)

*AR-S31 · §3.1 · Diagrama 18*

La idea central de §3.1 es el puerto: una interfaz con la que el núcleo dice qué necesita, sin saber quién se lo da. Del lado que maneja están el endpoint, el componente y la prueba, que llaman a los casos de uso, el puerto de entrada. Del lado manejado, ClienteRepositorio, el adaptador con EF Core, implementa IClienteRepositorio, el puerto de salida que define Application.

### 6. La misma inyección, con la interfaz en dos lugares

![AR-S69 · §3.1 · Diagrama 19](Presentacion-Capitulo-3/06-s69.png)

*AR-S69 · §3.1 · Diagrama 19*

Inyección de dependencias no es lo mismo que inversión de dependencias: en el esquema en capas también se inyectaba el DAO. La diferencia está en dónde vive la interfaz. Con la interfaz en la DAL, el servicio sigue referenciando a la DAL para compilar; con la interfaz en Application, la referencia se da vuelta y Application no sabe que existe una base. Schuchert lo resume: la DI es el cableado, la IoC es la dirección y el DIP es la forma.

### 7. La regla que ordena todo

![AR-S32 · §3.2 · Diagrama 20](Presentacion-Capitulo-3/07-s32.png)

*AR-S32 · §3.2 · Diagrama 20*

Clean Architecture se sostiene en una sola regla: las dependencias del código apuntan hacia adentro, hacia las reglas del negocio. En el ABM, en el centro están Cliente y sus reglas; alrededor, los casos de uso; después, los adaptadores, como los endpoints, los componentes y el repositorio; y afuera, ASP.NET Core, Blazor, EF Core y SQL Server. Martin la llama Dependency Rule.

## DI1 Decidir la arquitectura (ADR): el flujo, la cadena historia → ASR → ADR y lo que deja en el proyecto

### 8. DI1 · Decidir la arquitectura (ADR)

![AR-F11 · §3.3 · Diagrama 21](Presentacion-Capitulo-3/08-f11.png)

*AR-F11 · §3.3 · Diagrama 21*

Primer paso del diseño: decidir la arquitectura y dejarla escrita con su porqué. Se parte de los requisitos que pesan en la arquitectura, que el análisis separó en el paso 6; se ven las opciones con sus consecuencias, se decide, y queda un ADR por decisión. No todas se toman al principio: una decisión nueva que aparece más adelante también se registra. Cada ADR va al esqueleto, que pone en práctica el ADR-0001, y a la lista de trabajo si pide o precisa un ítem técnico.

### 9. El orden es historia → ASR → ADR

![AR-S33 · §3.3](Presentacion-Capitulo-3/09-s33.png)

*AR-S33 · §3.3*

El ASR no es un documento que se escribe después del ADR: es un requisito que ya existe, muchas veces un criterio de la historia, y que se reconoce como significativo para la arquitectura. Ese reconocimiento dispara la decisión, y el ADR la registra. En el ejercicio hay dos cadenas: el volumen de la planilla lleva a la cola de trabajos del ADR-0002, y las dos aplicaciones que comparten clientes y reglas llevan a Clean Architecture, el ADR-0001, que el esqueleto pone en práctica.

### 10. El proyecto después de decidir la arquitectura

![AR-R12 · §3.3 · Anexo D](Presentacion-Capitulo-3/10-r12.png)

*AR-R12 · §3.3 · Anexo D*

Decidir la arquitectura deja la carpeta docs/decisiones con su primer ADR, el 0001, en la hoja 38 del 1/4. Tiene la forma de Nygard: el estado, el contexto con las fuerzas en juego, la decisión y todas sus consecuencias, no sólo las positivas. Lo pide el requisito de las dos aplicaciones que comparten clientes y reglas, y deja abierto cómo se reparten los hosts, que es el ADR-0004 del capítulo 4.

## DI2 El esqueleto: los proyectos, sus referencias y la solución vacía

### 11. DI2 · El esqueleto del proyecto

![AR-F12 · §3.4 · Diagrama 22](Presentacion-Capitulo-3/11-f12.png)

*AR-F12 · §3.4 · Diagrama 22*

Segundo paso: el esqueleto. Con la arquitectura decidida, se arma la estructura del código: qué proyectos tiene la solución, quién referencia a quién y dónde se arma todo al arrancar. Lo que queda es la solución creada en el repositorio, vacía pero con la forma correcta. Si al armarla aparece una duda que el ADR no responde, se vuelve al paso anterior; si no, va al traslado y a las pruebas.

### 12. Referencias entre proyectos

![AR-S34 · §3.4 · Diagrama 23](Presentacion-Capitulo-3/12-s34.png)

*AR-S34 · §3.4 · Diagrama 23*

La solución Distribuidora.sln tiene cinco proyectos, y las referencias apuntan hacia adentro: los hosts conocen a Application; Application, a Domain; Domain no conoce a nadie. Infrastructure también apunta a Application, porque implementa sus puertos. El host sí referencia a Infrastructure, pero sólo en el composition root, que en .NET es Program.cs.

### 13. El proyecto después del esqueleto

![AR-R13 · §3.4 · Anexo D](Presentacion-Capitulo-3/13-r13.png)

*AR-R13 · §3.4 · Anexo D*

El esqueleto agrega la solución y sus cinco proyectos, al lado de las carpetas docs del análisis y del proceso. Cada proyecto tiene su papel: Domain, las entidades y las reglas de toda la empresa; Application, los casos de uso, los puertos y los DTO; Infrastructure, EF Core y los repositorios; Api y Web, los dos hosts. Todavía no hay clases: la solución compila vacía, y el paso está listo cuando las referencias apuntan hacia adentro.

## DI3 El traslado: los mapas de cada elemento del análisis al código, las preguntas para crear las clases y dónde vive cada clase

### 14. DI3 · El traslado: de los requisitos a clases

![AR-F13 · §3.5 · Diagrama 24](Presentacion-Capitulo-3/14-f13.png)

*AR-F13 · §3.5 · Diagrama 24*

Tercer paso, la pregunta central del documento: cómo pasa lo que escribiste en el análisis a clases, métodos y pruebas. Trasladar es asignar responsabilidades: decidir qué clase sabe qué y qué clase hace qué. Cada regla va a la clase que tiene los datos, cada historia o caso de uso a un caso de uso del código y cada criterio a una prueba; todo queda en una ficha de traslado por historia. Si la carpeta no responde algo, se vuelve al análisis a preguntar: no se inventa.

### 15. Trasladar es asignar responsabilidades

![AR-S60 · §3.5](Presentacion-Capitulo-3/15-s60.png)

*AR-S60 · §3.5*

El mapa del traslado, de un vistazo. A la izquierda, lo que tiene la carpeta del análisis; a la derecha, dónde termina en la solución. Cada historia, o cada caso de uso si seguiste el Proceso Unificado, es una clase de caso de uso en Application. Cada regla vive una sola vez, en la entidad, salvo la que necesita ver a otros objetos, que va al caso de uso a través de un puerto. La autorización, R6, va en el host (AR-S63). El glosario le da el nombre a la entidad, cada criterio es una prueba y el ASR obliga a una decisión de arquitectura, que queda en un ADR.

### 16. Cada pieza de lo que escribiste tiene un destino

![AR-S35 · §3.5](Presentacion-Capitulo-3/16-s35.png)

*AR-S35 · §3.5*

La tabla central del traslado, con la historia H1. La historia va a Application como el caso de uso CargarCliente; sus datos, a las propiedades de Cliente y a los campos del comando; y el «para que pueda pedir por internet» no va al código: es el valor, que justifica la historia y su lugar en el backlog. Cada criterio es una prueba, las reglas de la entidad van a Domain, la del DNI único al caso de uso con la ayuda de la base, la autorización al host y el ASR de H5 a la cola de trabajos del ADR-0002.

### 17. La historia H1, ¿en qué clase termina?

![AR-S61 · §3.5 · §3.6](Presentacion-Capitulo-3/17-s61.png)

*AR-S61 · §3.5 · §3.6*

La oración de la historia se parte y cada parte va a su lugar. «Quiero cargar un cliente nuevo» es el caso de uso CargarCliente, una clase de Application con su método EjecutarAsync. Los datos, el DNI, el nombre, el teléfono y el email, son los campos del comando CargarClienteComando y las propiedades de la entidad Cliente. El «para que pueda pedir por internet» no va al código: es el valor, que justifica la historia y su lugar en el backlog.

### 18. Cada regla, a la clase que tiene los datos

![AR-S63 · §3.5 · §3.6](Presentacion-Capitulo-3/18-s63.png)

*AR-S63 · §3.5 · §3.6*

Cada regla va con quien tiene los datos para cumplirla. R1, R2, R4 y R5 las puede cumplir Cliente con sus propios datos: son las validaciones del constructor, la guarda de Modificar y el método DarDeBaja. R3, el DNI único, necesita ver a los demás clientes: la verifica el caso de uso por el puerto, y la base la refuerza con un índice único por si llegan dos cargas al mismo tiempo. R6, la autorización, va en el host, porque así la resuelve ASP.NET Core.

### 19. De las palabras del negocio a las del sistema

![AR-S64 · §1.2 · §3.5](Presentacion-Capitulo-3/19-s64.png)

*AR-S64 · §1.2 · §3.5*

Las palabras del negocio llegan al código por la tabla de traducción del análisis, que dice de dónde sale cada palabra del sistema y qué deja abierto. Cliente se queda con su nombre: en el código la entidad se llama Cliente. El cliente activo es el que no está dado de baja, algo que confirma contabilidad. El comprobante con impuesto es el recibo, ReciboCompra y sus subtipos. Y usuario no es cliente: es la cuenta para entrar, otra cosa. Evans propone un solo lenguaje, tomado del negocio, para todos, incluido el código.

### 20. Las clases de análisis en la carga de un cliente

![AR-S36 · §3.5 · Diagrama 25](Presentacion-Capitulo-3/20-s36.png)

*AR-S36 · §3.5 · Diagrama 25*

El camino del Proceso Unificado reparte el caso de uso entre clases de análisis. La boundary modela la interacción con el entorno: el formulario de carga para el administrador, el endpoint para otro sistema. La control coordina un solo caso de uso, CargarCliente. La entity guarda la información y su comportamiento: Cliente, con sus reglas. La equivalencia con Clean es casi directa: la boundary es el host, la control es el caso de uso y la entity es la entidad de Domain.

### 21. El camino del Proceso Unificado

![AR-S62 · §3.5 · §3.6](Presentacion-Capitulo-3/21-s62.png)

*AR-S62 · §3.5 · §3.6*

Si escribiste casos de uso, cada caso de uso termina siendo una clase, CargarCliente, y sus pasos son las sentencias de su método. El paso 2 lo cumple la entidad al construirse; el paso 3 pregunta por el puerto si el DNI ya existe, y la extensión 3a es la excepción con el mismo mensaje; el paso 4 guarda y el paso 5 devuelve el id para que el host arme la confirmación. Larman lo dice así: los mensajes de un diagrama de interacción se vuelven las sentencias de los métodos.

### 22. Si una regla la puede verificar la entidad sola, ¿dónde va?

![AR-S67 · §3.5](Presentacion-Capitulo-3/22-s67.png)

*AR-S67 · §3.5*

La pregunta que decide dónde vive una regla es qué clase tiene la información para cumplirla. Si la clase la puede cumplir con sus propios datos, va en la clase: R1, R2, R4 y R5 en Cliente. Si necesita ver a otros objetos, va en quien los coordina, el caso de uso, a través de un puerto: R3 en CargarCliente, con un índice único en la base. La autorización puede ir en el host o en el caso de uso; acá va en el host. Que R3 se verifique en el caso de uso no la hace menos regla del negocio.

### 23. Preguntas de juicio

![AR-S68 · §3.5](Presentacion-Capitulo-3/23-s68.png)

*AR-S68 · §3.5*

Cuatro preguntas que avisan que el traslado no va bien. Un criterio que no se puede probar todavía es una intención, y vuelve al capítulo 1. Una clase con veinte métodos junta varios casos de uso: es el ClienteService de siempre. Una pantalla no es una clase del núcleo, sino una boundary del host. Y una palabra que nadie definió, como cliente activo, no se define en el código: se busca en la carpeta, y si no está, vuelve al análisis.

### 24. La ficha de traslado de cada historia

![AR-S66 · §3.5 · Anexo D](Presentacion-Capitulo-3/24-s66.png)

*AR-S66 · §3.5 · Anexo D*

La ficha de traslado se llena antes de programar, de arriba abajo, y cada campo responde una pregunta. De qué hoja sale la historia; a qué clase va lo que escribiste, que es el caso de uso, y qué entidades toca; qué clase tiene la información para cumplir cada regla; cómo se prueba cada criterio; qué puertos hacen falta y qué ADR la afecta. El último campo es lo que la carpeta no responde: eso vuelve al análisis a preguntar, no se inventa. Para H1 no quedó ninguna pregunta abierta.

### 25. El proyecto después del traslado

![AR-R14 · §3.5 · Anexo D](Presentacion-Capitulo-3/25-r14.png)

*AR-R14 · §3.5 · Anexo D*

El traslado deja una ficha por historia en docs/diseno/traslado, antes de programar. La del ejemplo es la de H8, el recibo con impuesto, hoja 42 del 28/4, en el ciclo 3: por eso el repositorio ya tiene las pruebas, el despliegue y el código de los ciclos anteriores. La ficha dice el caso de uso, las entidades, qué método cumple cada regla, qué prueba cumple cada criterio, los puertos y el ADR que la afecta.

### 26. Dónde vive cada clase

![AR-R15 · §3.4 · §3.5](Presentacion-Capitulo-3/26-r15.png)

*AR-R15 · §3.4 · §3.5*

Así se ve la solución con las clases del ABM de clientes, cada una en su proyecto; el traslado de H1 ubica las suyas, y las demás historias siguen el mismo camino. En Domain, la entidad Cliente y la excepción de las reglas. En Application, un caso de uso por historia, el puerto IClienteRepositorio, el comando y el DTO. En Infrastructure, el contexto de EF Core y el repositorio que cumple el puerto. En los hosts, los endpoints y el componente Clientes.razor, con su Program.cs. Y aparte, las pruebas de la entidad y del caso de uso.

## IM1 e IM2 Pruebas, dominio y casos de uso: del criterio a la prueba y el núcleo en el repositorio

### 27. IM1 e IM2 · Pruebas, dominio y casos de uso

![AR-F14 · §3.6 · Diagrama 26](Presentacion-Capitulo-3/27-f14.png)

*AR-F14 · §3.6 · Diagrama 26*

Cuarto bloque: se construye desde la prueba. De la ficha de traslado sale una prueba por criterio, que primero falla; después, el código mínimo que la hace pasar, en las entidades y los casos de uso; y con las pruebas en verde, se mejora el código. Lo que queda es el núcleo, funcionando y probado. Si un criterio es vago y no se puede probar, se vuelve al análisis: el criterio está mal escrito.

### 28. E2 como prueba

![AR-S37 · §3.6](Presentacion-Capitulo-3/28-s37.png)

*AR-S37 · §3.6*

Los criterios Dado, Cuando, Entonces se vuelven pruebas casi sin traducción: el Dado prepara el estado, el Cuando ejecuta lo que se especifica y el Entonces verifica el resultado. Es el patrón Arrange, Act, Assert. En E2, el Dado es un repositorio falso en memoria con una carga previa del DNI; el Cuando, la segunda carga con el mismo DNI; y el Entonces, que se espere la excepción de la regla. En el código, el Assert envuelve al Act en una sola sentencia.

### 29. El proyecto después de las pruebas

![AR-R16 · §3.6 · Anexo D](Presentacion-Capitulo-3/29-r16.png)

*AR-R16 · §3.6 · Anexo D*

Primero la prueba: el 1/4, en el ciclo 1, aparecen la carpeta docs/diseno/pruebas, con el plan de pruebas de H1 en la hoja 39, y la carpeta tests del código. El plan dice qué prueba cumple cada criterio, de E1 a E4, y en qué orden: primero fallan; después, el código mínimo que las hace pasar. La prueba de E3 prueba la entidad sola, sin base y sin host.

### 30. El proyecto después del dominio y los casos de uso

![AR-R17 · §3.6 · Anexo D](Presentacion-Capitulo-3/30-r17.png)

*AR-R17 · §3.6 · Anexo D*

Con las pruebas que fallan, se escribe el código mínimo que las hace pasar: la entidad Cliente, que protege sus reglas, en Domain; el puerto y un caso de uso por clase en Application, cada uno con su caso de uso o su historia del análisis en un comentario; y el repositorio que implementa el puerto con EF Core en Infrastructure. Application no sabe nada de EF Core, de HTTP ni de Blazor. Lo que queda es el núcleo, funcionando y probado.

## IM4 Las aplicaciones: dos hosts sobre el mismo núcleo

### 31. IM4 · Las aplicaciones: API y administración

![AR-F15 · §3.7 · Diagrama 27](Presentacion-Capitulo-3/31-f15.png)

*AR-F15 · §3.7 · Diagrama 27*

Último paso del capítulo: el núcleo funciona, pero nadie lo usa todavía. Este paso construye las aplicaciones que lo usan: una API, para otros programas, y la herramienta de administración en Blazor, para las personas. Las dos comparten el mismo núcleo; sólo cambia el adaptador de entrada. Lo construido, usable de punta a punta, se muestra en la revisión del ciclo, y el capítulo 4 decide cómo se despliegan las dos aplicaciones.

### 32. Mismas capas, dos hosts

![AR-S38 · §3.7 · Diagrama 28](Presentacion-Capitulo-3/32-s38.png)

*AR-S38 · §3.7 · Diagrama 28*

El recorrido de la carga de un cliente por las capas, desde la API: el endpoint traduce el POST en un comando y llama al caso de uso; el caso de uso crea el Cliente, que valida R1 y R2, pregunta al repositorio por el DNI para R3 y lo agrega; el repositorio habla con la base. El caso de uso devuelve el id y el endpoint responde 201 Created. Entre la API y Blazor sólo cambia el adaptador de entrada: el componente hace el mismo trabajo que el endpoint.

### 33. El proyecto después de las aplicaciones

![AR-R18 · §3.7](Presentacion-Capitulo-3/33-r18.png)

*AR-R18 · §3.7*

Las aplicaciones completan lo que el esqueleto dejó sin contenido en los hosts: los endpoints y el composition root en el Program.cs de cada uno, y agregan el componente Clientes.razor. El endpoint y el componente hacen el mismo trabajo: arman el comando, llaman a CargarCliente y muestran el resultado o el mensaje de la regla. Ninguno tiene reglas propias: la autorización de R6 se aplica en el borde, y los errores de E2 a E4 llegan como ReglaDeNegocioException desde el núcleo.

## Un puente: si venís del esquema entidad–DAO–servicio–controlador

### 34. Cada pieza del esquema clásico y su lugar en Clean

![AR-S39 · §3.8 · Diagramas 29 y 30](Presentacion-Capitulo-3/34-s39.png)

*AR-S39 · §3.8 · Diagramas 29 y 30*

Un puente para quien programa con el esquema clásico. Las piezas son casi las mismas; cambia hacia dónde apuntan las dependencias. La entidad deja de ser una fila: sus datos y sus reglas van a Domain, y las anotaciones del ORM, al mapeo en Infrastructure. El DAO se parte en dos: la interfaz, el puerto en Application, y la implementación, en Infrastructure. El servicio deja sus reglas de una sola entidad en Domain y queda como caso de uso, que orquesta y verifica R3. El controlador pasa a ser el endpoint del host, que recibe un comando.

## Qué preguntás en cada paso y qué entregás a los capítulos 4 y 5

### 35. Qué preguntás

![AR-S65 · §3.3 a §3.7](Presentacion-Capitulo-3/35-s65.png)

*AR-S65 · §3.3 a §3.7*

Cada paso del capítulo tiene sus preguntas, y todas apuntan a no inventar. Al decidir la arquitectura, qué requisito pide cada decisión. Al armar el esqueleto, si un proyecto puede conocer a otro y si el nombre dice de qué negocio se trata. Al trasladar, de qué hoja sale cada cosa, qué clase tiene la información para cumplir cada regla y cómo se prueba cada criterio. Al probar, qué criterio prueba cada prueba y si falló antes del código. Y con las aplicaciones, si quien la va a usar puede hacerlo sin ayuda.

### 36. Qué entregás a los capítulos 4 y 5

![AR-R19 · capítulo 3 · Anexo D](Presentacion-Capitulo-3/36-r19.png)

*AR-R19 · capítulo 3 · Anexo D*

Al cerrar el capítulo, el repositorio tiene la solución con sus cinco proyectos y las pruebas, las decisiones de arquitectura y la carpeta del diseño. Eso es lo que se entrega: los ADR 0001 y 0002 con la lista de los pendientes, el esqueleto, la tabla de traslado de cada historia, el núcleo con sus pruebas y dos hosts sobre el mismo núcleo. El capítulo 4 decide si los hosts se quedan así, y el capítulo 5 mapea las entidades a la base.
