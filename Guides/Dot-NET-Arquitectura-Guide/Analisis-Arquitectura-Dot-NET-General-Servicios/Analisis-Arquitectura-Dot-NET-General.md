# De la conversación con el cliente al código: análisis, proceso y arquitectura en .NET

> Borrador v0.28 · 31/12/2026 · el ejemplo 2 de la migración, sobre un cambio que el ejercicio tiene: el tipo de cliente pasa a obligatorio en tres pasos (§5.9, D-71); *expand/contract* con los tres pasos en todo el documento (§4.5.1)
> Un recorrido con un solo ejercicio, el portal de una distribuidora: desde lo que cuenta el cliente hasta el código, con Clean Architecture y Entity Framework Core.

## Índice

- [Introducción: por dónde empezar](#introducción-por-dónde-empezar)
  - [I.1 Para quién es y qué vas a lograr](#i1-para-quién-es-y-qué-vas-a-lograr)
  - [I.2 El ejercicio: el portal de una distribuidora](#i2-el-ejercicio-el-portal-de-una-distribuidora)
  - [I.3 El mapa: de la conversación a la pieza de software](#i3-el-mapa-de-la-conversación-a-la-pieza-de-software)
  - [I.4 Cómo leer cada capítulo](#i4-cómo-leer-cada-capítulo)
- [Capítulo 1. Análisis: de la necesidad al requisito](#capítulo-1-análisis-de-la-necesidad-al-requisito)
  - [1.1 Escuchar: ¿quién más tiene algo que decir? (paso de análisis AN1)](#11-escuchar-quién-más-tiene-algo-que-decir-paso-de-análisis-an1)
  - [1.2 Necesidad, solución y requisito (paso de análisis AN2)](#12-necesidad-solución-y-requisito-paso-de-análisis-an2)
  - [1.3 Elegir el camino (paso de análisis AN3)](#13-elegir-el-camino-paso-de-análisis-an3)
  - [1.4 Escribir los requisitos (paso de análisis AN4)](#14-escribir-los-requisitos-paso-de-análisis-an4)
  - [1.5 Reglas de negocio (paso de análisis AN5)](#15-reglas-de-negocio-paso-de-análisis-an5)
  - [1.6 Los requisitos que pesan en la arquitectura (paso de análisis AN6)](#16-los-requisitos-que-pesan-en-la-arquitectura-paso-de-análisis-an6)
  - [1.7 Validar con el cliente (paso de análisis AN7)](#17-validar-con-el-cliente-paso-de-análisis-an7)
  - [1.8 Vocabulario de la norma: definiciones para el trabajo del analista](#18-vocabulario-de-la-norma-definiciones-para-el-trabajo-del-analista)
  - [Qué entregás al capítulo 2](#qué-entregás-al-capítulo-2)
  - [Preguntas de repaso del capítulo 1](#preguntas-de-repaso-del-capítulo-1)
- [Capítulo 2. Proceso: del *backlog* al incremento](#capítulo-2-proceso-del-backlog-al-incremento)
  - [2.1 El *Product Backlog* (paso de planificación PL1)](#21-el-product-backlog-paso-de-planificación-pl1)
  - [2.2 El *sprint* (paso de planificación PL2)](#22-el-sprint-paso-de-planificación-pl2)
  - [2.3 Entrega y revisión (pasos de entrega EN1 y EN2)](#23-entrega-y-revisión-pasos-de-entrega-en1-y-en2)
  - [2.4 El *spec*, sumado al camino: GitHub Spec Kit](#24-el-spec-sumado-al-camino-github-spec-kit)
  - [2.5 La bifurcación del Proceso Unificado: el plan de iteración](#25-la-bifurcación-del-proceso-unificado-el-plan-de-iteración)
  - [Qué entregás al capítulo 3](#qué-entregás-al-capítulo-3)
  - [Preguntas de repaso del capítulo 2](#preguntas-de-repaso-del-capítulo-2)
- [Capítulo 3. Del requisito al código](#capítulo-3-del-requisito-al-código)
  - [El recorrido del código: adónde va cada requisito, qué hacés una vez y qué repetís](#el-recorrido-del-código-adónde-va-cada-requisito-qué-hacés-una-vez-y-qué-repetís)
  - [3.1 Hexagonal, Onion y Clean, y qué es un puerto](#31-hexagonal-onion-y-clean-y-qué-es-un-puerto)
  - [3.2 La regla que ordena todo](#32-la-regla-que-ordena-todo)
  - [3.3 Decidir y registrar la arquitectura: el ADR (paso de diseño DI1)](#33-decidir-y-registrar-la-arquitectura-el-adr-paso-de-diseño-di1)
  - [3.4 El esqueleto del proyecto (paso de diseño DI2)](#34-el-esqueleto-del-proyecto-paso-de-diseño-di2)
  - [3.5 El traslado: de los requisitos a clases y métodos (paso de diseño DI3)](#35-el-traslado-de-los-requisitos-a-clases-y-métodos-paso-de-diseño-di3)
  - [3.6 Pruebas, dominio y casos de uso (pasos de implementación IM1 e IM2)](#36-pruebas-dominio-y-casos-de-uso-pasos-de-implementación-im1-e-im2)
  - [3.7 Los hosts: API REST y Blazor (paso de implementación IM4)](#37-los-hosts-api-rest-y-blazor-paso-de-implementación-im4)
  - [3.8 Si venís del esquema entidad–DAO–servicio–controlador](#38-si-venís-del-esquema-entidaddaoserviciocontrolador)
  - [3.9 Clean con rebanadas verticales](#39-clean-con-rebanadas-verticales)
  - [Qué entregás a los capítulos 4 y 5](#qué-entregás-a-los-capítulos-4-y-5)
  - [Preguntas de repaso del capítulo 3](#preguntas-de-repaso-del-capítulo-3)
- [Capítulo 4. Despliegue: núcleo compartido o backend con API](#capítulo-4-despliegue-núcleo-compartido-o-backend-con-api)
  - [La decisión de despliegue (paso de diseño DI4)](#la-decisión-de-despliegue-paso-de-diseño-di4)
  - [4.1 El planteo en una línea](#41-el-planteo-en-una-línea)
  - [4.2 Términos, para no mezclarlos](#42-términos-para-no-mezclarlos)
  - [4.3 Los dos esquemas](#43-los-dos-esquemas)
  - [4.4 Contraste](#44-contraste)
  - [4.5 Los problemas del planteo, uno por uno](#45-los-problemas-del-planteo-uno-por-uno)
  - [4.6 Matices a las conclusiones del planteo original](#46-matices-a-las-conclusiones-del-planteo-original)
  - [4.7 Opinión](#47-opinión)
  - [4.8 Preguntas abiertas](#48-preguntas-abiertas)
  - [Cerrar la decisión de despliegue (paso de diseño DI4)](#cerrar-la-decisión-de-despliegue-paso-de-diseño-di4)
  - [Qué entregás](#qué-entregás)
  - [Preguntas de repaso del capítulo 4](#preguntas-de-repaso-del-capítulo-4)
- [Capítulo 5. Persistencia con Entity Framework Core](#capítulo-5-persistencia-con-entity-framework-core)
  - [La persistencia (paso de implementación IM3)](#la-persistencia-paso-de-implementación-im3)
  - [5.1 Tres formas de mapear](#51-tres-formas-de-mapear)
  - [5.2 Relaciones: uno a uno, uno a muchos y muchos a muchos](#52-relaciones-uno-a-uno-uno-a-muchos-y-muchos-a-muchos)
  - [5.3 Herencia: recibos minoristas y mayoristas](#53-herencia-recibos-minoristas-y-mayoristas)
  - [5.4 Estrategias de mapeo de la herencia: TPH, TPT y TPC](#54-estrategias-de-mapeo-de-la-herencia-tph-tpt-y-tpc)
  - [5.5 Composición](#55-composición)
  - [5.6 Consultas sobre el modelo](#56-consultas-sobre-el-modelo)
  - [5.7 Compilación: del modelo al SQL](#57-compilación-del-modelo-al-sql)
  - [5.8 Generación de scripts](#58-generación-de-scripts)
  - [5.9 Migraciones: cómo evoluciona la base](#59-migraciones-cómo-evoluciona-la-base)
  - [Cerrar la persistencia (paso de implementación IM3)](#cerrar-la-persistencia-paso-de-implementación-im3)
  - [Qué entregás](#qué-entregás-1)
  - [Preguntas de repaso del capítulo 5](#preguntas-de-repaso-del-capítulo-5)
- [Anexo A. Referencias](#anexo-a-referencias)
- [Anexo B. Verificación de fuentes](#anexo-b-verificación-de-fuentes)
- [Anexo C. Índice de diagramas](#anexo-c-índice-de-diagramas)
- [Anexo D. Formularios y repositorio de la carpeta del análisis](Anexo-D-Formularios-Y-Repositorio.md), en un archivo aparte

## Introducción: por dónde empezar

### I.1 Para quién es y qué vas a lograr

Sabés programar y hablás con el cliente. El problema es lo que pasa entre esas dos cosas: el cliente cuenta lo que necesita y no sabés qué hacer con eso. Sabés que existen técnicas para esto: historias de usuario, casos de uso, Scrum, registros de decisiones de arquitectura (ADR), Clean Architecture. Pero las aprendiste en cursos desconectados entre sí, con conceptos vagos, y en la práctica no las usás porque resultan engorrosas.

Este documento es un hilo conductor sobre un problema concreto. Empieza en la conversación con el cliente y termina en el código que funciona. En cada paso dice qué estás haciendo, por qué y qué te llevás para el paso siguiente.

**Ninguna palabra se da por sabida.** Cada término, sigla o código se presenta la primera vez que aparece: primero en palabras simples, después con su nombre técnico y, cuando hace falta, con la definición de la fuente. Si alguno tiene que nombrarse antes de tiempo, el texto dice dónde se explica.

**Qué vas a poder hacer**, según el camino que elijas. Los nombres técnicos de la tabla van entre paréntesis: no hace falta conocerlos todavía, porque cada capítulo los presenta.

| Capítulo | Qué vas a poder hacer | Qué le entregás al capítulo siguiente |
|---|---|---|
| 1. Análisis | Separar lo que el cliente necesita de lo que te pide, escribir historias de usuario con sus criterios de aceptación (o casos de uso), enunciar las reglas del negocio y reconocer los requisitos que pesan en la arquitectura | Historias, reglas y requisitos que pesan en la arquitectura, validados con el cliente |
| 2. Proceso | Armar la lista ordenada de lo que hay que hacer (*Product Backlog*), planificar un ciclo de trabajo (*sprint*) y, si se le suma el *spec*, escribir la especificación de cada funcionalidad | La lista ordenada, el plan del ciclo y el acuerdo de cuándo algo está terminado (*Definition of Done*) |
| 3. Del requisito al código | Registrar cada decisión de arquitectura (ADR), armar el esqueleto del proyecto y trasladar lo que escribiste a clases, métodos y pruebas | Las decisiones registradas y el núcleo del sistema funcionando |
| 4. Despliegue | Decidir en cuántas aplicaciones se reparte el sistema (*hosts*), si se comunican por una API y cómo se la versiona | La decisión de despliegue y el contrato de la API |
| 5. Persistencia | Guardar el modelo en la base de datos con Entity Framework Core y hacer evolucionar la base con migraciones | El modelo guardado en la base |

### I.2 El ejercicio: el portal de una distribuidora

Todo el documento resuelve un mismo encargo. *Es un caso hipotético: la empresa, las personas y las reglas fiscales son inventadas.*

> Una distribuidora vende a comercios minoristas y mayoristas. Su gerente llamó con un pedido corto: «quiero mejorar la administración de las planillas». En la primera reunión, lo cuenta así: «Todos los meses perdemos días con las planillas. Los pedidos nos llegan por teléfono y por mensaje, y los anotamos en una planilla. Hoy hay dos personas de administración autorizadas a cargar a los clientes nuevos y a mantener sus datos al día, en un sistema que tenemos; anda, pero le faltan cosas: lo que se carga ahí, después hay que volver a escribirlo en las planillas. Cada cliente es un comercio chico o un mayorista, y los pedidos se mandan a la dirección de su comercio. A fin de mes, contabilidad arma la planilla de los clientes activos, para facturar, y la carga a mano; siempre hay errores. Cada venta lleva su comprobante con el impuesto, que no es el mismo para un comercio chico que para un mayorista, y eso también se calcula a mano. Queremos que los clientes puedan pedir por internet y que las planillas salgan solas. Más adelante, queremos publicar novedades para los clientes».

La gerente habla de su trabajo, no del sistema: no dice «usuarios», ni «altas», ni «panel». Esas palabras las pone el analista cuando traduce lo que ella cuenta a lo que el sistema tiene que hacer (§1.2). Lo primero que sale de esa traducción es un **ABM** de clientes: altas, bajas y modificaciones; en este caso, también el listado. Y aparece una palabra que el negocio no usa: **usuario**, la cuenta con la que alguien entra al sistema.

**El sistema ya existe, y no es informático** (*planteo de quien escribe el documento; se contrasta abajo con los autores*). El error más grande de un análisis es hablar en términos informáticos y no en los del negocio. La distribuidora ya tiene un sistema: pedidos que llegan por teléfono, dos personas que cargan a los clientes, una planilla que contabilidad arma cada mes, un comprobante con su impuesto. En un sistema manual, el formulario y los procedimientos escritos son el sistema. Lo informático es un medio para que ese sistema funcione mejor, y como todo medio se puede sustituir: el mismo trabajo puede hacerse con papel, con planillas o con un portal. Por eso este documento empieza por el trabajo de la distribuidora y no por sus pantallas.

**Lo que dicen los autores.** Cuatro fuentes llegan, por caminos distintos, a la misma idea:

- **Steven Alter**, desde los sistemas de información, propone dejar de ver el sistema como un artefacto técnico. Para él, un sistema de trabajo es aquel en el que personas o máquinas hacen un trabajo con información, tecnología y otros recursos, para entregar productos o servicios a sus clientes. Las personas son parte del sistema, no sólo usuarias de la tecnología. Y la mayoría de los sistemas de una organización se apoyan en la informática, pero no son sistemas informáticos, porque no tratan de informática [119].
- **El BABOK**, desde el análisis de negocio, define la solución como una forma de satisfacer necesidades en un contexto, sin decir que sea software; y habla de procesos manuales y automatizados [99].
- **Zave y Jackson**, desde la ingeniería de requisitos, piden describir el mundo del cliente como sería sin la máquina y como se espera que sea con ella, sin describir la máquina [117].
- **Evans**, desde el diseño de software, pide que el lenguaje del equipo salga del dominio, no de la técnica [118].

**Opinión: qué cambia para quien lee.** Si el sistema es el trabajo del negocio, el análisis describe primero ese trabajo (cómo trabaja hoy la organización, §1.1) y recién después el software, como la parte que cambia. El software se diseña para el sistema de trabajo; no al revés.

<details>
<summary>Evidencia: el sistema de trabajo y la solución (Alter [119], BABOK [99])</summary>

- Alter, la definición: *"A work system is a system in which human participants and/or machines perform work (processes and activities) using information, technology, and other resources to produce specific products/services for specific internal and/or external customers."* («un sistema de trabajo es un sistema en el que participantes humanos o máquinas hacen un trabajo, con procesos y actividades, usando información, tecnología y otros recursos para producir productos o servicios específicos para clientes internos o externos específicos.»)
- Alter, el cambio de mirada: *"WST replaces the prevailing system-as-technical-artifact perspective with a genuine system perspective for focusing on IT-reliant systems in organizations. That perspective treats human participants (frequently including customers, especially in service situations) as part of the systems that generate business results, not just as users of technology."* («la teoría del sistema de trabajo reemplaza la mirada predominante del sistema como artefacto técnico por una mirada de sistema genuina sobre los sistemas de las organizaciones que se apoyan en la informática. Esa mirada trata a los participantes humanos, que con frecuencia incluyen a los clientes, como parte de los sistemas que generan resultados para el negocio, no sólo como usuarios de la tecnología.»)
- Alter, sobre los sistemas de una organización: *"Almost all value chain systems (e.g., systems for inbound logistics, operations, sales and marketing, and customer service) and support systems (e.g., systems for procurement and human resources) are IT-reliant work systems that use IT in order to operate efficiently and effectively. Most are not IT systems, however, because they are not about IT."* («casi todos los sistemas de la cadena de valor, como los de logística, operaciones, ventas y atención al cliente, y los de apoyo, como compras y recursos humanos, son sistemas de trabajo que se apoyan en la informática para operar con eficiencia y eficacia. Sin embargo, la mayoría no son sistemas informáticos, porque no tratan de informática.»)
- Alter, los sistemas de información como caso particular: *"Information systems, which are work systems whose processes and activities are totally devoted to processing information"* («los sistemas de información, que son sistemas de trabajo cuyos procesos y actividades se dedican por completo a procesar información»).
- BABOK, *solution*: *"A specific way of satisfying one or more needs in a context."* («una forma específica de satisfacer una o más necesidades en un contexto.»); *business process management*: *"A management discipline that determines how manual and automated processes are created, modified, cancelled, and governed."* («una disciplina de gestión que determina cómo se crean, se modifican, se cancelan y se gobiernan los procesos manuales y automatizados.»)

</details>

De ahí salen, a lo largo de los capítulos:

- **en el análisis (capítulo 1):** ocho historias de usuario con sus criterios, las reglas del negocio y los requisitos que pesan en la arquitectura;
- **en el proceso (capítulo 2):** la lista de trabajo ordenada y el primer ciclo de trabajo;
- **en el diseño y el código (capítulo 3):** las decisiones de arquitectura, el esqueleto del proyecto, las clases y sus pruebas;
- **en el despliegue (capítulo 4):** si el portal de los clientes y la herramienta de administración son una aplicación o varias, y cómo se comunican;
- **en la persistencia (capítulo 5):** cómo se guardan en la base los clientes, su tipo, sus domicilios y sus recibos, y cómo evoluciona la base.

### I.3 El mapa: de la conversación a la pieza de software

Alguien te habla y, de pronto, tenés que analizar, diseñar y construir una pieza de software. El mapa de abajo es el recorrido completo. Cada capítulo empieza mostrando en qué parte de este mapa estás, de dónde venís y a dónde vas.

**Cómo leer el mapa.** Cada caja es un paso del recorrido. Los pasos se agrupan en zonas: el análisis (capítulo 1), el proceso (capítulo 2) y el diseño y el código (capítulos 3 a 5). Para poder nombrar cada paso sin repetirlo entero, tiene un código corto: dos letras por la actividad y un número por el orden.

| Letras | Actividad | Ejemplo |
|---|---|---|
| AN | Análisis: entender qué se necesita | AN1, el primer paso del análisis: escuchar |
| PL | Planificación: decidir qué se hace primero | PL1, ordenar la lista de trabajo |
| DI | Diseño: decidir cómo se organiza el sistema | DI1, decidir la arquitectura |
| IM | Implementación: construir y probar | IM1, escribir las pruebas |
| EN | Entrega: mostrarle al cliente lo construido | EN2, la revisión con el cliente |

Las flechas llenas son el recorrido; las punteadas, las vueltas atrás: cuando falta algo, se vuelve a un paso anterior. **No hace falta entender ahora el nombre de cada caja.** Cada paso se explica en su sección y el mapa reaparece al empezar cada capítulo. Por ahora basta con ver el orden de las zonas y de dónde sale cada paso. Adentro de un ciclo, el orden es otro: el plan, el ADR, el esqueleto y la primera historia (el recorrido del código, al empezar el capítulo 3).

**Diagrama 1. El recorrido completo: de la conversación a la pieza de software**

```mermaid
flowchart TB
    START(["Alguien necesita algo<br/>y lo cuenta"])

    subgraph AN["ANÁLISIS · capítulo 1"]
        AN1["AN1 Escuchar: ¿quién más<br/>tiene algo que decir?"]
        AN2["AN2 Separar necesidad,<br/>solución y requisito"]
        AN3{"AN3 Elegir<br/>el camino"}
        AN4a["AN4 Historias con criterios"]
        AN4b["AN4 Casos de uso"]
        AN5["AN5 Reglas de negocio"]
        AN6["AN6 Requisitos que pesan<br/>en la arquitectura"]
        AN7["AN7 Validar con el cliente"]
        AN1 --> AN2 --> AN3
        AN3 -->|"Scrum + XP"| AN4a
        AN3 -->|"Proceso Unificado"| AN4b
        AN4a --> AN5
        AN4b --> AN5
        AN5 --> AN6 --> AN7
    end

    subgraph PL["PROCESO · capítulo 2"]
        PL1["PL1 La lista de trabajo,<br/>una sola y ordenada<br/>(Product Backlog)"]
        PL2["PL2 Planificar el ciclo:<br/>por qué · qué · cómo<br/>(Sprint Planning)"]
        EN1["EN1 Lo construido, usable<br/>(Increment)"]
        EN2["EN2 Mostrárselo al cliente<br/>(Sprint Review)"]
        PL1 --> PL2
        EN1 --> EN2
    end

    subgraph DI["DISEÑO Y CÓDIGO · capítulos 3 a 5"]
        DI1["DI1 Decidir la arquitectura<br/>y registrarla (ADR)"]
        DI2["DI2 Esqueleto del proyecto"]
        DI3["DI3 Traslado a clases<br/>y métodos"]
        DI4["DI4 Despliegue · cap. 4"]
        IM1["IM1 Pruebas desde los criterios"]
        IM2["IM2 Dominio y casos de uso"]
        IM3["IM3 Persistencia · cap. 5"]
        IM4["IM4 Las aplicaciones:<br/>API y Blazor"]
        DI1 --> DI2 --> DI3 --> IM1 --> IM2 --> IM3 --> IM4
        DI1 --> DI4
    end

    START --> AN1
    AN7 --> PL1
    AN6 --> DI1
    DI1 -->|"ítems técnicos"| PL1
    PL2 --> IM1
    IM4 --> EN1
    AN7 -.->|"falta algo"| AN1
    EN2 -.->|"la lista se ajusta"| PL1
    EN2 -.->|"una necesidad nueva"| AN1
```

**Dónde estás: por la actividad, no por el calendario.** Hay distintas formas de organizar el trabajo, y en cada una «fase» significa algo distinto: en algunas, el análisis se hace todo al principio; en otras, se repite en cada ciclo. Las vas a conocer en §1.3. Por eso, para ubicarte, no te preguntes «¿en qué fase estoy?», sino **qué actividad estás haciendo y qué producto tenés en la mano**:

| Actividad | Pregunta que te hacés | Producto | Capítulo |
|---|---|---|---|
| Análisis | ¿Qué se necesita? | Historias, reglas, requisitos que pesan en la arquitectura | 1 |
| Planificación | ¿Qué se hace primero? | La lista de trabajo ordenada y el plan del ciclo | 2 |
| Diseño | ¿Cómo se organiza? | Las decisiones de arquitectura y el esqueleto del proyecto | 3 y 4 |
| Implementación | ¿Cómo se construye? | Clases, métodos, migraciones | 3 y 5 |
| Prueba | ¿Funciona? | Pruebas | 3 |
| Entrega | ¿Es lo que se necesitaba? | Lo construido, mostrado al cliente | 2 |

Cómo cambia cada actividad en cada forma de trabajo se ve en §1.3, después de presentarlas. **El camino principal de este documento es Scrum + XP**; el Proceso Unificado aparece donde se separa, y la cascada, como contraste (§1.3). El *spec* no es otro camino: se le puede sumar a uno iterativo, una vez por funcionalidad (§1.3 y §2.4).

### I.4 Cómo leer cada capítulo

**Cada capítulo** abre con tres marcas: **estás acá** (la zona del mapa), **venís de** (lo que traés del capítulo anterior) y **vas a** (lo que vas a entregar). Cierra con **qué entregás** y con **preguntas de repaso**, con su respuesta.

**El documento cuenta un viaje, y el protagonista sos vos:** alguien que llega a una organización con un pedido y sale con una pieza de software andando. Cada capítulo es un tramo del viaje, y cada paso deja hojas escritas que el paso siguiente usa.

**Cada paso abre con «De qué se trata»:** un párrafo que lo cuenta a grandes rasgos y en general, como pasaría en cualquier proyecto. De dónde venís, con qué trabajás, qué dejás para el paso siguiente y qué otros pasos intervienen o te devuelven atrás. El escenario concreto del ejercicio viene después, en el contexto de cada capa.

**Después, el paso se lee en capas, de menos a más densidad.** La primera ya sirve sola; las siguientes la profundizan con los mismos personajes:

1. **Preparar el escenario.** Lo que mirás antes de salir: de dónde venís, qué tener listo, a quién pedir, qué leer, qué puede salir mal y cuándo estás listo.
2. **Lo esencial.** El caso evidente y la definición en una línea.
3. **Más a fondo.** La historia completa, en cuatro momentos:
   - **Contexto:** qué está pasando en el ejercicio y qué pregunta te hacés.
   - **Concepto:** la definición de la herramienta o del concepto, con su fuente.
   - **Análisis:** el concepto aplicado al caso. Un ejemplo que lo cumple, el preconcepto que conviene dejar, un caso dudoso que se contrasta con la definición y preguntas del tipo «si esto es así, entonces…», con su respuesta. Así vas de la definición a la evidencia y de la evidencia a la definición, y aprendés a reconocer lo mismo en tu propio entorno.
   - **Formalización:** el producto escrito, con su plantilla, listo para el paso siguiente.
4. **Los casos difíciles.** Las excepciones, y quién decide en cada una.
5. **En el campo.** La dimensión práctica: qué escenario vas a encontrar, qué pedir, qué preguntar, cómo ordenar lo que juntás y qué de la teoría estás aplicando.

Y cierra con un **repaso del paso:** la lista de lo que tenés que poder recordar, con un enlace a la parte a la que volver si algo no te suena.

En este borrador, los pasos de los cinco capítulos ya tienen todas sus partes y su repaso.

**Dos hilos: el tema y la carpeta** (**Opinión**). Cada paso se lee con dos hilos a la vez. Uno es el tema: qué es un interesado, un requisito o una regla. El otro es la carpeta del análisis, que crece hoja por hoja con tres reglas: toda hoja lleva número y fecha, nada se borra y el índice manda (§1.1, «En el campo»). Para no perder el segundo hilo, cada paso trae en «Preparar el escenario» una fila «En la carpeta», con lo que creás, lo que actualizás y lo que revisás antes de cerrar, y el repaso del paso lo vuelve a pedir. La carpeta entera, paso por paso, está en el Diagrama 47, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md#el-proyecto-en-su-evolución-el-mapa).

**Las marcas del texto:**

- Un número entre corchetes, por ejemplo [3], remite a la fuente en el [Anexo A](#anexo-a-referencias).
- **La evidencia va en bloques desplegables** («Evidencia: …»). Adentro están las citas textuales, en inglés y en cursiva, como en la fuente, cada una con su traducción entre « ». En la traducción, los términos conceptuales quedan en inglés y en cursiva, por ejemplo *use case* o *Composition Root*. Si lo citado es sólo el nombre de un concepto, como *"Entities"*, no se traduce.
- **Opinión** marca un razonamiento propio, no evidencia.
- **Ejemplo** aplica una definición al ejercicio. Es ilustrativo: no lo dice la fuente. Si es hipotético, se aclara.
- Los diagramas están en Mermaid. GitHub los muestra tal cual; la vista previa de VS Code necesita una extensión.
- El código C# es ilustrativo y no se compiló, salvo que se diga otra cosa.

**Los códigos del ejercicio.** Para nombrar cada pieza sin repetirla entera, el texto usa códigos cortos. Cada uno se presenta donde nace; esta tabla sirve para buscarlo si lo olvidaste:

| Código | Qué es | Dónde nace |
|---|---|---|
| AN1 a AN7, PL1 y PL2, DI1 a DI4, IM1 a IM4, EN1 y EN2 | Los pasos del mapa: análisis, planificación, diseño, implementación y entrega | §I.3 |
| P1, P2… | Las preguntas abiertas de la carpeta del análisis; P, de pregunta | §1.1, «En el campo» |
| D1 a D5 | Los documentos del inventario; D, de documento | §1.1, «En el campo» |
| F0 a F29 | Los formularios para imprimir de la carpeta del análisis; F, de formulario | Anexo D |
| E01, O01, Q01… | Las hojas de entrevista, de observación y de encuesta de la carpeta del análisis; el número va con dos cifras, para no confundirlas con los criterios E1 a E4 | §1.1, «En el campo» |
| C1, C2… | Las propuestas de cambio del análisis: al objetivo, al alcance o a un requisito ya confirmado; C, de cambio | §1.1, formalización, punto 4 |
| H1 a H8 | Las historias de usuario del ejercicio | §1.4 |
| E1 a E4 | Los criterios de aceptación de la carga de un cliente (H1); E, de escenario | §1.4 |
| EF1 a EF4 | Los criterios de aceptación de los recibos (H8); EF, de escenario de facturación | §1.4 |
| CU-01 | El caso de uso de la carga de un cliente | §1.4 |
| R1 a R6 | Las reglas del negocio de los clientes | §1.5 |
| RF1 a RF6 | Las reglas del negocio de los recibos; RF, de regla de facturación | §1.5 |
| FR-001…, SC-001…, P1 (*Priority*) | Los requisitos funcionales, los criterios de éxito y la prioridad del *spec* de Spec Kit; no son las preguntas P1… ni las reglas RF1… | §2.4 |
| T1 | Un ítem técnico de la lista de trabajo | §2.1 |
| ADR-0001 a ADR-0004 | Las decisiones de arquitectura registradas | §3.3 |

## Capítulo 1. Análisis: de la necesidad al requisito

> **Estás acá:** la zona de análisis del mapa (Diagrama 1, §I.3), pasos de análisis (AN1 a AN7).
> **Venís de:** el encargo de la gerente (§I.2).
> **Vas a:** entregarle al capítulo 2 las historias con sus criterios, las reglas del negocio, los requisitos que pesan en la arquitectura y la validación del cliente.

**Los siete pasos del análisis y qué vas a lograr en cada uno.** En el mapa se llaman AN1 a AN7: AN, por análisis; el número, por el orden.

| Paso | Qué vas a lograr | Sección |
|---|---|---|
| AN1 Escuchar | Identificar a los interesados, entrevistarlos y volver con notas ordenadas, el objetivo y el alcance | §1.1 |
| AN2 Separar | Distinguir lo que el cliente necesita de lo que te pide, y escribirlo como requisito | §1.2 |
| AN3 Elegir el camino | Elegir una forma de trabajo (Scrum + XP, el Proceso Unificado o la cascada) y saber por qué; el *spec*, si se usa, se suma a un camino iterativo | §1.3 |
| AN4 Escribir | Escribir historias de usuario con criterios de aceptación, o casos de uso | §1.4 |
| AN5 Reglas | Separar las reglas del negocio de los pasos de cada proceso | §1.5 |
| AN6 Arquitectura | Reconocer los requisitos que van a obligar a decidir la arquitectura | §1.6 |
| AN7 Validar | Validar todo con el cliente antes de construir | §1.7 |

### 1.1 Escuchar: ¿quién más tiene algo que decir? (paso de análisis AN1)

**De qué se trata.** Es el primer paso del análisis y el comienzo del viaje. Llegás con un pedido y todavía no sabés quién más tiene algo que decir, ni qué hay detrás de cada cosa que se pide. El paso consiste en pedir las reuniones, escuchar a cada interesado, mirar cómo se trabaja hoy, juntar los papeles que ya existen y guardar todo en una carpeta, hoja por hoja. Lo que dejás para el paso siguiente es esa carpeta: una hoja por entrevista, el mapa de interesados que sale de ellas, el inventario de documentos, las preguntas abiertas, una descripción corta de cómo trabaja la organización y un primer borrador del objetivo y el alcance. No hace falta leer el paso 2 antes de salir: el paso 2 es lo que se hace con esas hojas al volver. Pero este paso nunca se cierra del todo: cualquier paso siguiente puede mandarte de vuelta a repreguntar, y la validación (paso 7) vuelve a reunir a todos.

**Cómo leer el Diagrama 2.** Es la zona de análisis del Diagrama 1, abierta. El paso 1 muestra adentro sus cuatro productos, en el orden en que nacen; los otros pasos se ven en sus secciones. Las flechas punteadas son las vueltas atrás.

**Diagrama 2. El análisis, paso a paso: estás en escuchar**

```mermaid
flowchart TB
    PED(["El pedido<br/>de la gerente"]) --> E
    subgraph AN1["AN1 Escuchar · estás acá"]
        direction TB
        E["1. Hojas de entrevista<br/>(la primera, con quien pidió)"] --> M["2. Mapa de interesados"]
        M -.->|"a quién escuchar después"| E
        E --> C["3. Cómo trabaja hoy<br/>la organización"]
        C --> O["4. Objetivo y alcance<br/>(preliminar, con versiones)"]
    end
    O --> AN2["AN2 Separar necesidad,<br/>solución y requisito"]
    AN2 --> AN3["AN3 Elegir el camino"]
    AN3 --> AN4["AN4 Escribir historias<br/>o casos de uso"]
    AN4 --> AN5["AN5 Reglas del negocio"]
    AN5 --> AN6["AN6 Requisitos que pesan<br/>en la arquitectura"]
    AN6 --> AN7["AN7 Validar<br/>con el cliente"]
    AN7 --> CAP2(["Capítulo 2:<br/>la lista de trabajo"])
    AN2 -.->|"falta un dato: repreguntar"| E
    AN7 -.->|"un cambio vuelve<br/>al paso que corresponde"| O
```

#### Preparar el escenario

Antes de leer el paso, y antes de salir, conviene saber qué tiene que estar listo. Esta parte es corta a propósito: es lo que mirás antes de empezar.

| | En este paso |
|---|---|
| **De dónde venís** | De un pedido corto, por teléfono: la gerente de una distribuidora dijo «quiero mejorar la administración de las planillas» y quiere contarte más. Lo que cuenta en la primera reunión es el relato de §I.2. Todavía no sabés a quién más vas a encontrar |
| **Qué tener listo** | La carpeta del análisis, con su primera hoja: el pedido con sus palabras, quién lo hizo y cuándo. Una hoja de notas para cada entrevista. Las dos cosas se ven al final del paso, en «En el campo», y se imprimen del Anexo D |
| **A quién pedir** | No vas a la organización sin aviso. A la gerente le pedís una primera reunión y que te ayude a coordinar las siguientes: con quién conviene hablar y cuándo |
| **Qué leer antes** | Lo público de la organización: su sitio, si tiene, qué vende y a quién. Si el pedido nombra una norma, por ejemplo la de un impuesto, buscarla |
| **Qué puede salir mal** | Que alguien no tenga tiempo, que no quiera que lo miren trabajar o que un papel diga otra cosa que una persona. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Tenés día y hora para la primera reunión, sabés con quién, la carpeta está abierta y llevás tus preguntas escritas |
| **En la carpeta** | *Creás:* la portada (F0), la carátula y el índice (F2), el plan (F19), una hoja por entrevista u observación (F4: E01, O01…), el mapa de interesados (F5), el inventario (F6) con una ficha por documento (F15), las preguntas abiertas (F7), la guía de cada entrevista siguiente (F17), la encuesta si hace falta (F29: Q01), el objetivo y el alcance (F16), el registro de cambios del análisis (F18, con la primera propuesta) y el cierre (F8). *Actualizás:* el índice, con cada hoja, su código y su estado; el mapa y el objetivo y el alcance, con una versión nueva cuando cambian; la línea «Estado» de la portada. *Revisás:* cada archivo tiene su fila en el índice, y cada fila su archivo; cada versión nueva dice a cuál reemplaza; los cambios a lo confirmado están en el registro con su C; las preguntas respondidas se aplicaron en sus hojas; no hay papeles con datos de personas en el repositorio; `git status` está limpio y se hizo el `git push` |

**Ejemplo: el pedido de la primera reunión** (hipotético). Lo que pide es tiempo y ayuda para coordinar, nada más; los papeles se piden en la reunión:

```text
Asunto: Reunión para entender lo que necesitan

Buenos días. Para entender bien lo que necesitan, le propongo una primera reunión de una hora con usted, esta semana, en la distribuidora. Le voy a preguntar para qué quieren el sistema y quiénes más trabajan con lo que se va a construir.
Con eso, si puede, le pido ayuda para coordinar charlas cortas, de media hora, con esas personas.
¿Le queda bien el martes o el jueves a la mañana?
```

**Ejemplo: el proyecto después de la primera reunión** (hipotético). Así queda el repositorio el 4/3, cuando volvés de hablar con la gerente: sólo lo que ya existe. Cada archivo es una hoja de la carpeta del análisis y sale de un formulario del Anexo D; el número de hoja y la fecha son los del índice de la carpeta, que se ve en «En el campo». El árbol completo, con todos los pasos, está en el Anexo D, [«El repositorio del proyecto»](Anexo-D-Formularios-Y-Repositorio.md#el-repositorio-del-proyecto-dónde-va-cada-hoja) (**Opinión**: el árbol es una propuesta).

```text
portal-distribuidora/                    el repositorio, el 4/3
├── README.md                            F0 · la portada: qué es el proyecto y por dónde empezar
└── docs/
    ├── analisis/                        la carpeta del análisis
    │   ├── 00-indice.md                 F2 · hoja 2 (2/3): el índice manda
    │   ├── 00-plan.md                   F19 · 2/3, sin número de hoja: las tareas y el diagrama de Gantt
    │   ├── 00-caratula.md               F2 · hoja 1 (2/3): el pedido, con las palabras de la gerente
    │   ├── interesados.md               F5 · hoja 4 (4/3): el mapa, versión 1
    │   ├── documentos.md                F6 · hoja 5 (4/3): el inventario
    │   ├── preguntas-abiertas.md        F7 · hoja 6 (4/3): P1, P2…
    │   └── 01-escuchar/                 paso de análisis AN1 (§1.1)
    │       ├── preparar.md              F1 y F3: la lista para antes de salir y el pedido de la reunión
    │       ├── E01-gerente.md           F4 · hoja 3 (4/3): la entrevista 1, con la gerente
    │       └── objetivo-y-alcance.md    F16 · hoja 7 (4/3): la versión 1, preliminar
    └── plantillas/                      F0 a F29, en Markdown, para copiar
```

| Archivo | Hoja y fecha | Formulario del Anexo D | Qué queda escrito |
|---|---|---|---|
| `README.md` | Antes de salir | [F0 Portada del proyecto](Anexo-D-Formularios-Y-Repositorio.md#f0-portada-del-proyecto-en-el-campo-la-carpeta-del-análisis-11) | Qué es el proyecto, para quién, en qué estado está y por dónde empezar a leer |
| `01-escuchar/preparar.md` | Antes de salir | [F1 Lista para antes de salir](Anexo-D-Formularios-Y-Repositorio.md#f1-lista-para-antes-de-salir-preparar-el-escenario-11) y [F3 Pedido de una reunión](Anexo-D-Formularios-Y-Repositorio.md#f3-pedido-de-una-reunión-preparar-el-escenario-11) | Lo que tiene que estar listo y el pedido de arriba, con su respuesta |
| `00-caratula.md` | 1 · 2/3 | [F2 Carátula e índice](Anexo-D-Formularios-Y-Repositorio.md#f2-carátula-e-índice-en-el-campo-la-carpeta-del-análisis-11) | El pedido con sus palabras, quién lo hizo y cuándo |
| `00-indice.md` | 2 · 2/3 | [F2 Carátula e índice](Anexo-D-Formularios-Y-Repositorio.md#f2-carátula-e-índice-en-el-campo-la-carpeta-del-análisis-11) | Cada hoja, con su número y su fecha |
| `00-plan.md` | 2/3 | [F19 Plan del análisis](Anexo-D-Formularios-Y-Repositorio.md#f19-plan-del-análisis-anexo-d) | Las tareas del análisis y su diagrama de Gantt |
| `01-escuchar/E01-gerente.md` | 3 · 4/3 | [F4 Hoja de entrevista u observación](Anexo-D-Formularios-Y-Repositorio.md#f4-hoja-de-entrevista-u-observación-el-anotador-11) | Lo que dijo la gerente, con sus palabras |
| `interesados.md` | 4 · 4/3 | [F5 Mapa de interesados](Anexo-D-Formularios-Y-Repositorio.md#f5-mapa-de-interesados-en-el-campo-el-mapa-de-interesados-11) | Quién más tiene algo que decir: la versión 1 del mapa |
| `documentos.md` | 5 · 4/3 | [F6 Inventario de documentos](Anexo-D-Formularios-Y-Repositorio.md#f6-inventario-de-documentos-en-el-campo-el-inventario-de-documentos-11) | Los papeles del negocio: qué es cada uno, quién lo dio y cuándo, y dónde está |
| `preguntas-abiertas.md` | 6 · 4/3 | [F7 Ficha de pregunta abierta](Anexo-D-Formularios-Y-Repositorio.md#f7-ficha-de-pregunta-abierta-en-el-campo-las-preguntas-abiertas-11) | Lo que todavía no se sabe, con su número, para preguntarlo |
| `01-escuchar/objetivo-y-alcance.md` | 7 · 4/3 | [F16 Cómo trabaja la organización, objetivo y alcance](Anexo-D-Formularios-Y-Repositorio.md#f16-cómo-trabaja-la-organización-objetivo-y-alcance-11) | Para qué es el sistema y qué entra: la versión 1, preliminar |

**Cómo se ve cada archivo el 4/3** (hipotético). Cada uno es un recorte del ejemplo lleno de su formulario en el Anexo D, en el estado de ese día. Sirve para ver cuánto lleva cada hoja: casi todas entran en media página. El plan (`00-plan.md`) no va recortado acá: se ve en el Anexo D, en [F19](Anexo-D-Formularios-Y-Repositorio.md#f19-plan-del-análisis-anexo-d) y en [la tabla de tareas](Anexo-D-Formularios-Y-Repositorio.md#planificar-el-análisis-la-tabla-de-tareas-y-el-diagrama-de-gantt).

`README.md`, la portada (F0):

```text
PORTADA DEL PROYECTO                                    Actualizada: 4/3

Qué es:          un sistema para que los clientes de la distribuidora pidan por internet
                 y las planillas de fin de mes salgan solas
Para quién:      la gerente, que lo contrató
Por qué:         «Todos los meses perdemos días con las planillas»
Estado:          análisis, paso 1 (escuchar), desde el 2/3
Quién es quién:  la gerente; administración (2 personas); contabilidad; quien mantiene
                 el sistema actual (nadie lo nombró)
Dónde está:      la carpeta del análisis, en docs/analisis/; código y pruebas, todavía no hay
Por dónde empezar a leer: 1. esta portada  2. la carátula  3. el objetivo y el alcance, versión 1
                          4. el mapa de interesados  5. las preguntas abiertas
```

`01-escuchar/preparar.md`, la lista para antes de salir (F1) y el pedido de la reunión (F3):

```text
LISTA PARA ANTES DE SALIR                                     Fecha: 2/3
[x] De dónde vengo:  un llamado de la gerente: «quiero mejorar la administración de las planillas»
[x] La carpeta está abierta, con la carátula y el índice (hojas 1 y 2)
[x] Pedí la primera reunión a: la gerente, para el día 4/3 a las 10
[x] Leí lo público:  el sitio de la distribuidora, qué vende y a quién
[x] Estoy listo: tengo día, hora, con quién, la carpeta abierta y las preguntas

PEDIDO DE REUNIÓN                                             Fecha: 2/3
Para:            la gerente
Para qué:        entender para qué quieren el sistema y quiénes más trabajan con él
Dos opciones:    martes 3/3 / jueves 5/3, a la mañana
Respuesta:       no podía ninguno de los dos días; propuso el miércoles 4/3 a las 10
```

`00-caratula.md`, la carátula (F2):

```text
CARÁTULA                                                            Hoja 1
Proyecto:          la distribuidora
Paso:              escuchar (AN1)
Pedido por:        la gerente, que contrató el desarrollo
Decide el alcance: la gerente (lo confirmó en la primera reunión, el 4/3)
Fecha y medio:     2/3, por teléfono
El pedido, con sus palabras: «Quiero mejorar la administración de las planillas»
```

`00-indice.md`, el índice (F2):

```text
ÍNDICE                                                              Hoja 2
Hoja  Fecha  Qué es
  1   2/3    Carátula: el pedido de la gerente
  2   2/3    Índice (esta hoja)
  3   4/3    Entrevista 1: la gerente
  4   4/3    Mapa de interesados, versión 1
  5   4/3    Inventario de documentos
  6   4/3    Preguntas abiertas
  7   4/3    Objetivo y alcance, versión 1
```

`01-escuchar/E01-gerente.md`, la entrevista 1 (F4), recortada; la hoja completa está en [«En el campo»](#en-el-campo-con-el-anotador-en-la-organización):

```text
Hoja 3 · 4/3 · E01          Entrevista n.º 1            Técnica: entrevista
Con quién:   la gerente, que contrató el desarrollo (acquirer)
 2. Qué pide              «Queremos que los clientes puedan pedir por internet y que las planillas salgan solas»
 3. Para qué              «Todos los meses perdemos días con las planillas»
 4. Palabras del negocio  cliente, comercio chico, mayorista, pedido, planilla, comprobante, activo
 9. Quién más             las dos personas de administración y contabilidad (las nombró);
                          quien mantiene el sistema que ya tienen (nadie lo nombró)
10. Preguntas abiertas    P1 a P6
```

`interesados.md`, el mapa de interesados, versión 1 (F5):

```text
MAPA DE INTERESADOS · versión 1                         Hoja 4   Fecha: 4/3
Quién (por puesto)                Qué es         Interés  Poder  ¿Escuchado?
la gerente                        acquirer       alto     alto   sí: entrevista 1, 4/3
contabilidad                      customer       alto     medio  pendiente: sin fecha
administración (2 personas)       customer       alto     bajo   pendiente: 6/3
minoristas y mayoristas           usuario final  medio    bajo   por ahora no
quien mantiene el sistema actual  operator       bajo     alto   pendiente: ¿quién es?
el organismo del impuesto         regulador      ninguno  alto   no se entrevista: se lee su norma
```

`documentos.md`, el inventario de documentos (F6). El 4/3 todavía no llegó ningún papel; lo que hay son los pedidos en la entrevista (P6), porque un papel que pediste y no llegó también es una fila:

```text
INVENTARIO DE DOCUMENTOS                                Hoja 5   Fecha: 4/3
N.º     Qué es                          Quién y cuándo               Dónde está
D1      la planilla de fin de mes       pedida a la gerente, 4/3     todavía no llegó
D2, D3  un comprobante de cada tipo     pedidos a la gerente, 4/3    todavía no llegaron
```

`preguntas-abiertas.md`, las preguntas abiertas (F7). Cada una es una ficha; el 4/3 son las seis de la entrevista 1, todas abiertas:

```text
PREGUNTAS ABIERTAS                     Hoja 6   Fecha: 4/3   Nacieron en: hoja 3 (entrevista 1)
P1  ¿Cómo cargan hoy un cliente nuevo en el sistema que tienen? ¿Me lo pueden mostrar?
P2  ¿Cómo se darían cuenta de que el sistema nuevo salió bien?
P3  ¿Cuándo un cliente está «activo»?
P4  ¿Cuál es el impuesto de cada tipo de venta?
P5  ¿Cuántos clientes hay? ¿Cuántos pedidos por mes?
P6  ¿Me pasan una copia de cada planilla y un comprobante de cada tipo?
```

`01-escuchar/objetivo-y-alcance.md`, el objetivo y el alcance (F16), versión 1, recortado; el ejemplo completo está más abajo, en este mismo paso:

```text
OBJETIVO Y ALCANCE                       Hoja 7   Fecha: 4/3   Versión: 1, preliminar
Meta:      dejar de perder días con las planillas, con la facturación al día
Objetivo:  contabilidad factura cada mes sin cargar datos a mano, desde el cierre de marzo; responsable: la gerente
```

#### Lo esencial

**Contexto.** La gerente terminó de hablar en la primera reunión. Tenés anotadas sus palabras: los pedidos por teléfono, dos personas que cargan clientes en un sistema que anda a medias, la planilla de fin de mes, el comprobante con impuesto. La primera tentación es traducirlo enseguida a pantallas y abrir el editor. Antes hay que escuchar a los demás, y ahí aparecen tres preguntas: **¿a quién más escucho?, ¿qué le pregunto?, ¿qué anoto?**

**El caso evidente.** La gerente nombró a otras personas: las dos de administración, que cargan a los clientes en el sistema que ya tienen, y contabilidad, que todos los meses arma la planilla. Ninguna contrató el sistema, pero todas tienen algo en juego: si cargar un cliente sigue costando el doble, administración pierde tiempo; si la planilla viene mal, contabilidad no puede facturar. Hay que escucharlas.

**En una línea.** Un **interesado** es toda persona que tiene algo en juego en el sistema: lo paga, lo usa, recibe lo que produce o lo mantiene andando. Escuchar es buscar a todos los interesados, preguntarles y anotar lo que dicen.

Con esto ya podés empezar. Pero hay interesados que nadie nombra, como quien mantiene el servidor andando, y una entrevista sola no alcanza: eso es lo que sigue, más a fondo.

#### Más a fondo: los interesados y cómo escucharlos

**Concepto.** La norma internacional de ingeniería de requisitos, ISO/IEC/IEEE 29148, llama a los interesados ***stakeholders***. La palabra es inglesa: *stake* es lo que alguien tiene en juego. Un *stakeholder* (en castellano, *parte interesada*) es toda persona u organización que tiene un derecho, una participación, un reclamo o un interés en el sistema. De acá en adelante se usa la palabra inglesa en los conceptos, porque es la que vas a encontrar en las fuentes, e *interesado* en el trabajo de todos los días.

La norma distingue, entre otros:

- el ***acquirer*** (adquirente), que contrata y paga;
- el ***customer*** (cliente), que recibe el producto;
- el ***operator*** (operador), que opera el sistema;
- el ***supplier*** (proveedor), la persona u organización que acuerda con el *acquirer* proveerle el sistema;
- el ***developer*** (desarrollador), que lo construye; la definición incluye el análisis de requisitos, así que el analista también es *developer*.

Sacar las necesidades a la luz, preguntándoles a todos ellos, se llama **elicitación** (*requirements elicitation*). La norma la define como algo *proactivo*: el analista pregunta, no espera a que se lo digan. Para el SWEBOK es la primera etapa para entender el problema que el software tiene que resolver, y es ahí donde se identifican los *stakeholders* [101].

**Cómo se escucha.** El glosario del BABOK nombra las técnicas más usadas [99]:

- la **entrevista**: preguntarle a una persona o a un grupo y registrar las respuestas;
- la **observación**: mirar a la persona mientras trabaja, en su lugar de trabajo;
- el **análisis de documentos**: leer lo que ya existe, como planillas, recibos, formularios o manuales;
- el **taller** (*requirements workshop*): una reunión guiada con varios *stakeholders* elegidos, para definir o refinar requisitos;
- la **encuesta** (*survey*), con su **cuestionario** (*questionnaire*): las mismas preguntas, con opciones de respuesta, a muchas personas, para contar cuántas eligen cada opción. La norma 29148 nombra las encuestas estructuradas entre las técnicas de la elicitación (en la evidencia de abajo, 3.1.20).

**Cuándo sirve cada una** (**Opinión**: la tabla es una propuesta, armada con las definiciones del BABOK [99]):

| Técnica | Sirve para | No sirve para | En el ejercicio |
|---|---|---|---|
| Entrevista | Entender el porqué, descubrir lo que nadie anotó y seguir el hilo de una respuesta | Saber cuántos piensan lo mismo | La gerente, administración y contabilidad (E01 a E03) |
| Observación | Ver cómo se trabaja de verdad, también lo que nadie cuenta | Saber qué opinan, o lo que no pasa mientras mirás | Administración cargando un cliente (O01) |
| Encuesta | Contar, en muchas personas dispersas, cuántas eligen cada opción | Descubrir opciones nuevas o el porqué: sólo cuenta lo que se preguntó | Una muestra de los clientes minoristas y mayoristas (Q01) |

La encuesta va después de las entrevistas: la entrevista te da las opciones, y la encuesta las cuenta.

**Qué buscar.** El SWEBOK enumera seis fuentes de requisitos y pide identificarlas y evaluarlas todas [101]. Cada una es una pregunta para la entrevista (la última columna es propia):

| Fuente | Qué es | Qué preguntás |
|---|---|---|
| Objetivos (*goals*) | Los objetivos generales del software: dan el motivo, pero suelen venir vagos | ¿Para qué lo quieren? ¿Cómo se darían cuenta de que salió bien? |
| Conocimiento del dominio | Lo que hay que saber del negocio para entender lo que te dicen | ¿Qué significa cada palabra que usan? |
| *Stakeholders* | Los puntos de vista de cada tipo de interesado | ¿Quién más usa, recibe, opera o controla esto? |
| Reglas de negocio | Frases que definen o restringen cómo funciona el negocio | ¿Qué vale siempre? ¿Qué no se puede hacer? |
| Entorno operativo | Las condiciones en que va a correr el software, como tiempos y rendimiento | ¿Cuántos? ¿Cada cuánto? ¿Cuánto se puede esperar? |
| Entorno organizacional | Los procesos, la estructura y la cultura de la organización | ¿Cómo lo hacen hoy? ¿Qué no hay que cambiar? |

Junto con la lista de *stakeholders* conviene escribir, a grandes rasgos, qué quiere hacer la organización con el sistema. La norma llama a esa descripción ***concept of operations*** (concepto de operaciones).

<details>
<summary>Evidencia: <em>stakeholder</em> y <em>elicitation</em> en ISO/IEC/IEEE 29148 [100]</summary>

- 3.1.28, *stakeholder*: *"individual or organization having a right, share, claim or interest in a system or in its possession of characteristics that meet their needs and expectations"* («persona u organización con un derecho, una participación, un reclamo o un interés en un sistema, o en que tenga características que cumplan sus necesidades y expectativas»).
- Su nota 1: *"Stakeholders include, but are not limited to, end users, end user organizations, supporters, developers, producers, trainers, maintainers, disposers, acquirers, customers, operators, supplier organizations, accreditors and regulatory bodies."* («los *stakeholders* incluyen, entre otros, usuarios finales, organizaciones de usuarios finales, quienes dan soporte, desarrolladores, productores, capacitadores, quienes mantienen el sistema, quienes lo dan de baja, adquirentes, clientes, operadores, organizaciones proveedoras, acreditadores y organismos reguladores.»)
- 3.1.20, *requirements elicitation*: *"use of systematic techniques, such as prototyping and structured surveys, to proactively identify and document customer and end user needs"* («uso de técnicas sistemáticas, como prototipos y encuestas estructuradas, para identificar y documentar de forma proactiva las necesidades de clientes y usuarios finales»).
- 3.1.5, *concept of operations*: *"verbal and graphic statement, in broad outline, of an organization’s assumptions or intent in regard to an operation or series of operations"* («enunciado verbal y gráfico, a grandes rasgos, de los supuestos o la intención de una organización respecto de una operación o una serie de operaciones»).
- El glosario de la *BABOK Guide*, la guía de conocimiento del análisis de negocio que publica el IIBA (*International Institute of Business Analysis*) [99], lo dice más simple: *stakeholder*, *"A group or individual with a relationship to the change, the need, or the solution."* («un grupo o una persona que tiene una relación con el cambio, la necesidad o la solución.»)

Las definiciones de *acquirer*, *customer*, *supplier*, *operator* y *developer* están en el vocabulario de §1.8.

</details>

<details>
<summary>Evidencia: la elicitación, sus técnicas y las fuentes de requisitos (SWEBOK [101], BABOK [99])</summary>

**SWEBOK, §3** [101]:

- *"Requirements elicitation is concerned with the origins of software requirements and how the software engineer can collect them. It is the first stage in building an understanding of the problem the software is required to solve. It is fundamentally a human activity and is where the stakeholders are identified and relationships established between the development team and the customer."* («la elicitación de requisitos se ocupa del origen de los requisitos de software y de cómo puede reunirlos el ingeniero de software. Es la primera etapa para entender el problema que el software tiene que resolver. Es una actividad fundamentalmente humana, y es donde se identifica a los *stakeholders* y se establecen las relaciones entre el equipo de desarrollo y el *customer*.»)
- *"A critical element of requirements elicitation is informing the project scope."* («un elemento crítico de la elicitación es dar forma al alcance del proyecto.»)
- §3.1: *"Requirements have many sources in typical software, and it is essential that all potential sources be identified and evaluated."* («en el software típico, los requisitos tienen muchas fuentes, y es esencial identificar y evaluar todas las fuentes posibles.») Las seis fuentes:
  - *Goals*: *"refers to the overall, high-level objectives of the software. Goals provide the motivation for the software but are often vaguely formulated."* («se refiere a los objetivos generales, de alto nivel, del software. Los *goals* dan la motivación del software, pero suelen formularse de manera vaga.»)
  - *Domain knowledge*: *"Domain knowledge provides the background against which all elicited requirements knowledge must be set in order to understand it."* («el conocimiento del dominio da el fondo contra el que hay que poner todo lo elicitado para entenderlo.»)
  - *Stakeholders*: *"Much software has proved unsatisfactory because it has stressed the requirements of one group of stakeholders at the expense of others."* («mucho software resultó insatisfactorio porque privilegió los requisitos de un grupo de *stakeholders* a costa de otros.»)
  - *Business rules*: *"These are statements that define or constrain some aspect of the structure or the behavior of the business itself."* («son enunciados que definen o restringen algún aspecto de la estructura o del comportamiento del propio negocio.»)
  - *The operational environment*: *"Requirements will be derived from the environment in which the software will be executed."* («los requisitos van a derivarse del entorno en que se ejecute el software.»); *"These must be sought out actively because they can greatly affect software feasibility and cost as well as restrict design choices."* («hay que buscarlos activamente, porque pueden afectar mucho la factibilidad y el costo del software, y restringir las opciones de diseño.»)
  - *The organizational environment*: *"Software is often required to support a business process, the selection of which may be conditioned by the structure, culture, and internal politics of the organization."* («a menudo el software tiene que dar soporte a un proceso de negocio, cuya elección puede estar condicionada por la estructura, la cultura y la política interna de la organización.»); *"new software should not force unplanned change on the business process."* («el software nuevo no debería forzar cambios no planificados en el proceso de negocio.»)

**Glosario de la *BABOK Guide*** [99]:

- *elicitation*: *"Iterative derivation and extraction of information from stakeholders or other sources."* («derivación y extracción iterativa de información a partir de los *stakeholders* o de otras fuentes.»)
- *interview*: *"Eliciting information from a person or group of people in an informal or formal setting by asking relevant questions and recording the responses."* («elicitar información de una persona o de un grupo, en un ámbito informal o formal, haciendo preguntas pertinentes y registrando las respuestas.»)
- *observation*: *"Studying and analyzing one or more stakeholders in their work environment in order to elicit requirements."* («estudiar y analizar a uno o más *stakeholders* en su entorno de trabajo para elicitar requisitos.»)
- *document analysis*: *"An examination of the documentation of an existing system in order to elicit requirements."* («examinar la documentación de un sistema existente para elicitar requisitos.»)
- *requirements workshop*: *"A structured meeting in which a carefully selected group of stakeholders collaborate to define and/or refine requirements under the guidance of a skilled neutral facilitator."* («una reunión estructurada en la que un grupo de *stakeholders* elegido con cuidado colabora para definir o refinar requisitos, guiado por un facilitador neutral y experimentado.»)
- *survey*: *"Collecting and measuring the opinions or experiences of a group of people through a series of questions."* («reunir y medir las opiniones o las experiencias de un grupo de personas por medio de una serie de preguntas.»)
- *questionnaire*: *"A set of defined questions, with a choice of answers, used to collect information from respondents."* («un conjunto de preguntas definidas, con opciones de respuesta, que se usa para reunir información de quienes responden.»)
- *stakeholder list*: *"A catalogue of the stakeholders affected by a change, business need, or proposed solution, and a description of their attributes and characteristics related to their involvement in the initiative."* («un catálogo de los *stakeholders* afectados por un cambio, una necesidad de negocio o una solución propuesta, con una descripción de sus atributos y características en relación con su participación en la iniciativa.»)

</details>

**Análisis.** En el ejercicio, la lista sale así:

| *Stakeholder* | Quién es en la distribuidora | Qué le importa |
|---|---|---|
| *Acquirer* | La gerente que contrató el desarrollo | Dejar de perder días con las planillas y que contabilidad cierre el mes |
| *Customer* | Las dos personas de administración y contabilidad | Cargar cada cliente una sola vez, en el caso de administración; la planilla, en el de contabilidad |
| Usuarios finales | Los clientes minoristas y mayoristas | Pedir y recibir el comprobante correcto |
| *Operator* | Quien mantiene el servidor andando | Que nada lo tire abajo |
| *Developer* y *supplier* | Vos y tu equipo | Entender bien antes de construir |

**El preconcepto: «alcanza con la que paga».** Es fácil pensar que la gerente sabe todo: contrató el sistema y sabe qué quiere. Pero ella no carga a los clientes ni arma la planilla. Lo que pasa en esas tareas lo saben administración y contabilidad, y por eso la tabla tiene cinco filas y no una.

**El caso dudoso: el *operator*.** No carga clientes, no pidió nada y no estuvo en la reunión. ¿Hay que hablar con él? Según la definición, sí: tiene un interés en el sistema. Ese interés, que el servidor no se caiga, va a ser un requisito que nadie más va a pedir (§1.6).

**Preguntas de juicio:**

- *Si contabilidad no va a usar el sistema, ¿es un stakeholder?* Sí: recibe un producto del sistema, la planilla. Es un *customer*.
- *Si la gerente es la que paga, ¿ella valida los requisitos?* Valida lo que le importa a ella. La planilla la valida contabilidad, que es quien la usa.
- *Si sólo hablé con una persona, ¿hice elicitación?* Hiciste una entrevista. La elicitación es proactiva: buscás a los que faltan y les preguntás.
- *¿Tengo que leer el paso 2 antes de ir a la organización?* No hace falta: para la primera entrevista alcanzan el anotador de la formalización y la guía «En el campo», al final de este paso. El paso 2 es lo que hacés con las notas al volver. Pero hay una pregunta del paso 2 que conviene hacer ya en la entrevista, porque después no tenés a quién hacérsela: «¿para qué?».
- *Si el entrevistado no dijo algo, ¿lo completo con lo que supongo?* No. Lo que no dijo queda como pregunta abierta en la hoja. Esos huecos son la lista de preguntas de la próxima entrevista.

**Cómo reconocerlo en tu entorno.** Si en la reunión nadie habla del servidor, de los datos que salen hacia otra área o de una norma que haya que cumplir, faltan *stakeholders* en la mesa.

**Formalización.** Volvés de la organización con cuatro cosas escritas. Son el resultado del paso y van en este orden porque cada una se apoya en la anterior. Primero escuchás a quien hizo el pedido, y de esa entrevista salen los demás interesados: el mapa. El mapa dice a quién escuchar después, y cada entrevista nueva lo hace crecer. Con todas las entrevistas describís cómo trabaja hoy la organización y, al final, fijás qué se quiere lograr y hasta dónde.

1. **Una hoja de notas por entrevista:** qué dijo o hizo cada persona, empezando por quien hizo el pedido.
2. **El mapa de interesados:** quiénes tienen algo en juego y cuánto pesa cada uno. Nace de la primera entrevista.
3. **El concepto de operaciones:** cómo trabaja hoy la organización, en una o dos oraciones.
4. **El objetivo y el alcance:** qué se quiere lograr, cómo se va a saber y qué queda afuera. Es el resultado final del paso.

Cada uno se explica abajo, con su modelo. Los ejemplos llenos, hoja por hoja, están al final del paso, en «En el campo», y las plantillas para imprimir, en el Anexo D.

##### 1. Una hoja de notas por entrevista: el anotador

**Qué es.** Una hoja por cada entrevista u observación, con lo que dijo o hizo esa persona. La primera es la de quien hizo el pedido, y de ella sale el mapa de interesados. Esa primera entrevista es exploratoria: todavía no sabés a quién vas a encontrar, así que se pregunta sobre todo quiénes intervienen y cómo es el flujo de trabajo. Las siguientes son más dirigidas: van con una guía que dice qué confirmar del objetivo y el alcance (se ve en «En el campo»). Sus partes siguen las seis fuentes de requisitos del SWEBOK, más los ejemplos y las preguntas abiertas: la misma hoja te recuerda qué preguntar.

**Cómo se llena.** Lo que la persona dice va textual y entre comillas. Lo que no dijo no se completa: se anota como pregunta, entre signos de interrogación (¿…?), y pasa a las preguntas abiertas. La hoja de la primera entrevista con la gerente, llena, está en «En el campo». Para imprimir: [F4](Anexo-D-Formularios-Y-Repositorio.md#f4-hoja-de-entrevista-u-observación-el-anotador-11), en el Anexo D.

**Dos formatos: preguntar y describir un proceso.** En una entrevista no todo es preguntar. A veces la persona te cuenta o te muestra, paso a paso, cómo hace una tarea, y lo que corresponde es registrarlo y describirlo. Para eso hay otro formato: la descripción de un proceso. El anotador ordena lo que se dijo según las fuentes; la descripción ordena lo que se hace, en secuencia: qué lo dispara, quién hace cada paso, con qué, cuánto tarda, qué sale y qué falla. Las dos hojas se complementan: la parte 1 del anotador («qué hace hoy») dice que el proceso existe, y la descripción lo cuenta entero. El BABOK llama proceso de negocio a un conjunto de actividades que responde a un evento y transforma información y recursos en un resultado con valor, y modelo de proceso a sus diagramas con la información que los acompaña [99]. El ejemplo, el cierre de fin de mes de contabilidad, está en el Anexo D ([ejemplo: una entrevista que describe un proceso](Anexo-D-Formularios-Y-Repositorio.md#ejemplo-una-entrevista-que-describe-un-proceso)); para imprimir: [F20](Anexo-D-Formularios-Y-Repositorio.md#f20-descripción-de-un-proceso-11).

<details>
<summary>Evidencia: proceso de negocio, modelo de proceso y carril (BABOK [99])</summary>

- *business process*: *"An end-to-end set of activities which collectively responds to an event, and transforms information, materials, and other resources into outputs that deliver value directly to the customers of the process."* («un conjunto de actividades, de punta a punta, que en conjunto responde a un evento y transforma información, materiales y otros recursos en resultados que entregan valor directamente a los clientes del proceso.»)
- *process model*: *"A set of diagrams and supporting information about a process and factors that could influence the process."* («un conjunto de diagramas e información de apoyo sobre un proceso y sobre los factores que podrían influir en él.»)
- *swimlane*: *"A horizontal or vertical section of a process diagram that shows which activities are performed by a particular actor or role."* («una franja horizontal o vertical de un diagrama de proceso que muestra qué actividades hace un actor o un rol determinado.»)

</details>

**El anotador: una hoja por entrevista** (**Opinión**: la plantilla es una propuesta; sus partes siguen las seis fuentes del SWEBOK, más los ejemplos y las preguntas abiertas):

```text
Entrevista n.º ___          Fecha: ___________      Técnica: entrevista / observación / documentos / taller
Con quién:   nombre y puesto
Qué es:      acquirer / customer / usuario final / operator / otro

 1. Qué hace hoy          cómo lo resuelve hoy, con qué herramientas, cada cuánto      (entorno organizacional)
 2. Qué pide              sus palabras, textuales, entre comillas
 3. Para qué              qué cambia si funciona; cómo se daría cuenta de que salió bien (objetivos)
 4. Palabras del negocio  los términos que usa y qué significan para él                 (dominio)
 5. Reglas                lo que vale siempre o está prohibido                           (reglas de negocio)
 6. Cantidades y tiempos  cuántos, cada cuánto, cuánto puede esperar, en qué momento    (entorno operativo)
 7. Ejemplos              un caso normal, uno raro y uno extremo, con números
 8. Lo que no entra       lo que nombra pero no es para ahora                            (alcance)
 9. Quién más             los interesados que nombra, y los que nadie nombró             (stakeholders)
10. Preguntas abiertas    lo que no dijo o no quedó claro: la lista de la próxima entrevista
```

##### 2. El mapa de interesados

**Qué es.** La lista de todos los que tienen algo en juego en el sistema, con una fila por cada uno. El BABOK la llama *stakeholder list*: un catálogo de los interesados con sus atributos y su participación [99]. Nace de la primera entrevista: las personas que nombra quien hizo el pedido (la parte 9 de su hoja, «quién más») son sus primeras filas. Crece con cada entrevista: cada persona que alguien nombra, o que descubrís vos, es una fila nueva. La tabla del análisis de arriba es su forma más simple.

**Cómo se llena** (**Opinión**: las columnas son una propuesta). Una fila por interesado, por puesto y no por nombre:

```text
MAPA DE INTERESADOS · versión ___                 Fecha: ___________

Quién (por puesto)  el puesto o el área, no el nombre de la persona
Qué es              acquirer / customer / usuario final / operator / regulador / otro
Qué le importa      qué gana o qué pierde con el sistema, en sus palabras
Interés             alto / medio / bajo: cuánto lo afecta lo que se construya
Poder               alto / medio / bajo: cuánto puede cambiar el rumbo del proyecto
Quién lo nombró     quién te habló de él, o «nadie»: entonces es un hallazgo tuyo
¿Escuchado?         sí (en qué entrevista) / pendiente (para cuándo) / no se entrevista (por qué)
```

El interés y el poder ubican a cada interesado en una grilla de cuatro grupos, que se explica en «En el campo», junto con la versión 1 del mapa del ejercicio. Para imprimir: [F5](Anexo-D-Formularios-Y-Repositorio.md#f5-mapa-de-interesados-en-el-campo-el-mapa-de-interesados-11), en el Anexo D.

##### 3. El concepto de operaciones

**Qué es.** Una descripción corta y a grandes rasgos de cómo trabaja hoy la organización, en lo que toca al sistema: quién trae el trabajo, quién lo hace, con qué y qué sale al final. La norma la llama *concept of operations*, un enunciado *"in broad outline"* («a grandes rasgos») de lo que la organización supone o se propone (la definición completa está en la evidencia de arriba). Sirve para que cualquiera que llegue después entienda el escenario en dos líneas, antes de leer las entrevistas.

**Cómo se escribe** (**Opinión**: el modelo es una propuesta). Con las palabras del negocio, sin nombrar todavía el sistema que se va a construir:

```text
CONCEPTO DE OPERACIONES                           Fecha: ___________

Quién trae el trabajo   lo que dispara todo: los clientes, los pedidos, un vencimiento
Quién lo hace           los puestos que intervienen, en orden
Con qué                 las herramientas de hoy: papel, planillas, un sistema propio
Qué sale al final       el producto del proceso y a quién va
En una o dos oraciones  lo anterior, de corrido
```

**En el ejercicio:** «La distribuidora recibe pedidos de comercios minoristas y mayoristas por teléfono y por mensaje; dos personas de administración cargan a los clientes en un sistema propio; cada venta lleva un comprobante con su impuesto; y, cada fin de mes, contabilidad arma a mano la planilla de los clientes activos para facturar». Para imprimir: [F16](Anexo-D-Formularios-Y-Repositorio.md#f16-cómo-trabaja-la-organización-objetivo-y-alcance-11), en el Anexo D, junto con el objetivo y el alcance.

##### 4. El objetivo y el alcance: el resultado del paso

**Por qué.** La gerente dijo qué quiere, pero no para cuándo, ni cómo va a saber que salió bien, ni qué queda afuera; en el anotador, son las partes 3 y 8, «para qué» y «lo que no entra». Sin eso, la lista de pedidos crece sola.

**Concepto.**

- **Meta y objetivo.** El BABOK (*Business Analysis Body of Knowledge*), la guía de conocimiento del análisis de negocio que publica el IIBA, separa en su glosario la meta de negocio (un estado que la organización quiere alcanzar, en general cualitativo) del objetivo de negocio (un resultado medible que indica que la meta se alcanzó) [99].
- **Objetivos SMART.** Doran propuso en 1981 que un objetivo sea *Specific*, *Measurable*, *Assignable*, *Realistic* y *Time-related* [106]. Él mismo aclara que no todo objetivo tiene que cumplir las cinco letras: es una guía.
- **Alcance.** El BABOK define el alcance de la solución como el conjunto de capacidades que tiene que entregar para cubrir la necesidad del negocio [99]. El PMI (*Project Management Institute*), en su léxico de términos de gestión de proyectos, separa el alcance del producto (sus características y funciones) del alcance del proyecto (el trabajo para entregarlo), y llama *scope creep* a la expansión sin control de cualquiera de los dos [107].

<details>
<summary>Evidencia: meta, objetivo y alcance (BABOK [99], Doran [106], PMI [107])</summary>

- BABOK, *business goal*: *"A state or condition that an organization is seeking to establish and maintain, usually expressed qualitatively rather than quantitatively."* («un estado o una condición que una organización busca alcanzar y mantener, en general expresado de forma cualitativa y no cuantitativa.»)
- BABOK, *business objective*: *"An objective, measurable result to indicate that a business goal has been achieved."* («un resultado objetivo y medible que indica que se alcanzó una *business goal*.»)
- BABOK, *solution scope*: *"The set of capabilities a solution must deliver in order to meet the business need."* («el conjunto de capacidades que una *solution* tiene que entregar para cubrir la necesidad del negocio.»)
- BABOK, *scope*: *"The boundaries of control, change, a solution, or a need."* («los límites del control, del cambio, de una *solution* o de una necesidad.»)
- Doran: *"Ideally speaking, each corporate, department, and section objective should be:"* («idealmente, cada objetivo de la empresa, del departamento y de la sección debería ser:») *"Specific—target a specific area for improvement."* («específico: apuntar a un área concreta de mejora.») *"Measurable—quantify or at least suggest an indicator of progress."* («medible: cuantificar, o al menos sugerir un indicador de avance.») *"Assignable—specify who will do it."* («asignable: decir quién lo va a hacer.») *"Realistic—state what results can realistically be achieved, given available resources."* («realista: decir qué resultados se pueden alcanzar con los recursos disponibles.») *"Time-related—specify when the result(s) can be achieved."* («con plazo: decir cuándo se pueden alcanzar los resultados.»)
- Doran, sobre su propia sigla: *"It should also be understood that the suggested acronym doesn't mean that every objective written will have all five criteria."* («también hay que entender que la sigla propuesta no significa que todo objetivo escrito vaya a cumplir los cinco criterios.»)
- PMI: *"project scope. The work performed to deliver a product, service, or result with the specified features and functions."* («*project scope*: el trabajo que se hace para entregar un producto, servicio o resultado con las características y funciones especificadas.»); *"scope creep. The uncontrolled expansion to product or project scope without adjustments to time, cost, and resources."* («*scope creep*: la expansión sin control del alcance del producto o del proyecto, sin ajustar tiempo, costo y recursos.»)

</details>

**Análisis.** «Que las planillas salgan solas» es una meta, no un objetivo: no se puede medir. «Que contabilidad facture el mes sin cargar datos a mano, desde el cierre de marzo» sí es un objetivo: tiene área, medida, responsable y plazo (hipotético). Que el plazo sea realista (la R de Doran) lo pone a prueba la entrevista con contabilidad: no lo es, y se corre con el cambio C3 (más abajo, en el registro de cambios). El alcance dice qué entra y, tan importante como eso, qué no entra.

**Preguntas de juicio:**

- *Si un pedido nuevo aparece a mitad del trabajo, ¿es scope creep?* Sólo si entra sin ajustar tiempo, costo o recursos. Si se negocia y se ordena en la lista de trabajo (el *backlog*, que se presenta en §1.3), es un cambio de alcance controlado.
- *Si el objetivo no tiene plazo, ¿sirve?* Sirve como meta. Para saber si se cumplió, le falta la letra T.

**El modelo** (**Opinión**: es una propuesta, armada con las definiciones de arriba). Para imprimir, completo: [F16](Anexo-D-Formularios-Y-Repositorio.md#f16-cómo-trabaja-la-organización-objetivo-y-alcance-11), en el Anexo D (acá, la parte del objetivo y el alcance):

```text
OBJETIVO Y ALCANCE                                Fecha: ___________
Versión: ___   Reemplaza a la hoja: ___   Incorpora los cambios: C___
Estado: [ ] a discutir  [ ] aprobada  [ ] fijada en el baseline del ___

Meta        el estado que se quiere alcanzar, en palabras (cualitativa)
Objetivo    qué se logra · cómo se mide · quién responde · para cuándo
Alcance     incluye: lo que se va a hacer
            no incluye: lo que se nombró pero no es para ahora
Confirmó    quién lo validó y cuándo
```

**En el ejercicio** (hipotético):

```text
Meta:      dejar de perder días con las planillas, con la facturación al día
Objetivo:  contabilidad factura cada mes sin cargar datos a mano, desde el cierre de marzo; responsable: la gerente
Alcance:   incluye la carga de clientes (con su tipo y su dirección), los pedidos por internet, el comprobante con impuesto y la planilla mensual; no incluye pagos en línea, envíos ni integración con el sistema contable
Versión:   1, preliminar, después de la primera reunión (4/3)
```

**Cómo queda redactado.** El modelo ordena los datos. Para la carpeta, y para quien lea después, el objetivo y el alcance se redactan como un texto corto, que se lee de corrido y que quien contrató puede confirmar con su firma. Así quedaría la versión 1 (hipotética):

> **Objetivo y alcance del proyecto** · versión 1, preliminar · 4/3 · lo confirma: la gerente
>
> **Meta.** La distribuidora quiere dejar de perder días con las planillas y tener la facturación al día.
>
> **Objetivo.** Desde el cierre de marzo, contabilidad factura cada mes sin cargar datos a mano. Se va a dar por cumplido cuando la planilla de fin de mes salga del sistema, sin copiar ni cruzar listas a mano. Responde por el objetivo la gerente.
>
> **Alcance.** El proyecto incluye:
>
> - la carga de los clientes, con su tipo (comercio chico o mayorista) y la dirección de su comercio;
> - los pedidos por internet;
> - el comprobante de cada venta, con su impuesto;
> - la planilla mensual de los clientes activos.
>
> Por ahora no incluye los pagos en línea, los envíos ni la conexión con el sistema contable. La publicación de novedades queda para más adelante.
>
> **Lo que todavía no se sabe.** Las cantidades (cuántos clientes, cuántos pedidos por mes) no se conocen todavía (P5). Es una versión preliminar: la dijo una sola persona, y se confirma o se cambia en las entrevistas siguientes, con el registro de cambios.

**Una versión preliminar que evoluciona.** El objetivo y el alcance nacen en la primera reunión, con quien hizo el pedido, y son preliminares: los dijo una sola persona. Con ellos preparás las entrevistas siguientes, y en esas entrevistas aparecen propuestas para cambiarlos: algo que falta, algo que sobra, un plazo que no se puede cumplir. Ninguna propuesta se aplica sola ni se pierde:

- **Cada propuesta de cambio es una fila** en un registro: qué cambia, quién lo propone y en qué entrevista, por qué, quién decide y qué decidió. Se numera C1, C2… (C, de cambio).
- **Decide quien está a cargo de pactar el producto con vos**: quien contrató, la gerente en el ejercicio, porque ordena las prioridades y paga. Si en la primera reunión hay varios gerentes, se pregunta ahí mismo «¿quién decide si algo entra o sale?», y la respuesta queda en la carátula. Quien propone no decide, y vos tampoco.
- **Un cambio aprobado hace una versión nueva** del objetivo y el alcance, que dice qué cambios incorpora. La versión anterior queda.
- **Al validar con el cliente (§1.7), la última versión se aprueba y se fecha:** desde ahí es el *baseline*, y cambiarla pasa por un control de cambios formal.
- **¿Cambio o corrección?** Todo cambio a algo que ya confirmó un interesado es una propuesta con su número C en el registro, aunque parezca chico. Vale para el objetivo y el alcance, y también para los requisitos que vienen después: una ficha (§1.2), una historia (§1.4), una regla (§1.5) o un requisito que pesa en la arquitectura (§1.6). Lo propone cualquiera y lo decide quien contrató. Una corrección que no cambia el sentido, como una errata o una frase mejor escrita, se guarda con su mensaje y sin número C (**Opinión**: el criterio es una propuesta; el SWEBOK pone la gestión de cambios en el centro de la gestión de los requisitos [101]).

El PMI llama *change request* a la propuesta formal de modificar un documento o un *baseline*, y *change control* al proceso en el que esas modificaciones se identifican, se documentan y se aprueban o se rechazan. El BABOK agrega para qué sirve: que el impacto de un cambio se entienda y se acuerde antes de hacerlo [107] [99].

<details>
<summary>Evidencia: propuesta de cambio, control de cambios y <em>baseline</em> (PMI [107], BABOK [99])</summary>

- PMI, *change request*: *"A formal proposal to modify a document, deliverable, or baseline."* («una propuesta formal para modificar un documento, un entregable o un *baseline*.»)
- PMI, *change control*: *"A process whereby modifications to documents, deliverables, or baselines associated with the project are identified, documented, approved, or rejected."* («un proceso por el cual las modificaciones a documentos, entregables o *baselines* del proyecto se identifican, se documentan y se aprueban o se rechazan.»)
- PMI, *baseline*: *"The approved version of a work product that can be changed using formal change control procedures and is used as the basis for comparison to actual results."* («la versión aprobada de un producto de trabajo, que se puede cambiar mediante procedimientos formales de control de cambios y que sirve de base para comparar los resultados reales.»)
- BABOK, *change control*: *"Controlling changes to requirements and designs so that the impact of requested changes is understood and agreed-to before the changes are made."* («controlar los cambios a los requisitos y a los diseños, para que el impacto de los cambios pedidos se entienda y se acuerde antes de hacerlos.»)
- SWEBOK, §7.2 [101]: *"Change management is central to the management of requirements. This topic describes the role of change management, the procedures that need to be in place, and the analysis that should be applied to proposed changes."* («la gestión de cambios es central en la gestión de los requisitos. Este tema describe el papel de la gestión de cambios, los procedimientos que tienen que existir y el análisis que hay que aplicar a los cambios propuestos.»)
- SWEBOK, §7.4 [101]: *"Tracing is fundamental to performing impact analysis when requirements change."* («la trazabilidad es fundamental para analizar el impacto cuando los requisitos cambian.»)

</details>

**Ejemplo: el registro de cambios del análisis** (hoja 16 de la carpeta, abierta el 9/3; hipotético). Nace con el objetivo y el alcance, y después recibe también los cambios a los requisitos ya confirmados. Cada propuesta dice su impacto y qué hojas se actualizan si se aprueba: es el disparo de la actualización. Para imprimir: [F18](Anexo-D-Formularios-Y-Repositorio.md#f18-registro-de-cambios-del-análisis-11), en el Anexo D.

```text
Hoja 16 · abierta el 9/3      Registro de cambios del análisis

C1   9/3   Alcance: que los clientes carguen ellos mismos la dirección de su comercio
           Lo propone: administración (hoja 8, entrevista 2, el 6/3): «cada vez que un cliente se muda, nos llama para que se la cambiemos»
           Datos: hoja 11, la encuesta Q01, cerrada el 9/3: 15 de 22 la cargarían
           Impacto: una función más en el alcance; administración deja de cambiar direcciones a mano
           Decide: la gerente · aprobado el 11/3 → objetivo y alcance, versión 2
           Al aprobarse se actualizan: hoja 18 (objetivo y alcance, versión 2) e índice (hoja 2)

C2   9/3   Alcance: conectar la planilla con el sistema contable
           Lo propone: contabilidad (hoja 13, entrevista 3), para no copiar las facturas a mano
           Impacto: suma una conexión con otro sistema, el contable
           Decide: la gerente · rechazado el 11/3: queda para más adelante, en
           «no incluye»
           Al aprobarse se actualizan: no corresponde; la versión 2 lo anota en «no incluye»

C3   9/3   Objetivo: el plazo pasa del cierre de marzo al cierre de mayo
           Lo propone: contabilidad (hoja 13, entrevista 3): «para esa fecha no va a haber nada andando»
           Datos: hoja 14, el cierre de fin de mes, el último día hábil (el 31/3); el plan del análisis, que llega al baseline el 27/3
           Impacto: cambia el plazo del objetivo; el alcance no cambia. Mayo deja abril para construir la planilla, después de la carga de clientes
           Decide: la gerente · aprobado el 11/3 → objetivo y alcance, versión 2
           Al aprobarse se actualizan: hoja 18 (objetivo y alcance, versión 2) e índice (hoja 2)
```

El cambio C1 vuelve más adelante como una historia: la del domicilio, H7 (§1.4). C3 es el plazo que no se puede cumplir: lo detecta la entrevista con contabilidad (hoja 13, en «En el campo»), y la versión 2 lo corrige.

**Tres palabras para no confundirse.** En la carpeta de papel, una hoja nueva se ve. En el repositorio, el mismo archivo cambia muchas veces, y conviene separar tres cosas (**Opinión**: la definición de versión es una propuesta; las otras dos siguen a las fuentes):

- **Un cambio guardado** es cada vez que guardás algo en el repositorio, con un mensaje que dice qué cambió y por qué. En git se llama ***commit***. En la carpeta del análisis, el mensaje empieza con el número de hoja: «Hoja 10: mapa de interesados, versión 2».
- **Una versión** es un cambio de contenido acordado. Lleva un número entero en la cabecera de la hoja («Versión: 2») y una línea «Estado», y ocupa una hoja nueva en el índice. El documento vivo se sigue editando en el mismo archivo, y sus versiones anteriores quedan en el historial del repositorio. Una corrección que no cambia el sentido, como una errata, es un cambio guardado, pero no una versión.
- **El *baseline*** es lo aprobado y fijado en una fecha, que desde ahí cambia sólo por el control de cambios. La norma 29148 lo define como la versión aprobada formalmente, fijada en un momento de su ciclo de vida (§1.8). En el repositorio se marca con una **etiqueta** (en git, un *tag*): un nombre puesto a un cambio guardado, para volver a él cuando haga falta. Cómo se guarda y cómo se etiqueta está en el Anexo D, [«El historial»](Anexo-D-Formularios-Y-Repositorio.md#el-historial-un-cambio-guardado-por-hoja).

**Las versiones, una detrás de otra.** Es un solo documento, el objetivo y el alcance, con versiones. Cada versión es una hoja nueva (en el repositorio, un cambio con su mensaje), dice a cuál reemplaza y cuál es su estado, y la anterior queda en la carpeta (en el repositorio, en el historial). En el ejercicio (hipotético):

| Versión | Fecha | Estado | De dónde sale | Quién la confirma |
|---|---|---|---|---|
| 1 | 4/3 | Preliminar | La reunión exploratoria con la gerente (entrevista 1, hoja 3) | Nadie todavía: la dijo una sola persona |
| 2, propuesta | 9/3 | A discutir | La versión 1, más las propuestas de las entrevistas individuales: C1 (administración), y C2 y C3 (contabilidad) | Se lleva a una reunión de revisión con la gerente |
| 2, aprobada | 11/3 | Aprobada | La reunión de revisión: la gerente aprueba C1 y C3, y rechaza C2 | La gerente, el 11/3 |
| *Baseline* | 27/3 | Fijada | La validación con el cliente (§1.7): la versión 2 aprobada se fija junto con el resto del análisis | La gerente, en el acta de validación |

**Qué cambia la versión 2.** Suma al alcance que los clientes carguen la dirección de su comercio (C1) y corre el plazo del objetivo (C3): «Desde el cierre de mayo, contabilidad factura cada mes sin cargar datos a mano». El resto queda como en la versión 1.

La propuesta y la aprobada son dos hojas distintas: la propuesta muestra lo que se discutió, y la aprobada, lo que se decidió. Desde el *baseline*, un cambio ya no se decide en una charla: es un C en el registro de cambios del análisis, que decide la gerente, y si se aprueba entra a la lista de trabajo del capítulo 2 (§1.7, «Cuando terminás»).

**Cómo sabés de qué entrevista sale cada cambio.** Por la cadena de números, que se recorre en las dos direcciones:

1. La versión 2 aprobada dice «incorpora los cambios C1 y C3».
2. En el registro, C1 dice quién lo propuso, en qué hoja y con qué palabras: administración, en la hoja 8 (entrevista 2, del 6/3): «cada vez que un cliente se muda, nos llama para que se la cambiemos».
3. En la hoja 8 está la entrevista completa, con su contexto.

Al revés, desde una entrevista: la hoja 8 anota la propuesta y su número, C1, y el registro dice qué se decidió y en qué versión entró. Por eso cada cambio lleva un número, y cada versión, la lista de los cambios que incorpora.

#### Los casos difíciles

Las capas anteriores cuentan el paso cuando las cosas salen como se espera. Acá están las excepciones. En cada una, la regla es la misma: **no completás con lo que suponés, y no decidís por otro.** Anotás lo que pasó, dejás la pregunta abierta y buscás a la persona que decide (**Opinión**; los casos son hipotéticos).

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Contabilidad no tiene tiempo: está en el cierre del mes | No la salteás. Pedís veinte minutos después del cierre o le mandás por escrito tres preguntas cortas; mientras tanto, lo de la planilla queda como pregunta abierta | Contabilidad decide cuándo. Si la espera frena el trabajo, la gerente, que contrató y ordena las prioridades |
| Una de las personas de administración no quiere que la miren trabajar | Le explicás que se mira la tarea, no a la persona. Si igual no quiere, no se observa: quedan la entrevista y los documentos, y lo anotás en la carpeta | Esa persona. Observar a alguien se hace con su acuerdo |
| Dos personas usan la misma palabra con distinto sentido: para una de las personas de administración, «activo» es el que compró este mes; para contabilidad, el que no está dado de baja | Anotás las dos frases, textuales, con quién dijo cada una. No elegís vos | Contabilidad, que usa la planilla. Si el sentido toca a otras áreas, la gerente |
| Un papel dice otra cosa que una persona: la gerente dijo que los comercios chicos pagan impuesto, y el recibo de una venta chica a un comercio no tiene impuesto | No corregís ni el papel ni la frase. Anotás lo dicho y lo visto, y preguntás: «¿hay compras minoristas sin impuesto?» | Si el impuesto lo fija una norma, la norma. Cómo la aplica la empresa, la gerente |

El tercer caso se resuelve en las reglas del negocio (§1.5): quien se da de baja queda inactivo. El cuarto, en la conversación sobre el impuesto minorista (§1.4): paga sólo si la compra supera un monto.

#### En el campo: con el anotador en la organización

Hasta acá, la teoría del paso y sus productos. Esta parte es la dimensión práctica: leíste el paso, tomás el anotador y vas a la organización. ¿Qué vas a encontrar, qué pedís, qué preguntás, cómo ordenás lo que juntás y qué de la teoría estás aplicando?

**Qué escenario vas a encontrar** (**Opinión**, apoyada en lo que advierte el SWEBOK [101]):

- **Un relato del día a día, con el objetivo vago.** El SWEBOK advierte que los objetivos *"are often vaguely formulated"* («suelen formularse de manera vaga»). En el ejercicio, la gerente cuenta un dolor («perdemos días con las planillas») y un deseo («que las planillas salgan solas»), pero no cómo se daría cuenta de que salió bien.
- **Una sola voz.** Quien contrató habla por todos. El SWEBOK atribuye mucho software insatisfactorio a privilegiar a un grupo de *stakeholders* a costa de otros. En el ejercicio, contabilidad y administración todavía no hablaron.
- **Nadie nombra el entorno operativo**: cuántos clientes, cuánto puede tardar algo, quién mantiene el servidor. El SWEBOK pide buscarlo activamente. En el ejercicio, nadie nombró a quien mantiene el sistema que ya tienen.
- **Un proceso que ya existe**, con papeles, planillas y costumbres. El SWEBOK advierte que el software nuevo no debería forzar cambios no planificados en ese proceso.

**Qué debería haber y qué pedir.** Antes de preguntar, pedí lo que ya existe; es la técnica del análisis de documentos [99]:

- los documentos que hoy se usan: en el ejercicio, cada planilla que se usa hoy, un comprobante de cada tipo y capturas de la pantalla del sistema actual;
- de dónde salen las reglas: la norma o la disposición que fija el impuesto;
- quién es quién: el organigrama o, al menos, los nombres de quienes usan, reciben y mantienen lo que se va a construir;
- un rato para mirar trabajar a alguien (la observación [99]): administración cargando un cliente en el sistema actual, contabilidad armando la planilla del mes.

**Qué preguntás** (**Opinión**: el orden es una propuesta; las preguntas de cada parte están en la tabla de las seis fuentes, en el concepto):

1. Seguir el orden del anotador: primero cómo lo hacen hoy y qué piden; después para qué, las palabras, las reglas, las cantidades, los ejemplos, lo que no entra y quién más.
2. Escuchar la necesidad en palabras del cliente y anotarla textual, entre comillas. Si trae una solución («quiero exportar a Excel»), preguntar de qué se trata y para qué.
3. Reformular en voz alta: «Entonces, necesitás la lista de los clientes activos del mes para facturar, ¿es así?».
4. Pedir ejemplos con números y casos borde: «¿y si un cliente cerró su cuenta a mitad de mes?», «¿cuántos registros puede haber?».
5. Preguntar quién más está en la cancha: quién opera el servidor, quién recibe el archivo, si hay que cumplir alguna norma.

**Cómo ordenás lo que juntás: la carpeta del análisis.** Todo lo que juntás en el paso va a una sola carpeta, hoja por hoja. Puede ser de papel o una carpeta compartida con el equipo; lo que importa es cómo se ordena. Los formularios para imprimirla, con ejemplos guía adentro, y el árbol para armarla en el repositorio del proyecto están en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md#anexo-d-formularios-y-repositorio-de-la-carpeta-del-análisis). Tiene estas hojas:

| Hoja | Qué guarda | Cuándo nace |
|---|---|---|
| Plan del análisis | Las tareas, quién, cuánto duran, de qué dependen y qué hoja deja cada una, con su diagrama de Gantt (Anexo D) | Antes de salir; versión nueva cada vez que algo se corre |
| Portada del proyecto | Qué es el proyecto, para quién, en qué estado está, dónde está cada cosa y por dónde empezar a leer | Antes de salir; se actualiza al cerrar cada paso |
| Carátula | El pedido con sus palabras, quién lo hizo y cuándo | Antes de salir |
| Índice | Una línea por hoja: número, fecha, código, qué es, estado y a cuál reemplaza | Antes de salir; crece con cada hoja |
| Entrevista u observación | Lo que dijo o hizo una persona, con la plantilla del anotador | En cada reunión |
| Encuesta | El cuestionario, su prueba, el resultado en totales y el cruce con las entrevistas | Después de las entrevistas, si los interesados son muchos |
| Descripción de un proceso | Cómo se hace hoy una tarea, paso a paso: qué la dispara, quién, con qué, cuánto tarda y qué falla | Cuando alguien cuenta o muestra un proceso |
| Mapa de interesados | Quién es quién, qué le importa, cuánto pesa y si ya lo escuchaste | En la primera reunión; cambia con cada una |
| Guía de la entrevista siguiente | Para qué es, qué llevar, qué confirmar y qué preguntar | Antes de cada entrevista, desde la segunda |
| Registro de cambios del análisis | Cada propuesta de cambio al objetivo, al alcance o a un requisito ya confirmado: quién la hizo, su impacto, quién decidió, qué y qué hojas se actualizan | Con la primera propuesta |
| Inventario de documentos | Qué papeles te dieron, quién y cuándo, y qué muestran | Con el primer papel |
| Preguntas abiertas | Lo que falta saber, de dónde nació cada pregunta y a quién se le hace | En la primera reunión; se cierra pregunta por pregunta |
| Cierre del paso | Qué se sabe, qué no y qué sigue | Al terminar el paso |

Tres reglas la mantienen en orden:

- **Toda hoja lleva número y fecha.**
- **Nada se borra.** Si el mapa cambia, se agrega una versión nueva que dice a cuál reemplaza, y la anterior queda. Una pregunta respondida no se tacha: se le anota la respuesta, quién la dio y cuándo. Así se puede ver qué se sabía y desde cuándo.
- **El índice manda.** Una hoja que no está en el índice se pierde: para el equipo, no existe.

**La portada: por dónde empieza quien llega después.** Delante de todo va una hoja que no es sólo del análisis sino de todo el proyecto. Es para quien llega después, como un empleado nuevo, un programador que retoma el proyecto o alguien que quiere saber de qué se trata y empezar de cero. Dice qué es el proyecto y para quién, en qué estado está, quién es quién (por puesto), dónde está cada cosa y en qué orden leerla. En papel es la primera hoja del bibliorato; en el repositorio, el `README.md`. Su plantilla es [F0](Anexo-D-Formularios-Y-Repositorio.md#f0-portada-del-proyecto-en-el-campo-la-carpeta-del-análisis-11), en el Anexo D.

No es el acta de constitución del proyecto (*project charter*), que el PMI define como el documento con el que quien inicia o patrocina el proyecto autoriza formalmente que exista [107]. Si hay acta, la portada dice dónde está (**Opinión**: no encontré una norma de acceso abierto que fije el contenido de una portada así; las organizaciones lo resuelven con la carátula y el índice de sus biblioratos).

<details>
<summary>Evidencia: el acta de constitución del proyecto (PMI [107])</summary>

- *"project charter. A document issued by the project initiator or sponsor that formally authorizes the existence of a project and provides the project manager with the authority to apply organizational resources to project activities."* («*project charter*: el documento que emite quien inicia o patrocina el proyecto, que autoriza formalmente su existencia y le da al director del proyecto la autoridad para aplicar recursos de la organización a las actividades del proyecto.»)

</details>

**Opinión:** en las fuentes de requisitos citadas no encontré una forma de ordenar la carpeta hoja por hoja. Estas reglas vienen de la práctica administrativa del expediente: hojas numeradas, un índice y nada que se arranque.

**Ejemplo: el índice de la carpeta, después de la segunda entrevista** (hipotético):

```text
Carpeta del análisis · Portal de la distribuidora · Paso: escuchar (AN1)

Hoja  Fecha  Qué es
  1   2/3    Carátula: el pedido de la gerente
  2   2/3    Índice (esta hoja)
  3   4/3    Entrevista 1: la gerente
  4   4/3    Mapa de interesados, versión 1
  5   4/3    Inventario de documentos
  6   4/3    Preguntas abiertas
  7   4/3    Objetivo y alcance, versión 1
  8   6/3    Entrevista 2: administración
  9   6/3    Observación 1: administración cargando un cliente
 10   6/3    Mapa de interesados, versión 2 (reemplaza a la hoja 4)
```

**Dónde queda la carpeta.** Donde la vea el equipo: una carpeta compartida o el repositorio del proyecto, porque de ahí toman lo suyo los pasos siguientes (la tabla del final). Los papeles con datos de personas, como la planilla de contabilidad, que trae DNI, nombre y email, van aparte y con acceso restringido. En la carpeta queda la fila del inventario y, si hace falta, una copia con los datos tapados (**Opinión**).

**La hoja de cada entrevista.** Este es el ejemplo de la primera entrevista, con la gerente. Se llenó sólo con lo que dijo en el encargo (§I.2), usando la plantilla de la formalización. Lo que no dijo no se inventa: queda anotado como pregunta, entre signos de interrogación (¿…?), y pasa a las preguntas abiertas.

```text
Hoja 3 · 4/3 · E01          Entrevista n.º 1            Técnica: entrevista
Con quién:   la gerente, que contrató el desarrollo
Qué es:      acquirer

 1. Qué hace hoy          Vende a comercios minoristas y mayoristas; los pedidos llegan por teléfono y por mensaje, y se anotan en una planilla.
                          «dos personas de administración autorizadas a cargar a los clientes nuevos y a mantener sus datos al día, en un sistema que tenemos»
                          ¿Cómo cargan hoy un cliente en ese sistema?                     → P1
 2. Qué pide              «Queremos que los clientes puedan pedir por internet y que las planillas salgan solas»
 3. Para qué              «Todos los meses perdemos días con las planillas»
                          ¿Cómo se darían cuenta de que salió bien?                       → P2
 4. Palabras del negocio  cliente, comercio chico, mayorista, pedido, planilla, comprobante, activo
                          ¿Qué es un cliente «activo»?                                    → P3
 5. Reglas                El impuesto «no es el mismo para un comercio chico que para un mayorista». ¿Cuánto es cada uno?                                → P4
                          «los pedidos se mandan a la dirección de su comercio»
 6. Cantidades y tiempos  «todos los meses» (la planilla). ¿Cuántos clientes y pedidos? No dio cifras. → P5
 7. Ejemplos              ¿Algún ejemplo con números? Ninguno.                            → P6
 8. Lo que no entra       «Más adelante, queremos publicar novedades para los clientes»:
                          fuera del primer alcance, a confirmar
 9. Quién más             las dos personas de administración y contabilidad (las nombró); quien mantiene el sistema que ya tienen (nadie lo nombró)
10. Preguntas abiertas
    P1 ¿Cómo cargan hoy un cliente nuevo en el sistema que tienen? ¿Me lo pueden mostrar?
    P2 ¿Cómo se darían cuenta de que el sistema nuevo salió bien?
    P3 ¿Cuándo un cliente está «activo»?
    P4 ¿Cuál es el impuesto de cada tipo de venta?
    P5 ¿Cuántos clientes hay? ¿Cuántos pedidos por mes?
    P6 ¿Me pasan una copia de cada planilla y un comprobante de cada tipo?
```

**Pasar en limpio y confirmar** (**Opinión**: los plazos y el resumen son una propuesta). En la reunión anotás rápido, con el anotador. Ese mismo día, o al siguiente, pasás la hoja en limpio: completás lo que quedó a medias, ponés las marcas y armás las fichas de las preguntas. Después le mandás a la persona entrevistada un resumen corto de lo que entendiste: qué pidió, para qué, las palabras que usó y lo que quedó como pregunta. Si confirma, la hoja queda confirmada. Si corrige algo, la corrección se anota debajo, con su fecha, sin borrar lo anterior, y se guarda con un mensaje que dice por qué cambió. El estado de cada entrevista (hecha, en limpio o confirmada) va al índice, en su columna «Estado», y no a la hoja: así se ve en un solo lugar qué falta confirmar. Si querés grabar la reunión, pedís permiso antes y lo anotás en la hoja; la grabación no entra al repositorio (Anexo D, [las reglas de la carpeta](Anexo-D-Formularios-Y-Repositorio.md#el-repositorio-del-proyecto-dónde-va-cada-hoja)).

Es el escenario que anticipaba el SWEBOK: hay un dolor y un deseo, pero faltan la medida del éxito, las cantidades y los ejemplos. Los huecos no son un fracaso: son la lista de preguntas de la próxima entrevista. Las respuestas aparecen en los pasos siguientes: la de P4, en el recibo con impuesto (§1.4); la de P5, en el volumen de la planilla (§1.2 y §1.6).

**El mapa de interesados.** Después de la primera reunión ya podés escribir la primera versión. Tiene dos partes: una lista, que es lo que el BABOK llama *stakeholder list* [99], y una grilla que ubica a cada interesado según cuánto le importa el sistema y cuánto puede influir en él.

**La grilla de poder e interés.** Bryson, en un artículo sobre la gestión de interesados, la atribuye a Eden y Ackermann. Cruza dos preguntas: cuánto **interés** tiene cada interesado en el asunto (interés en el sentido de qué tiene en juego, no de curiosidad) y cuánto **poder** tiene para cambiar su futuro. Salen cuatro grupos [116]:

- los ***players*** (jugadores): tienen interés y mucho poder;
- los ***subjects*** (sujetos): tienen interés, pero poco poder;
- los ***context setters*** (los que fijan el contexto): tienen poder, pero poco interés directo;
- la ***crowd*** (el público): poco interés y poco poder.

<details>
<summary>Evidencia: la grilla de poder e interés (Bryson [116])</summary>

- *"Power versus interest grids are described in detail by Eden and Ackermann (1998: 121–5, 344–6)"* («las grillas de poder e interés las describen en detalle Eden y Ackermann (1998: 121–5, 344–6)»). La figura de la grilla lleva *"Source: Eden and Ackermann (1998: 122)"* («fuente: Eden y Ackermann (1998: 122)»).
- *"These grids array stakeholders on a two-by-two matrix where the dimensions are the stakeholder's interest (in a political sense as opposed to simple inquisitiveness …) in the organization or issue at hand, and the stakeholder's power to affect the organization's or issue's future."* («estas grillas ubican a los *stakeholders* en una matriz de dos por dos, cuyas dimensiones son el interés del *stakeholder* en la organización o en el asunto (en un sentido político, no de simple curiosidad) y su poder para influir en el futuro de la organización o del asunto.»)
- *"Four categories of stakeholders result: players who have both an interest and significant power; subjects who have an interest but little power; context setters who have power but little direct interest; and the crowd which consists of stakeholders with little interest or power."* («resultan cuatro categorías de *stakeholders*: los *players*, que tienen interés y un poder significativo; los *subjects*, que tienen interés pero poco poder; los *context setters*, que tienen poder pero poco interés directo; y la *crowd*, formada por *stakeholders* con poco interés y poco poder.»)
- *"Power versus interest grids typically help determine which players' interests and power bases must be taken into account in order to address the problem or issue at hand."* («las grillas de poder e interés suelen ayudar a determinar qué intereses y qué bases de poder hay que tener en cuenta para atender el problema o el asunto.»)
- **Una advertencia sobre la atribución.** Muchas guías llaman a esta grilla «matriz de Mendelow». El artículo de Mendelow de 1981 propone otra: *"a grid may be constructed using Power and Dynamism as the two axes"* («se puede construir una grilla con el poder y el dinamismo como ejes»), y la usa para decidir cómo observar el entorno. Acá se sigue la atribución de Bryson.

</details>

**Ejemplo: el mapa de interesados, versión 1** (hoja 4 de la carpeta, después de la primera reunión; hipotético):

| Quién (por puesto) | Qué es | Qué le importa | Interés | Poder | Quién lo nombró | ¿Escuchado? |
|---|---|---|---|---|---|---|
| La gerente | *Acquirer* | Dejar de perder días con las planillas y que contabilidad cierre el mes | Alto | Alto: contrató y ordena las prioridades | Pidió el sistema | Sí: entrevista 1, 4/3 |
| Contabilidad | *Customer*: recibe la planilla | Facturar a tiempo, sin cargar datos a mano | Alto | Medio: si la planilla no le sirve, no la acepta | La gerente | Pendiente: sin fecha |
| Las dos personas de administración | *Customer*: cargan a los clientes en el sistema actual | Cargar cada cliente una sola vez, sin errores ni demoras | Alto | Bajo | La gerente | Pendiente: 6/3 |
| Minoristas y mayoristas | Usuarios finales | Pedir y recibir el comprobante correcto | Medio | Bajo | La gerente | Por ahora no: se los conoce por sus recibos y por administración |
| Quien mantiene el sistema actual y su servidor | *Operator* | Que nada lo tire abajo | Bajo, hasta que algo falla | Alto: sin su servidor, no hay sistema | Nadie: salió de tu pregunta «¿quién mantiene el servidor?» | Pendiente: ¿quién es? |
| El organismo que fija el impuesto | Regulador | Que se cumpla su norma | Ninguno en este sistema | Alto: su norma no se negocia | Nadie: lo trae el impuesto que nombró la gerente | No se entrevista: se lee su norma |

El regulador también es un *stakeholder*: la nota de la definición de 29148 nombra a los organismos reguladores (§1.1, en la evidencia).

La misma lista, en la grilla:

| | **Poco poder** | **Mucho poder** |
|---|---|---|
| **Mucho interés** | *Subjects*: administración; minoristas y mayoristas | *Players*: la gerente; contabilidad |
| **Poco interés** | *Crowd*: quienes lean las novedades, cuando existan | *Context setters*: quien mantiene el servidor; el organismo del impuesto |

**Qué hacés con la grilla** (**Opinión**):

- **A los *players*** los escuchás primero y validás con ellos (§1.7).
- **A los *subjects*** los escuchás en su tarea: con entrevista y observación si son pocos; con una encuesta a una muestra, y una o dos entrevistas cortas, si son muchos. Saben cómo se trabaja de verdad.
- **De los *context setters*** averiguás temprano sus límites: qué aguanta el servidor, qué dice la norma. No piden nada, pero pueden frenarlo todo.
- **A la *crowd*** la tenés en cuenta, sin entrevistarla.

Dos de las seis filas no las nombró nadie: una salió de una pregunta tuya y la otra, de un impuesto. **Un interesado que nadie nombró también es un hallazgo.** El mapa cambia con cada reunión, y cada versión nueva es una hoja nueva que dice a cuál reemplaza. En el ejercicio, la fila de minoristas y mayoristas cambia con la encuesta (hipotético): en la versión 2 del mapa (hoja 10, 6/3), su columna «¿Escuchado?» dice «pendiente: encuesta Q01, del 7/3 al 9/3», y en la versión 3 (hoja 19), «sí: encuesta Q01, del 7/3 al 9/3».

**Preparar la entrevista siguiente.** El mapa dice a quién escuchar después; el objetivo y el alcance preliminares dicen qué confirmar con esa persona. Antes de cada entrevista armás una guía corta: para qué es la entrevista, qué llevás, qué parte del objetivo y el alcance tiene que confirmar esa persona, qué preguntas abiertas le tocan y qué preguntar por cada fuente. La guía no es un cuestionario para leer en voz alta: es lo que no te podés olvidar (**Opinión**). Para imprimir: [F17](Anexo-D-Formularios-Y-Repositorio.md#f17-guía-de-la-entrevista-siguiente-en-el-campo-11), en el Anexo D.

**Ejemplo: la guía de la entrevista con contabilidad** (hoja 12 de la carpeta; hipotético):

```text
Hoja 12 · 9/3                 Guía de la entrevista 3: contabilidad

Para qué:        confirmar lo que le toca del objetivo y el alcance (versión 1) y entender la planilla de fin de mes
Qué llevo:       la planilla D1, impresa; el objetivo y el alcance, versión 1
Para confirmar:  «contabilidad factura cada mes sin cargar datos a mano, desde el cierre de marzo»: ¿es lo que necesitan?, ¿es posible para marzo?
Sus preguntas:   P3 (qué es «activo»), P5 (cuántos clientes), P6 (copia de cada planilla)
Por fuente:      hoy: ¿cómo arman la planilla?  reglas: ¿a qué cliente se le factura? cantidades: ¿cuántas filas?  ejemplos: la del mes pasado, fila por fila
Quién más:       ¿alguien más recibe la planilla o la usa?
```

**Lo que respondió** (hoja 13, la entrevista 3; un recorte, hipotético). La pregunta de la guía tiene su respuesta en la hoja de la entrevista, con la razón, y de ahí sale una propuesta de cambio:

```text
Hoja 13 · 9/3 · E03          Entrevista n.º 3            Técnica: entrevista, con observación
Con quién:   contabilidad · recorte: lo que respondió a «Para confirmar» (guía, hoja 12)

 3. Para qué              «Sí, es lo que necesitamos: facturar sin copiar listas a mano»
                          ¿Es posible para marzo? «No: el cierre de marzo lo hacemos el 31, y para esa fecha no va a haber nada andando»
                          [INFIERO] el plan del análisis llega al baseline el 27/3; la planilla se construye después, y antes, la carga de clientes
                          → propuesta de cambio al objetivo: correr el plazo · C3 en el registro (hoja 16)
```

**La guía y el cuestionario.** La guía es lo que no te podés olvidar en una conversación, y se adapta a lo que te van contando. El cuestionario es lo contrario: las mismas preguntas cerradas para todos, con sus opciones a la vista, porque no vas a estar ahí para repreguntar. Por eso se arma con las opciones que ya dieron las entrevistas, y se prueba antes con dos o tres personas, en voz alta, para ver si se entiende (**Opinión**).

**Ejemplo: la encuesta a los clientes** (hoja 11 de la carpeta; hipotético). Los minoristas y los mayoristas son muchos y están dispersos: no se los puede entrevistar a todos. Después de la entrevista con administración (E02, hoja 8), que propuso que los clientes carguen su dirección, se arma una encuesta corta para una muestra. Va en una sola hoja con dos partes, el cuestionario y el resultado, y cierra el 9/3, antes de que la gerente decida el cambio C1 (11/3). La marca **[ENCUESTA n=22/40]** dice siempre sobre cuántas respuestas se midió: 22 de 40 enviadas. Para imprimir: [F29](Anexo-D-Formularios-Y-Repositorio.md#f29-encuesta-cuestionario-y-resultado-en-el-campo-11), en el Anexo D.

```text
Hoja 11 · 6/3                 Encuesta Q01: los clientes · cuestionario y resultado

1. CUESTIONARIO
Para qué:     la propuesta de administración en E02 (hoja 8): que los clientes carguen ellos mismos la dirección de su comercio; y cómo piden hoy
A quién:      los clientes minoristas y mayoristas · muestra: 40, la mitad de cada tipo, elegidos al azar de la lista de administración
Cómo llega:   por mensaje, con un enlace      Anónima: sí
Preguntas:    1. Si pudiera cambiar usted mismo la dirección de su comercio en el portal, ¿lo haría? (sí / no / no sé; sale de E02)
              2. ¿Cómo hace hoy sus pedidos? (por teléfono / por mensaje / de otra forma; sale de E01)
              3. ¿Algo más que quiera contarnos? (la única abierta)
Probada:      el 6/3, con 2 clientes, en voz alta: no entendían «dirección de entrega»; se cambió por «la dirección de su comercio»
Abierta:      del 7/3 al 9/3
La lista de contactos y las respuestas de cada persona: fuera del repositorio, en la carpeta aparte

2. RESULTADO                                                  Cierre: 9/3
Se mandaron 40 · respondieron 22 (55 %)
Pregunta 1:   sí 15 · no 5 · no sé 2                         [ENCUESTA n=22/40]
Pregunta 2:   por teléfono 12 · por mensaje 9 · de otra forma 1   [ENCUESTA n=22/40]
Pregunta 3:   4 comentarios; ninguno abre una pregunta nueva
Cruce:        E02 dijo «cada vez que un cliente se muda, nos llama para que se la cambiemos» · la encuesta: 15 de 22 la cargarían · coincide → la propuesta sigue: es C1 en el registro (hoja 16)
              E01 dijo que los pedidos llegan «por teléfono y por mensaje» · la encuesta: 21 de 22 · coincide
Sigue:        P12: ¿por qué 5 de 22 no la cargarían? Se pregunta en una o dos entrevistas cortas con clientes
```

Si un resultado no coincide con la entrevista que dio la opción, no elegís vos: se abre una pregunta (P) o, si toca algo ya confirmado, una propuesta de cambio (C).

**El inventario de documentos.** Cada papel que recibís, o que pediste y no llegó, es una fila. Lleva un número (D1, D2…; D, de documento), para poder nombrarlo desde las otras hojas. Es la técnica del análisis de documentos [99] puesta en una hoja.

**Ejemplo: el inventario, después de la segunda entrevista** (hoja 5; hipotético):

| N.º | Qué es | Quién lo dio y cuándo | Forma | Qué muestra | ¿Datos de personas? | Dónde está | Qué pregunta abre |
|---|---|---|---|---|---|---|---|
| D1 | La planilla que armó contabilidad el mes pasado | Contabilidad, por correo, 5/3 | Excel | Columnas: DNI, nombre, email y fecha de alta. No hay ninguna que diga quién está activo | Sí | Aparte, con acceso restringido; en la carpeta, esta fila y los nombres de las columnas | P3: ¿cómo eligen hoy las filas? |
| D2 | Un recibo minorista de una compra chica | Administración, en la entrevista 2, 6/3 | PDF | El total, sin línea de impuesto | Sí: el nombre del cliente | Aparte; en la carpeta, una copia con el nombre tapado | P7: ¿hay compras minoristas sin impuesto? |
| D3 | Un recibo mayorista | Administración, 6/3 | PDF | Una línea de impuesto y un código de importación | Sí: el nombre del cliente | Igual que D2 | P8: ¿qué es el código de importación y quién lo informa? |
| D4 | La norma del impuesto | Pedida a contabilidad el 6/3; no llegó | — | — | — | — | Sigue pendiente |
| D5 | Capturas de la pantalla de carga de clientes del sistema actual | Administración, en la observación 1, 6/3 | Imágenes | Los campos que se cargan: nombre, DNI, teléfono, email y tipo de cliente. No hay forma de sacar de ahí la lista de los clientes activos | Sí, en los ejemplos de la pantalla | Aparte; en la carpeta, una captura con los datos tapados | P10: ¿quién entra al sistema, el comercio o una persona del comercio? |

La planilla D1 es, además, de donde salen los campos del requisito de §1.2: DNI, nombre, email y fecha de alta.

**La ficha de cada documento del negocio.** Cuando el negocio nombra un documento que usa todos los días, como las planillas de la gerente, la fila del inventario no alcanza. Quien lea la carpeta después, el diseñador o el equipo, va a preguntar: «nos piden un sistema que gestione estas planillas; bien, ¿de qué se tratan?». La ficha responde antes de que pregunten. Tiene cinco partes (**Opinión**; el respaldo es la técnica del análisis de documentos [99] y el conocimiento del dominio como fondo de todo lo elicitado [101]):

1. **De qué se trata:** para qué existe y quién la usa.
2. **Una copia**, adjunta a la carpeta, con los datos de personas tapados.
3. **Su glosario:** cada columna y cada término, con lo que significa para quien la usa.
4. **Cómo se genera:** quién la arma, cuándo, con qué datos y de dónde salen, y a quién va.
5. **Qué le duele hoy.**

**Ejemplo: la ficha de la planilla de contabilidad** (hoja 15 de la carpeta; hipotético). La planilla de pedidos lleva su propia ficha.

```text
Hoja 15 · 9/3                 Ficha de documento: la planilla de fin de mes (D1)

De qué se trata:  la lista de los clientes activos del mes, para facturar.
                  La usa contabilidad; la mencionó la gerente.
Copia:            D1, con los datos de personas tapados (la original, aparte)
Glosario:         DNI            documento de la persona que figura como contacto del comercio (a confirmar: P10)
                  Nombre         nombre y apellido de esa persona
                  Email          a dónde se manda la factura
                  Fecha de alta  el día en que administración cargó al cliente
                  Activo         ¿qué es? No hay columna: contabilidad elige las filas a mano (P3)
Cómo se genera:   el último día hábil del mes, contabilidad copia los clientes del sistema actual y los cruza a mano con la planilla de pedidos
Qué le duele:     la carga a mano y los errores. [DICHO] la gerente: «siempre hay errores»
```

**Por qué importa: el método del clavo ardiente** (*planteo de quien escribe el documento; se contrasta abajo con las fuentes*). Es muy común que las conversaciones giren alrededor de conceptos que nadie define, como «la planilla». Quedan vagos, no se especifican y llegan así a la mesa de diseño. El diseñador rara vez habla con la persona que conoce la planilla: le deja al analista un gran signo de pregunta, sin saber qué preguntar. El analista, que no entendió que esa planilla tiene que implementarse, pregunta a medias y trae una especificación incompleta. La mesa de diseño inventa lo que le falta, para poder mostrarle algo al cliente. El cliente mira y dice «falta esto, falta aquello»; si tiene buena voluntad, hace una revisión completa. Así se arma un ciclo de rehacer: hay quien lo llama método ágil; quien escribe lo llama el método del clavo ardiente. Es un desgaste continuo que encarece el producto por un mal análisis: las partes se enojan, las diferencias se vuelven insalvables en cada vuelta, nacen egos y el equipo termina rompiéndose, con un resultado que no satisface a nadie.

**Frente a las fuentes (Opinión).** Ese ciclo no es lo que piden las fuentes ágiles, sino su ausencia. El Manifiesto Ágil pide lo contrario del diseñador sin contacto: *"Business people and developers must work together daily throughout the project."* («la gente del negocio y los desarrolladores tienen que trabajar juntos todos los días, durante todo el proyecto.») [97]. XP pone al cliente adentro del equipo (*Whole Team*) y le hace definir las pruebas (*Customer Tests*) [104]. El clavo ardiente toma la iteración y deja afuera la conversación: se itera sobre lo que se inventó, no sobre lo que se entendió. La ficha de cada documento es una defensa barata: deja escrito lo que el diseñador no va a poder preguntar.

**Las preguntas abiertas.** Cada pregunta lleva un número (P1, P2…; P, de pregunta) que no se vuelve a usar.

**Dónde nacen.** De cinco lugares:

1. **Una parte del anotador que quedó vacía.** La gerente no dijo cómo se daría cuenta de que el sistema salió bien (P2).
2. **Algo dicho sin número, sin ejemplo o con una palabra sin definir.** «Los clientes activos»: ¿qué es activo? (P3).
3. **Dos voces que no coinciden:** dos personas entre sí, o una persona y un papel. La gerente dijo que los comercios chicos pagan impuesto, y el recibo D2 no tiene impuesto (P7).
4. **Un papel que muestra algo que nadie dijo.** El código de importación del recibo D3 (P8).
5. **Alguien que se nombró y todavía no se escuchó, o a quien nadie nombró.** Quien mantiene el servidor (P9).

Hay una sexta señal, y es tuya: cada vez que estás por completar algo con lo que suponés, ahí hay una pregunta.

**Cómo se transcriben** (**Opinión**: la forma es una propuesta). Una ficha por pregunta, con:

- **la pregunta**, escrita para quien la va a responder: corta, con sus palabras y, si se puede, con las opciones a la vista («¿activo es el que compró en el mes o el que no está dado de baja?»);
- **a quién** se le hace;
- **dónde nació**: la hoja y la parte del anotador, o el documento;
- **el contexto**, con tres marcas que no se mezclan:
  - **[DICHO]**: lo que alguien dijo, textual, entre comillas y con quién lo dijo;
  - **[OBSERVADO]**: lo que viste en el trabajo o en un papel;
  - **[INFIERO]**: lo que deducís vos;
- **qué depende de la respuesta**: qué queda en suspenso mientras no se responde;
- **el estado**: abierta, respondida o descartada, con la fecha. Si se responde, va la respuesta, quién la dio y cuándo; la pregunta no se tacha.

**¿Hace falta anotar el contexto?** Sí. Sin el contexto, a las dos semanas nadie sabe por qué se hizo la pregunta, ni siquiera quien la escribió, y quien la responde no sabe qué se le está preguntando. Las marcas sirven para otra cosa más: cuando la respuesta llega, se ve enseguida qué parte de lo anotado era cierta y qué parte era una deducción tuya. El PMI llama *issue log* al documento donde se registran y se siguen los problemas abiertos, y *assumption log* al de los supuestos [107]. La hoja de preguntas abiertas hace los dos papeles en pequeño (**Opinión**).

**Ejemplo: dos fichas de la hoja de preguntas abiertas** (hoja 6; hipotéticas):

```text
P3   ¿«Activo» es el cliente que compró en el mes o el que no cerró su cuenta?
     A quién:     contabilidad, que usa la planilla
     Nació en:    hoja 3 (entrevista 1, la gerente), parte 4; creció en la hoja 8 (entrevista 2, administración)
     Contexto:    [DICHO] la gerente: «A fin de mes, contabilidad arma la planilla de los clientes activos, para facturar»
                  [DICHO] una persona de administración: «activo es el que compró este mes»
                  [OBSERVADO] la planilla D1 no tiene ninguna columna «activo»
                  [INFIERO] si activo es «compró en el mes», la planilla depende de las compras; si es «no cerró su cuenta», sólo de los clientes
     Depende:     qué filas trae la planilla, y cuántas (§1.2)
     Estado:      abierta · 6/3

P7   ¿Hay compras minoristas que no pagan impuesto?
     A quién:     la gerente
     Nació en:    el recibo D2, frente a la hoja 3, parte 5
     Contexto:    [DICHO] la gerente: el impuesto «no es el mismo para un comercio chico que para un mayorista»
                  [OBSERVADO] el recibo D2, de una compra chica, no tiene línea de impuesto
                  [INFIERO] puede haber un monto mínimo, o el recibo puede estar mal hecho
     Depende:     la regla del impuesto minorista (§1.4 y §1.5)
     Estado:      respondida · 9/3 · la gerente: «el minorista paga sólo en las compras grandes»; el monto exacto queda como P11
```

La respuesta de P7 abrió otra pregunta, la P11. Es lo normal: cada respuesta afina la anterior, hasta que la regla se puede escribir sin ambigüedad (§1.4).

**La hoja de cierre del paso.** Cuando las entrevistas dejan de traer novedades, cerrás el paso con una hoja que dice tres cosas (hipotética):

```text
Hoja 20 · 13/3                Cierre del paso: escuchar (AN1)

Qué se sabe:   quiénes son los interesados (mapa, versión 3); cómo se trabaja hoy; el objetivo y el alcance, versión 2 (hoja 18)
Qué no:        P5 (cuántos clientes y cuántos pedidos por mes), P9 (quién mantiene el servidor),
               P10 (quién entra al sistema, el comercio o una persona del comercio),
               P11 (desde qué monto paga el impuesto el minorista) y P12 (por qué
               5 de 22 clientes no cargarían la dirección de su comercio)
Qué sigue:     el paso 2 (§1.2), con las hojas de entrevista; P5 y P9 se llevan a la validación con el cliente (§1.7),
               donde se anota quién las trae; P11 se lleva al paso 4 (§1.4), para preguntarla al escribir las historias; P10 y P12 siguen abiertas
```

**Qué de la teoría estás aplicando.** Cada concepto del paso se vuelve algo que hacés con el anotador en la mano:

| Concepto | En el campo |
|---|---|
| *Stakeholder* y su clasificación | A quién visitás; la línea «Qué es» de cada hoja |
| *Stakeholder list* y la grilla de poder e interés | El mapa de interesados, en dos partes: la lista y la grilla |
| Elicitación proactiva | Llevar las preguntas escritas y buscar a los que nadie nombró |
| Técnicas: entrevista, observación, documentos, taller, encuesta | Cómo juntás la información de cada uno; la línea «Técnica» de la hoja; la encuesta, en su propia hoja (Q01) |
| Análisis de documentos | El inventario de documentos |
| *Issue log* y *assumption log* | La hoja de preguntas abiertas, con sus marcas [DICHO], [OBSERVADO] e [INFIERO] |
| Las seis fuentes de requisitos | Las partes 1 a 9 del anotador |
| *Concept of operations* | La primera oración que escribís al volver |
| Objetivo con sus letras SMART | La pregunta «¿cómo se darían cuenta de que salió bien, y para cuándo?» |
| Alcance | La parte 8: lo que nombran pero no es para ahora |

**Cuando volvés: a dónde va cada parte del anotador.** Nada de lo que anotaste se pierde: cada parte es la materia prima de un paso siguiente.

| Parte del anotador | La usa |
|---|---|
| 1. Qué hace hoy | El *concept of operations*, en este mismo paso |
| 2 y 3. Qué pide y para qué | Separar necesidad, solución y requisito (paso de análisis AN2, §1.2) |
| 4. Palabras del negocio | Las historias de usuario (paso de análisis AN4, §1.4) |
| 5. Reglas | Las reglas de negocio (paso de análisis AN5, §1.5) |
| 6. Cantidades y tiempos | Las condiciones del requisito (§1.2) y los requisitos que pesan en la arquitectura (paso de análisis AN6, §1.6) |
| 7. Ejemplos | Los criterios de aceptación (§1.4) |
| 8. Lo que no entra | El alcance, en este mismo paso |
| 9. Quién más | El mapa de interesados y la próxima entrevista |
| 10. Preguntas abiertas | La hoja de preguntas abiertas, la próxima entrevista y la validación con el cliente (paso de análisis AN7, §1.7) |
| El inventario de documentos | Los campos del requisito (§1.2) y las reglas del negocio (§1.5) |
| La hoja de cierre | El paso 2 (§1.2), que arranca con lo que se sabe y con la lista de lo que no |

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, o te lo salteaste, la flecha dice a qué parte volver.

1. Antes de salir abriste la carpeta con la portada, la carátula (el pedido en sus palabras) y el plan, y pediste la primera reunión. → [Preparar el escenario](#preparar-el-escenario)
2. Sabés qué es un interesado (*stakeholder*) y por qué no alcanza con escuchar a quien paga. → [Lo esencial](#lo-esencial) y [Más a fondo](#más-a-fondo-los-interesados-y-cómo-escucharlos)
3. En la reunión exploratoria con quien hizo el pedido, la entrevista 1, anotaste lo que dijo, preguntaste quiénes intervienen y cómo es el flujo, y nació el mapa de interesados. → [la hoja de entrevista](#1-una-hoja-de-notas-por-entrevista-el-anotador) y [el mapa](#2-el-mapa-de-interesados)
4. Escribiste cómo trabaja hoy la organización y la versión 1, preliminar, del objetivo y el alcance. → [el concepto de operaciones](#3-el-concepto-de-operaciones) y [el objetivo y el alcance](#4-el-objetivo-y-el-alcance-el-resultado-del-paso)
5. Antes de cada entrevista siguiente armaste una guía, y cada propuesta de cambio del objetivo o del alcance fue al registro, para que decida quien contrató. → [En el campo](#en-el-campo-con-el-anotador-en-la-organización) y [el objetivo y el alcance](#4-el-objetivo-y-el-alcance-el-resultado-del-paso)
6. Ordenaste lo que juntaste en la carpeta: hojas numeradas y fechadas, el inventario con la ficha de cada documento y las preguntas abiertas con su contexto. → [En el campo](#en-el-campo-con-el-anotador-en-la-organización)
7. Sabés qué hacer cuando algo sale mal: no completás con suposiciones ni decidís por otro. → [Los casos difíciles](#los-casos-difíciles)
8. Cerraste el paso con una hoja que dice qué se sabe, qué no y qué sigue. → [En el campo](#en-el-campo-con-el-anotador-en-la-organización), al final
9. La fila «En la carpeta» del paso está cumplida: lo que creaste, lo que actualizaste y lo que revisaste antes de cerrar. → [Preparar el escenario](#preparar-el-escenario)

### 1.2 Necesidad, solución y requisito (paso de análisis AN2)

**De qué se trata.** De las entrevistas se vuelve con frases: pedidos, deseos, palabras del negocio. Este paso las separa en tres cosas: qué necesita de verdad cada interesado, qué solución imaginó y qué tiene que cumplir lo que se construya, y en qué condiciones. Se trabaja con lo que dejó el paso 1: las hojas de entrevista (sobre todo lo que se pidió, para qué y las cantidades), el inventario de documentos y las preguntas abiertas. Lo que dejás es una ficha de requisito por pedido: el paso 3 la usa para elegir la forma de trabajar, y el paso 4, para escribir las historias; las condiciones con números van, además, al paso 6. Si a una ficha le falta el «para qué» o un número, este paso te devuelve al 1, a repreguntar.

**Cómo leer el Diagrama 3.** Es la misma zona de análisis del Diagrama 2, ahora con el paso 2 abierto: lo que se hace con cada pedido, en orden. Los demás pasos quedan en fila. Las flechas punteadas son la vuelta atrás, a repreguntar, y el atajo de las condiciones con números hacia el paso 6.

**Diagrama 3. El análisis, paso a paso: estás en separar**

```mermaid
flowchart TB
    AN1["AN1 Escuchar<br/>(la carpeta: entrevistas, documentos<br/>y preguntas abiertas)"] --> P
    subgraph AN2["AN2 Separar necesidad, solución y requisito · estás acá"]
        direction TB
        P["Cada pedido, con sus<br/>palabras textuales"] --> N["1. La necesidad:<br/>¿para qué?"]
        P --> S["2. La solución que imaginó<br/>el cliente, anotada aparte"]
        N --> T["3. Las palabras del negocio,<br/>traducidas a las del sistema"]
        T --> R["4. El requisito, con sus condiciones<br/>y sus limitaciones: ¿y si no?"]
        S --> F
        R --> F["Una ficha de requisito<br/>por pedido"]
    end
    F --> AN3["AN3 Elegir el camino"]
    AN3 --> AN4["AN4 Escribir historias<br/>o casos de uso"]
    AN4 --> AN5["AN5 Reglas del negocio"]
    AN5 --> AN6["AN6 Requisitos que pesan<br/>en la arquitectura"]
    AN6 --> AN7["AN7 Validar<br/>con el cliente"]
    F -.->|"las condiciones con números"| AN6
    N -.->|"falta el para qué o un número:<br/>repreguntar"| AN1
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del paso 1, con la carpeta del análisis: las hojas de entrevista, el inventario de documentos, las preguntas abiertas y la hoja de cierre |
| **Qué tener listo** | De cada hoja de entrevista, las partes 2 y 3 («qué pide» y «para qué») y la 6 («cantidades y tiempos»). La planilla de contabilidad (D1). Una ficha de requisito por pedido, que se ve en la formalización y se imprime del Anexo D (F9) |
| **A quién pedir** | A quien hizo cada pedido, un rato corto para repreguntar lo que falte: el «para qué», si no quedó anotado, y los números. Si hace falta una entrevista nueva, su hoja va igual a `01-escuchar/`, con el código siguiente (E04, si la última fue E03) y «Pedida desde: AN2» en la cabecera (**Opinión**) |
| **Qué leer antes** | Las frases textuales de la parte 2, una por una, y las preguntas abiertas que tocan cantidades (en el ejercicio, P5) |
| **Qué puede salir mal** | Que el cliente insista con la solución que pidió, o que nadie sepa los números. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Cada pedido tiene su frase textual y su «para qué», o una pregunta abierta que lo busca |
| **En la carpeta** | *Creás:* una ficha de requisito por pedido (F9), en `02-requisitos/`, desde la hoja 21. *Actualizás:* el índice; las preguntas abiertas que se responden; si una ficha cambia algo ya confirmado, un C en el registro de cambios. *Revisás:* cada archivo tiene su fila en el índice, y cada fila su archivo; cada versión nueva dice a cuál reemplaza; los cambios a lo confirmado están en el registro con su C; las preguntas respondidas se aplicaron en sus hojas; no hay papeles con datos de personas en el repositorio; `git status` está limpio y se hizo el `git push` |

#### Lo esencial

**El caso evidente.** En su entrevista, contabilidad dijo: «necesito la planilla de los clientes activos en Excel, como la armo ahora». La planilla es lo que pide; facturar cada mes sin errores es lo que necesita. Y para construir la planilla hay que decir qué tiene que traer y hasta dónde: qué campos, de qué clientes, cuántas filas.

**En una línea.** La **necesidad** es el problema que hay que resolver; la **solución** es una forma de resolverlo; el **requisito** expresa la necesidad: qué tiene que cumplir lo que se construya y en qué condiciones.

Con esto ya podés empezar. Pero hay pedidos que parecen requisitos y son deseos («que no sea lento»), y condiciones escondidas en un «siempre»: eso es lo que sigue, más a fondo.

#### Más a fondo: de la necesidad al requisito

**Contexto.** Contabilidad pidió «la planilla de los clientes activos en Excel, como la armo ahora». ¿Eso ya es el requisito?

**El planteo de quien escribe el documento** (*observación propia; se contrasta abajo con los estándares*):

- Todo nace de una necesidad del cliente: algo que no está cubierto, o que está cubierto pero no de manera satisfactoria. A veces el cliente no sabe cómo resolverlo; otras veces sabe lo que quiere, pero no cómo lograrlo.
- Entonces aparece el analista con una propuesta: «lo que necesitás es esto, y te lo puedo dar de esta manera y con esta forma». El cliente no queda conforme, porque su necesidad tiene requisitos que la propuesta no cumple.
- De ahí sale la definición: **el requisito expresa la necesidad.** Por ejemplo: necesito un reporte (la necesidad); tiene que filtrar, incluir tal o cual campo y respetar un estilo o una plantilla (las reglas que lo definen); y todo eso vale siempre que no se superen los 50 000 registros (las condiciones en que esas reglas se cumplen).
- Definir es acotar. En matemática, una fórmula se da junto con las condiciones en que vale: bajo estas condiciones y con estas reglas, esto es válido; fuera de ellas, no sabemos. Un requisito es igual: dice qué tiene que cumplirse y en qué condiciones.
- Un caso vivido por quien escribe: el cliente pide «exportar a Excel». Quien escribe lo acepta como necesidad y, en lugar de preguntar para qué, pregunta por el requisito: qué campos, con qué formato van los valores y qué pasa si alguien pide un millón de registros. Un programador promedio trabaja con pocos jugadores en la cancha: escribe la exportación, la prueba hasta que anda y la da por terminada. Muchas situaciones quedan libradas al azar; por ejemplo, que con muchos registros tarde demasiado o tire abajo el servidor. Todo esto nace de la pobreza de los elementos con que se narra la necesidad y se definen los requisitos.

**Concepto.** Tres fuentes definen estos términos y coinciden en lo esencial: la norma ISO/IEC/IEEE 29148, que ya apareció en §1.1; el IIBA, con el BABOK y su modelo de conceptos centrales (BACCM, *Business Analysis Core Concept Model*); y el SWEBOK (*Software Engineering Body of Knowledge*), la guía del cuerpo de conocimiento de la ingeniería de software que publica la IEEE Computer Society.

| Término | Qué es | Ejemplo del ejercicio |
|---|---|---|
| **Necesidad** | Un problema, una oportunidad o una restricción, con valor para alguien (IIBA) | «Contabilidad necesita facturar cada mes a los clientes activos» |
| **Solución** (*design*) | Una representación usable de una forma de resolverla (IIBA) | «Una planilla de Excel» |
| **Requisito** | El enunciado de una necesidad con sus *constraints* (limitaciones impuestas desde afuera) y sus *conditions* (cuándo se aplica), sin ambigüedad (ISO/IEC/IEEE 29148); una propiedad que el software tiene que tener para resolver un problema del mundo real (SWEBOK) | «La planilla incluye DNI, nombre, email y fecha de alta de los clientes activos del mes; hasta 50 000 filas en menos de 10 segundos» |

**Definir es acotar.** La *condition* de la norma es exactamente la idea de la fórmula con su dominio: un atributo medible que indica *"a circumstance or event under which a requirement applies"* («una circunstancia o un evento en el que el requisito se aplica»). Así como «a ÷ b» vale si b ≠ 0, «generar la planilla en segundo plano» vale si son más de 50 000 filas (cifra hipotética).

<details>
<summary>Evidencia: necesidad, requisito y solución (IIBA [98] [99], ISO/IEC/IEEE 29148 [100], SWEBOK [101])</summary>

- IIBA, BACCM [98]: requisito, *"a usable representation of a need."* («una representación usable de una necesidad.»); necesidad, *"a problem, opportunity, or constraint, with potential value to a stakeholder."* («un problema, una oportunidad o una *constraint*, con valor potencial para un *stakeholder*.»); diseño, *"a usable representation of a solution,"* («una representación usable de una *solution*,»).
- Glosario de la *BABOK Guide* [99]: necesidad, *"A problem or opportunity to be addressed."* («un problema o una oportunidad que hay que atender.»)
- ISO/IEC/IEEE 29148 [100]:
  - 3.1.19, requisito: *"statement which translates or expresses a need and its associated constraints and conditions"* («enunciado que traduce o expresa una necesidad y sus *constraints* y *conditions* asociadas»). Nota 2: *"A requirement is an expression of one or more particular needs in a very specific, precise and unambiguous manner."* («un requisito es la expresión de una o más necesidades particulares, de manera muy específica, precisa y sin ambigüedad.»)
  - 3.1.7, *constraint*: *"externally imposed limitation on the system, its design, or implementation or on the process used to develop or modify a system"* («limitación impuesta desde afuera al sistema, a su diseño o implementación, o al proceso con que se lo desarrolla o modifica»). Nota 1: *"A constraint is a factor that is imposed on the solution by force or compulsion and may limit or modify the design."* («una *constraint* es un factor que se le impone a la *solution* por fuerza u obligación, y puede limitar o modificar el *design*.»)
  - 3.1.6, *condition*: *"measurable qualitative or quantitative attribute that is stipulated for a requirement and that indicates a circumstance or event under which a requirement applies"* («*attribute* medible, cualitativo o cuantitativo, que se estipula para un requisito e indica una circunstancia o un evento en el que el requisito se aplica»).
- SWEBOK [101], §1.1: *"At its most basic, a software requirement is a property that must be exhibited by something in order to solve some problem in the real world."* («en lo más básico, un requisito de software es una propiedad que algo tiene que exhibir para resolver algún problema del mundo real.»)

</details>

**El preconcepto: «lo que pide el cliente es el requisito».** Es fácil copiar el pedido tal como viene y ponerse a construir: si pidió Excel, Excel. Pero el pedido trae la solución que el cliente imagina, no la necesidad ni sus condiciones. Copiarlo es quedarse con la parte que menos dice.

**Análisis: el caso del Excel, contra la definición.**

- **«Exportar a Excel» no cumple la definición de necesidad:** es una solución, un *design*. La necesidad es el problema que esa solución resolvería: facturar a tiempo. Si escribís el requisito sobre la solución pedida, perdés la posibilidad de ofrecer otra mejor; por ejemplo, un informe que le llegue a contabilidad automáticamente cada mes (hipotético).
- **El planteo de quien escribe, frente a la norma (Opinión).** Coincide con 29148 en lo central: el requisito expresa la necesidad, junto con sus *constraints* y sus *conditions*. Las condiciones del planteo («siempre que no se superen los 50 000 registros») son exactamente las *conditions* de la norma. Hay dos ajustes:
  - **«Un reporte» todavía es una solución.** Es el artefacto que se pide. La necesidad es lo que el reporte resuelve: facturar cada mes a los clientes activos.
  - **Lo que el planteo llama «reglas», la norma lo reparte en dos.** Qué campos incluir y qué filtrar es lo que el requisito le pide al sistema. El estilo o la plantilla, si los impone contabilidad, son *constraints*: vienen impuestos desde afuera. En este documento, «reglas» queda para las reglas del negocio (§1.5), que son otra cosa: por ejemplo, qué es un usuario «activo».
- **Fuera de las condiciones (Opinión).** En matemática, fuera del dominio la fórmula no dice nada. En software, fuera de la condición el sistema igual hace algo, y si nadie lo escribió, queda librado al azar: es el servidor que se cae del caso vivido. Por eso cada condición trae la pregunta «¿y si no?», y la respuesta es otro requisito («si son más de 50 000 registros, la planilla se genera en segundo plano y con aviso») o un límite explícito («no se piden más de 50 000»).
- **Las preguntas no compiten, se suman.** «¿De qué se trata?» trae el pedido, con la solución que el cliente imagina. «¿Para qué?» busca la necesidad (el problema y su valor) que hay detrás de esa solución. «¿Qué campos?, ¿con qué formato?, ¿cuántos registros?» definen el requisito.
- **«Que no sea lento» no es un requisito: es un deseo.** El SWEBOK pide enunciar los requisitos *"as clearly and as unambiguously as possible, and, where appropriate, quantitatively"* («con la mayor claridad y la menor ambigüedad posibles y, cuando corresponde, con cantidades») y advierte que *"Requirements that cannot be validated are really just “wishes.”"* («los requisitos que no se pueden validar son, en realidad, sólo “deseos”.») [101]. «Hasta 50 000 filas en menos de 10 segundos; si son más, en segundo plano y con aviso» sí es un requisito (cifras hipotéticas).
- **El millón de registros es un requisito no funcional.** Los requisitos funcionales dicen qué hace el sistema: qué comportamiento tiene y qué información maneja. Los no funcionales dicen cómo tiene que hacerlo: con qué desempeño y con qué calidad [99]. Para el SWEBOK, los no funcionales *"act to constrain the solution"* («restringen la solución») y a veces se llaman *"constraints or quality requirements"* («*constraints* o *quality requirements*») [101]. La norma de calidad del producto de software, ISO/IEC 25010, los ubica en la eficiencia de desempeño: la capacidad (*capacity*, cuánto aguanta) y el comportamiento en el tiempo (*time behaviour*, qué tan rápido responde) [103]. Se retoman en §1.6.

<details>
<summary>Evidencia: requisitos medibles, funcionales y no funcionales (BABOK [99], SWEBOK [101], ISO/IEC 25010 [103])</summary>

- Glosario de la *BABOK Guide* [99]: *functional requirement*, *"A capability that a solution must have in terms of the behaviour and information the solution will manage."* («una capacidad que una *solution* tiene que tener, en términos del comportamiento y de la información que va a manejar.»); *non-functional requirement*, *"A type of requirement that describes the performance or quality attributes a solution must meet. Non-functional requirements are usually measurable and act as constraints on the design of a solution as a whole."* («un tipo de requisito que describe los atributos de desempeño o de calidad que una *solution* tiene que cumplir. Los requisitos no funcionales suelen ser medibles y actúan como *constraints* sobre el diseño de la *solution* en su conjunto.»)
- SWEBOK §1.5: *"Software requirements should be stated as clearly and as unambiguously as possible, and, where appropriate, quantitatively."* («los requisitos de software deberían enunciarse con la mayor claridad y la menor ambigüedad posibles y, cuando corresponde, con cantidades.»); *"It is important to avoid vague and unverifiable requirements that depend for their interpretation on subjective judgment"* («es importante evitar requisitos vagos e inverificables, cuya interpretación depende de un juicio subjetivo»).
- SWEBOK §6.4: *"Requirements that cannot be validated are really just “wishes.”"* («los requisitos que no se pueden validar son, en realidad, sólo “deseos”.»)
- SWEBOK §1.3: *"Nonfunctional requirements are the ones that act to constrain the solution."* («los requisitos no funcionales son los que restringen la solución.»); *"Nonfunctional requirements are sometimes known as constraints or quality requirements."* («a veces se los llama *constraints* o *quality requirements*.») Entre sus clases nombra los *"performance requirements"* («requisitos de rendimiento»).
- ISO/IEC 25010, *performance efficiency* [103]: *capacity*, *"Degree to which the maximum limits of a product or system parameter meet requirements."* («grado en que los límites máximos de un parámetro del producto o sistema cumplen los requisitos.»); *time behaviour*, *"Degree to which the response time and throughput rates of a product or system, when performing its functions, meet requirements."* («grado en que el tiempo de respuesta y el *throughput* de un producto o sistema, al cumplir sus funciones, cumplen los requisitos.»)

</details>

**De las palabras del negocio a las del sistema.** La gerente y contabilidad hablan de clientes, comercios, pedidos y comprobantes. El sistema guarda esas mismas cosas, pero necesita además palabras propias, como el usuario (la cuenta para entrar), el permiso o el recibo. Esa traducción la hace el analista, en este paso, y tiene que quedar escrita, porque cada palabra nueva es una decisión. Zave y Jackson piden que toda la terminología de los requisitos salga del mundo del cliente, no de la máquina que se va a construir [117]. Evans advierte que cada lado habla su jerga y que traducir sin cesar empobrece lo que se aprende del negocio [118]. Por eso la tabla dice de dónde sale cada palabra del sistema y qué deja abierto:

| En el negocio (quién lo dice) | En el sistema | Qué deja abierto |
|---|---|---|
| Cliente: un comercio chico o un mayorista (la gerente) | Cliente, con su tipo: minorista o mayorista. Si entra al sistema para pedir, tiene además una cuenta de usuario | ¿Entra al sistema el comercio o una persona del comercio? (P10) |
| Las dos personas de administración autorizadas (la gerente) | Personas de administración, cada una con su cuenta de usuario y el permiso para cargar clientes | — |
| «Cargar a los clientes nuevos y mantener sus datos al día» (la gerente) | Alta, modificación y baja de clientes, y su listado: el ABM | ¿Qué pasa con un cliente que deja de comprar? Es la baja |
| Cliente activo (la gerente y contabilidad) | Cliente que no está dado de baja | Lo confirma contabilidad (P3) |
| Comprobante con impuesto (la gerente) | Recibo | — |
| La dirección del comercio (la gerente) | Domicilio del cliente | — |

**Usuario no es cliente** (*planteo de quien escribe el documento*, 27/12). Un cliente es una entidad del negocio: un comercio que compra, exista o no un sistema. Un usuario nace con el sistema: es la cuenta con la que alguien entra. Un cliente pasa a ser usuario sólo si entra al sistema, y lo mismo una persona de administración. Son dos cosas distintas, no dos nombres de la misma cosa.

**Opinión:** la tabla es la lección del caso. Sin ella, «usuario» llega al diseño como si lo hubiera dicho el cliente, y nadie sabe ya de qué persona real se habla. Evans va más lejos: propone un solo lenguaje, tomado del negocio, para todos, incluido el código. Este documento lo sigue: en el análisis y el proceso se habla de clientes, y en el código del capítulo 3 la entidad se llama `Cliente`; la cuenta para entrar es otra cosa.

<details>
<summary>Evidencia: las palabras del mundo del cliente (Zave y Jackson [117], Evans [118])</summary>

- Zave y Jackson [117]: *"All the terminology used in requirements engineering should be grounded in the reality of the environment for which a machine is to be built."* («toda la terminología de la ingeniería de requisitos debería estar anclada en la realidad del entorno para el que se va a construir una máquina.»); *"It is not necessary or desirable to describe (however abstractly) the machine to be built. Rather, the environment is described in two ways: as it would be without or in spite of the machine, and as we hope it will become because of the machine."* («no es necesario ni deseable describir, ni siquiera en abstracto, la máquina que se va a construir. En cambio, el entorno se describe de dos maneras: como sería sin la máquina o a pesar de ella, y como esperamos que llegue a ser gracias a ella.»)
- Evans [118]: *"Domain experts use their jargon while technical team members have their own language tuned for discussing the domain in terms of design."* («los expertos del dominio usan su jerga, mientras que los técnicos del equipo tienen su propio lenguaje, afinado para hablar del dominio en términos de diseño.»); *"Translation blunts communication and makes knowledge crunching anemic."* («la traducción embota la comunicación y vuelve anémica la elaboración del conocimiento.»); *ubiquitous language*: *"A language structured around the domain model and used by all team members within a bounded context to connect all the activities of the team with the software."* («un lenguaje estructurado alrededor del modelo del dominio, que usan todos los miembros del equipo dentro de un *bounded context* para conectar todas las actividades del equipo con el software.»)

</details>

**Preguntas de juicio:**

- *Si el cliente nombra una tecnología («en Excel», «con una app»), ¿es una necesidad?* Casi nunca: es una solución. Preguntá para qué. Pero si viene impuesta desde afuera («contabilidad sólo acepta .xlsx»), es una *constraint* del requisito.
- *Si un requisito no tiene número, ¿es requisito?* Si se puede verificar sin número («incluye el DNI»), sí. Si depende del juicio de alguien («rápido», «fácil»), es un deseo: falta la cifra.
- *Si el requisito vale «siempre», ¿no tiene condiciones?* Tiene una implícita. Hacela explícita: ¿siempre, aunque sean un millón de filas?

**Cómo reconocerlo en tu entorno.** Un pedido que nombra una herramienta suele ser una solución. Un adjetivo sin número («ágil», «seguro», «intuitivo») suele ser un deseo. Un «siempre» o un «todos» esconde una condición.

**Formalización.** Plantilla de requisito (**Opinión**: es una propuesta, armada con las partes de la definición de la norma):

```text
Necesidad:    quién necesita qué, y para qué
Requisito:    qué tiene que cumplir el sistema
Conditions:   en qué circunstancias se aplica
Constraints:  qué limitaciones vienen impuestas desde afuera
Medida:       cómo se verifica que se cumple
```

Aplicada al Excel (hipotético):

```text
Necesidad:    contabilidad necesita los clientes activos del mes para facturar
Requisito:    el sistema genera una planilla con DNI, nombre, email y fecha de alta de los clientes activos del mes
Conditions:   hasta 50 000 filas, en el momento; si son más, en segundo plano y con aviso
Constraints:  formato .xlsx, con la plantilla que usa hoy contabilidad (lo exige contabilidad); corre en el servidor actual
Medida:       hasta 50 000 filas en menos de 10 segundos; el portal sigue respondiendo
```

#### Los casos difíciles

La regla es la misma del paso 1: **no completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos).

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| El cliente insiste con su solución: «lo quiero en Excel, no en otra cosa» | Preguntás si viene impuesta desde afuera, por ejemplo porque el sistema contable sólo lee .xlsx. Si es así, es una *constraint* y se respeta. Si es una preferencia, anotás la necesidad y la solución pedida, y ofrecés la alternativa si la hay | El cliente: la necesidad es suya. Vos proponés; no imponés |
| Nadie sabe los números: «no sé cuántos clientes hay» | No inventás la cifra. Pedís un dato que la reemplace, como cuántos recibos se emitieron el mes pasado, o un rango. Si no hay nada, la condición queda como pregunta abierta, con un valor provisorio marcado como tal | Quien conoce el negocio, la gerente o contabilidad. El valor provisorio lo confirma el cliente en la validación (§1.7) |
| El pedido es un deseo sin medida: «que sea rápido» | Pedís un ejemplo con número: «¿cuánto es rápido?, ¿esperarías diez segundos?». Si la respuesta es «depende», preguntás de qué depende: ahí está la condición | Quien usa lo que se construye: en la planilla, contabilidad |
| El «para qué» no aparece: «lo necesitamos y listo» | No lo inventás. Preguntás qué pasa hoy sin eso, o qué pasaría si no se hiciera. Si igual no aparece, el requisito se escribe sin necesidad y se marca como pregunta abierta | La gerente, que contrató y puede decir para qué |

#### En el campo: con la carpeta sobre la mesa

Este paso se hace más en el escritorio que en la organización: la carpeta del paso 1 sobre la mesa, la ficha de requisito en blanco y, si falta algo, una vuelta corta para repreguntar.

**Qué escenario vas a encontrar** (**Opinión**, apoyada en el SWEBOK [101]):

- **Pedidos escritos como soluciones:** «en Excel», «con una app», «un botón que exporte». Son *designs*, no necesidades.
- **Adjetivos sin número:** «rápido», «fácil», «seguro». El SWEBOK advierte que un requisito que no se puede validar es sólo un deseo.
- **Un «siempre» o un «todos»** que esconde una condición: «todos los clientes», ¿aunque sean un millón?

**Qué pedir.** Lo que falte para las condiciones y las *constraints*: las cifras (cuántos clientes, cuántos pedidos por mes: P5), la planilla que se usa hoy (D1) y quién exige el formato, si alguien lo exige.

**Qué preguntás:**

1. «¿Para qué?», por cada pedido que trae una solución.
2. «¿Cómo lo hacen hoy?», para ver el proceso que el requisito no tiene que romper.
3. «¿Cuántos?, ¿cada cuánto?, ¿cuánto se puede esperar?», para las condiciones.
4. «¿Y si son más?», por cada condición: la respuesta es otro requisito o un límite.
5. «¿Esto lo exige alguien de afuera?», para separar las *constraints* de las preferencias.

**Cómo ordenás lo que juntás.** Una ficha de requisito por pedido, en la carpeta, con su número de hoja. La ficha dice de qué hoja de entrevista sale el pedido, qué documentos usa y qué preguntas abiertas la afectan. Así, cuando una pregunta se responde, sabés qué ficha cambiar. Si la ficha ya la confirmó un interesado, el cambio va al registro de cambios del análisis con su número C: es el criterio «¿cambio o corrección?» de §1.1 (el objetivo y el alcance, punto 4).

**Ejemplo: la ficha de requisito de la planilla** (hoja 21 de la carpeta; hipotético):

```text
Hoja 21 · 16/3                Ficha de requisito n.º 1

Sale de:      hoja 3 (E01, la gerente), parte 2; hoja 13 (E03, contabilidad); D1, la planilla del mes pasado
Pedido:       [DICHO] contabilidad: «necesito la planilla de los clientes activos en
              Excel, como la armo ahora»
Necesidad:    contabilidad necesita los clientes activos del mes para facturar
Solución pedida: una planilla de Excel
Requisito:    el sistema genera una planilla con DNI, nombre, email y fecha de alta de los clientes activos del mes
Conditions:   hasta 50 000 filas, en el momento; si son más, en segundo plano y con aviso
Constraints:  .xlsx, con la plantilla que usa hoy contabilidad (lo exige contabilidad)
Medida:       hasta 50 000 filas en menos de 10 segundos; el portal sigue respondiendo
Preguntas:    P3 (qué es «activo»): respondida; P5 (cuántos clientes): abierta, y las
              50 000 filas son un valor provisorio hasta que se responda
```

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Necesidad (IIBA) | La línea «Necesidad», que sale de la parte 3 de la hoja: el «para qué» |
| Solución, *design* (IIBA) | La línea «Solución pedida»: lo que el cliente imaginó, anotado aparte |
| Requisito, con *conditions* y *constraints* (29148) | Las líneas «Requisito», «Conditions» y «Constraints» |
| Requisitos claros y, cuando se puede, con cantidades (SWEBOK) | La línea «Medida» y la pregunta «¿cuánto es rápido?» |
| Un requisito que no se puede validar es un deseo (SWEBOK) | Cada adjetivo sin número se vuelve una pregunta abierta |

**Cuando terminás: a dónde va cada ficha.** A elegir el camino (paso de análisis AN3, §1.3) y a escribir las historias (paso de análisis AN4, §1.4). Las condiciones y las medidas, además, a los requisitos que pesan en la arquitectura (paso de análisis AN6, §1.6).

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, o te lo salteaste, la flecha dice a qué parte volver.

1. Llevaste a la mesa las hojas de entrevista (qué pidió cada uno, para qué y las cantidades), el inventario y las preguntas abiertas. → [Preparar el escenario](#preparar-el-escenario-1)
2. En cada pedido separaste la necesidad, la solución que imaginó el cliente y el requisito. → [Lo esencial](#lo-esencial-1) y [Más a fondo](#más-a-fondo-de-la-necesidad-al-requisito)
3. Tradujiste las palabras del negocio a las del sistema y dejaste escrito de dónde sale cada una. → [Más a fondo](#más-a-fondo-de-la-necesidad-al-requisito), la tabla de traducción
4. Escribiste cada requisito con sus condiciones y sus limitaciones, y a cada condición le preguntaste «¿y si no?». → [Más a fondo](#más-a-fondo-de-la-necesidad-al-requisito)
5. Convertiste los deseos sin número en preguntas. → [Los casos difíciles](#los-casos-difíciles-1)
6. Dejaste una ficha de requisito por pedido, con de dónde sale y qué preguntas abiertas la afectan. → [En el campo](#en-el-campo-con-la-carpeta-sobre-la-mesa)
7. La fila «En la carpeta» del paso está cumplida: lo que creaste, lo que actualizaste y lo que revisaste antes de cerrar. → [Preparar el escenario](#preparar-el-escenario-1)

### 1.3 Elegir el camino (paso de análisis AN3)

**De qué se trata.** Antes de escribir los requisitos en su forma final hay que decidir cómo va a trabajar el equipo, porque de eso depende la forma de lo que se escribe: historias o casos de uso, todo al principio o un poco en cada vuelta. Este paso no agrega requisitos: elige el camino. Se trabaja con las fichas del paso 2, con lo que todavía no se sabe (la hoja de cierre del paso 1) y con dos o tres datos del cliente: cada cuánto puede revisar lo construido y qué tan cerrado está el acuerdo. Lo que dejás es una hoja de decisión, con su porqué y con lo que haría cambiarla: el paso 4 la usa para elegir la forma de escribir, y el capítulo 2, para organizar el trabajo. Si después cambia lo que la sostenía, se vuelve a este paso.

**Cómo leer el Diagrama 4.** Es la zona de análisis con el paso 3 abierto: los datos que hacen falta, los caminos posibles y la decisión. Los demás pasos quedan en fila. La flecha punteada es la vuelta: si cambia lo que sostenía la decisión, se vuelve a decidir.

**Diagrama 4. El análisis, paso a paso: estás en elegir el camino**

```mermaid
flowchart TB
    AN1["AN1 Escuchar"] --> AN2["AN2 Separar<br/>(una ficha de requisito por pedido)"]
    AN2 --> D
    subgraph AN3["AN3 Elegir el camino · estás acá"]
        direction TB
        D["Tres datos: cada cuánto revisa el cliente,<br/>qué tan cerrado está el acuerdo<br/>y qué sabe hacer el equipo"] --> O["Los caminos posibles: Scrum + XP,<br/>Proceso Unificado, cascada;<br/>a uno iterativo se le puede sumar el spec"]
        O --> E["El camino elegido,<br/>con su porqué"]
        E --> H["La hoja de decisión,<br/>con lo que la haría cambiar"]
    end
    H --> AN4["AN4 Escribir: historias o<br/>casos de uso, según el camino"]
    AN4 --> AN5["AN5 Reglas del negocio"]
    AN5 --> AN6["AN6 Requisitos que pesan<br/>en la arquitectura"]
    AN6 --> AN7["AN7 Validar<br/>con el cliente"]
    H -.->|"organiza el trabajo"| CAP2(["Capítulo 2"])
    E -.->|"si cambia lo que la sostenía:<br/>volver a decidir"| D
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del paso 2, con una ficha de requisito por pedido, y de la hoja de cierre del paso 1, que dice qué todavía no se sabe |
| **Qué tener listo** | Las fichas de requisito; lo que fija el acuerdo con el cliente (fecha, precio y alcance, si están cerrados); y una hoja de decisión en blanco, que se ve en «En el campo» y se imprime del Anexo D (F10) |
| **A quién pedir** | A la gerente: cada cuánto puede mirar lo que se va construyendo, y si el alcance puede cambiar. Al equipo: cómo trabajó hasta ahora |
| **Qué leer antes** | El Diagrama 5 y la tabla «cuándo elegir cada camino», al final de «Más a fondo» |
| **Qué puede salir mal** | Que el cliente no pueda revisar seguido, que el contrato cierre todo o que el camino ya venga impuesto. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Sabés cada cuánto revisa el cliente, qué tan cerrado está el alcance y qué sabe hacer el equipo |
| **En la carpeta** | *Creás:* la hoja de decisión del camino (F10, `03-camino.md`, hoja 25). *Actualizás:* el índice y la línea «Estado» de la portada. *Revisás:* cada archivo tiene su fila en el índice, y cada fila su archivo; cada versión nueva dice a cuál reemplaza; los cambios a lo confirmado están en el registro con su C; las preguntas respondidas se aplicaron en sus hojas; no hay papeles con datos de personas en el repositorio; `git status` está limpio y se hizo el `git push` |

#### Lo esencial

**El caso evidente.** El equipo del ejercicio es nuevo, la gerente puede mirar lo construido cada dos semanas y la planilla de contabilidad todavía no está cerrada: los requisitos van a cambiar. Con eso, conviene trabajar en vueltas cortas y mostrarle al cliente, en cada vuelta, algo que funcione. En este documento, esa forma de trabajar es **Scrum + XP**: dos marcos de la corriente ágil que se presentan enseguida, más a fondo.

**En una línea.** El **camino** es la forma de trabajar del equipo. Decide **cómo** escribís los requisitos y **cuándo** los detallás. No cambia la necesidad, ni las reglas, ni la validación con el cliente.

Con esto ya podés elegir. Pero hay tres caminos, y cada uno escribe los requisitos de otra forma; los cursos los presentan como rivales, y no lo son: eso es lo que sigue, más a fondo.

#### Más a fondo: los caminos y cuándo se plantean los requisitos

**Contexto.** Ya sabés con quién hablar y qué es un requisito. Ahora tenés que escribirlos y ordenarlos. Ahí aparece la bifurcación: ¿historias o casos de uso? ¿Scrum, XP, Proceso Unificado? Los cursos los presentan por separado, como si fueran rivales. No lo son: responden preguntas distintas.

**Concepto: dos corrientes, la cascada como contraste y el *spec*, que se suma a un camino.** Una **corriente** agrupa caminos con la misma idea (la línea de Jacobson, la ágil); el **camino** es la forma concreta que sigue el equipo: Scrum + XP, el Proceso Unificado o la cascada.

- **La línea de Jacobson.** Ivar Jacobson inventó los casos de uso: el relato, paso a paso, de cómo alguien usa el sistema para lograr algo. Con Grady Booch y James Rumbaugh armó el Proceso Unificado (UP, por *Unified Process*): un proceso guiado por los casos de uso, centrado en la arquitectura, iterativo e incremental; es decir, se construye en vueltas y cada vuelta agrega una parte. Sus diagramas usan UML (*Unified Modeling Language*), un lenguaje gráfico para modelar software. UML es la notación, no la metodología.
- **La corriente ágil** toma su nombre del Manifiesto Ágil (2001) y no es un método, sino tres capas: el Manifiesto da los valores; Scrum y XP (*Extreme Programming*) son los marcos de trabajo; y las prácticas, como las historias de usuario o escribir la prueba antes que el código, dicen cómo se hace cada cosa. Se ve en detalle más abajo.
- **La cascada** pone todo el análisis al principio y después avanza paso a paso. Sirve de contraste para ver qué cambia en las otras dos.
- **El desarrollo guiado por especificaciones** (*spec-driven development*) es lo más nuevo, y no es una corriente ni un camino (**Opinión**; el porqué, en «¿Y el *spec*?»): es una forma de especificar y generar cada funcionalidad con asistentes de código con IA, que se suma a un camino iterativo. Primero se escribe la especificación (el *spec*), y de ella salen el plan, las tareas y el código. GitHub lo propone con su herramienta Spec Kit [109]; se ve en §2.4.

<details>
<summary>Evidencia: qué es un <em>spec</em> en el <em>spec-driven development</em> [109]</summary>

- Delimarsky, en el blog de GitHub: *"Instead of coding first and writing docs later, in spec-driven development, you start with a (you guessed it) spec. This is a contract for how your code should behave and becomes the source of truth your tools and AI agents use to generate, test, and validate code."* («en lugar de programar primero y documentar después, en el *spec-driven development* se empieza por un *spec* (como era de esperar). Es un contrato de cómo tiene que comportarse el código, y se vuelve la fuente de verdad que tus herramientas y tus agentes de IA usan para generar, probar y validar el código.»)

</details>

**Cómo leer el Diagrama 5.** Arriba están las dos corrientes: la línea de Jacobson y la corriente ágil. Abajo hay dos grupos que corren aparte y que vas a usar después: cómo se organiza el código (capas, hexagonal, Clean), que se ve en el capítulo 3, y dos ideas que no pertenecen a ninguna corriente: las reglas de negocio (§1.5) y el registro de decisiones de arquitectura (ADR, §3.3). Los nombres de abajo no hace falta entenderlos ahora; el diagrama sólo muestra que son otra pregunta.

**Diagrama 5. Las corrientes y sus puentes**

```mermaid
flowchart TB
    subgraph JA["Cómo se trabaja: la línea de Jacobson"]
        J["Casos de uso<br/>Jacobson (1992)"]
        UML["UML: la notación<br/>estándar desde 1997"]
        UP["Proceso Unificado (1999)<br/>guiado por casos de uso, centrado<br/>en la arquitectura, iterativo e incremental"]
        CK["Casos de uso escritos<br/>Cockburn (2000)"]
        J -->|"conducen"| UP
        UML -->|"notación del"| UP
    end
    subgraph AG["Cómo se trabaja: la corriente ágil"]
        XP["Historias de usuario<br/>XP, Kent Beck"]
        MAN["Manifiesto Ágil (2001)"]
        BDD["BDD: Dado / Cuando / Entonces<br/>North (2006)"]
        SC["Scrum: Product Backlog<br/>no prescribe historias"]
        MAN -->|"prácticas de las que sale"| BDD
    end
    subgraph AR["Cómo se organiza el código"]
        CAP["Capas: interfaz,<br/>lógica y datos"]
        HEX["Hexagonal: puertos y adaptadores<br/>Cockburn (2005)"]
        ON["Onion<br/>Palermo (2008)"]
        CL["Clean Architecture<br/>Martin (2012)"]
        HEX --> CL
        ON --> CL
    end
    subgraph FU["Fuera de las corrientes"]
        BR["Business Rules Manifesto (2003)"]
        ADR["Registro de decisiones (ADR)<br/>Nygard (2011)"]
    end
    UC2["Use-Case 2.0 (2016)<br/>casos de uso inspirados en historias"]
    UP --> UC2
    XP --> UC2
    J -->|"las clases de análisis (BCE)<br/>llegan a Clean (cap. 3)"| CL
```

<details>
<summary>Evidencia: la línea de Jacobson, el Proceso Unificado y UML [29] [66] [67] [70]</summary>

**Quién y qué.**

- Ivar Jacobson inventó los casos de uso. Lo dicen él y Cockburn en un texto que firmaron juntos: *"Ivar Jacobson, the inventor of use cases and co-creator of component-based development, UML and RUP"* («Ivar Jacobson, el inventor de los *use cases* y co-creador del *component-based development*, de UML y de RUP») [70].
- Su libro de 1992 lleva el enfoque en el título: *Object-Oriented Software Engineering: A Use Case Driven Approach* [29].
- En 1999, con Booch y Rumbaugh, presentó el Proceso Unificado (*Unified Process*, UP): *"First and foremost the Unified Process is a software development process."* («ante todo, el *Unified Process* es un proceso de desarrollo de software.») [66]

**El nombre de la corriente lo dan sus tres expresiones clave:** *"the real distinguishing aspects of the Unified Process are captured in the three key words—use-case driven, architecture-centric, and iterative and incremental."* («lo que de verdad distingue al *Unified Process* son tres expresiones clave: *use-case driven*, *architecture-centric* e *iterative and incremental*.») [66] En castellano se la suele llamar «desarrollo dirigido por casos de uso».

**UML no es la metodología: es la notación sobre la que se apoya.** *"The Unified Process uses the Unified Modeling Language when preparing all blueprints of the software system. In fact, UML is an integral part of the Unified Process—they were developed hand in hand."* («el *Unified Process* usa el *Unified Modeling Language* para preparar todos los planos del sistema. De hecho, UML es parte integral del *Unified Process*: se desarrollaron juntos.») [66] UML unificó tres métodos en una sola notación: *"Grady Booch, Rumbaugh, and Jacobson, working at Rational Software, unified these methods into a single notation and submitted it to the OMG for standardization."* («Grady Booch, Rumbaugh y Jacobson, que trabajaban en Rational Software, unificaron esos métodos en una sola notación y la presentaron al OMG para estandarizarla.»); *"OMG adopted UML 1.0 in 1997"* («el OMG adoptó UML 1.0 en 1997») [67]. La versión vigente es la 2.5.1 [67].

**Su nomenclatura**, según el artículo de 1999 [66]:

| Término | Qué es, en palabras del UP | Ejemplo en el ABM de clientes |
|---|---|---|
| *User* (actor) | *"The term user refers not only to human users but to other systems."* («el término *user* no se refiere sólo a usuarios humanos, sino también a otros sistemas.») | La persona de administración que carga clientes. También sería un *user* otro sistema que llamara a la API, por ejemplo una app móvil (§4.7) |
| *Use case* | *"A use case is a piece of functionality in the system that gives a user a result of value."* («un *use case* es una porción de funcionalidad del sistema que le da a un *user* un resultado de valor.») | CU-01 Cargar un cliente nuevo (§1.4). El resultado de valor: el cliente queda registrado y puede pedir por internet |
| *Use-case model* | *"All the use cases together make up the use-case model, which describes the complete functionality of the system."* («todos los *use cases* juntos forman el *use-case model*, que describe la funcionalidad completa del sistema.») | Los cuatro casos de uso del ABM (carga, modificación, baja y listado), con su actor, la persona de administración |
| *Analysis model* | Sirve *"to refine the use cases in more detail and to make an initial allocation of the behavior of the system to a set of objects that provides the behavior."* («para refinar los *use cases* con más detalle y hacer una primera asignación del comportamiento del sistema a un conjunto de objetos que lo proveen.») | La carga repartida entre un formulario (*boundary*), `CargarCliente` (*control*) y `Cliente` (*entity*): ver el Diagrama 25, en §3.5 |
| *Design model* | Define *"the use cases realized as collaborations among the subsystems, classes, and interfaces."* («los *use cases* realizados como colaboraciones entre los subsistemas, las clases y las interfaces.») | `CargarCliente`, `IClienteRepositorio`, `ClienteRepositorio` y `AppDbContext`, con sus proyectos y referencias (Diagrama 23, en §3.4) |
| *Use-case realization* | Lo que une un caso de uso con su diseño y su prueba: *"a use case (in the use-case model) can be traced to a use-case realization (in the design model) to a test case (in the test model)."* («un *use case* (en el *use-case model*) se puede seguir hasta una *use-case realization* (en el *design model*) y hasta un *test case* (en el *test model*).») | El Diagrama 28 (§3.7) es la realización de CU-01: muestra cómo colaboran las clases para cumplirlo. La prueba `Dni_repetido_se_rechaza` verifica su extensión 3a |
| *Implementation*, *deployment* y *test models* | Los componentes con el código fuente; los nodos físicos donde corren; y *"the test cases that verify the use cases"* («los *test cases* que verifican los *use cases*») | Los proyectos `Distribuidora.*`; el servidor donde corre `Distribuidora.Api` y el de la base; las clases `ClienteTests` y `CargarClienteTests` |
| *Phases* | *"Each cycle consists of four phases: inception, elaboration, construction, and transition."* («cada ciclo tiene cuatro fases: *inception*, *elaboration*, *construction* y *transition*.») | *Ilustrativo:* en *inception* se decide qué casos de uso entran; en *elaboration* se detalla CU-01 y se prueba la arquitectura de §3; en *construction* se completan los otros tres; en *transition* se entrega a los administradores |
| *Workflows* | *"The five workflows—requirements, analysis, design, implementation, and test—take place over the four phases"* («los cinco *workflows* (*requirements*, *analysis*, *design*, *implementation* y *test*) transcurren a lo largo de las cuatro fases») | Para CU-01: escribirlo (*requirements*), repartirlo en BCE (*analysis*), diseñar las clases (*design*), programarlas (*implementation*) y probarlas (*test*) |
| *Iteration* e *increment* | *"Each mini-project is an iteration that results in an increment."* («cada miniproyecto es una *iteration* que da como resultado un *increment*.») | *Ilustrativo:* la iteración 1 implementa los casos de uso de la carga (CU-01) y del listado (CU-04); su incremento es poder cargar clientes y listarlos |
| *Milestone* | *"Each phase terminates in a milestone."* («cada fase termina en un *milestone*.») | *Ilustrativo:* el fin de *elaboration*, cuando la carga funciona de punta a punta sobre la arquitectura elegida |
| *Architecture baseline* | El resultado de la elaboración: *"The result of this phase is an architecture baseline."* («el resultado de esta fase es una *architecture baseline*.») | Domain, Application, Infrastructure y un host, con CU-01 funcionando de punta a punta: el esqueleto de §3 |

</details>

<details>
<summary>Evidencia: ¿el Proceso Unificado es <em>plan-driven</em>? [59] [66] [69] [74]</summary>

**El término.** Boehm y Turner comparan dos familias de métodos con los nombres «ágiles» y «dirigidos por planes» (*plan-driven*) [74]. No pude abrir su texto para ver dónde ubican al Proceso Unificado, así que esa clasificación no la afirmo.

**Lo que el UP dice de sí mismo sobre los planes** [66]:

- *"To be most effective, the iterations must be controlled; that is they must be selected and carried out in a planned way. This is why they are mini-projects."* («para ser más efectivas, las *iterations* tienen que estar controladas: hay que elegirlas y llevarlas a cabo de forma planificada. Por eso son miniproyectos.»)
- *"A successful project will proceed along a straight course with only small deviations from the course the developers initially planned."* («un proyecto exitoso avanza en línea recta, con sólo pequeños desvíos respecto del rumbo que los desarrolladores planificaron al principio.»)
- *"At the end of the elaboration phase, the project manager is in a position to plan the activities and estimate the resources required to complete the project."* («al final de la fase de *elaboration*, el *project manager* está en condiciones de planificar las actividades y estimar los recursos necesarios para terminar el proyecto.»)

**Lo que dice el Manifiesto Ágil:** *"Responding to change over following a plan"* («responder al cambio por sobre seguir un plan») [59].

**Pero no es cascada.** El UP es iterativo e incremental, y reconoce *"that user needs and the corresponding requirements cannot be fully defined up front"* («que las necesidades de los usuarios y sus requisitos no se pueden definir del todo al principio») [66]. Además, la propia línea de Jacobson se acercó a lo ágil. Use-Case 2.0 es *"the new generation of use-case-driven development"* («la nueva generación del *use-case-driven development*»), *"inspired by user stories and the agile methodologies Scrum and Kanban"* («inspirada en las *user stories* y en las metodologías ágiles Scrum y Kanban») [69].

**Opinión: la respuesta corta es «sí, pero iterativo».** El UP planifica las iteraciones, fija fases con *milestones*, estima después de la elaboración y trata el desvío del plan como un riesgo a reducir. Ese es el rasgo de la familia *plan-driven*. Lo que no hace es definir todo al principio y ejecutarlo de una vez: eso sería la cascada.

</details>

<details>
<summary>Evidencia: la corriente ágil, el Manifiesto, XP, Scrum y BDD [59] [60] [61] [62]</summary>

- **El Manifiesto Ágil** es de 2001 [59]. Sus cuatro valores:
  - *"Individuals and interactions over processes and tools"* («los individuos y las interacciones por sobre los procesos y las herramientas»);
  - *"Working software over comprehensive documentation"* («el *working software* por sobre la documentación exhaustiva»);
  - *"Customer collaboration over contract negotiation"* («la colaboración con el cliente por sobre la negociación de contratos»);
  - *"Responding to change over following a plan"* («responder al cambio por sobre seguir un plan»).

  Entre sus 17 firmantes están Kent Beck, Ron Jeffries, Alistair Cockburn, Martin Fowler, Robert C. Martin, Ken Schwaber y Jeff Sutherland [59].
- **Las historias de usuario vienen de XP** (*Extreme Programming*). Fowler: *"Kent Beck first introduced the term as part of Extreme Programming"* («Kent Beck introdujo el término como parte de *Extreme Programming*»). Su definición: *"User Stories are chunks of desired behavior of a software system."* («las *User Stories* son porciones del comportamiento deseado de un sistema de software.») [60]
  - *Ejemplo en el ABM:* H1 de §1.4, «Como persona de administración, quiero cargar un cliente nuevo…», es una porción: la carga, sin la modificación ni la baja.
- **Scrum no prescribe historias.** La guía de Scrum de 2020 no menciona las historias de usuario; se buscó en el texto completo el 22/12/2026 [61].
  - Lo que define es el *Product Backlog*: *"The Product Backlog is an emergent, ordered list of what is needed to improve the product."* («el *Product Backlog* es una lista emergente y ordenada de lo que hace falta para mejorar el producto.»)
    - *Ejemplo en el ABM:* *Ilustrativo:* H1 carga, H4 listado, H2 modificación y H3 baja, en el orden en que el negocio las necesita.
  - Deja lugar a otras prácticas: *"The Scrum framework is purposefully incomplete, only defining the parts required to implement Scrum theory."* («el *framework* de Scrum es incompleto a propósito: sólo define las partes necesarias para implementar la teoría de Scrum.»); *"Various processes, techniques and methods can be employed within the framework."* («dentro del *framework* se pueden usar distintos procesos, técnicas y métodos.») [61]

  Un equipo Scrum que escribe su backlog como historias las toma de XP, no de Scrum.
- **Los criterios Dado / Cuando / Entonces vienen de BDD** (*behaviour-driven development*). Dan North, 2006: *"My response is behaviour-driven development (BDD). It has evolved out of established agile practices"* («mi respuesta es el *behaviour-driven development (BDD)*. Surgió de prácticas ágiles ya establecidas») [62]. Su plantilla: *"Given some initial context (the givens), When an event occurs, Then ensure some outcomes."* («Dado un contexto inicial (los *givens*), Cuando ocurre un evento, Entonces asegurar ciertos resultados.») [62]
  - *Ejemplo en el ABM:* el criterio E2 de §1.4. Dado que ya existe un cliente con DNI 30111222, Cuando administración intenta cargar otro con ese DNI, Entonces se rechaza con «El DNI ya está registrado.».

</details>

**Cómo se estructura la corriente ágil.** No es un método, sino tres capas que se apoyan una en la otra.

| Capa | Qué es | Qué define | Fuente |
|---|---|---|---|
| Valores y principios | El Manifiesto Ágil | Qué se prioriza: individuos, *working software*, colaboración, respuesta al cambio | [59] [97] |
| Marcos y métodos | Scrum y XP, entre otros | Scrum, cómo se organiza el trabajo; XP, cómo se construye el software | [61] [104] |
| Prácticas | Historias de usuario, criterios Dado / Cuando / Entonces (BDD), Example Mapping, TDD, integración continua; se presentan abajo y en §1.4 | Cómo se hace cada cosa concreta | [60] [62] [102] [104] |

- **Scrum** se define a sí mismo como *"a lightweight framework that helps people, teams and organizations generate value through adaptive solutions for complex problems."* («un *framework* liviano que ayuda a personas, equipos y organizaciones a generar valor mediante soluciones adaptativas para problemas complejos.») [61]
  - El equipo: *"The Scrum Team consists of one Scrum Master, one Product Owner, and Developers."* («el *Scrum Team* está formado por un *Scrum Master*, un *Product Owner* y los *Developers*.») El *Product Owner* ordena la lista de trabajo y responde por el valor del producto; el *Scrum Master* ayuda a que el equipo y la organización entiendan y usen Scrum; los *Developers* construyen [61].
  - Tres artefactos: el *Product Backlog*, la lista ordenada de todo lo que hace falta para el producto (en el texto, la lista de trabajo o el *backlog*); el *Sprint Backlog*, lo elegido para el *sprint* más el plan para hacerlo; y el *Increment*, lo terminado en el *sprint*, que tiene que poder usarse [61].
  - Los eventos: el *Sprint*, un ciclo de duración fija, de un mes o menos, que contiene a los demás. Dentro de él están la *Sprint Planning*, donde se planifica el ciclo; la *Daily Scrum*, quince minutos por día para revisar el avance; la *Sprint Review*, donde se muestra lo hecho y se decide cómo seguir; y la *Sprint Retrospective*, donde el equipo revisa cómo trabajó [61].
- **XP**, según Ron Jeffries: *"Extreme Programming is a discipline of software development based on values of simplicity, communication, feedback, courage, and respect."* («*Extreme Programming* es una disciplina de desarrollo de software basada en los valores de simplicidad, comunicación, *feedback*, coraje y respeto.») [104] Sus prácticas, con los nombres de Jeffries y su traducción: *Whole Team* (todo el equipo junto, con el cliente), *Planning Game* (la planificación con el cliente), *Customer Tests* (las pruebas que define el cliente), *Small Releases* (entregas chicas y frecuentes), *Simple Design* (diseño simple), *Pair Programming* (programar de a dos), *Test-Driven Development* (TDD: escribir la prueba antes que el código), *Design Improvement (Refactoring)* (mejorar el diseño del código sin cambiar lo que hace), *Continuous Integration* (integrar el código de todos varias veces al día), *Collective Code Ownership* (el código es de todo el equipo), *Coding Standard* (un mismo estilo de código), *Metaphor* (una imagen compartida de cómo funciona el sistema) y *Sustainable Pace* (un ritmo de trabajo sostenible). Las historias de usuario nacieron en XP [60].

**Diagrama 6. Cómo se estructura la corriente ágil** (el agrupamiento de las prácticas de XP es propio)

```mermaid
flowchart TB
    M["Manifiesto Ágil (2001)<br/>valores y principios"]
    M --> SC["Scrum<br/>cómo se organiza el trabajo"]
    M --> XP["XP<br/>cómo se construye"]
    SC --> SCR["Equipo<br/>Product Owner · Scrum Master · Developers"]
    SC --> SCA["Artefactos<br/>Product Backlog · Sprint Backlog · Increment"]
    SC --> SCE["Eventos<br/>Sprint: Planning · Daily · Review · Retrospective"]
    XP --> XPP["Planificar<br/>Planning Game · Small Releases · historias"]
    XP --> XPT["Probar<br/>Customer Tests · TDD"]
    XP --> XPC["Codificar<br/>Pair Programming · Refactoring · CI"]
    XPT -.->|"surgió de prácticas<br/>ágiles establecidas"| BDD["BDD (2006)<br/>Dado / Cuando / Entonces"]
    SCA -.->|"Scrum no dice cómo<br/>escribir los ítems"| XPP
```

Las flechas que salen del Manifiesto marcan capas, no origen: XP es de fines de los años noventa [114], anterior al Manifiesto, y entre sus firmantes están Kent Beck, Ken Schwaber y Jeff Sutherland [59].

**Opinión: cómo encajan.** Scrum organiza el trabajo y deja huecos a propósito (*"purposefully incomplete"*); los equipos los llenan con las prácticas de XP: escriben el *Product Backlog* como historias y prueban con TDD. El ADR no está en este árbol: no es una práctica ágil, sino de arquitectura (§3.3).

**Las dos corrientes, frente a frente.**

- Martin Fowler, uno de los firmantes del Manifiesto, las ubica en 2003 en el mismo lugar, con funciones distintas [68]:
  - *"Use cases and stories are similar in that they are both ways to organize requirements."* («los *use cases* y las *stories* se parecen en que las dos son formas de organizar requisitos.»)
  - *"Use cases organize requirements to form a narrative of how users relate to and use a system."* («los *use cases* organizan los requisitos en una narración de cómo los usuarios se relacionan con un sistema y lo usan.»)
  - *"XP stories (and similar things, often called features) break requirements into chunks for planning purposes."* («las *stories* de XP (y cosas parecidas, a menudo llamadas *features*) parten los requisitos en porciones para poder planificar.»)
    - *Ejemplo en el ABM:* el caso de uso de la carga (CU-01) cuenta la carga entera, con sus extensiones 2a y 3a; la historia de la carga (H1) es la porción que se estima y se pone en el *backlog*.
- Desde el lado ágil: *"User stories are usually easier to estimate and prioritize than use cases or long lists of requirement statements."* («las *user stories* suelen ser más fáciles de estimar y priorizar que los *use cases* o que largas listas de requisitos.»); *"Use cases are often too large to estimate usefully."* («los *use cases* suelen ser demasiado grandes para estimarlos de forma útil.») [71]
- Desde el lado de Jacobson: los casos de uso *"have been part of the inspiration for more-recent techniques such as user stories"* («fueron parte de la inspiración de técnicas más recientes, como las *user stories*») [69].
- **Hay personas que cruzan las dos.** Cockburn firmó el Manifiesto Ágil [59] y escribió el libro de referencia sobre casos de uso [36]. Robert C. Martin también firmó el Manifiesto [59], y en Clean Architecture llama *use cases* al segundo círculo y cita BCE, de Jacobson [28] [29].

| | Línea de Jacobson | Corriente ágil |
|---|---|---|
| Unidad de requisito | Caso de uso: la interacción completa, con extensiones | Historia: una porción de comportamiento para planificar |
| Cómo se confirma | *Test model*: casos de prueba que verifican los casos de uso | Criterios de aceptación Dado / Cuando / Entonces |
| Notación | UML: casos de uso, clases, secuencia | No prescribe ninguna |
| Proceso | UP: fases, *workflows*, iteraciones planificadas | Scrum, XP y otros: *backlog* ordenado e iteraciones cortas |
| Trazabilidad | Explícita: caso de uso → realización → prueba | Historia → criterio → prueba |

**¿En qué momento se plantean los requisitos?**

Hay tres respuestas, y cada una corresponde a una familia: todos al principio (la cascada), sobre todo al principio pero refinados en cada iteración (el Proceso Unificado), o todo el tiempo, con el detalle justo antes de construir (la corriente ágil).

**Diagrama 7. Cuándo se plantean los requisitos en cada familia**

```mermaid
flowchart LR
    subgraph CA["Cascada (Royce, 1970)"]
        direction LR
        R1["Requisitos del sistema<br/>y del software"] --> A1["Análisis y diseño"] --> C1["Código"] --> T1["Prueba"]
    end
    subgraph UP["Proceso Unificado"]
        direction LR
        I2["Inception<br/>casos de uso críticos"] --> E2["Elaboration<br/>la mayoría, en detalle"] --> C2["Construction<br/>el resto"] --> T2["Transition"]
    end
    subgraph AG["Ágil (XP y Scrum)"]
        direction LR
        B3["Product Backlog<br/>siempre abierto"] --> RF["Refinamiento<br/>continuo"] --> SP["Sprint Planning<br/>se eligen ítems"] --> S3["Sprint<br/>conversación y<br/>pruebas de aceptación"] --> RV["Sprint Review<br/>el backlog se ajusta"]
        RV --> B3
    end
```

**En la cascada: todos al principio.** Winston Royce describió en 1970 los pasos para desarrollar *"a large computer program for delivery to a customer"* («un programa grande para entregarle a un cliente»): requisitos del sistema, requisitos del software, análisis, diseño del programa, codificación, prueba y operación [96].

- *"The analysis and coding steps are still in the picture, but they are preceded by two levels of requirements analysis, are separated by a program design step, and followed by a testing step."* («el análisis y la codificación siguen estando, pero los preceden dos niveles de análisis de requisitos, los separa un paso de diseño del programa y los sigue un paso de prueba.»)
- *"At any point in the design process after the requirements analysis is completed there exists a firm and closeup, moving baseline to which to return in the event of unforeseen design difficulties."* («en cualquier punto del diseño, una vez completado el análisis de requisitos, hay una *baseline* firme y cercana a la que volver si aparecen dificultades de diseño imprevistas.»)
- El propio Royce advirtió el riesgo: *"I believe in this concept, but the implementation described above is risky and invites failure."* («creo en este concepto, pero la implementación descrita es riesgosa e invita al fracaso.») Si la prueba final revela problemas, *"Either the requirements must be modified, or a substantial change in the design is required."* («o hay que modificar los requisitos, o hace falta un cambio sustancial en el diseño.») [96]

**En el Proceso Unificado: sobre todo al principio, y refinados en cada iteración** [66].

- ***Inception***: *"During the inception phase, a good idea is developed into a vision of the end product and the business case for the product is presented."* («en la fase de *inception*, una buena idea se convierte en una visión del producto final y se presenta el *business case* del producto.») El *business case* es la justificación de negocio. A la primera pregunta de esa fase, *"What is the system primarily going to do for each of its major users?"* («¿qué va a hacer principalmente el sistema para cada uno de sus usuarios principales?»), la responde *"A simplified use-case model that contains the most critical use cases"* («un *use-case model* simplificado, con los *use cases* más críticos»).
- ***Elaboration***: *"During the elaboration phase, most of the product's use cases are specified in detail and the system architecture is designed."* («en la fase de *elaboration*, la mayoría de los *use cases* del producto se especifican en detalle y se diseña la arquitectura del sistema.»)
- ***Construction***: *"At the end of this phase, the product contains all the use cases that management and the customer agreed to develop for this release."* («al final de esta fase, el producto contiene todos los *use cases* que la dirección y el cliente acordaron desarrollar para esta versión.»)
- **En cada iteración:** *"In every iteration, the developers identify and specify the relevant use cases, create a design using the chosen architecture as a guide, implement the design in components, and verify that the components satisfy the use cases."* («en cada *iteration*, los desarrolladores identifican y especifican los *use cases* que corresponden, crean un diseño guiado por la arquitectura elegida, lo implementan en componentes y verifican que los componentes cumplan los *use cases*.») Los requisitos *"are typically refined in successive iterations."* («suelen refinarse en *iterations* sucesivas.»)
- En la figura 4 del artículo, la curva del *workflow* de *requirements* es alta en *inception* y *elaboration*, y baja en *construction* y *transition*. El artículo aclara que esas curvas *"approximate (they should not be taken too literally)"* («son aproximadas (no hay que tomarlas demasiado al pie de la letra)»).

**En la corriente ágil: todo el tiempo, y el detalle justo antes de construir.**

- Los principios del Manifiesto [97]: *"Welcome changing requirements, even late in development."* («recibir bien los cambios de requisitos, incluso tarde en el desarrollo.»); *"Business people and developers must work together daily throughout the project."* («la gente del negocio y los desarrolladores tienen que trabajar juntos todos los días, durante todo el proyecto.»); *"The best architectures, requirements, and designs emerge from self-organizing teams."* («las mejores arquitecturas, requisitos y diseños surgen de equipos *self-organizing*.»)
- **En XP**, la historia se conversa en dos momentos [33]: *"This conversation takes place over time, particularly when the story is estimated (usually during release planning),"* («esta conversación ocurre a lo largo del tiempo, sobre todo cuando se estima la historia (normalmente en el *release planning*),») *"again at the iteration planning meeting when the story is scheduled for implementation."* («y de nuevo en el *iteration planning meeting*, cuando se programa la historia para implementarla.») La confirmación *"is the acceptance test"* («es la *acceptance test*»), y se fija al empezar la iteración: *"At the beginning of the iteration, the customer communicates to the programmers what she wants,"* («al comienzo de la *iteration*, la clienta les comunica a los programadores lo que quiere,») *"She defines the acceptance tests that will be used to show that the story has been implemented correctly."* («ella define las *acceptance tests* que van a mostrar que la historia se implementó bien.»)
- **En Scrum**, el *backlog* se trabaja siempre [61]:
  - *"Product Backlog refinement is the act of breaking down and further defining Product Backlog items"* («el *Product Backlog refinement* es el acto de partir y definir mejor los *Product Backlog items*»); *"This is an ongoing activity to add details, such as a description, order, and size."* («es una actividad continua para agregar detalles, como la descripción, el orden y el tamaño.»)
  - Quien los crea es el *Product Owner*, responsable de *"Creating and clearly communicating Product Backlog items;"* («crear y comunicar con claridad los *Product Backlog items*;»).
  - En la planificación, los ítems que se pueden terminar en un *sprint* *"are deemed ready for selection in a Sprint Planning event."* («se consideran listos para elegirlos en una *Sprint Planning*.»)
  - Durante el *sprint*: *"Scope may be clarified and renegotiated with the Product Owner as more is learned."* («el alcance se puede aclarar y renegociar con el *Product Owner* a medida que se aprende más.»)
  - En la revisión: *"Based on this information, attendees collaborate on what to do next."* («con esa información, los asistentes colaboran para decidir qué hacer después.»); *"The Product Backlog may also be adjusted to meet new opportunities."* («el *Product Backlog* también se puede ajustar para aprovechar nuevas oportunidades.»)
- **En BDD**, la historia nace de una conversación y trae sus criterios [32]: *"A story should be the product of a conversation involving several people."* («una *story* debería ser el producto de una conversación entre varias personas.») Tiene que ser *"a description of a requirement and its business benefit,"* («una descripción de un requisito y de su beneficio para el negocio,») *"and a set of criteria by which we all agree that it is “done”."* («y un conjunto de criterios con los que todos acordamos que está “terminada”.»)

| | Cascada | Proceso Unificado | Ágil |
|---|---|---|---|
| Cuándo aparecen | Al principio, en dos niveles: sistema y software | Los críticos en *inception*; la mayoría, en detalle, en *elaboration*; el resto en *construction* | En el *backlog*, desde el principio y en cualquier momento |
| Cuándo se detallan | Antes del diseño, todos juntos | En cada iteración, los casos de uso que le tocan | En el refinamiento y la planificación, justo antes de construir; durante el *sprint* se aclaran |
| Unidad | La especificación de requisitos | El caso de uso | La historia o el ítem del *backlog* |
| Cuándo se fija la confirmación | En la prueba, al final | En el *test model* de cada iteración | Al empezar la iteración, con las pruebas de aceptación (XP) o los criterios de la historia (BDD) |
| Si los requisitos cambian | Se vuelve al origen [96] | Se refinan en la iteración siguiente | Se reordena o se ajusta el *backlog* |

**Ejemplo en el ABM** (ilustrativo):

- **Cascada:** los cuatro casos de uso y las reglas de los clientes (R1 a R6) se escriben enteros antes de diseñar nada.
- **Proceso Unificado:** el caso de uso de la carga (CU-01) aparece en *inception* entre los críticos. En *elaboration* se escribe con sus extensiones 2a y 3a, y en la iteración que lo construye se especifica en detalle y se prueba.
- **Ágil:** la historia de la carga (H1) está en el *backlog*. En el refinamiento se le agregan sus criterios (E1 a E4), en la *Sprint Planning* se la elige, y durante el *sprint* la conversación puede descubrir una regla nueva, que vuelve al *backlog* o se aclara con el *Product Owner*.

**Opinión: dónde cae en el tiempo la cadena de §1.4.**

- La historia y la conversación son ágiles: existen desde que el ítem entra al *backlog*.
- Los criterios Dado / Cuando / Entonces se escriben a más tardar al empezar la iteración, como pide XP.
- El caso de uso, con sus extensiones, conviene escribirlo cuando la historia está por construirse: es el «detalle justo a tiempo». En el UP se escribiría antes, en *elaboration*.
- Las reglas se anotan con enunciado propio en cuanto aparecen, en cualquier momento.
- El ADR se escribe cuando se toma la decisión.

**Dónde estás, según el camino.** Ahora que conocés los tres caminos, se puede ver por qué en §I.3 la ubicación se da por la actividad y no por la fase: «fase» no significa lo mismo en cada uno.

- **En la cascada, la fase es tiempo.** Los pasos van uno detrás del otro: requisitos, análisis, diseño, codificación, prueba y operación [96].
- **En el Proceso Unificado hay dos ejes.** Las fases son tiempo (*inception*, *elaboration*, *construction*, *transition*) y las actividades corren a lo largo de todas ellas [66].
- **En Scrum, todo pasa dentro de cada *sprint*:** se analiza, se planifica, se construye y se revisa una y otra vez [61].

<details>
<summary>Evidencia: las fases y las actividades en la cascada, el Proceso Unificado y Scrum</summary>

- Royce [96]: *"The analysis and coding steps are still in the picture, but they are preceded by two levels of requirements analysis, are separated by a program design step, and followed by a testing step."* («el análisis y la codificación siguen estando, pero los preceden dos niveles de análisis de requisitos, los separa un paso de diseño del programa y los sigue un paso de prueba.»)
- Proceso Unificado [66]: *"The five workflows—requirements, analysis, design, implementation, and test—take place over the four phases"* («los cinco *workflows* (*requirements*, *analysis*, *design*, *implementation* y *test*) transcurren a lo largo de las cuatro fases»).
- Scrum [61]: *"All the work necessary to achieve the Product Goal, including Sprint Planning, Daily Scrums, Sprint Review, and Sprint Retrospective, happen within Sprints."* («todo el trabajo necesario para alcanzar el *Product Goal*, incluidas la *Sprint Planning*, las *Daily Scrums*, la *Sprint Review* y la *Sprint Retrospective*, ocurre dentro de los *Sprints*.»)

</details>

| Actividad | Pregunta que te hacés | Cascada | Proceso Unificado | Scrum + XP | Producto | Capítulo |
|---|---|---|---|---|---|---|
| Análisis | ¿Qué se necesita? | Requisitos, al principio | *Requirements* y *analysis*, fuertes en *inception* y *elaboration* | Historias y criterios; refinamiento continuo del *backlog* | Historias, reglas, requisitos que pesan en la arquitectura (ASR, §1.6) | 1 |
| Planificación | ¿Qué se hace primero? | Un plan al inicio | Un plan por fase y por iteración | *Sprint Planning*: por qué, qué y cómo | *Backlog* ordenado, *Sprint Backlog* | 2 |
| Diseño | ¿Cómo se organiza? | Antes de codificar | *Design*; la arquitectura, en *elaboration* | ADR cuando aparece la decisión; diseño simple y *refactoring* | ADR, esqueleto | 3 y 4 |
| Implementación | ¿Cómo se construye? | Codificación | *Implementation*, fuerte en *construction* | TDD, *pair programming*, integración continua | Clases, métodos, migraciones | 3 y 5 |
| Prueba | ¿Funciona? | Al final | En cada iteración | Pruebas del cliente, BDD, *Definition of Done* | Pruebas | 3 |
| Entrega | ¿Es lo que se necesitaba? | Operación | *Transition* | *Increment* usable y *Sprint Review* | Incremento | 2 |

Es la tabla de §I.3 con una columna por camino. Leída por filas, te dice en qué actividad estás, sigas el camino que sigas. Leída por columnas, muestra cómo cambia cada camino. Los nombres de las prácticas de la columna de Scrum + XP están más arriba, en «Cómo se estructura la corriente ágil»; la *Definition of Done* se ve en §2.2.

**Análisis: la bifurcación.** Mirá dónde estás parado (el mapa de §I.3): estás en la actividad de análisis, con necesidades y primeros requisitos en la mano. Lo que cambia según el camino es **la forma** de lo que vas a escribir y **cuándo** lo detallás. Lo que no cambia es la necesidad, las reglas, los requisitos de calidad y la validación.

**El mismo proyecto por los tres caminos** (ilustrativo; **Opinión**: es la distribuidora, con sus fechas, recorrida por cada camino según lo que el documento cita de cada uno, completado con juicio propio donde no hay fuente). La tabla de «¿En qué momento se plantean los requisitos?» dice cuándo se escribe cada requisito; esta dice cómo avanzaría el proyecto entero, qué vería la gerente y qué carpeta quedaría:

| | Cascada | Proceso Unificado | Scrum + XP (el camino del ejercicio) |
|---|---|---|---|
| **Cómo avanza** | Una etapa detrás de la otra: requisitos, análisis, diseño, codificación, prueba y operación [96]. Se entrega una vez, al final | Cuatro fases con hitos (*inception*, *elaboration*, *construction*, *transition*) e iteraciones planificadas, cada una un miniproyecto [66] | *Sprints* de dos semanas en el ejercicio (Scrum pide un mes o menos): en cada uno se analiza, se planifica, se construye y se revisa [61] |
| **Marzo** | Se escribe todo el análisis antes de diseñar: los casos de uso y las reglas, R1 a R6 y RF1 a RF6, enteros | *Inception*: la visión y los casos de uso críticos, CU-01 entre ellos. Empieza *elaboration*: CU-01 con sus extensiones y la arquitectura | La carpeta del análisis hasta el *baseline* del 27/3: las historias enunciadas; H1, H5 y H8 con sus ejemplos; las reglas (R1 a R6 y RF1 a RF6) y los requisitos que pesan en la arquitectura (ASR, §1.6). H2 a H4, H6 y H7 se detallan en el refinamiento |
| **Abril y mayo** | Diseño, después codificación, después prueba. La gerente no ve nada funcionando hasta el final | Sigue *elaboration*: la iteración 1 implementa CU-01 y el listado, y su hito es la carga de punta a punta, la línea base de la arquitectura (§2.5). Después, *construction*: una iteración detrás de otra, cada una con su plan, con el resto de los casos de uso | El ciclo 1, del 31/3 al 13/4, con H1 y H4. La gerente lo revisa el 13/4, y H5, la planilla, sube al primer lugar y entra al ciclo 2, del 14/4 al 27/4 |
| **Si algo cambia** (la planilla de contabilidad) | Hay que reabrir el documento aprobado, y el cambio llega cuando ya se diseñó o se programó | Se replanifica la iteración siguiente y se refina el caso de uso | En la revisión se reordena el *backlog*: el 13/4, H5 sube al primer lugar (§2.3). Si cambia algo ya aprobado, es un C en el registro de cambios, y si la gerente lo aprueba, entra al *backlog* (§1.7) |
| **La carpeta** (el marco documental) | Un documento de requisitos completo y aprobado antes de diseñar, el diseño y el plan de prueba | La visión, el modelo de casos de uso con sus especificaciones, la arquitectura, el plan de cada iteración y los casos de prueba que verifican los casos de uso | El *backlog* con sus historias y criterios, el plan de cada *sprint* (F22) y el acta de cada revisión (F23), dos formularios del Anexo D que se ven en §2.2 y §2.3, y la *Definition of Done* |

**¿Y el *spec*?** No es una cuarta columna de esta tabla: se suma a un camino iterativo, y así lo muestran el Diagrama 4 y la hoja de decisión; el flujo, en §2.4. **Opinión**, como en §2.4: no ordena lo mismo que los caminos. El *spec-driven development* es una forma de especificar y generar cada funcionalidad, y Spec Kit es la herramienta que la lleva a comandos; los caminos ordenan el trabajo del equipo en el tiempo, con su ritmo y sus revisiones. Por eso se suma a uno: un equipo puede correr el flujo de Spec Kit para cada ítem que entra en un *sprint* (§2.4) o, en el Proceso Unificado, para cada caso de uso de una iteración, partido en historias (§1.4). Con la cascada choca: Spec Kit va del *spec* al código funcionalidad por funcionalidad, y la cascada escribe todo el análisis antes de diseñar y entrega una vez.

Adentro de cada funcionalidad, Spec Kit se combina con técnicas del capítulo 1, los escenarios Dado / Cuando / Entonces de BDD y las preguntas de Example Mapping (las marcas *NEEDS CLARIFICATION*), y con el registro de decisiones al estilo de un ADR (§3.3), que en Spec Kit es la investigación del plan (§2.4). Al repositorio le suma sus propias carpetas: una `constitution.md` por proyecto y, por funcionalidad, una carpeta con `spec.md`, `plan.md`, `research.md` y `tasks.md`, entre otros (el árbol, en el Anexo D).

**Opinión: lo que no cambia con el camino.** La carpeta del análisis de este capítulo (la carátula, las entrevistas, el mapa de interesados, las reglas, los requisitos que pesan en la arquitectura y el acta de validación) tiene sentido por los tres caminos, porque escuchar, separar y validar (AN1, AN2 y AN7) son actividades del análisis, no de un camino en particular (§I.3). Las reglas se enuncian aparte, las decisiones de arquitectura se registran (en este documento, en un ADR, §3.3) y el código llega a las mismas capas (capítulo 3). Lo que cambia es cuándo se escribe cada cosa, qué tan detallada nace y cada cuánto la ve el cliente.

**Opinión: cuándo elegir cada camino.**

| Situación | Camino | Por qué |
|---|---|---|
| Hay que ordenar un equipo: roles, ritmo, revisión con el cliente | Scrum | Da el marco, pero no dice cómo construir |
| El equipo ya se organiza y le falta disciplina técnica | XP | Da las prácticas de ingeniería y una planificación liviana propia |
| Un equipo que arranca de cero, como el del ejercicio | **Scrum + XP** | Scrum para el marco; XP para construir: historias, pruebas del cliente, TDD, integración continua |
| Requisitos estables, contrato cerrado y fases con hitos | Proceso Unificado | Casos de uso detallados en *elaboration*, iteraciones planificadas |
| Se trabaja con asistentes de código con IA y se quiere que la especificación guíe la generación | Un camino iterativo (Scrum + XP o el Proceso Unificado) **más** el *spec* con GitHub Spec Kit | El *spec* no reemplaza al camino: se suma, una vez por funcionalidad, y de él salen el plan, las tareas y el código (§2.4) |

**Preguntas de juicio:**

- *Si elijo Scrum, ¿tengo que escribir historias?* No. Scrum no las prescribe; las historias vienen de XP. Un equipo Scrum que escribe su *backlog* como historias las toma de XP.
- *Si el Proceso Unificado planifica, ¿es cascada?* No. Es iterativo e incremental y reconoce que los requisitos no se pueden definir del todo al principio. Planifica las iteraciones; no congela el análisis.
- *Si escribo historias, ¿puedo escribir también casos de uso?* Sí. Fowler las ubica en el mismo lugar con funciones distintas: el caso de uso cuenta la interacción completa; la historia la parte en porciones para planificar.
- *Si elijo un camino ágil, ¿puedo analizar menos?* No. Lo ágil detalla más tarde, no menos, y pide que el negocio esté cerca todo el tiempo. Iterar sin esa conversación es el método del clavo ardiente (§1.1).
- *¿Y la cascada?* Sirve cuando todo se puede saber al principio y casi nada cambia. El propio Royce advirtió el riesgo: si la prueba final revela problemas, hay que volver a los requisitos o al diseño [96].

**Cómo reconocerlo en tu entorno.** Si en tu equipo hay *sprints*, *dailies* y un *Product Owner*, estás en Scrum. Si además se programa con pruebas primero y en pareja, hay XP. Si se habla de fases con hitos y de casos de uso detallados antes de construir, es el Proceso Unificado. Si el análisis se cierra y se firma antes de diseñar, es cascada.

**Formalización.** Dejá escrita la decisión, con su porqué. En el ejercicio:

```text
Camino elegido: Scrum + XP
Con el spec:    no, por ahora (se le puede sumar después, por funcionalidad; §2.4)
Por qué:        equipo nuevo, cliente disponible para revisar cada dos semanas, requisitos que van a cambiar (la planilla de contabilidad todavía no está cerrada)
Consecuencias:  los requisitos se escriben como historias con criterios; el detalle se completa en el refinamiento, justo antes de construir; los casos de uso se usan sólo donde la interacción es compleja (la carga, CU-01)
```

#### Los casos difíciles

En este paso, la regla es la misma: **no decidís por otro.** El camino lo elige el equipo, pero el tiempo del cliente y lo que firmó son del cliente (**Opinión**; los casos son hipotéticos).

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| El cliente no puede revisar seguido: «avísenme cuando esté terminado» | Le explicás qué se pierde: sin revisiones, los cambios aparecen al final, cuando son más caros. Proponés una revisión corta cada tanto, o que alguien de su lado revise por él. Si igual no se puede, el camino tiene que absorberlo: más detalle al principio y una validación formal (§1.7) | La gerente: el tiempo es suyo |
| El acuerdo cierra precio, fecha y alcance | Un camino ágil puede funcionar igual, pero cada cambio de alcance se negocia; lo anotás como una limitación del camino. Si además el acuerdo exige documentos por fase, el Proceso Unificado o la cascada lo cubren con menos fricción | Quien firma de cada lado: la gerente y quien vende el desarrollo |
| El camino ya viene impuesto: «acá se trabaja así» | No cambiás todo de golpe. Elegís dentro de lo que existe y anotás lo que falta, por ejemplo que nadie revisa con el cliente | Quien dirige el equipo |
| Te piden trabajar con un asistente de código con IA y un *spec* | Sirve si la especificación se puede escribir y revisar antes de generar el código. Si los requisitos cambian mucho, el *spec* cambia con ellos: hay que revisarlo en cada vuelta | El equipo, con el cliente |

#### En el campo: la mesa de trabajo con el equipo

Este paso no se hace en la organización del cliente sino con tu equipo, alrededor de una mesa, con dos o tres datos que sólo el cliente te puede dar.

**Qué escenario vas a encontrar** (**Opinión**):

- **Un camino que ya viene a medias:** el acuerdo con el cliente fija fechas, o el equipo tiene costumbres.
- **Nombres que no dicen lo mismo:** «hacemos Scrum», pero sin revisiones con el cliente ni lista de trabajo ordenada.
- **Un cliente que quiere verlo todo junto al final.**

**Qué pedir.** Lo que fija el acuerdo con el cliente (fecha, precio y alcance), la disponibilidad del cliente para revisar y cómo trabajó el equipo hasta ahora.

**Qué preguntás:**

1. Al cliente: «¿cada cuánto puede mirar lo que vamos haciendo?», «¿el alcance puede cambiar o está cerrado?», «¿hay una fecha que no se mueve?».
2. Al equipo: «¿qué hacemos hoy de verdad: vueltas cortas, revisiones, pruebas antes del código?», «¿quién va a ordenar la lista de trabajo?».
3. A vos mismo, con la carpeta en la mano: «¿cuántas preguntas abiertas quedan?». Muchas preguntas abiertas piden vueltas cortas, para ir respondiéndolas mientras se construye.

**Cómo ordenás lo que juntás.** La decisión de la formalización va a la carpeta como una hoja más, con dos líneas nuevas: de dónde salen los datos y qué haría cambiar la decisión.

**Ejemplo: la hoja de decisión del camino** (hoja 25 de la carpeta; hipotético):

```text
Hoja 25 · 18/3                Decisión del camino

Sale de:        hoja 20 (cierre del paso 1: quedan P5, P9, P10, P11 y P12 abiertas); hoja 24 (la gerente: «puedo mirarlo cada dos semanas»); fichas de requisito
Opciones:       Scrum + XP · Proceso Unificado · cascada
Camino elegido: Scrum + XP
Con el spec:    no, por ahora (se le puede sumar después, por funcionalidad; §2.4)
Por qué:        equipo nuevo, cliente disponible cada dos semanas, requisitos que van a cambiar (la planilla de contabilidad todavía no está cerrada)
Consecuencias:  historias con criterios; el detalle, justo antes de construir; casos de uso sólo donde la interacción es compleja (la carga, CU-01)
Qué la cambia:  si la gerente deja de revisar, o si el acuerdo pasa a cerrar el alcance
```

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Scrum: roles, eventos y la lista de trabajo | «¿Quién ordena la lista?», «¿cada cuánto se revisa con el cliente?» |
| XP: las prácticas para construir | «¿Pruebas antes del código?», «¿historias?» |
| Proceso Unificado: fases con hitos y casos de uso | Un acuerdo que pide documentos por fase |
| Cascada: todo el análisis al principio | Un alcance que se puede saber entero y casi no cambia |
| *Spec-driven development* | Un asistente de código con IA y una especificación que se revisa antes de generar |
| Lo que no cambia con el camino | La carpeta: la necesidad, las reglas y la validación siguen ahí |

**Cuando terminás: a dónde va la hoja de decisión.** A escribir los requisitos (paso de análisis AN4, §1.4), porque el camino decide si van como historias o como casos de uso, y al capítulo 2, que organiza el trabajo según el camino elegido.

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, o te lo salteaste, la flecha dice a qué parte volver.

1. Averiguaste cada cuánto revisa el cliente, qué tan cerrado está el acuerdo y qué sabe hacer el equipo. → [Preparar el escenario](#preparar-el-escenario-2)
2. Sabés qué decide el camino (cómo se escriben los requisitos y cuándo se detallan) y qué no cambia con él. → [Lo esencial](#lo-esencial-2)
3. Conocés los caminos (Scrum + XP, el Proceso Unificado y la cascada) y sabés que el *spec* se suma a uno iterativo. → [Más a fondo](#más-a-fondo-los-caminos-y-cuándo-se-plantean-los-requisitos)
4. Elegiste uno con su porqué y con lo que haría cambiarlo, sabiendo que lo ágil no es analizar menos. → [Más a fondo](#más-a-fondo-los-caminos-y-cuándo-se-plantean-los-requisitos) y [Los casos difíciles](#los-casos-difíciles-2)
5. Dejaste la hoja de decisión del camino. → [En el campo](#en-el-campo-la-mesa-de-trabajo-con-el-equipo)
6. La fila «En la carpeta» del paso está cumplida: lo que creaste, lo que actualizaste y lo que revisaste antes de cerrar. → [Preparar el escenario](#preparar-el-escenario-2)

### 1.4 Escribir los requisitos (paso de análisis AN4)

**De qué se trata.** Es el paso donde los requisitos toman la forma que el equipo va a construir: historias de usuario con los ejemplos que dicen cuándo están hechas, o casos de uso, según el camino. Se trabaja con las fichas del paso 2, la decisión del paso 3 y, sobre todo, con quien sabe de cada tema, en una sesión de ejemplos. De ese trabajo salen cosas para otros pasos: las frases que valen siempre van a las reglas (paso 5); los criterios con tiempos o volúmenes, a los requisitos que pesan en la arquitectura (paso 6); y las dudas que nadie pudo responder, a las preguntas abiertas. Las historias esperan la validación (paso 7) y después forman la lista de trabajo del capítulo 2.

**Cómo leer el Diagrama 8.** Es la zona de análisis con el paso 4 abierto: de las fichas y el camino elegido, a la sesión de ejemplos, y de ahí a las historias con sus criterios. Las flechas punteadas son lo que sale de la sesión hacia otros pasos.

**Diagrama 8. El análisis, paso a paso: estás en escribir**

```mermaid
flowchart TB
    AN1["AN1 Escuchar"] --> AN2["AN2 Separar"]
    AN2 --> AN3["AN3 Elegir el camino<br/>(la hoja de decisión)"]
    AN3 --> F
    subgraph AN4["AN4 Escribir · estás acá"]
        direction TB
        F["Las fichas de requisito<br/>y el camino elegido"] --> S["La sesión de ejemplos<br/>con quien sabe del tema"]
        S --> H["Historias: quién, qué y para qué<br/>(o casos de uso)"]
        S --> C["Criterios de aceptación:<br/>ejemplos con números"]
        H --> HH["Una hoja por historia"]
        C --> HH
    end
    HH --> AN5["AN5 Reglas del negocio"]
    AN5 --> AN6["AN6 Requisitos que pesan<br/>en la arquitectura"]
    AN6 --> AN7["AN7 Validar<br/>con el cliente"]
    S -.->|"frases que valen siempre"| AN5
    C -.->|"tiempos y volúmenes"| AN6
    S -.->|"tarjetas rojas"| PA(["Preguntas abiertas"])
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del paso 3, con el camino elegido (en el ejercicio, Scrum + XP), y del paso 2, con una ficha de requisito por pedido |
| **Qué tener listo** | Las fichas de requisito, las hojas de entrevista (sobre todo la parte 7, «ejemplos») y tarjetas en blanco de cuatro colores para la sesión de ejemplos. La hoja de cada historia se imprime del Anexo D (F11) |
| **A quién pedir** | A quien sabe del tema de cada historia, media hora para escribir juntos los ejemplos: contabilidad para la planilla, la gerente para el impuesto |
| **Qué leer antes** | Las reglas que ya aparecieron en las entrevistas (parte 5) y las preguntas abiertas que todavía no tienen respuesta |
| **Qué puede salir mal** | Una historia demasiado grande, criterios sin números o un cliente que describe la pantalla en lugar de la necesidad. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Cada pedido tiene su ficha, y sabés con quién vas a escribir los ejemplos de cada historia |
| **En la carpeta** | *Creás:* una hoja por historia (F11), en `04-historias/`, desde la hoja 27. *Actualizás:* el índice, con el estado de cada historia; el estado de las fichas de las que sale cada una; las preguntas abiertas. *Revisás:* cada archivo tiene su fila en el índice, y cada fila su archivo; cada versión nueva dice a cuál reemplaza; los cambios a lo confirmado están en el registro con su C; las preguntas respondidas se aplicaron en sus hojas; no hay papeles con datos de personas en el repositorio; `git status` está limpio y se hizo el `git push` |

#### Lo esencial

**El caso evidente.** Administración tiene que cargar a los clientes nuevos. Escrito como historia: «Como persona de administración, quiero cargar un cliente nuevo con su DNI, nombre, teléfono y email, para que pueda pedir por internet». En el documento se la llama H1 (H, de historia). Debajo van los ejemplos que dicen cuándo está hecha: «dado un DNI que ya existe, cuando lo cargo, entonces el sistema lo rechaza».

**En una línea.** Una **historia de usuario** dice quién necesita qué y para qué; sus **criterios de aceptación** son los ejemplos que comprueban que está hecha.

Con esto ya podés escribir. Pero una regla que «parecía clara» puede esconder tres ambigüedades, y una historia puede ser demasiado grande para construirla de una vez: eso es lo que sigue, más a fondo.

#### Más a fondo: historias, criterios y casos de uso

**Contexto.** Con el camino elegido, toca escribir. Del relato de la gerente y de las entrevistas salieron cinco temas: la carga de clientes, su tipo, su dirección, el comprobante con impuesto y la planilla de contabilidad. Cada uno se convierte en una o más historias. La pregunta es cómo escribir una historia que se pueda construir y probar, y no una frase vaga.

**Concepto: historia, criterios y caso de uso.**

- **La historia de usuario** nació en XP: una porción del comportamiento deseado, en el formato «Como [rol] quiero [funcionalidad] para [beneficio]».
- **La frase sola no alcanza.** Jeffries la describe con tres aspectos: la tarjeta (*Card*), la conversación (*Conversation*) y la confirmación (*Confirmation*). La tarjeta es sólo una ficha que representa el requisito.
- **Los criterios de aceptación** son la confirmación: los ejemplos que, si se cumplen, dicen que la historia está terminada. BDD (*behaviour-driven development*, desarrollo guiado por el comportamiento) los escribe como escenarios Dado / Cuando / Entonces.
- **INVEST** es una lista de control para revisar una historia: que sea independiente, negociable, valiosa, estimable, chica (*small*) y que se pueda probar (*testable*) [34].
- **El caso de uso** (el camino del Proceso Unificado) cuenta la interacción completa: un escenario principal, en el que todo sale bien, y sus extensiones, lo que pasa cuando algo sale distinto.

<details>
<summary>Evidencia: historia, criterios, caso de uso e INVEST [31] [32] [33] [34] [35] [36]</summary>

**La historia.** El formato «Como…, quiero…, para…» se conoce como *formato Connextra*: *"the “role-feature-reason” format for expressing user stories is invented at Connextra in the UK"* («el formato “*role-feature-reason*” para expresar *user stories* se inventó en Connextra, en el Reino Unido»), en 2001 [31]. Dan North lo escribe *"As a [role] I want [feature] so that [benefit]"* («Como [*role*] quiero [*feature*] para [*benefit*]») [32].

La frase sola no alcanza:

- Ron Jeffries describe tres aspectos: *"We can call these Card, Conversation, and Confirmation."* («Podemos llamarlos *Card*, *Conversation* y *Confirmation*.») La tarjeta es *"a token representing the requirement"* («una ficha que representa el requisito») [33].
- Mike Cohn: *"A user story represents a requirement, but the written sentence is rarely the whole requirement."* («una *user story* representa un requisito, pero la oración escrita rara vez es el requisito completo.») [35]
- Bill Wake propone revisar cada historia con INVEST: *Independent, Negotiable, Valuable, Estimable, Small, Testable* [34].

</details>

**Análisis: H1, cargar un cliente nuevo.**

> **H1. Cargar un cliente nuevo.** Como persona de administración, quiero cargar un cliente nuevo con su DNI, nombre, teléfono y email, para que pueda pedir por internet.

**Los criterios de aceptación** son la *confirmación*. North los presenta como escenarios *"Given [context]"*, *"When [event]"*, *"Then [outcome]"* [32]; en castellano, *Dado / Cuando / Entonces*. Cada criterio lleva un código, E1 a E4 (E, de escenario), para poder nombrarlo después:

| # | Dado | Cuando | Entonces |
|---|---|---|---|
| E1 | no hay ningún cliente con DNI 30111222 | administración carga a Ana con ese DNI y datos válidos | Ana queda cargada y activa |
| E2 | ya existe un cliente con DNI 30111222 | administración intenta cargar otro con ese DNI | se rechaza con «El DNI ya está registrado.» |
| E3 | cualquier estado | administración ingresa el DNI «30A11222» | se rechaza con «El DNI debe tener 7 u 8 dígitos.» |
| E4 | cualquier estado | administración deja el nombre vacío | se rechaza con «El nombre es obligatorio.» |

**La bifurcación: el mismo requisito como caso de uso.** Si el camino fuera el Proceso Unificado, H1 se escribiría así:

**El caso de uso** describe la interacción completa. Alistair Cockburn la organiza en un escenario principal de éxito (*main success scenario*) y extensiones (*extensions*) [36]. Una versión breve; los códigos R1, R2 y R3 nombran reglas del negocio que se enuncian aparte, en §1.5:

```text
CU-01 Cargar un cliente nuevo
Actor principal: una persona de administración
Objetivo: registrar un cliente para que pueda pedir por internet
Precondición: la persona de administración entró al sistema con su usuario

Escenario principal
  1. La persona de administración ingresa DNI, nombre, teléfono y email.
  2. El sistema valida los datos (R1, R2).
  3. El sistema verifica que el DNI no esté registrado (R3).
  4. El sistema registra al cliente como activo.
  5. El sistema confirma la carga.

Extensiones
  2a. Un dato no cumple una regla: el sistema muestra el motivo y vuelve al paso 1.
  3a. El DNI ya está registrado: el sistema lo informa y vuelve al paso 1.
```

**Opinión: cómo se relacionan.** La historia dice qué necesita quién y para qué; la conversación la completa; los criterios la vuelven verificable; el caso de uso ordena la interacción y sus extensiones. Más adelante, en el código (capítulo 3), cada caso de uso termina siendo una clase (`CargarCliente`) y cada criterio de aceptación, una prueba.

**Si venís de los casos de uso: cómo se lee una historia** (**Opinión**: es una correspondencia para orientarse, no una regla). El salto es menor de lo que parece. El caso de uso cuenta la interacción entera en un solo texto, con su escenario principal y sus extensiones (en el Proceso Unificado, ese texto se refina de iteración en iteración). La historia escribe primero quién, qué y para qué, y deja el resto para la conversación y para los criterios, que se escriben con ejemplos justo antes de construir. Renglón por renglón, CU-01 y H1:

| En el caso de uso (CU-01) | En la historia (H1) y sus criterios | Qué cambia |
|---|---|---|
| Actor principal: una persona de administración | «Como persona de administración» | Nada: es quién |
| Objetivo: registrar un cliente para que pueda pedir por internet | «quiero cargar un cliente nuevo» y «para que pueda pedir por internet» | La historia separa la acción del valor |
| Precondición: entró al sistema con su usuario | No va en la frase ni en los criterios: es la regla R6, que H1 cita en la lista de historias; los criterios la suponen (quien actúa, en el Cuando, es administración) | Se escribe como regla, no como precondición |
| Escenario principal, pasos 1 a 5 | Los datos del paso 1 ya están en la frase de H1; el resto no se escribe de antemano: sale de la conversación y queda como ejemplo en E1, la carga que sale bien | El detalle llega justo antes de construir |
| Extensión 2a: un dato no cumple una regla | E3 (un DNI con letras, por R1) y E4 (el nombre vacío, por R2) | Una extensión se vuelve uno o más ejemplos con datos, uno por regla |
| Extensión 3a: el DNI ya está registrado | E2 (el DNI 30111222, repetido, por R3) | Ídem |
| Las reglas R1 a R3, aparte | Las mismas reglas, aparte (§1.5) | Nada |
| Un caso de uso cuenta toda la interacción | Una historia es la porción que se estima y se planifica; un caso de uso grande puede partirse en varias historias | El tamaño: la historia es para planificar |

Por eso el documento usa las dos: H1 para planificar y construir de a porciones, y CU-01 donde la interacción es compleja, como dice la decisión del camino (§1.3, la formalización). En el código, las dos terminan en la misma clase de Application (§3.5).

**Cómo se enriquece la conversación: Example Mapping.** Para la planilla de contabilidad (la historia H5 de la lista del final de esta sección), la conversación se puede ordenar con una técnica de tarjetas: Example Mapping (mapa de ejemplos).

Matt Wynne la propuso en 2015 [102]: *"Before you pull a user story into development, it's crucial to have a conversation to clarify and confirm the acceptance criteria."* («antes de pasar una *user story* a desarrollo, es crucial tener una conversación para aclarar y confirmar los *acceptance criteria*.») La conversación se anota en tarjetas de cuatro colores:

- Amarilla, la historia: *"We start by writing the story under discussion on a yellow card"* («empezamos escribiendo en una tarjeta amarilla la *story* que se discute»).
- Azul, las reglas: *"Next we write each of the acceptance criteria, or rules that we already know, on a blue card"* («después escribimos en una tarjeta azul cada uno de los *acceptance criteria*, o *rules*, que ya conocemos»). Son *"rules that summarise a bunch of examples, or express other agreed constraints about the scope of the story."* («*rules* que resumen un conjunto de *examples* o expresan otras *constraints* acordadas sobre el alcance de la *story*.»)
- Verde, los ejemplos: *"For each rule, we may need one or more examples to illustrate it."* («para cada *rule* puede hacer falta uno o más *examples* que la ilustren.»)
- Roja, las preguntas: *"we may uncover questions that nobody in the room can answer. We capture those on a red card and move on with the conversation."* («pueden aparecer *questions* que nadie en la sala sabe responder. Las anotamos en una tarjeta roja y seguimos con la conversación.»)

La mesa sirve de medida: *"A table covered in red (question) cards tells us that we still have a lot to learn about this story."* («una mesa cubierta de tarjetas rojas (*questions*) nos dice que todavía tenemos mucho que aprender sobre esta *story*.»); *"A table covered in blue (rule) cards tells us that this story is big and complicated."* («una mesa cubierta de tarjetas azules (*rules*) nos dice que esta *story* es grande y complicada.») Una historia bien entendida se mapea en *"about 25 minutes"* («unos 25 minutos»).

**Ejemplo: el mapa del Excel** (hipotético; los datos son de ejemplo):

```text
[Amarilla] Como contador, quiero los clientes activos del mes en una planilla, para facturar.
  [Azul]  Incluye DNI, nombre, email y fecha de alta.
    [Verde] Ana, activa, con fecha de alta 03/12/2026: aparece.
    [Verde] Beto, dado de baja el 10/12/2026: no aparece.
  [Azul]  Las fechas van como dd/mm/aaaa.
    [Verde] Fecha de alta, 3 de diciembre de 2026: «03/12/2026».
  [Azul]  Hasta 50 000 filas, en menos de 10 segundos; si son más, se genera en segundo plano y se avisa.
    [Verde] 1 000 000 de filas: «Te avisamos cuando la planilla esté lista».
  [Roja]  ¿Contabilidad necesita también a los dados de baja durante el mes?
  [Roja]  ¿Qué carga tolera el servidor en horario de atención? (la responde quien lo opera)
```

**El caso dudoso: H8, el recibo con impuesto.** Cuando le preguntás por el impuesto, la gerente lo detalla: «si una compra minorista supera los USD 1.000, paga un impuesto del 50 %; los mayoristas pagan siempre el 5 % e informan su código de importación» (responde P11). La primera frase parece clara. No lo es.

**La primera regla tiene tres ambigüedades.** En la lista de reglas de §1.5 va a ser RF1: las reglas de los recibos se numeran RF1 a RF6 (RF, de regla de facturación). Son el tipo de duda que resuelve la conversación con ejemplos, como en Example Mapping:

1. ¿El 50 % se aplica sobre el total de la compra o sólo sobre lo que excede los USD 1.000?
2. ¿«Una compra» es cada recibo por separado, o lo acumulado en un período, por ejemplo un mes?
3. ¿«Supera» incluye exactamente USD 1.000?

Para el ejemplo se eligió: 50 % sobre el total, por recibo, y exactamente USD 1.000 no paga. Escrito como criterios de aceptación, con los códigos EF1 a EF4 (EF, de escenario de facturación):

| # | Dado | Cuando | Entonces |
|---|---|---|---|
| EF1 | un minorista | compra por USD 1.000 | no paga impuesto |
| EF2 | un minorista | compra por USD 1.200 | paga USD 600 de impuesto: USD 1.800 en total |
| EF3 | un mayorista con código `IMP-123456` | compra por USD 1.000 | paga USD 50 de impuesto |
| EF4 | un mayorista | informa el código `123` | se rechaza con «El código de importación debe tener el formato IMP-000000.» |

**Preguntas de juicio:**

- *Si la historia está escrita, ¿ya tengo el requisito?* No del todo: *"the written sentence is rarely the whole requirement"* («la oración escrita rara vez es el requisito completo») [35]. Lo completan la conversación y los criterios.
- *Si un criterio no se puede probar, ¿es un criterio?* No. Un criterio es la confirmación; si no se puede convertir en prueba, todavía es una intención.
- *Si una historia lleva una semana de conversación y la mesa se llena de tarjetas azules, ¿qué pasa?* Que es grande y complicada: hay que partirla (Example Mapping) y revisar que cumpla INVEST.
- *Si la regla del impuesto minorista (RF1) «parecía clara», ¿cómo me doy cuenta de que no lo es?* Pidiendo ejemplos con números: USD 1.000 justos, USD 1.200, dos compras en el mes. Cada ejemplo que la regla no decide es una ambigüedad.

**Cómo reconocerlo en tu entorno.** Una historia sin «para…» no dice el valor. Una historia sin criterios no se puede terminar. Una regla sin ejemplos con números esconde ambigüedades.

**Formalización: las historias del ejercicio.** Los detalles de la carga (H1), la planilla (H5) y el recibo (H8) están arriba. La lista completa, que pasa al capítulo 2:

| # | Historia | Criterios | Reglas |
|---|---|---|---|
| H1 | Como persona de administración, quiero cargar un cliente nuevo con su DNI, nombre, teléfono y email, para que pueda pedir por internet | E1 a E4 | R1, R2, R3, R6 |
| H2 | Como persona de administración, quiero modificar los datos de un cliente, para mantenerlos al día | Se escriben en el refinamiento (§2.1) | R1, R2, R5, R6 |
| H3 | Como persona de administración, quiero dar de baja a un cliente que dejó de comprar, sin perder su historia | Se escriben en el refinamiento | R4, R6 |
| H4 | Como persona de administración, quiero ver la lista de clientes, para encontrarlos y revisarlos | Se escriben en el refinamiento | R6 |
| H5 | Como contador, quiero los clientes activos del mes en una planilla, para facturar | El mapa de Example Mapping; el ASR de §1.6 | — |
| H6 | Como persona de administración, quiero indicar si un cliente es minorista o mayorista, para habilitar lo que puede comprar | Se escriben en el refinamiento | RF6 |
| H7 | Como cliente, quiero cargar yo mismo la dirección de mi comercio, para que los pedidos lleguen bien (sale del cambio C1, §1.1) | Se escriben en el refinamiento | — |
| H8 | Como cliente, quiero que cada compra me emita un recibo con el impuesto que corresponde, para tener mi comprobante | EF1 a EF4 | RF1 a RF6 |

Las demás (H2 a H4, H6 y H7) quedan con una línea a propósito: en Scrum + XP, el detalle se escribe justo antes de construir (§1.3).

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| La historia es demasiado grande: «quiero manejar a los clientes» | La partís por lo que logra quien la usa: cargar, modificar, dar de baja, ver la lista. Cada parte tiene que poder mostrarse sola | El cliente ordena las partes; el equipo dice si cada una entra en una vuelta |
| El cliente describe la pantalla: «un botón verde arriba a la derecha» | Anotás la descripción como idea de solución y preguntás qué quiere lograr con ese botón. La historia va con el logro; la pantalla, aparte | El cliente decide qué quiere lograr; cómo se ve, después, con el diseño |
| Un ejemplo que nadie sabe responder: «¿y si dos compras suman más de USD 1.000?» | No lo respondés vos. Queda como tarjeta roja, es decir, como pregunta abierta, y la historia no se da por lista | Quien fija la regla: la gerente o la norma |
| Dos historias se contradicen | Las ponés juntas, con su origen, y llevás la contradicción a la próxima conversación | La gerente, que ordena las prioridades |

#### En el campo: la sesión de ejemplos con el cliente

Este paso se hace sentado con quien sabe del tema, con las tarjetas sobre la mesa, como en el Example Mapping de más arriba.

**Qué escenario vas a encontrar** (**Opinión**):

- **Historias como títulos:** «la planilla», «el recibo». Les falta el quién y el para qué.
- **Criterios sin números:** «que calcule bien el impuesto». Sólo un ejemplo con números dice qué es «bien».
- **Reglas que aparecen recién con el ejemplo:** el monto mínimo del impuesto minorista salió así.

**Qué pedir.** Media hora por historia con quien sabe del tema, y casos reales: un recibo de cada tipo y una planilla del mes pasado (D1 a D3).

**Qué preguntás:**

1. «¿Quién lo usa y para qué?»: el «como…» y el «para…» de la historia.
2. «¿Cómo te darías cuenta de que está hecho?»: los criterios.
3. «Dame un ejemplo con números», y después «¿y si…?»: el caso normal, el borde y el raro.
4. «¿Esto vale siempre o sólo acá?»: si la respuesta es «siempre», es una regla del negocio y va al paso 5.

**Cómo ordenás lo que juntás.** Una hoja por historia en la carpeta, con sus criterios y sus reglas. Las tarjetas rojas de la sesión pasan a la hoja de preguntas abiertas, con su número.

**Ejemplo: la hoja de la historia de la carga** (hoja 27 de la carpeta; hipotético):

```text
Hoja 27 · 20/3                Historia H1

Como:       persona de administración
Quiero:     cargar un cliente nuevo con su DNI, nombre, teléfono y email
Para:       que pueda pedir por internet
Sale de:    ficha de requisito n.º 2 (hoja 22); hoja 8 (entrevista 2, administración)
Criterios:  E1 a E4, escritos con administración el 20/3
Reglas:     R1, R2, R3 y R6 (§1.5)
Preguntas:  ninguna abierta
```

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Tarjeta, conversación y confirmación | La hoja de la historia, la sesión y los criterios |
| Criterios como escenarios «Dado / Cuando / Entonces» | Cada ejemplo con números que se escribe en la sesión |
| Example Mapping | Las tarjetas de cuatro colores sobre la mesa; las rojas, a preguntas abiertas |
| Caso de uso, si el camino es el Proceso Unificado | Una hoja con el escenario principal y sus extensiones, en lugar de la historia |

**Cuando terminás: a dónde va cada historia.** A la lista de trabajo del capítulo 2 (§2.1). Las reglas que aparecieron en los ejemplos van a las reglas del negocio (paso de análisis AN5, §1.5), y los criterios con números de tiempo o de volumen, a los requisitos que pesan en la arquitectura (§1.6).

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, o te lo salteaste, la flecha dice a qué parte volver.

1. Llevaste las fichas de requisito y conseguiste media hora con quien sabe de cada tema. → [Preparar el escenario](#preparar-el-escenario-3)
2. Escribiste cada pedido como historia (quién, qué y para qué), con criterios de aceptación que son ejemplos con números. → [Lo esencial](#lo-esencial-3) y [Más a fondo](#más-a-fondo-historias-criterios-y-casos-de-uso)
3. En la sesión de ejemplos, las dudas fueron tarjetas rojas y pasaron a las preguntas abiertas. → [Más a fondo](#más-a-fondo-historias-criterios-y-casos-de-uso) y [En el campo](#en-el-campo-la-sesión-de-ejemplos-con-el-cliente)
4. Partiste las historias grandes y separaste la pantalla de lo que quiere lograr quien la usa. → [Los casos difíciles](#los-casos-difíciles-3)
5. Mandaste las frases que valen siempre al paso 5, y los números de tiempo y de volumen, al paso 6. → [En el campo](#en-el-campo-la-sesión-de-ejemplos-con-el-cliente)
6. La fila «En la carpeta» del paso está cumplida: lo que creaste, lo que actualizaste y lo que revisaste antes de cerrar. → [Preparar el escenario](#preparar-el-escenario-3)

### 1.5 Reglas de negocio (paso de análisis AN5)

**De qué se trata.** Al escribir los ejemplos aparecen frases que no son pasos de ninguna historia, sino leyes del negocio: valen siempre, en cualquier pantalla y en cualquier momento. Este paso las saca de donde aparecieron, les da un enunciado propio y un número, y anota de dónde salen, quién las fija y en qué historias se usan. Se trabaja con los criterios del paso 4, la parte de reglas de cada entrevista y los papeles que fijan reglas, como normas o reglamentos. Lo que dejás es una lista de reglas: las historias las nombran por su número, la validación (paso 7) las confirma y el capítulo 3 decide dónde vive cada una en el código. Una regla que cambia seguido puede pesar en la arquitectura y pasar al paso 6.

**Cómo leer el Diagrama 9.** Es la zona de análisis con el paso 5 abierto: de las frases que valen siempre a la lista de reglas. Las flechas punteadas son los usos de la lista: las historias la nombran, una regla que cambia seguido pasa al paso 6 y el capítulo 3 decide dónde vive cada regla.

**Diagrama 9. El análisis, paso a paso: estás en las reglas**

```mermaid
flowchart TB
    AN1["AN1 Escuchar"] --> AN2["AN2 Separar"]
    AN2 --> AN3["AN3 Elegir el camino"]
    AN3 --> AN4["AN4 Escribir<br/>(historias con sus criterios)"]
    AN4 --> J
    subgraph AN5["AN5 Reglas del negocio · estás acá"]
        direction TB
        J["Las frases que valen siempre,<br/>juntadas de criterios y entrevistas"] --> EN["Cada una como enunciado,<br/>no como instrucción"]
        EN --> Q["De dónde sale, quién la fija,<br/>para quién vale y cada cuánto cambia"]
        Q --> L["La lista de reglas,<br/>cada una con su número"]
    end
    L --> AN6["AN6 Requisitos que pesan<br/>en la arquitectura"]
    AN6 --> AN7["AN7 Validar<br/>con el cliente"]
    L -.->|"las historias las nombran por número"| AN4
    L -.->|"una regla que cambia seguido"| AN6
    L -.->|"dónde vive cada regla"| CAP3(["Capítulo 3"])
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del paso 4, con las historias y sus criterios. En los ejemplos aparecieron frases que valen siempre |
| **Qué tener listo** | La parte 5 («reglas») de cada hoja de entrevista, los criterios de cada historia y los papeles que fijan reglas, como la norma del impuesto (D4). La hoja de cada regla se imprime del Anexo D (F12) |
| **A quién pedir** | A quien fija cada regla: la gerente, para las de la empresa; contabilidad, para lo que sale de la norma del impuesto |
| **Qué leer antes** | Los criterios con «siempre», «nunca», «todo» o «ningún»: casi siempre esconden una regla |
| **Qué puede salir mal** | Que nadie sepa de dónde sale una regla, o que dos áreas la cuenten distinto. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Tenés juntas, en una lista, las frases que valen siempre, cada una con la historia donde apareció |
| **En la carpeta** | *Creás:* la lista de reglas del negocio (F12, `05-reglas.md`, hoja 30). *Actualizás:* el índice; las preguntas abiertas que la lista responde; si una regla cambia una historia ya confirmada, un C en el registro de cambios. *Revisás:* cada archivo tiene su fila en el índice, y cada fila su archivo; cada versión nueva dice a cuál reemplaza; los cambios a lo confirmado están en el registro con su C; las preguntas respondidas se aplicaron en sus hojas; no hay papeles con datos de personas en el repositorio; `git status` está limpio y se hizo el `git push` |

#### Lo esencial

**El caso evidente.** «No puede haber dos clientes con el mismo DNI.» Vale en la carga y en la modificación, hoy y dentro de un año, con este sistema, con otro o con una planilla. No es un paso de la carga: es una ley del negocio, que la carga tiene que respetar.

**En una línea.** Una **regla de negocio** es algo que el negocio sostiene siempre, escrito como enunciado («el DNI tiene 7 u 8 dígitos»), no como instrucción («si tiene menos de 7, mostrar un error»).

Con esto ya podés escribirlas. Pero hay reglas de toda la empresa y reglas de una sola aplicación, y reglas escritas como pasos que hay que reescribir: eso es lo que sigue, más a fondo.

#### Más a fondo: qué es una regla y dónde vale

**Contexto.** Al escribir la carga (H1) y el recibo (H8) aparecieron frases que valen siempre, no sólo en un paso: «no puede haber dos clientes con el mismo DNI», «toda compra mayorista paga un 5 %». ¿Son pasos del caso de uso? ¿Dónde se anotan?

**Concepto.** Una regla de negocio es una condición que el negocio sostiene siempre, no un paso de un proceso. Las reglas de negocio tienen un movimiento propio, el *Business Rules Manifesto* (2003). Dice tres cosas que importan acá: las reglas son requisitos de pleno derecho; no son procesos ni procedimientos, y no deberían quedar escondidas adentro de ellos; y se escriben en forma declarativa (dicen qué vale, no qué hacer), en lenguaje del negocio.

Robert C. Martin, el autor de Clean Architecture (la forma de organizar el código que usa este documento, capítulo 3), distingue dos tipos: las reglas que valen para toda la empresa y las que valen sólo para esta aplicación [28]. Al analista le alcanza con anotar a cuál de los dos pertenece cada una; dónde va a vivir cada regla en el código se decide en el capítulo 3.

<details>
<summary>Evidencia: el <em>Business Rules Manifesto</em> [63], con ejemplos</summary>

**Las reglas de negocio** tienen un movimiento propio. El *Business Rules Manifesto* (2003) [63] dice:

- 1.1: *"Rules are a first-class citizen of the requirements world."* («las reglas son ciudadanas de primera clase en el mundo de los requisitos.»)
  - *Ejemplo en el ABM:* R3, «no puede haber dos clientes con el mismo DNI», tiene su propio enunciado en la tabla de reglas de §1.5; no es sólo el paso 3 de CU-01.
- 2.2: *"Rules are not process and not procedure. They should not be contained in either of these."* («las reglas no son proceso ni procedimiento. No deberían quedar contenidas en ninguno de los dos.»)
  - *Ejemplo en el ABM:* R2, «el nombre es obligatorio», vale en la carga y en la modificación. Si viviera dentro del procedimiento de carga, la modificación podría saltearla.
- 4.1: *"Rules should be expressed declaratively in natural-language sentences for the business audience."* («las reglas deberían expresarse en forma declarativa, con oraciones en lenguaje natural para el público del negocio.»)
  - *Ejemplo en el ABM:* declarativa: «El DNI tiene 7 u 8 dígitos». Procedural: «si la longitud del DNI es menor que 7, mostrar un error». La primera la entiende el negocio; la segunda es una instrucción para el programa.

La tabla de las reglas de los clientes (R1 a R6), abajo, sigue esa idea: cada regla tiene enunciado propio, separado del caso de uso. Dónde vive cada una en el código lo resuelve la distinción de Martin entre los dos tipos de regla [28], en §3.5.

</details>

**Análisis: las reglas del ejercicio.** Martin llama a los dos tipos *"Enterprise wide business rules"* («reglas de negocio de toda la empresa») y *"application specific business rules"* («reglas de negocio propias de la aplicación») [28].

| Regla | Enunciado | Vale para | Aparece en |
|---|---|---|---|
| R1 | El DNI tiene 7 u 8 dígitos (regla de ejemplo) | Toda la empresa | Carga (H1), modificación (H2) |
| R2 | El nombre es obligatorio | Toda la empresa | Carga (H1), modificación (H2) |
| R3 | No puede haber dos clientes con el mismo DNI | Toda la empresa | Carga (H1) |
| R4 | La baja es lógica: el cliente queda inactivo, no se borra | Toda la empresa | Baja (H3) |
| R5 | Un cliente dado de baja no se puede modificar | Toda la empresa | Modificación (H2) |
| R6 | Sólo una persona de administración autorizada carga, modifica o da de baja clientes | Esta aplicación | Carga, modificación, baja y listado (H1 a H4) |

- **El caso dudoso: R6.** «Sólo una persona de administración autorizada carga clientes» suena a regla de la empresa. **Opinión:** es de esta aplicación, porque dice quién puede hacer qué en el panel del administrador; otra aplicación de la misma empresa, como la página pública que la gerente quiere sumar, tiene otros permisos. Las demás valen en cualquier aplicación que maneje clientes.
- R1, el formato del DNI, es una regla de ejemplo: el formato real del DNI lo define el negocio.

Las reglas de los recibos (H8), con la ambigüedad del impuesto minorista (RF1) ya resuelta en §1.4. Son inventadas para el ejemplo:

| Regla | Enunciado | Vale para | Aparece en |
|---|---|---|---|
| RF1 | Si una compra minorista supera los USD 1.000, paga un impuesto del 50 % | Toda la empresa | H8 |
| RF2 | Toda compra mayorista paga un impuesto del 5 % | Toda la empresa | H8 |
| RF3 | El mayorista informa un código de importación con formato `IMP-000000` | Toda la empresa | H8 |
| RF4 | El importe de una compra es mayor que cero | Toda la empresa | H8 |
| RF5 | El impuesto se calcula al emitir, se redondea a 2 decimales (mitad hacia arriba) y queda guardado; si la tasa cambia después, los recibos emitidos no cambian | Toda la empresa | H8 |
| RF6 | Sólo a un cliente mayorista se le emiten recibos mayoristas | Esta aplicación | Tipo de cliente (H6), recibo (H8) |

**Preguntas de juicio:**

- *Si una regla aparece como paso de un caso de uso, ¿está mal?* No está mal que aparezca; está mal que viva sólo ahí. R2, el nombre obligatorio, vale en la carga y en la modificación: si vive en el procedimiento de la carga, la modificación puede saltearla.
- *Si para verificar una regla hay que mirar a todos los clientes (R3), ¿deja de ser de toda la empresa?* No. Sigue siendo del negocio. Lo que cambia es cómo se la verifica en el código, y eso se decide en §3.5.
- *Si una regla está escrita como «si la longitud es menor que 7, mostrar un error», ¿es una regla de negocio?* Es una instrucción para el programa. La regla es «el DNI tiene 7 u 8 dígitos».

**Cómo reconocerlo en tu entorno.** Si una condición se repite en dos pantallas o en dos servicios, es una regla que todavía no tiene enunciado propio. Si alguien del negocio no la entendería al leerla, está escrita como procedimiento.

**Formalización.** Una tabla con una fila por regla: número, enunciado declarativo, para quién vale (toda la empresa o esta aplicación) y en qué historias aparece. Es la tabla de arriba. Pasa al capítulo 3, donde se decide dónde vive cada regla en el código y cómo se prueba (§3.5).

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Nadie sabe de dónde sale una regla: «siempre se hizo así» | La anotás como regla con origen desconocido y preguntás quién podría cambiarla. Si nadie puede, probablemente viene de afuera: una norma o un contrato | Quien tiene autoridad sobre el tema: la gerente o la norma |
| Dos áreas cuentan la misma regla distinto | Escribís las dos versiones, con quién dijo cada una, y no elegís | La gerente, o la norma si la regla sale de una |
| La regla tiene excepciones: «los mayoristas siempre pagan el 5 %, salvo…» | Cada excepción es parte de la regla o una regla aparte; se escribe con su ejemplo y con quién la autoriza | Quien fija la regla |
| Una regla cambia seguido, como una tasa de impuesto | La enunciás igual, pero anotás que cambia y quién la cambia. Eso va a pesar en el diseño: conviene que cambiarla no obligue a cambiar el programa | La gerente o la norma fija el valor; el diseño decide cómo se cambia (capítulo 3) |

#### En el campo: la lista de reglas con quien las fija

Este paso se hace en el escritorio, con una vuelta corta para confirmar cada regla con quien la fija.

**Qué escenario vas a encontrar** (**Opinión**):

- **Reglas escondidas en procedimientos:** «primero se fija si el DNI ya está y, si está, se avisa».
- **Reglas que nadie escribió**, que viven en la costumbre o en la cabeza de una persona.
- **La misma regla repetida** en varios lugares, cada vez con otras palabras.

**Qué pedir.** Los papeles que fijan reglas: la norma del impuesto (D4), algún reglamento interno o un instructivo, si existe.

**Qué preguntás:**

1. «¿Esto vale siempre o sólo en este caso?»
2. «¿Quién puede cambiar esta regla?»: dice si es de la empresa, de una norma o de esta aplicación.
3. «¿Hay excepciones?», y un ejemplo de cada una.
4. «¿Cada cuánto cambia?»

**Cómo ordenás lo que juntás.** Una sola hoja con la lista de reglas, que crece. Cada regla lleva número, enunciado, de dónde salió, quién la fija y en qué historias aparece. Si una regla cambia, la fila no se borra: se agrega la versión nueva con su fecha.

**Ejemplo: una fila de la lista de reglas** (hoja 30 de la carpeta; hipotético):

```text
Hoja 30 · 23/3                Reglas del negocio

RF2   Toda compra mayorista paga un impuesto del 5 %
      Sale de:     hoja 3 (entrevista 1, la gerente), parte 5; recibo mayorista D3
      La fija:     la norma del impuesto (D4); la confirmó contabilidad el 23/3
      Vale para:   toda la empresa
      Aparece en:  el recibo (H8)
      Cambia:      cuando cambia la norma
```

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Una regla es un requisito de pleno derecho, no un paso | Cada frase que «vale siempre» sale del procedimiento y va a la lista |
| Enunciado declarativo, en lenguaje del negocio | La regla se escribe para que la entienda la gerente, no el programa |
| Reglas de toda la empresa y reglas de esta aplicación | La línea «Vale para» |

**Cuando terminás: a dónde va la lista.** A los requisitos que pesan en la arquitectura (§1.6), si alguna regla obliga a decidir el diseño, como la tasa que cambia; a la validación con el cliente (§1.7); y al capítulo 3, donde se decide dónde vive cada regla en el código (§3.5).

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, o te lo salteaste, la flecha dice a qué parte volver.

1. Juntaste las frases que valen siempre, con la historia donde apareció cada una. → [Preparar el escenario](#preparar-el-escenario-4)
2. Las escribiste como enunciados («el DNI tiene 7 u 8 dígitos») y no como instrucciones. → [Lo esencial](#lo-esencial-4)
3. Distinguiste las reglas de toda la empresa de las de esta aplicación. → [Más a fondo](#más-a-fondo-qué-es-una-regla-y-dónde-vale)
4. De cada regla anotaste de dónde sale, quién la fija y cada cuánto cambia. → [Los casos difíciles](#los-casos-difíciles-4) y [En el campo](#en-el-campo-la-lista-de-reglas-con-quien-las-fija)
5. Dejaste la lista de reglas, que las historias nombran por su número. → [En el campo](#en-el-campo-la-lista-de-reglas-con-quien-las-fija)
6. La fila «En la carpeta» del paso está cumplida: lo que creaste, lo que actualizaste y lo que revisaste antes de cerrar. → [Preparar el escenario](#preparar-el-escenario-4)

### 1.6 Los requisitos que pesan en la arquitectura (paso de análisis AN6)

**De qué se trata.** Los pasos anteriores miran qué tiene que hacer el sistema; este mira lo que obliga a decidir cómo está armado: volúmenes, tiempos de respuesta, partes que comparten datos, cosas que vienen «más adelante». No crea requisitos nuevos: los encuentra entre los que ya están escritos (las condiciones de las fichas del paso 2, los criterios con números del paso 4, alguna regla que cambia seguido del paso 5) y los escribe como escenarios medibles. Se trabaja con la carpeta y con quien mantiene el servidor, un interesado que casi nunca está en las primeras reuniones. Lo que dejás es una hoja con esos requisitos y la decisión que provoca cada uno: la validación (paso 7) confirma sus números, y el diseño (capítulos 3 y 4) toma las decisiones.

**Cómo leer el Diagrama 10.** Es la zona de análisis con el paso 6 abierto. Este paso no recibe sólo del anterior: las flechas punteadas de arriba muestran que busca en lo que dejaron los pasos 2, 4 y 5. La de abajo, que sus decisiones las toma el diseño.

**Diagrama 10. El análisis, paso a paso: estás en los requisitos que pesan en la arquitectura**

```mermaid
flowchart TB
    AN1["AN1 Escuchar"] --> AN2["AN2 Separar"]
    AN2 --> AN3["AN3 Elegir el camino"]
    AN3 --> AN4["AN4 Escribir"]
    AN4 --> AN5["AN5 Reglas del negocio"]
    AN5 --> B
    subgraph AN6["AN6 Requisitos que pesan en la arquitectura · estás acá"]
        direction TB
        B["Buscar en lo escrito: condiciones con números,<br/>criterios de tiempo y volumen,<br/>reglas que cambian seguido"] --> O["La charla con quien<br/>mantiene el servidor"]
        O --> E["Cada uno como escenario<br/>medible, en seis partes"]
        E --> H["La hoja, con la decisión<br/>que provoca cada uno"]
    end
    AN2 -.->|"condiciones"| B
    AN4 -.->|"criterios con números"| B
    H --> AN7["AN7 Validar<br/>con el cliente"]
    H -.->|"las decisiones"| CAP34(["Capítulos 3 y 4"])
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | De los pasos 2, 4 y 5: las fichas de requisito con sus condiciones, los criterios con números y la lista de reglas |
| **Qué tener listo** | La parte 6 («cantidades y tiempos») de cada hoja de entrevista, las líneas «Conditions» y «Medida» de las fichas, y el mapa de interesados abierto en la fila de quien mantiene el servidor. La hoja de este paso se imprime del Anexo D (F13) |
| **A quién pedir** | A quien mantiene el servidor, una charla corta: qué aguanta hoy y qué no. En el ejercicio, todavía hay que averiguar quién es (P9) |
| **Qué leer antes** | Los criterios y las condiciones con «todos», «siempre», «al mismo tiempo» o un número grande |
| **Qué puede salir mal** | Que nadie sepa los volúmenes, o que nadie se haga cargo del servidor. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Tenés juntas las condiciones con números y sabés con quién hablar del servidor |
| **En la carpeta** | *Creás:* la hoja de los requisitos que pesan en la arquitectura (F13, `06-arquitectura.md`, hoja 32). *Actualizás:* el índice; las preguntas abiertas de números (P5, P9). *Revisás:* cada archivo tiene su fila en el índice, y cada fila su archivo; cada versión nueva dice a cuál reemplaza; los cambios a lo confirmado están en el registro con su C; las preguntas respondidas se aplicaron en sus hojas; no hay papeles con datos de personas en el repositorio; `git status` está limpio y se hizo el `git push` |

#### Lo esencial

**El caso evidente.** Contabilidad pide la planilla del mes. Con cien filas, cualquier forma de armarla anda. Con un millón, si se arma en el momento, el portal puede quedar trabado para todos mientras tanto. El requisito «hasta 50 000 filas en menos de 10 segundos; si son más, en segundo plano y con aviso» obliga a decidir cómo se arma el sistema entero, no sólo la pantalla de la planilla.

**En una línea.** Un requisito **pesa en la arquitectura** cuando, para cumplirlo, hay que decidir cómo se arma el sistema completo: dónde corre cada parte, cómo se comunican, qué se hace en segundo plano.

Con esto ya podés buscarlos. Pero tienen un nombre propio, una forma de escribirse en seis partes y una decisión que provocan: eso es lo que sigue, más a fondo.

#### Más a fondo: requisitos arquitectónicamente significativos

**Contexto.** Hay requisitos que no cambian qué hace el sistema, sino cómo tiene que estar armado. En el ejercicio aparecen dos:

- en la planilla de contabilidad (H5), «hasta 50 000 filas en menos de 10 segundos; si son más, en segundo plano y con aviso»;
- en el relato de la gerente, los clientes van a pedir por internet, y las dos personas de administración ya cargan a los clientes en un sistema propio: dos públicos distintos que comparten clientes y reglas, y quizá dos aplicaciones. Más adelante, además, quiere publicar novedades.

¿Son requisitos como los otros?

**Concepto.** Se llaman requisitos arquitectónicamente significativos, en inglés ***Architecturally Significant Requirements*** (ASR): requisitos con un efecto medible sobre la arquitectura y la calidad del sistema. Suelen ser requisitos de calidad, que para el SWEBOK son propiedades emergentes: no dependen de una clase, sino de cómo está armado el sistema entero. Para hacerlos concretos, arc42, una plantilla abierta para documentar arquitecturas, propone escribirlos como escenarios de calidad (***quality scenarios***), con seis partes: quién lo dispara (*source*), qué pasa (*stimulus*), en qué contexto (*environment*), qué parte del sistema se ve afectada (*artifact*), qué hace el sistema (*response*) y cómo se mide (*response measure*).

<details>
<summary>Evidencia: ASR, propiedades emergentes y <em>quality scenarios</em> (adr.github.io [65], SWEBOK [101], arc42 [105])</summary>

- adr.github.io [65]: *"An Architecturally Significant Requirement (ASR) is a requirement that has a measurable effect on the architecture and quality of a software and/or hardware system."* («un *Architecturally Significant Requirement* (ASR) es un requisito que tiene un efecto medible sobre la arquitectura y la calidad de un sistema de software o de hardware.»)
- SWEBOK §1.4 [101]: *"Some requirements represent emergent properties of software"* («algunos requisitos representan *emergent properties* del software»); *"Emergent properties are crucially dependent on the system architecture."* («las *emergent properties* dependen de manera crucial de la arquitectura del sistema.»)
- arc42, sección 10 [105]: incluye los requisitos de calidad porque *"quality requirements will have a lot of influence on architectural decisions"* («los requisitos de calidad van a influir mucho en las decisiones de arquitectura»); *"Quality scenarios make quality requirements concrete and allow to decide whether they are fulfilled"* («los *quality scenarios* hacen concretos los requisitos de calidad y permiten decidir si se cumplen»). Su forma larga tiene seis partes: *source*, *stimulus*, *environment*, *artifact*, *response* y *response measure*.

</details>

**Análisis.**

- **El volumen de la planilla (H5) es un ASR.** Exportar un millón de filas sin tirar el servidor no se resuelve dentro de un método: pide leer por partes, generar el archivo en segundo plano y avisar. Eso es arquitectura.
- **Las dos aplicaciones son un ASR.** Que el portal de los clientes y la herramienta de administración compartan clientes y reglas obliga a decidir cómo se reparte el sistema: un núcleo de código compartido entre varias aplicaciones (*hosts*), una aplicación central (*backend*) que les da los datos a las otras por una API, o una sola aplicación. Es la pregunta del capítulo 4, que presenta esos términos.
- **El caso dudoso: R3, el DNI único.** ¿Es un ASR? Tiene un efecto sobre el diseño, porque obliga a un índice único en la base de datos (una restricción que impide guardar dos filas con el mismo DNI) por si llegan dos cargas al mismo tiempo. Pero ese efecto es local, no cambia la estructura del sistema. **Opinión:** es una regla con una consecuencia de diseño; no hace falta tratarla como ASR.

**Preguntas de juicio:**

- *Si un requisito es no funcional, ¿es un ASR?* No siempre. Lo es si tiene un efecto medible sobre la arquitectura. «Las fechas van como dd/mm/aaaa» es una regla de formato, no un ASR.
- *Si el ASR no tiene número, ¿sirve?* No: sin la medida del *quality scenario* no se puede decidir si la arquitectura lo cumple.
- *¿El ASR es una historia aparte?* No suele serlo. Es un criterio de una historia (el de la planilla, H5) o un *quality scenario* que acompaña a varias.

**Cómo reconocerlo en tu entorno.** Buscá las palabras «todos», «siempre», «al mismo tiempo», «millones», «sin cortar el servicio», «desde varias aplicaciones». Detrás de cada una suele haber un ASR.

**Formalización: el *quality scenario* de la planilla (H5)** (hipotético; las cifras son de ejemplo):

| Paso | Qué se escribe |
|---|---|
| Historia | «Como contador, quiero los clientes activos del mes en una planilla, para facturar.» |
| Criterio que resulta ASR | «Hasta 50 000 filas en menos de 10 segundos; si son más, en segundo plano y con aviso.» |
| *Quality scenario* | *Source:* un contador. *Stimulus:* pide la planilla con 1 000 000 de filas. *Environment:* último día hábil, con el portal en uso. *Artifact:* la exportación. *Response:* el archivo se genera en segundo plano y se avisa. *Response measure:* el portal sigue respondiendo como siempre, y el aviso llega en menos de 15 minutos. |
| Decisión (ADR) | «ADR-0002 Exportaciones grandes con una cola de trabajos»: contexto, decisión y consecuencias. El ADR, el registro de una decisión de arquitectura, se presenta en §3.3. |

El *quality scenario* de las dos aplicaciones se escribe en el capítulo 4, junto con la decisión que provoca.

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Nadie sabe los volúmenes | Pedís un dato que los reemplace, como cuántos recibos se emitieron el último año, y escribís el escenario con ese valor, marcado como provisorio | La gerente o contabilidad dan el dato; el cliente confirma el valor en la validación (§1.7) |
| Nadie se hace cargo del servidor | Lo anotás como un riesgo en la hoja de este paso: un requisito sin quien lo opere. Preguntás a la gerente quién va a mantener el portal andando | La gerente: es una decisión de la organización, no del equipo |
| El cliente quiere «todo instantáneo» | Pedís el número: «¿cuánto es instantáneo?, ¿dos segundos?, ¿diez?». Y mostrás el costo: más velocidad suele pedir más servidor | Quien usa lo que se construye pone el número; quien paga, el costo |
| Algo que viene «más adelante»: la página pública con novedades | Lo anotás como un cambio probable, no como un requisito de ahora. Pesa en la arquitectura porque conviene no cerrarle la puerta | La gerente decide si entra y cuándo; el equipo, cómo dejarle lugar |

#### En el campo: la charla con quien mantiene el servidor

Este paso se hace en el escritorio con la carpeta, más una charla corta con quien mantiene el servidor y otra con el equipo.

**Qué escenario vas a encontrar** (**Opinión**):

- **Nadie habla del servidor** hasta que algo se cae. En el ejercicio, quien lo mantiene no estaba en ninguna reunión.
- **Los números aparecen sueltos**, en una entrevista o en un papel, y nadie los relaciona con el diseño.
- **Lo que viene «más adelante»** se cuenta al pasar, como la página de novedades.

**Qué pedir.** Qué servidor hay hoy y qué aguanta, cuántos clientes y cuántos pedidos por mes (P5), y qué se planea sumar.

**Qué preguntás:**

1. A quien mantiene el servidor: «¿qué aguanta hoy?», «¿qué pasa si una tarea tarda un minuto?», «¿cuándo se puede cortar el servicio para actualizarlo?».
2. A quien usa cada cosa: «¿cuánto puede esperar?», «¿cuántos lo usan al mismo tiempo?».
3. A la gerente: «¿qué se va a sumar después?».

**Cómo ordenás lo que juntás.** Una hoja aparte con los requisitos que pesan en la arquitectura. Cada uno dice de dónde sale, su escenario medible y qué decisión provoca; la decisión misma se escribe después, en el diseño.

**Ejemplo: la hoja de los requisitos que pesan en la arquitectura** (hoja 32 de la carpeta; hipotético):

```text
Hoja 32 · 25/3                Requisitos que pesan en la arquitectura

1. La planilla del mes
   Sale de:     ficha de requisito n.º 1 (hoja 21); historia H5
   Escenario:   un contador pide la planilla con 1 000 000 de filas, el último día hábil, con el portal en uso: se genera en segundo plano y se avisa; el portal sigue respondiendo
   Provoca:     cómo se hacen las tareas largas (se decide después, en un ADR: §3.3)
   Pendiente:   P5 (cuántos clientes): el millón de filas es un valor provisorio

2. Dos aplicaciones que comparten clientes y reglas
   Sale de:     hoja 3 (entrevista 1, la gerente), partes 1 y 2: «un sistema que tenemos» para administración y «que los clientes puedan pedir por internet»
   Provoca:     si el portal de los clientes y la herramienta de administración son una aplicación o varias (capítulo 4)
   Probable:    la página pública de novedades, «más adelante»
```

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Requisito arquitectónicamente significativo (ASR) | La hoja aparte, con los requisitos que obligan a decidir el armado |
| Requisito de calidad como propiedad emergente | La pregunta «¿qué pasa con todo el portal mientras esto corre?» |
| *Quality scenario* en seis partes | La línea «Escenario», con quién lo dispara, qué pasa, en qué momento y qué se espera |

**Cuando terminás: a dónde va la hoja.** A la validación con el cliente (§1.7), que confirma los números, y al diseño: la planilla, al capítulo 3 (§3.3); las dos aplicaciones, al capítulo 4.

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, o te lo salteaste, la flecha dice a qué parte volver.

1. Juntaste las condiciones con números y hablaste con quien mantiene el servidor. → [Preparar el escenario](#preparar-el-escenario-5) y [En el campo](#en-el-campo-la-charla-con-quien-mantiene-el-servidor)
2. Sabés cuándo un requisito pesa en la arquitectura: cuando obliga a decidir cómo se arma el sistema entero. → [Lo esencial](#lo-esencial-5)
3. Escribiste cada uno como un escenario medible, en seis partes. → [Más a fondo](#más-a-fondo-requisitos-arquitectónicamente-significativos)
4. Anotaste lo que viene «más adelante» como un cambio probable, no como un requisito de ahora. → [Los casos difíciles](#los-casos-difíciles-5)
5. Dejaste la hoja con esos requisitos y la decisión que provoca cada uno. → [En el campo](#en-el-campo-la-charla-con-quien-mantiene-el-servidor)
6. La fila «En la carpeta» del paso está cumplida: lo que creaste, lo que actualizaste y lo que revisaste antes de cerrar. → [Preparar el escenario](#preparar-el-escenario-5)

### 1.7 Validar con el cliente (paso de análisis AN7)

**De qué se trata.** Es el último paso del análisis: volvés a la organización a mostrar lo que escribiste, antes de construir nada. Primero revisás que cada requisito esté bien formado; después lo mostrás, con ejemplos, a quien lo va a usar. Se trabaja con toda la carpeta: historias, reglas, requisitos que pesan en la arquitectura y preguntas abiertas. Lo que dejás es un acta con lo aprobado y fechado, que recibe el capítulo 2. Lo que cambia en la reunión vuelve al paso que corresponde (un pedido nuevo, al 2; un ejemplo que no coincide, al 4; una regla discutida, al 5), y lo que sigue abierto viaja como pregunta o como riesgo.

**Cómo leer el Diagrama 11.** Es la zona de análisis con el paso 7 abierto: de la verificación a la reunión y al acta. Las flechas punteadas son las vueltas: lo que cambia en la reunión vuelve al paso que corresponde.

**Diagrama 11. El análisis, paso a paso: estás en validar**

```mermaid
flowchart TB
    AN1["AN1 Escuchar"] --> AN2["AN2 Separar"]
    AN2 --> AN3["AN3 Elegir el camino"]
    AN3 --> AN4["AN4 Escribir"]
    AN4 --> AN5["AN5 Reglas del negocio"]
    AN5 --> AN6["AN6 Requisitos que pesan<br/>en la arquitectura<br/>(toda la carpeta, completa)"]
    AN6 --> V
    subgraph AN7["AN7 Validar con el cliente · estás acá"]
        direction TB
        V["La verificación:<br/>cada requisito, bien formado"] --> R["La reunión con quien usa cada cosa,<br/>con ejemplos y no leyendo el documento"]
        R --> A["El acta: lo aprobado,<br/>fechado (el baseline)"]
    end
    A --> CAP2(["Capítulo 2:<br/>la lista de trabajo"])
    R -.->|"un pedido nuevo"| AN2
    R -.->|"un ejemplo que no coincide"| AN4
    R -.->|"una regla discutida"| AN5
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | De los pasos 1 a 6: la carpeta tiene historias con criterios, la lista de reglas, la hoja de los requisitos que pesan en la arquitectura y las preguntas que siguen abiertas |
| **Qué tener listo** | Un resumen corto para cada interesado, con lo que le toca y en sus palabras; los ejemplos con números de cada historia; la lista de preguntas abiertas; y el acta de la reunión en blanco, que se imprime del Anexo D (F14) |
| **A quién pedir** | Una reunión con quienes usan o reciben cada cosa, no sólo con quien paga: la gerente, contabilidad y administración |
| **Qué leer antes** | La lista de control de la verificación, en la formalización: conviene pasarla antes de la reunión, para no llevar requisitos mal formados |
| **Qué puede salir mal** | Que el cliente apruebe sin leer, que aparezca un pedido nuevo o que alguien no venga. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Pasaste la verificación, cada interesado tiene su resumen y la reunión tiene fecha |
| **En la carpeta** | *Creás:* el acta (F14, `07-validacion/acta-01.md`, hoja 35). *Actualizás:* el índice (la hoja 35, y el estado «aprobada en el acta» o «fijada en el baseline» de cada pieza); las preguntas abiertas (P5 y P9, con quién las trae; P10 y P12 siguen abiertas); el registro de cambios, con el pedido nuevo (C4); la línea «Estado» de la portada; y ponés la etiqueta del *baseline*. *Revisás:* cada archivo tiene su fila en el índice, y cada fila su archivo; cada versión nueva dice a cuál reemplaza; los cambios a lo confirmado están en el registro con su C; las preguntas respondidas se aplicaron en sus hojas; no hay papeles con datos de personas en el repositorio; `git status` está limpio y se hizo el `git push` |

#### Lo esencial

**El caso evidente.** Contabilidad dijo «los clientes activos». Vos escribiste una planilla con DNI, nombre, email y fecha de alta de los clientes que no están dados de baja. Antes de construirla, se la mostrás a contabilidad con un ejemplo: tres clientes, uno dado de baja a mitad de mes. Si contabilidad dice «ese también lo facturo», el requisito estaba mal, y te enterás ahora y no después de construirlo.

**En una línea.** **Validar** es confirmar con quien lo va a usar que lo escrito es lo que necesita; **verificar** es confirmar que está bien escrito. Lo aprobado queda fechado, y desde ahí se miden los cambios.

Con esto ya podés validar. Pero el requisito nace como hipótesis en la conversación, y hay que poder seguir cada uno hasta la necesidad y hasta el código: eso es lo que sigue, más a fondo.

#### Más a fondo: verificación, validación y trazabilidad

**Contexto.** Tenés historias con criterios, reglas y ASR. Antes de construir, volvés a la gerente y a contabilidad. ¿Para qué, si ya lo dijeron ellas?

**Concepto.** La norma distingue dos revisiones. La **verificación** confirma que los requisitos están bien formados: que cada uno tenga su medida, que no se contradigan. La **validación** confirma que definen el sistema correcto, el que quieren los *stakeholders*. Lo validado queda como ***baseline***: la versión aprobada sobre la que se miden los cambios. Y la **trazabilidad** permite seguir cada requisito hacia arriba, hasta la necesidad, y hacia abajo, hasta el código y la prueba.

**Diagrama 12. De la necesidad al requisito validado**

```mermaid
flowchart LR
    N["Necesidad<br/>problema u oportunidad"] --> P["Pedido del cliente<br/>a veces ya es una solución:<br/>«exportar a Excel»"]
    P --> C["Conversación<br/>¿de qué se trata? ¿para qué?<br/>¿qué campos? ¿y con un millón?"]
    O["Otros stakeholders<br/>operación, contabilidad"] -.-> C
    C --> F["Ficha<br/>tarjeta o nombre del caso de uso"]
    F --> R["Requisito<br/>necesidad + constraints + conditions,<br/>con cantidades"]
    R --> VE["Verificación<br/>¿está bien formado?"]
    VE --> VA["Validación<br/>¿es lo que necesitan<br/>los stakeholders?"]
    VA -->|"falta algo"| C
```

<details>
<summary>Evidencia: la ficha, la verificación y la validación ([33] [35] [100])</summary>

**¿Se enuncia en la conversación?** En la conversación se anota una ficha; el requisito se enuncia después y se confirma con el cliente.

- **La conversación es elicitación.** ISO/IEC/IEEE 29148 (3.1.20): *"use of systematic techniques, such as prototyping and structured surveys, to proactively identify and document customer and end user needs"* («uso de técnicas sistemáticas, como prototipos y encuestas estructuradas, para identificar y documentar de forma proactiva las necesidades de clientes y usuarios finales»). La palabra que importa es *proactively*: el analista pregunta, no espera a que el cliente lo diga.
- **Lo que se anota ahí es una ficha.** Es la tarjeta de Jeffries, *"a token representing the requirement"* («una ficha que representa el requisito») [33]; Cohn agrega que *"the written sentence is rarely the whole requirement."* («la oración escrita rara vez es el requisito completo.») [35]
- **Después se enuncia y se revisa dos veces.** La norma distingue dos confirmaciones [100]:
  - verificación (3.1.26): *"confirmation by examination that requirements (individually and as a set) are well-formed"* («confirmación, por examen, de que los requisitos, uno por uno y en conjunto, están bien formados»);
  - validación (3.1.25): *"confirmation that requirements (individually and as a set) define the right system as intended by the stakeholders"* («confirmación de que los requisitos, uno por uno y en conjunto, definen el sistema correcto, tal como lo pretenden los *stakeholders*»).

</details>

**Análisis.**

- **Verificar es revisar el escrito.** En el ejercicio: ¿la planilla (H5) tiene su medida? Sí. ¿La modificación (H2) tiene criterios? Todavía no, y está bien: se escriben en el refinamiento. ¿La regla del nombre obligatorio (R2) y su criterio (E4) dicen lo mismo? Sí, son coherentes.
- **Validar es volver a preguntar.** A contabilidad: «¿esta planilla, con estas columnas, les sirve para facturar?». A la gerente: «¿el impuesto del 50 % es sobre el total de la compra?».
- **El caso dudoso: contabilidad pide otra columna después de aprobar.** No es un olvido del analista ni un fracaso: es un cambio sobre el *baseline*. Es un C en el registro de cambios del análisis, que decide la gerente; si se aprueba, entra al *backlog* con «Sale de: C__» y se ordena para decidir cuándo entra (en «En el campo», después del *baseline*).

**Ejemplo en el ABM** (ilustrativo): la necesidad sería «que administración cargue cada cliente una sola vez»; el pedido, «cargar los clientes nuevos»; el requisito, la historia de la carga (H1) con sus criterios (E1 a E4, §1.4) y las reglas de los clientes (R1 a R6, §1.5). En este ejemplo, R3 («no puede haber dos clientes con el mismo DNI») la descubre el analista al preguntar por el caso borde: en Example Mapping sería una tarjeta azul, con el criterio del DNI repetido (E2) como su ejemplo verde.

**Opinión: la conclusión.** El requisito nace como hipótesis en la conversación; lo enuncia el analista, con sus *constraints*, sus *conditions* y sus cantidades; y se vuelve requisito cuando el cliente lo valida. La pobreza de la narrativa que señala quien escribe (§1.2) es, en términos de la norma, una elicitación incompleta: pocos *stakeholders* en la conversación, reglas sin ejemplos y condiciones sin número.

**Preguntas de juicio:**

- *Si el cliente aprobó la lista, ¿el requisito ya no cambia?* Puede cambiar; lo que cambia es que ahora se nota. La *baseline* sirve para eso.
- *Si los requisitos están bien escritos, ¿están validados?* No. Bien escritos es verificación; que sean los correctos lo dice el cliente.
- *Si no puedo mostrar nada todavía, ¿cómo valido?* Con ejemplos y prototipos: una planilla de muestra con tres filas inventadas le dice más a contabilidad que la historia escrita.

**Diagrama 13. Cadena de trazabilidad: de la historia al código**

```mermaid
flowchart LR
    H["Historia H1<br/>Como persona de administración…"] --> C["Conversación"]
    C --> E["Criterios E1–E4<br/>Dado / Cuando / Entonces"]
    E --> CU["Caso de uso CU-01<br/>escenario y extensiones"]
    CU --> R["Reglas R1–R6"]
    R --> COD["Código<br/>entidad, caso de uso, host"]
    E --> T["Pruebas"]
    COD --> T
```

**Formalización: lista de control y matriz de trazabilidad.**

```text
Verificación (cada requisito)
  [ ] tiene medida o criterio que se puede probar
  [ ] no contradice a otro
  [ ] está en su nivel: negocio, stakeholder o sistema (§1.8)
  [ ] dice qué, no cómo (salvo una constraint impuesta)

Validación (con cada stakeholder)
  [ ] lo revisó quien lo usa, no sólo quien lo paga
  [ ] los ejemplos con números dan lo que el cliente espera
  [ ] lo aprobado quedó fechado y fijado como baseline, con su etiqueta anotada, subida con git push origin <etiqueta>
```

| Necesidad | Sale de (E__ / C__) | Historia | Criterios | Reglas | Va a ser (capítulo 3) |
|---|---|---|---|---|---|
| Cargar cada cliente una sola vez | E02 | Cargar un cliente nuevo (H1) | E1 a E4 | R1, R2, R3, R6 | `Cliente`, `CargarCliente`, sus pruebas |
| Facturar cada mes | E01 y E03 | Planilla de contabilidad (H5) | El mapa de Example Mapping; el *quality scenario* | — | La exportación y la decisión de la cola (ADR) |
| Emitir el comprobante con su impuesto | E01 | Recibo con impuesto (H8) | EF1 a EF4 | RF1 a RF6 | `ReciboCompra` y sus subtipos |


**Cuando el relevamiento cambia: qué se agrega, qué se versiona y cómo queda la traza.** Si rehacés una encuesta y lo que encontrás cambia una historia o un caso de uso, ¿se corrige la encuesta vieja? ¿Queda rastro del cambio? §1.1 ya contó cómo se versiona el objetivo y el alcance, y cómo un cambio lleva un número (C1) que se recorre en las dos direcciones. Acá se juntan las reglas para toda la carpeta, con lo que dicen las hojas del Anexo D:

- **Lo que registra lo que pasó no se versiona: se agrega.** Las entrevistas, las observaciones y las encuestas (E01, O01, Q01) cuentan lo que se dijo o se respondió en una fecha o en unos días. Son hojas que nacen y no cambian, un archivo cada una (**Opinión**, como el resto del repositorio en el Anexo D). Si algo quedó mal anotado, la corrección «se anota debajo, con su fecha, sin borrar lo anterior» (§1.1). Si rehacés la encuesta, es una hoja nueva, Q02, con su número en el índice, y Q01 queda «cerrada el 9/3, con resultado». El informe de cada encuesta ya está en su hoja: la segunda parte, el resultado, con el cruce contra lo que dijo una entrevista y lo que sigue (F29).
- **Lo que se deduce de eso sí se versiona, y la versión anterior queda.** Cada hoja lo dice a su manera. El objetivo y el alcance, en su cabecera: «Reemplaza a la hoja: ____   Incorpora los cambios: C____» (F16). El mapa de interesados, con «Reemplaza a la hoja» (F5). Las reglas, con una fila nueva, porque «la fila no se borra: se agrega la versión nueva con su fecha» (§1.5). La historia, con la misma línea que el objetivo y el alcance (F11). En la carpeta de papel, la versión nueva es una hoja nueva, y el índice muestra la anterior como reemplazada. En el repositorio es el mismo archivo, y la anterior queda en el historial (§1.1, «Tres palabras para no confundirse»).
- **El cambio entra por un solo canal: el registro de cambios del análisis (F18).** Cada C dice qué cambia, quién lo propone y en qué hoja, qué impacto tiene y qué se decidió. Desde el *baseline* (lo aprobado y fijado el 27/3, en el acta) es, además, el único canal para cambiar lo aprobado: lo cuenta, más abajo, «Después del *baseline*».

**La traza queda en las dos direcciones.** Hacia atrás, por la línea «Sale de» de las fichas, las historias y las reglas, y por «Lo propone: … en la hoja» del registro: H7 sale del cambio C1, y C1, de la entrevista de la hoja 8. Para que también lleve a la encuesta que lo puso a prueba, el registro tiene la línea «Datos: hoja ____» (F18); en el ejemplo, la de C1 nombra la hoja 11. Hacia adelante, por la cadena del Diagrama 13 y la matriz de arriba, hasta el código y sus pruebas, que llevan la marca del criterio y de la regla: `// E2 → R3` es el criterio E2 de H1 y la regla R3 (con dos cifras, E02, sería una entrevista). Con esa marca, desde el código se vuelve a la hoja («El recorrido del código», capítulo 3). SWEBOK (§7.4) dice para qué sirve: *"Tracing is fundamental to performing impact analysis when requirements change."* («la trazabilidad es fundamental para analizar el impacto cuando los requisitos cambian.») [101].

**El ejercicio ya tiene un caso completo, con una encuesta en el medio.** En la entrevista 2 (E02, hoja 8), administración propone que los clientes carguen ellos mismos la dirección de su comercio. La encuesta Q01 (hoja 11) lo pone a prueba con los clientes: «15 de 22 la cargarían · coincide → la propuesta sigue: es C1 en el registro (hoja 16)». La gerente aprueba C1 el 11/3, la versión 2 del objetivo y el alcance dice «incorpora los cambios C1 y C3» (§1.1), y C1 vuelve más adelante como la historia H7. **Opinión**, porque el ejercicio no tiene ese caso: si la encuesta hubiera dado lo contrario, el cruce decía «no coincide» y abría una pregunta (P) o llevaba ese dato al impacto de C1; decidía igual la gerente, y si lo rechazaba, C1 quedaba en el registro con su motivo y H7 no nacía.

**Si rehacés la encuesta después del *baseline*** (ilustrativo; **Opinión**: es el recorrido de los formularios del Anexo D, aplicado a un caso que el ejercicio no tiene):

```text
Hoja nueva · Q02: los clientes, otra vez · cuestionario y resultado          (Q01 no se toca)
  Cruce:  E02 dijo «cada vez que un cliente se muda, nos llama…» · la encuesta: __ de __
          · no coincide → C__        (Q01, hoja 11, había dado 15 de 22)
Registro de cambios (hoja 16)
  C__    Qué cambia: [x] requisito: historia H7
         Lo propone: el analista, en la hoja de Q02 · Datos: la hoja de Q02 y la hoja 11 (Q01)
         Impacto: H7 y lo que ya salga de ella · Decide: la gerente
         Si se aprueba → H7, versión 2
Hoja de H7, versión 2
  Reemplaza a la hoja: __ · Incorpora los cambios: C__ · Sale de: cambio C1 y cambio C__
  → si H7 ya se refinó y se construyó, cambian sus criterios, sus pruebas y el código;
    si todavía es un enunciado, cambia el enunciado
  → el C aprobado entra a la lista de trabajo, con «Sale de: C__»
```

Leída de abajo hacia arriba, la misma cadena contesta la pregunta del análisis de impacto: si cambia esta prueba, ¿de qué criterio, de qué historia, de qué cambio y de qué encuesta viene?

**En la industria** (**Opinión**): el reparto es el habitual. Los registros del relevamiento son evidencia con fecha, no documentos vivos; un estudio con muchas respuestas suele cerrar con un informe aparte, que acá es la segunda parte de la hoja de la encuesta. Lo que se mantiene, se aprueba y se cambia con control son los requisitos, y la traza se lleva de forma explícita cuando el proyecto la necesita: una matriz como la de arriba, o enlaces entre la herramienta del *backlog*, el repositorio y las pruebas. En un equipo chico alcanza con la línea «Sale de», el registro de cambios y el historial del repositorio, donde cada versión de una hoja queda con su fecha, su autor y su mensaje (`git log -- <la hoja>`).

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| El cliente aprueba sin leer: «sí, está todo bien» | Le mostrás un ejemplo con números y le preguntás qué espera ver. Si la respuesta no coincide con lo escrito, no estaba aprobado | El cliente, pero sobre ejemplos, no sobre un documento que no leyó |
| Aparece un pedido nuevo en la reunión | Lo anotás como pedido nuevo, con su fecha, y no lo sumás a lo aprobado. Vuelve al paso 2 | La gerente decide si entra y qué sale para hacerle lugar |
| Alguien no viene a la reunión | Lo que le toca queda sin validar y se lo mandás aparte, con sus ejemplos. Sin su respuesta, no está aprobado | Quien usa eso: en la planilla, contabilidad |
| Dos interesados aprueban cosas que se contradicen | No elegís. Las ponés frente a frente en la misma reunión | La gerente, que ordena las prioridades |

#### En el campo: la reunión de validación

Este paso vuelve a la organización: una reunión con quienes usan o reciben cada cosa, y un acta.

**Qué escenario vas a encontrar** (**Opinión**):

- **Gente que no leyó lo que le mandaste.** Por eso la reunión se hace con ejemplos, no leyendo el documento.
- **Pedidos nuevos**, que aparecen al ver los ejemplos.
- **Respuestas a preguntas viejas**, que nadie te había dado hasta que vieron un caso concreto.

**Qué pedir.** Una hora con todos, o media hora con cada uno; que venga quien usa cada cosa; y una respuesta escrita, aunque sea un correo, de lo que se aprueba.

**Qué preguntás:**

1. Por cada historia, con un ejemplo: «¿esto es lo que esperás ver?».
2. Por cada regla: «¿vale siempre?, ¿hay excepciones?».
3. Por cada número de los requisitos que pesan en la arquitectura: «¿es razonable?».
4. Por cada pregunta abierta: «¿ya se sabe?».
5. Al final: «¿falta algo?», y lo que falte va como pedido nuevo.

**Cómo ordenás lo que juntás.** Un acta de la reunión en la carpeta: quiénes vinieron, qué se revisó, qué se aprobó, qué cambió y qué sigue abierto. Lo aprobado queda fechado: es la versión sobre la que se miden los cambios desde ahí (el *baseline*).

**Ejemplo: el acta de la validación** (hoja 35 de la carpeta; hipotético):

```text
Hoja 35 · 27/3                Acta de validación

Vinieron:     la gerente, contabilidad y administración
Se revisó:    el objetivo y el alcance, versión 2 (hoja 18); H1 a H8 con sus ejemplos; la lista de reglas (hoja 30); los requisitos que pesan en la arquitectura (hoja 32)
Aprobado:     el objetivo y el alcance, versión 2; H1, H5 y H8, con sus ejemplos; H2 a H4, H6 y H7 como enunciado (sus criterios se escriben en el refinamiento); reglas R1 a R6 y RF1 a RF6
Cambió:       nada de lo revisado
Pedido nuevo: avisar por correo cuando la planilla esté lista (contabilidad):
              → C4 en el registro de cambios (hoja 16); si se aprueba, va al paso 2 como ficha nueva
Abierto:      P5 (cuántos clientes): contabilidad lo trae con el cierre de marzo; hasta entonces, las cifras de la planilla siguen siendo provisorias
              P9 (quién mantiene el servidor): la gerente lo averigua
              P10 (quién entra al sistema) y P12 (por qué 5 de 22 clientes no cargarían la dirección; pide una o dos entrevistas cortas con clientes): siguen abiertas; se responden antes de las historias que las necesitan
Baseline:     lo aprobado, al 27/3; cada pieza, con su hoja, su versión y su nivel:
                objetivo y alcance ........... hoja 18 · versión 2
                H1, H5 y H8 .................. desde la hoja 27 (H1) · versión 1 · con criterios
                H2 a H4, H6 y H7 ............. versión 1 · enunciado
                reglas R1 a R6 y RF1 a RF6 ... hoja 30 · versión 1
                requisitos que pesan ......... hoja 32 · versión 1
Lo aprobó:    la gerente, con su firma en esta hoja
Etiqueta:     analisis-baseline, puesta en el mismo cambio guardado que esta acta
```

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Verificación: requisitos bien formados | La lista de control, pasada antes de la reunión |
| Validación: el sistema correcto, el que quieren los interesados | Los ejemplos con números, revisados por quien usa cada cosa |
| *Baseline* | La línea «Baseline» del acta, con su fecha y la lista de lo fijado; el acta y la etiqueta, en el mismo cambio guardado (*commit*) |
| Trazabilidad | La línea «Sale de» de cada hoja, que permite volver de una historia a la entrevista donde nació |

**Cuando terminás: a dónde va lo aprobado.** Al capítulo 2: las historias aprobadas forman la lista de trabajo (§2.1). Lo que cambió vuelve al paso que corresponde, y lo que sigue abierto pasa a la lista de trabajo como pregunta o como riesgo.

**Después del *baseline*: un solo canal para cambiar lo aprobado.** Desde el 27/3, todo cambio a algo aprobado es un C en el registro de cambios del análisis (la hoja 16), con su impacto, aunque llegue en una revisión del ciclo (§2.3). Lo propone cualquiera y lo decide la gerente, que en Scrum es la *Product Owner* (§2.1). Si se aprueba, entra a la lista de trabajo con «Sale de: C__», y las hojas que nombra su renglón «Al aprobarse se actualizan» suben de versión. Para ver qué cambió desde lo aprobado, se compara contra la etiqueta: `git diff analisis-baseline -- docs/analisis/`. No hace falta una revisión formal del repositorio (un *pull request*) para cada cambio: alcanza con el registro y la decisión de la gerente (**Opinión**; el PMI llama *change control* a este proceso [107], y la regla del cambio o la corrección es la de §1.1, en el objetivo y el alcance, punto 4).

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, o te lo salteaste, la flecha dice a qué parte volver.

1. Antes de la reunión pasaste la verificación: cada requisito, bien formado. → [Preparar el escenario](#preparar-el-escenario-6)
2. Mostraste cada cosa, con ejemplos, a quien la va a usar: eso es validar. → [Lo esencial](#lo-esencial-6) y [Más a fondo](#más-a-fondo-verificación-validación-y-trazabilidad)
3. Lo que cambió volvió a su paso, lo nuevo fue al paso 2 y lo que sigue abierto viaja como pregunta o como riesgo. → [Los casos difíciles](#los-casos-difíciles-6) y [En el campo](#en-el-campo-la-reunión-de-validación)
4. Dejaste el acta con lo aprobado y fechado: el *baseline*. → [En el campo](#en-el-campo-la-reunión-de-validación)
5. Podés seguir cada requisito hacia arriba, hasta la necesidad, y hacia abajo, hasta el código. → [Más a fondo](#más-a-fondo-verificación-validación-y-trazabilidad)
6. La fila «En la carpeta» del paso está cumplida: lo que creaste, lo que actualizaste y lo que revisaste antes de cerrar. → [Preparar el escenario](#preparar-el-escenario-6)

### 1.8 Vocabulario de la norma: definiciones para el trabajo del analista

Estas son las definiciones de la cláusula 3 de ISO/IEC/IEEE 29148:2018 [100] que usa un analista. Cada una va con un ejemplo de cómo aparece en la tarea, tomado del caso del Excel o del ABM; **los ejemplos son hipotéticos**. Algunas ya se citaron más arriba y se repiten acá para que el vocabulario quede completo en un solo lugar. Quedaron afuera las entradas que no hacen al análisis: *document*, *human systems integration*, *information item*, *state* y *system-of-interest*.

**Quiénes participan**

| Término | Definición de la norma | En la tarea del analista |
|---|---|---|
| *stakeholder* (3.1.28) | *"individual or organization having a right, share, claim or interest in a system or in its possession of characteristics that meet their needs and expectations"* («persona u organización con un derecho, una participación, un reclamo o un interés en un sistema, o en que tenga características que cumplan sus necesidades y expectativas») | Antes de la primera reunión, listar a todos: quién paga, quién usa, quién recibe el resultado, quién opera. En el caso del Excel: la gerencia, contabilidad, el equipo de desarrollo y quien opera el servidor. |
| *acquirer* (3.1.1) | *"stakeholder that acquires or procures a product or service from a supplier"* («*stakeholder* que adquiere o contrata un producto o servicio a un *supplier*»). Nota 1: *"Other terms commonly used for an acquirer are buyer, customer, owner, purchaser or internal/organizational sponsor."* («otros términos habituales para el *acquirer* son comprador, cliente, dueño, adquirente o patrocinador interno u organizacional.») | La gerencia que contrata y paga el portal. Es quien decide entre alternativas cuando chocan dos requisitos. |
| *customer* (3.1.9) | *"person or organization that could or does receive a product or a service that is intended for or required by this person or organization"* («persona u organización que puede recibir o recibe un producto o servicio destinado a ella o requerido por ella»). Nota 1: *"Customers are a subset of stakeholders."* («los *customers* son un subconjunto de los *stakeholders*.») | Contabilidad, que recibe la planilla. No siempre es quien paga: por eso conviene separarlo del *acquirer*. |
| *supplier* (3.1.31) | *"organization or individual that enters into an agreement with the acquirer for the supply of a product or service"* («organización o persona que acuerda con el *acquirer* la provisión de un producto o servicio») | El equipo o la empresa que desarrolla el portal. Del lado del *supplier* está el analista. |
| *developer* (3.1.11) | *"individual or organization that performs development activities (including requirements analysis, design, testing through acceptance) during the system or software life-cycle process"* («persona u organización que realiza las actividades de desarrollo (incluidos el análisis de requisitos, el diseño y las pruebas hasta la aceptación) durante el ciclo de vida del sistema o del software») | La definición incluye el análisis de requisitos: el analista también es *developer*. Quien programa la exportación es otro *developer*, y tiene que estar en la conversación. |
| *operator* (3.1.18) | *"individual or organization that performs the operations of a system"* («persona u organización que opera un sistema») | Quien mantiene el servidor andando. En el caso del Excel, es quien sufre si la exportación lo tira abajo; su interés es un requisito de capacidad. |

**Qué se enuncia**

| Término | Definición de la norma | En la tarea del analista |
|---|---|---|
| *requirement* (3.1.19) | *"statement which translates or expresses a need and its associated constraints and conditions"* («enunciado que traduce o expresa una necesidad y sus *constraints* y *conditions* asociadas»). Nota 1: *"Requirements exist at different levels in the system structure."* («los requisitos existen en distintos niveles de la estructura del sistema.») Nota 3: *"A requirement always relates to a system, software or service, or other item of interest."* («un requisito siempre se refiere a un sistema, un software, un servicio u otro elemento de interés.») | «La planilla incluye DNI, nombre, email y fecha de alta de los clientes activos del mes.» Es un enunciado, se refiere al sistema y traduce la necesidad de contabilidad. |
| *attribute* (3.1.2) | *"inherent property or characteristic of an entity that can be distinguished quantitatively or qualitatively by human or automated means"* («propiedad o característica inherente de una entidad, que se puede distinguir de forma cuantitativa o cualitativa, por una persona o por medios automáticos») | El tiempo máximo de la exportación es un *attribute* cuantitativo; el formato dd/mm/aaaa de las fechas, uno cualitativo. Sobre los *attributes* se escriben las *conditions*. |
| *condition* (3.1.6) | *"measurable qualitative or quantitative attribute that is stipulated for a requirement and that indicates a circumstance or event under which a requirement applies"* («*attribute* medible, cualitativo o cuantitativo, que se estipula para un requisito e indica una circunstancia o un evento en el que el requisito se aplica») | «Si son más de 50 000 filas, el archivo se genera en segundo plano.» La *condition* dice cuándo vale el requisito; sin ella, el caso del millón de registros queda librado al azar. |
| *constraint* (3.1.7) | *"externally imposed limitation on the system, its design, or implementation or on the process used to develop or modify a system"* («limitación impuesta desde afuera al sistema, a su diseño o implementación, o al proceso con que se lo desarrolla o modifica») | «Contabilidad sólo acepta archivos .xlsx.» «Se usa el servidor que ya existe; no se compra otro.» No las elige el analista: las descubre y las anota. |
| *derived requirement* (3.1.10) | *"requirement deduced or inferred from the collection and organization of requirements into a particular system configuration and solution"* («requisito deducido o inferido al reunir y organizar los requisitos en una configuración y una solución particulares del sistema»). Nota 2: *"A derived requirement is typically identified during the elicitation of stakeholder requirements, requirements analysis, trade studies or validation."* («un *derived requirement* suele identificarse durante la elicitación de los requisitos de los *stakeholders*, el análisis de requisitos, los estudios de alternativas o la validación.») | De «más de 50 000 filas, en segundo plano y con aviso» se deriva «el sistema tiene una cola de trabajos y una forma de avisarle a quien la pidió». Nadie lo pidió, pero sale de la solución elegida; esa decisión va a un ADR (§3.3). |
| *level of abstraction* (3.1.15) | *"view at a specific level of detail in a description of a system"* («vista con un nivel de detalle específico en la descripción de un sistema») | El mismo caso en tres niveles: «facturar a tiempo» (negocio), «la planilla de clientes activos» (*stakeholder*) y «la cola de trabajos» (sistema). Conviene no mezclarlos en un mismo enunciado. |

**El contexto del sistema**

| Término | Definición de la norma | En la tarea del analista |
|---|---|---|
| *concept of operations* (3.1.5) | *"verbal and graphic statement, in broad outline, of an organization’s assumptions or intent in regard to an operation or series of operations"* («enunciado verbal y gráfico, a grandes rasgos, de los supuestos o la intención de una organización respecto de una operación o una serie de operaciones») | «Cada fin de mes, contabilidad factura a los clientes activos.» Es cómo trabaja la organización, con o sin sistema. |
| *operational concept* (3.1.16) | *"verbal and graphic statement of an organization’s assumptions or intent in regard to an operation or series of operations of a specific system or a related set of specific new, existing or modified systems"* («enunciado verbal y gráfico de los supuestos o la intención de una organización respecto de la operación de un sistema específico, o de un conjunto relacionado de sistemas nuevos, existentes o modificados») | «Cada fin de mes, contabilidad descarga la planilla desde el portal y factura con ella.» Ya nombra el sistema: es el *concept of operations* aplicado al portal. |
| *operational scenario* (3.1.17) | *"description of an imagined sequence of events or activities that includes the interaction of the product or service with its environment and users, as well as interaction among its product or service components when there is end-use significance"* («descripción de una secuencia imaginada de eventos o actividades, que incluye la interacción del producto o servicio con su entorno y sus usuarios, y la interacción entre sus componentes cuando importa para el uso final»). Nota 1: *"Operational scenarios are used to evaluate the requirements and design of the system and to verify and validate the system."* («los *operational scenarios* se usan para evaluar los requisitos y el diseño del sistema, y para verificarlo y validarlo.») | «El último día hábil, a las 18, tres contadores piden la planilla a la vez mientras los clientes siguen pidiendo por el portal.» Imaginar este escenario es lo que descubre el requisito de capacidad. |
| *context of use* (3.1.8) | *"users, tasks, equipment (hardware, software and materials), and the physical and social environments in which a product is used"* («usuarios, tareas, equipamiento (hardware, software y materiales) y entornos físicos y sociales en que se usa un producto») | Contadores, en la oficina, con Excel de escritorio, bajo la presión del cierre de mes. El contexto explica por qué importa el formato de las fechas y el tiempo de espera. |

**Cómo se trabaja**

| Término | Definición de la norma | En la tarea del analista |
|---|---|---|
| *requirements engineering* (3.1.21) | *"interdisciplinary function that mediates between the domains of the acquirer and supplier to establish and maintain the requirements to be met by the system, software or service of interest"* («función interdisciplinaria que media entre los dominios del *acquirer* y del *supplier* para establecer y mantener los requisitos que tiene que cumplir el sistema, el software o el servicio»). Nota 1: *"Requirements engineering is concerned with discovering, eliciting, developing, analyzing, verifying, validating, communicating, documenting and managing requirements."* («la ingeniería de requisitos se ocupa de descubrir, elicitar, desarrollar, analizar, verificar, validar, comunicar, documentar y gestionar requisitos.») | Es el oficio entero. La palabra clave es *mediates*: el analista está entre el que pide y el que construye, y traduce en los dos sentidos. |
| *requirements elicitation* (3.1.20) | *"use of systematic techniques, such as prototyping and structured surveys, to proactively identify and document customer and end user needs"* («uso de técnicas sistemáticas, como prototipos y encuestas estructuradas, para identificar y documentar de forma proactiva las necesidades de clientes y usuarios finales») | La conversación con contabilidad, el Example Mapping y una planilla de muestra que se les muestra antes de programar (un prototipo). |
| *requirements verification* (3.1.26) | *"confirmation by examination that requirements (individually and as a set) are well-formed"* («confirmación, por examen, de que los requisitos, uno por uno y en conjunto, están bien formados»). Nota 1: *"This means that a requirement or a set of requirements has been reviewed to help ensure the characteristics of good requirements are achieved and the requirements set is well organized."* («significa que un requisito o un conjunto de requisitos se revisó para asegurar que tenga las características de un buen requisito y que el conjunto esté bien organizado.») | Revisión de escritorio: ¿cada requisito tiene su número?, ¿hay dos que se contradigan?, ¿«rápido» quedó sin cifra? |
| *requirements validation* (3.1.25) | *"confirmation that requirements (individually and as a set) define the right system as intended by the stakeholders"* («confirmación de que los requisitos, uno por uno y en conjunto, definen el sistema correcto, tal como lo pretenden los *stakeholders*») | Volver a contabilidad con la lista y la planilla de muestra: «¿esto es lo que necesitan para facturar?». |
| *trade-off* (3.1.34) | *"decision-making actions that select from various requirements and alternative solutions on the basis of net benefit to the stakeholders"* («acciones de decisión que eligen entre varios requisitos y soluciones alternativas según el beneficio neto para los *stakeholders*») | Contabilidad quiere la planilla al instante; el *operator* no quiere picos de carga. Se elige «en segundo plano y con aviso». La elección y su motivo van a un ADR (§3.3). |
| *requirements management* (3.1.22) | *"activities that identify, document, maintain, communicate, trace and track requirements throughout the life cycle of a system, product or service"* («actividades que identifican, documentan, mantienen, comunican, trazan y siguen los requisitos durante todo el ciclo de vida de un sistema, producto o servicio») | El *backlog* y su refinamiento, o el registro de casos de uso: dónde vive cada requisito y en qué estado está. |
| *requirements traceability* (3.1.23) | *"identification and documentation of the derivation path (upward) and allocation/flow-down path (downward) of requirements in the requirements set"* («identificación y documentación del camino de derivación (hacia arriba) y del camino de asignación o bajada (hacia abajo) de los requisitos dentro del conjunto») | Hacia arriba: la cola de trabajos existe porque contabilidad necesita el millón de filas. Hacia abajo: ese requisito terminó en tal clase y tal prueba. Es la cadena de §1.4. |
| *requirements traceability matrix* (3.1.24) | *"structured information artifact that links requirements to their higher level requirements or needs or to lower level implementation"* («artefacto de información estructurado que vincula los requisitos con sus requisitos o necesidades de nivel superior, o con la implementación de nivel inferior») | Una tabla con una fila por requisito: necesidad de origen, historia, criterio, clase y prueba. La matriz del ejercicio está en §1.7; la tabla de reglas R1 a R6 de §1.5 es una versión chica: con su columna «Aparece en», liga cada regla con las historias donde se usa. |
| *baseline* (3.1.3) | *"formally approved version of a configuration item, regardless of media, formally designated and fixed at a specific time during the configuration item's life cycle"* («versión aprobada formalmente de un *configuration item*, en cualquier soporte, designada y fijada formalmente en un momento de su ciclo de vida») | La lista de requisitos validada el día que contabilidad la aprobó. Si después piden otra columna, es un cambio sobre esa *baseline*, no un olvido. |

**Los documentos**

| Término | Definición de la norma | En la tarea del analista |
|---|---|---|
| *business requirements specification* (3.1.4) | *"structured collection of the requirements (business or mission problem or opportunity definition, concepts, and required conditions of solutions) of the business or mission and its relation to the external environment"* («colección estructurada de los requisitos del negocio o la misión (la definición del problema u oportunidad, los conceptos y las *conditions* que tienen que cumplir las soluciones) y su relación con el entorno externo») | «Facturar a tiempo cada mes, sin trabajo manual.» El nivel del problema, antes de cualquier sistema. |
| *stakeholder requirements specification* (3.1.29) | *"structured collection of the requirements [characteristics, context, concepts, constraints and priorities] of the stakeholder and the relationship to the external environment"* («colección estructurada de los requisitos del *stakeholder* (características, contexto, conceptos, *constraints* y prioridades) y su relación con el entorno externo») | Lo que necesita contabilidad, en sus palabras pero ya ordenado: qué datos, cuándo, en qué formato y qué es prioritario. |
| *system requirements specification* (3.1.33) | *"structured collection of the requirements [functions, performance, design constraints, and other attributes] for the system and its operational environments and external interfaces"* («colección estructurada de los requisitos del sistema (funciones, rendimiento, *design constraints* y otros *attributes*), de sus entornos de operación y de sus interfaces externas») | El portal completo: la exportación, la cola de trabajos, el aviso y el servidor en que corre. |
| *software requirements specification* (3.1.27) | *"structured collection of the essential requirements [functions, performance, design constraints and attributes] of the software and its external interfaces"* («colección estructurada de los requisitos esenciales del software (funciones, rendimiento, *design constraints* y *attributes*) y de sus interfaces externas») | Lo que va a programar el equipo: los campos, el formato, «hasta 50 000 filas en menos de 10 segundos» y la interfaz con la cola. |

**Diagrama 14. Los cuatro documentos de la norma, del negocio al software** (lectura propia de las definiciones: cada una nombra su nivel, del negocio al software)

```mermaid
flowchart TB
    BRS["Business requirements specification<br/>el problema del negocio<br/>«facturar a tiempo cada mes»"]
    StRS["Stakeholder requirements specification<br/>lo que necesita cada stakeholder<br/>«la planilla de clientes activos»"]
    SyRS["System requirements specification<br/>el sistema y su entorno<br/>«exportación, cola de trabajos, aviso»"]
    SRS["Software requirements specification<br/>lo que se programa<br/>«campos, formato, 50 000 filas en 10 s»"]
    BRS -->|"se baja a"| StRS -->|"se baja a"| SyRS -->|"se baja a"| SRS
    SRS -.->|"traza hacia arriba"| BRS
```

**Opinión: el vocabulario, en orden de uso.** En una tarea real, los términos aparecen más o menos en este orden:

1. **Antes de la reunión:** listar los *stakeholders* y separar *acquirer*, *customer* y *operator*. Escribir el *concept of operations* en una o dos oraciones.
2. **En la reunión:** *requirements elicitation*. Imaginar *operational scenarios*, sobre todo los incómodos (fin de mes, carga máxima), y anotar el *context of use*.
3. **Después de la reunión:** enunciar cada *requirement* con sus *conditions* y *constraints*, en el *level of abstraction* que le corresponde.
4. **Al elegir la solución:** resolver los *trade-offs*, anotar los *derived requirements* y llevar las decisiones a un ADR.
5. **Antes de construir:** *verification* (¿están bien formados?) y *validation* (¿es lo que necesitan?). Lo validado queda como *baseline*.
6. **Durante todo el proyecto:** *requirements management* y *traceability*, en el *backlog*, en los casos de uso o en una matriz.

### Qué entregás al capítulo 2

**Los productos vivos: cuándo se vuelven a mirar** (**Opinión**: el principio y la tabla son una propuesta). Varias hojas de la carpeta no terminan el 27/3: siguen vivas mientras se construye. Cada una se actualiza **por evento**, cuando pasa algo (un cambio aprobado, una respuesta, un interesado nuevo, un número que llega), y además se mira **por calendario**, en momentos fijos, aunque no haya pasado nada. Durante el análisis, el calendario es la fila «En la carpeta» de cada paso, y el evento lo dispara el renglón «Al aprobarse se actualizan» del registro de cambios. Desde el 30/3, en Scrum + XP, el calendario son dos momentos que se presentan en el capítulo 2: el refinamiento de la lista de trabajo (§2.1), que la *Scrum Guide* llama una actividad continua, y la revisión de cada ciclo, la *Sprint Review* (§2.3), donde lo que se mostró puede ajustar la lista [61]. Cuando en una revisión no cambia nada del análisis, su acta lo dice en la línea «Análisis tocado: … · sin cambios en: ___» (F23). Quién lo hace no cambia: el par hace el cambio, y lo que cambia algo ya confirmado lo decide la gerente, con un C en el registro.

| Producto | Qué lo dispara | Cuándo se mira en Scrum + XP | Dónde queda |
|---|---|---|---|
| El mapa de interesados (F5) | Alguien nombra a una persona o un área nueva; cambia quién decide | En cada revisión del ciclo: ¿vino o se nombró alguien nuevo? | Una versión nueva del mapa; la línea «Análisis tocado» del acta de la revisión (F23) |
| El objetivo y el alcance (F16) | Un C aprobado en el registro; un pedido que no entra | En cada revisión del ciclo, contra la meta del producto | El registro de cambios (F18) y una versión nueva |
| Las preguntas abiertas (F7) | Una respuesta; una contradicción; el resultado de una encuesta | En cada refinamiento: los ítems de arriba de la lista no llevan preguntas abiertas (§2.1) | El estado de cada pregunta |
| Las fichas de requisito (F9) | Un pedido nuevo, en la validación o en una revisión | Cuando aparece: vuelve al paso 2 | `02-requisitos/`, y un C en el registro si toca algo aprobado |
| Las historias y sus criterios (F11) | Un ejemplo que no coincide; una regla nueva; la respuesta a una pregunta | En el refinamiento, antes de elegirla; en la revisión, lo que vio el cliente | La hoja de la historia y la lista de trabajo |
| Las reglas del negocio (F12) | Una excepción; cambia la norma del regulador | En el refinamiento de cada historia que la toca | La lista de reglas |
| Los requisitos que pesan en la arquitectura (F13) | Llega un número (P5); una medición real | En la revisión, si llegaron datos; al escribir o revisar un ADR (§3.3) | La hoja 32 y el ADR |
| La encuesta (F29) | Hace falta contar algo en muchas personas | Si hace falta, otra encuesta (Q02) después de una entrega | Una hoja nueva, con su código |

Es lo que la norma 29148 pide a la ingeniería de requisitos: establecer los requisitos y también mantenerlos (§1.8, *requirements engineering*).

<details>
<summary>Evidencia: el refinamiento y la revisión del ciclo (<em>Scrum Guide</em> [61])</summary>

- *"This is an ongoing activity to add details, such as a description, order, and size."* («es una actividad continua para agregar detalles, como la descripción, el orden y el tamaño.»), dicho del *Product Backlog refinement*.
- *"The purpose of the Sprint Review is to inspect the outcome of the Sprint and determine future adaptations."* («el propósito de la *Sprint Review* es revisar el resultado del *Sprint* y decidir las adaptaciones futuras.»)
- *"The Scrum Team presents the results of their work to key stakeholders and progress toward the Product Goal is discussed."* («el *Scrum Team* presenta los resultados de su trabajo a los *stakeholders* clave, y se discute el avance hacia el *Product Goal*.»)
- *"The Product Backlog may also be adjusted to meet new opportunities."* («el *Product Backlog* también se puede ajustar para aprovechar nuevas oportunidades.»)

</details>

Todo lo de esta lista está en **la carpeta del análisis**, con su índice al día: cada pieza es una hoja numerada y fechada, y dice de qué hoja anterior sale. El capítulo 2 arranca abriendo la carpeta.

- **El mapa de interesados** y el ***concept of operations*** (§1.1).
- **El objetivo y el alcance** (§1.1).
- **La decisión del camino**: Scrum + XP, con su porqué (§1.3).
- **Las ocho historias (H1 a H8)**: la carga, la planilla y el recibo (H1, H5 y H8) con sus criterios; las demás, con una línea (§1.4).
- **Las reglas** de los clientes (R1 a R6) y de los recibos (RF1 a RF6) (§1.5).
- **Los ASR**: el volumen de la planilla (H5) con su *quality scenario*, y las dos aplicaciones (§1.6).
- **La validación**: el acta con lo aprobado y fechado, y la matriz de trazabilidad (§1.7).
- **Las preguntas que siguen abiertas**, cada una con su contexto (§1.1, §1.7).
- **El registro de cambios del análisis**, al 27/3: C1 a C3, con lo que se decidió, y C4, el pedido nuevo del acta (§1.1, §1.7). Desde ahí sigue vivo: es el único canal para cambiar lo aprobado.

**Resumen: cada pieza y su origen.** Las cuatro últimas filas son de arquitectura del código y anticipan el capítulo 3.

| Pieza | Corriente | De dónde viene | Fuente |
|---|---|---|---|
| Caso de uso | Jacobson | *Object-Oriented Software Engineering* (OOSE), 1992; escritura sistematizada por Cockburn, 2000 | [29] [70] [36] |
| Proceso *use-case driven*, fases e iteraciones | Jacobson | *Unified Process*, 1999 | [66] |
| *Boundary*, *control*, *entity* | Jacobson | BCE; guía de RUP | [28] [94] |
| UML y el diagrama de secuencia | Jacobson (notación) | Estándar del OMG desde 1997 | [67] [72] [73] |
| Trazabilidad caso de uso → diseño → prueba | Jacobson | *Unified Process* | [66] |
| Historia de usuario | Ágil | XP, Kent Beck | [60] |
| Formato «Como…, quiero…, para…» | Ágil | Connextra, 2001 | [31] |
| *Card, Conversation, Confirmation* | Ágil | Ron Jeffries, 2001 | [33] |
| Criterios Dado / Cuando / Entonces | Ágil | BDD, Dan North, 2006 | [62] [32] |
| *Product Backlog* | Ágil | Scrum; no prescribe historias | [61] |
| Example Mapping: reglas, ejemplos y preguntas | Ágil | Matt Wynne, 2015 | [102] |
| Necesidad, requisito, *constraint* y *condition* | Ninguna | ISO/IEC/IEEE 29148:2018; IIBA (BACCM y *BABOK Guide*); SWEBOK | [98]–[101] |
| Requisitos de calidad: *capacity*, *time behaviour* | Ninguna | ISO/IEC 25010 | [103] |
| Reglas de negocio como requisito propio | Ninguna | *Business Rules Manifesto*, 2003 | [63] |
| Reglas de la empresa y reglas de la aplicación | Ninguna | Clean Architecture, 2012 | [28] |
| Registro de decisiones (ADR) | Ninguna: es una práctica de arquitectura; nació en equipos ágiles | Nygard, 2011 | [64] [65] [89] [90] |
| Capas UI, BLL, DAL | Arquitectura del código | Esquema en capas | [2] [75] |
| Puerto y adaptador | Arquitectura del código | Hexagonal, Cockburn, 2005 | [87] |
| Interfaz en el núcleo, implementación en el borde | Arquitectura del código | Onion, Palermo, 2008 | [88] |
| Regla de dependencias y círculos | Arquitectura del código | Clean Architecture, Martin, 2012 | [28] |

**Opinión: la cadena de §1.4 es un híbrido, y eso está bien.**

- De la corriente ágil toma la historia y su confirmación.
- De la línea de Jacobson, el caso de uso con extensiones y la trazabilidad.
- Del enfoque de reglas de negocio, las reglas con enunciado propio.

Funciona si cada pieza cumple una sola función:

- la historia sirve para conversar y planificar;
- el caso de uso, para contar la interacción completa, con sus desvíos;
- las reglas viven en el código, en la entidad o en el caso de uso;
- las decisiones de diseño, como dónde se verifica el DNI único (R3), se toman en el traslado (§3.5) y, si pesan en la arquitectura, van a un ADR (§3.3).

---

### Preguntas de repaso del capítulo 1

1. **El cliente pide «una app».** ¿Qué hacés primero? Preguntar de qué se trata y para qué: «una app» es una solución. Buscá la necesidad detrás (§1.2).
2. **¿Qué le falta a «el sistema tiene que ser rápido»?** La medida y la condición: cuánto, con cuánta carga, medido cómo. Sin eso es un deseo (§1.2).
3. **¿Quién valida la planilla: la gerente o contabilidad?** Contabilidad, que es quien la usa. La gerente valida el objetivo (§1.1, §1.7).
4. **Tu equipo usa Scrum, ¿tiene que escribir historias?** No; Scrum no las prescribe. Si las escribe, las toma de XP (§1.3).
5. **¿Cuándo una historia está lista para construir?** Cuando tiene criterios que se pueden probar, cumple INVEST y no deja preguntas rojas abiertas (§1.4).
6. **La regla del nombre obligatorio (R2) aparece en el paso 2 del caso de uso. ¿Dónde se anota?** Aparte, con enunciado propio en la tabla de reglas: vale también en la modificación (§1.5). En el código va a vivir en la clase `Cliente` (§3.5).
7. **¿Todo requisito no funcional es un ASR?** No; sólo el que tiene un efecto medible sobre la arquitectura (§1.6).
8. **Contabilidad pide una columna más después de aprobar. ¿Qué es?** Un cambio sobre la *baseline*: se anota y se ordena en el *backlog* (§1.7).

## Capítulo 2. Proceso: del *backlog* al incremento

> **Estás acá:** la zona de proceso del mapa (Diagrama 1, §I.3), pasos de planificación (PL1 y PL2) y de entrega (EN1 y EN2).
> **Venís de:** el capítulo 1, con la carpeta del análisis: el acta de validación con lo aprobado y fechado (el *baseline* del 27/3), las ocho historias de usuario (H1 a H8), las reglas del negocio, los requisitos que pesan en la arquitectura y las preguntas que siguen abiertas.
> **Vas a:** entregarle al capítulo 3 un *Product Backlog* ordenado, el primer *sprint* planteado y la *Definition of Done*.

**En este tramo del viaje cambiás de sombrero.** Ya no escuchás a la organización: organizás el trabajo con el equipo, junto con quien ordena la lista de trabajo, el *Product Owner* (§1.3). En el ejercicio, ese papel lo tiene la gerente: ella decide el orden, y vos la ayudás a decidir, explicando qué hace falta y por qué.

**Los pasos del proceso y qué vas a lograr en cada uno.** En el mapa se llaman PL1 y PL2 (PL, por planificación) y EN1 y EN2 (EN, por entrega).

| Paso | Qué vas a lograr | Sección |
|---|---|---|
| PL1 La lista de trabajo | Armar una sola lista, con lo funcional y lo técnico, y ordenarla con quien decide | §2.1 |
| PL2 El ciclo de trabajo | Plantear un ciclo (*sprint*) con su objetivo y partir cada ítem en tareas | §2.2 |
| EN1 y EN2 Entregar y revisar | Mostrar lo construido funcionando y ajustar la lista con lo que se aprende | §2.3 |
| El *spec*, sumado al camino | Especificar con Spec Kit cada ítem que entra en un ciclo, si el equipo trabaja con asistentes de código con IA | §2.4 |
| El otro camino iterativo | Llevar lo mismo a un plan de iteración del Proceso Unificado | §2.5 |

### 2.1 El *Product Backlog* (paso de planificación PL1)

**De qué se trata.** Con el análisis aprobado, el trabajo se ordena en una sola lista: lo que hay que construir, de lo más importante a lo menos. Entran las historias aprobadas y también los ítems técnicos que hacen falta para cumplirlas, porque los dos son trabajo del mismo equipo. Se trabaja con lo que dejó el capítulo 1: el acta de validación, las historias, las reglas, la hoja de los requisitos que pesan en la arquitectura y las preguntas que siguen abiertas. Lo que dejás es la lista ordenada, con la meta del producto, que el paso siguiente usa para planificar cada ciclo. La lista no se cierra nunca: cada revisión la ajusta, una historia que no se entiende vuelve al análisis, y las decisiones de diseño del capítulo 3 le suman ítems técnicos.

**Cómo leer el Diagrama 15.** Es la zona del proceso del Diagrama 1, con el paso PL1 abierto: de lo aprobado en el análisis a la lista ordenada. Las flechas punteadas son las vueltas: la revisión ajusta la lista, y una historia que no se entiende vuelve al capítulo 1.

**Diagrama 15. El proceso, paso a paso: estás en la lista de trabajo**

```mermaid
flowchart TB
    ACTA(["Del capítulo 1: el acta de validación,<br/>con lo aprobado (baseline del 27/3)"]) --> A
    subgraph PL1["PL1 La lista de trabajo · estás acá"]
        direction TB
        A["Un ítem por cada historia aprobada"] --> T["Los ítems técnicos que hacen falta<br/>(salen de los requisitos que pesan<br/>en la arquitectura y de los ADR)"]
        T --> O["Ordenar, con quien decide<br/>(Product Owner)"]
        O --> R["Refinar los ítems del tope:<br/>detalle, orden y tamaño"]
        R --> L["La lista ordenada,<br/>con la meta del producto"]
    end
    L --> PL2["PL2 El ciclo de trabajo<br/>(Sprint Planning)"]
    PL2 --> CON["Construir: capítulos 3 a 5"]
    CON --> EN1["EN1 Lo construido, usable"]
    EN1 --> EN2["EN2 Mostrárselo al cliente"]
    EN2 -.->|"la lista se ajusta"| O
    R -.->|"una historia que no se entiende:<br/>vuelve al análisis"| CAP1(["Capítulo 1"])
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del análisis cerrado: el acta de validación del 27/3, con lo aprobado y lo que sigue abierto |
| **Qué tener listo** | Las hojas de historia, la lista de reglas, la hoja de los requisitos que pesan en la arquitectura y las preguntas abiertas. La lista de trabajo en blanco se imprime del Anexo D (F21) |
| **A quién pedir** | A la gerente, una hora para ordenar la lista. Al equipo, que diga el tamaño de los ítems del tope |
| **Qué leer antes** | El acta: qué se aprobó, qué cambió y qué quedó abierto |
| **Qué puede salir mal** | Que todo sea urgente, que un ítem técnico no se entienda o que una historia sea demasiado grande. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Cada historia aprobada tiene su lugar en la lista, y los ítems del tope están listos para elegirse |

#### Lo esencial

**El caso evidente.** Tenés ocho historias aprobadas, y aparece un trabajo que nadie pidió como historia: preparar el sistema para que la planilla grande se arme en segundo plano. ¿Va a otra lista, la técnica? No: va a la misma, en el lugar que le corresponde, porque también es trabajo del equipo y sin él la planilla no cumple su requisito.

**En una línea.** La **lista de trabajo** (*Product Backlog*) es una sola, está ordenada y es la única fuente del trabajo del equipo; la ordena quien decide el producto.

Con esto ya podés armarla. Pero la lista se refina todo el tiempo, y hay quien imagina dos listas, una funcional y otra técnica: eso es lo que sigue, más a fondo.

#### Más a fondo: una sola lista, ordenada

**Contexto.** Tenés ocho historias, reglas y dos ASR. Pronto va a aparecer trabajo que nadie pidió como historia: montar la cola de trabajos para la planilla grande, por ejemplo. La pregunta de cualquiera que empieza: ¿armo un *backlog* funcional y otro técnico?

**Concepto.** En Scrum hay **un solo *Product Backlog***: la lista ordenada de lo que hace falta para mejorar el producto, y la única fuente del trabajo del equipo. Lo ordena el *Product Owner*. Apunta a un ***Product Goal*** (en el texto, la meta del producto: es la meta de §1.1, no el objetivo), el estado futuro del producto. Se trabaja todo el tiempo: el **refinamiento** parte los ítems y les agrega detalle, orden y tamaño. Un ítem que el equipo puede terminar dentro de un *sprint* está listo para elegirse.

<details>
<summary>Evidencia: el <em>Product Backlog</em>, su orden y su refinamiento (Scrum Guide [61])</summary>

- *"The Product Backlog is an emergent, ordered list of what is needed to improve the product. It is the single source of work undertaken by the Scrum Team."* («el *Product Backlog* es una lista emergente y ordenada de lo que hace falta para mejorar el producto. Es la única fuente del trabajo que hace el *Scrum Team*.»)
- *"The Product Owner is also accountable for effective Product Backlog management, which includes:"* («el *Product Owner* también es responsable de gestionar bien el *Product Backlog*, lo que incluye:») … *"Ordering Product Backlog items; and,"* («ordenar los *Product Backlog items*; y»)
- *"The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against."* («el *Product Goal* describe un estado futuro del producto que le sirve al *Scrum Team* como blanco para planificar.»)
- *"Product Backlog refinement is the act of breaking down and further defining Product Backlog items into smaller more precise items. This is an ongoing activity to add details, such as a description, order, and size. Attributes often vary with the domain of work."* («el *Product Backlog refinement* es el acto de partir y definir mejor los *Product Backlog items* en ítems más chicos y precisos. Es una actividad continua para agregar detalles, como la descripción, el orden y el tamaño. Los atributos suelen variar según el dominio del trabajo.»)
- *"Product Backlog items that can be Done by the Scrum Team within one Sprint are deemed ready for selection in a Sprint Planning event. They usually acquire this degree of transparency after refining activities."* («los *Product Backlog items* que el *Scrum Team* puede terminar dentro de un *Sprint* se consideran listos para elegirlos en una *Sprint Planning*. En general llegan a ese grado de transparencia después del refinamiento.»)

</details>

**El preconcepto: dos listas, una funcional y otra técnica.** Es lo que casi todos imaginan al empezar: las historias por un lado, lo técnico por otro. La guía de Scrum dice otra cosa, y el análisis que sigue muestra por qué.

**Análisis: ¿un *backlog* funcional y otro técnico?**

**¿Hay un *backlog* funcional y otro técnico?** En Scrum, no: hay uno solo.

- *"The Product Backlog is an emergent, ordered list of what is needed to improve the product. It is the single source of work undertaken by the Scrum Team."* («el *Product Backlog* es una lista emergente y ordenada de lo que hace falta para mejorar el producto. Es la única fuente del trabajo que hace el *Scrum Team*.») [61]
- El «cómo» va en el *Sprint Backlog*: *"The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how)."* («el *Sprint Backlog* se compone del *Sprint Goal* (por qué), los *Product Backlog items* elegidos para el *Sprint* (qué) y un plan accionable para entregar el *Increment* (cómo).») Es *"a plan by and for the Developers."* («un plan de los *Developers* y para ellos.»)
- La calidad que vale para todos los ítems va en la *Definition of Done* (en el texto, la definición de terminado): *"a formal description of the state of the Increment when it meets the quality measures required for the product."* («una descripción formal del estado del *Increment* cuando cumple las medidas de calidad que el producto requiere.») [61]

**¿Lo funcional da origen a lo técnico?** En parte.

- **Sí, para los requisitos derivados.** ISO/IEC/IEEE 29148 llama *derived requirement* al que se deduce *"from the collection and organization of requirements into a particular system configuration and solution"* («al reunir y organizar los requisitos en una configuración y una solución particulares del sistema») [100]. La cola de trabajos del caso del Excel es eso: sale de la solución elegida.
- **No, para la calidad y las restricciones.** Los requisitos de calidad y las *constraints* no se deducen de los funcionales: los traen los *stakeholders*. El *operator* pide que el portal no se caiga; contabilidad, que el archivo sea .xlsx. Una *constraint* es *"externally imposed"* («impuesta desde afuera») (3.1.7) [100].

**El planteo de quien escribe el documento, contrastado.** El flujo que uno imagina al empezar es: escribo las historias (lo funcional), después los ADR (lo técnico), después armo un *backlog* funcional a partir de las historias y uno técnico a partir de los ADR, y al final armo los *sprints* juntando lo técnico que hace posible lo funcional. La intuición de fondo es correcta: lo técnico existe para hacer posible lo funcional. Lo que se ajusta:

| Paso imaginado | Qué se mantiene | Qué se ajusta |
|---|---|---|
| Historias: lo funcional | Son la práctica ágil para escribir requisitos y entran al *backlog* a medida que se escriben | También traen criterios de calidad, y de ahí salen los ASR (§1.6) |
| ADR: lo técnico | Registran las decisiones de arquitectura | No se escriben todos al principio: los que fijan la estructura van al empezar el primer ciclo, antes de la primera línea de código, y los demás a medida que aparecen (§3.3) |
| Dos *backlogs* | Lo técnico sale de las historias más los ADR | Hay un solo *Product Backlog*, con ítems funcionales y técnicos, que ordena el *Product Owner*. El desglose técnico de cada ítem va en el *Sprint Backlog* (§2.2) |
| *Sprints* armados con lo técnico | Lo técnico hace posible lo funcional | El *sprint* se arma con un objetivo, y cada uno entrega algo usable (§2.2) |

**Preguntas de juicio:**

- *Si un ítem técnico no lo pidió el cliente, ¿va al Product Backlog?* Sí, si hace falta para mejorar el producto: el *backlog* es la única fuente de trabajo. Su orden lo decide el *Product Owner*, con el equipo explicando por qué hace falta.
- *Si H2 todavía no tiene criterios, ¿puede estar en el backlog?* Sí. El *backlog* es emergente: el detalle llega en el refinamiento, antes de elegirla para un *sprint*.
- *¿Cómo sé si un ítem está listo?* Cuando el equipo lo puede terminar dentro de un *sprint*: criterios claros, tamaño chico, sin preguntas abiertas.

**Cómo reconocerlo en tu entorno.** Si tu equipo tiene un tablero de «deuda técnica» que nadie ordena junto con el resto, tiene dos *backlogs*. Si los ítems del tope no tienen criterios, el refinamiento no está pasando.

**Formalización: el *backlog* del ejercicio** (orden y razones hipotéticos):

```text
Hoja 36 · 30/3          Lista de trabajo, versión 1 (la ordenó la gerente)

Meta del producto (Product Goal): que la distribuidora deje de perder días con las planillas: pedidos por internet y la facturación del mes sin carga a mano

Orden  Ítem                                            Tipo        Por qué en este lugar
  1    H1 Cargar un cliente nuevo                      Funcional   Sin clientes cargados no hay nada que probar
  2    H4 Ver la lista de clientes                     Funcional   Administración necesita ver lo que cargó
  3    H6 Indicar si el cliente es minorista o mayorista  Funcional   El impuesto depende del tipo de cliente (RF6)
  4    H8 El recibo de cada venta, con su impuesto     Funcional   Es lo que genera ingresos
  5    H5 La planilla de fin de mes para contabilidad  Funcional   El objetivo del cierre de mayo (§1.1)
  6    T1 Cola de trabajos para exportaciones grandes  Técnico     Lo pide el ASR de H5 (§1.6); se decide después, en un ADR (§3.3)
  7    H2 Modificar los datos de un cliente            Funcional
  8    H3 Dar de baja a un cliente                     Funcional
  9    H7 El cliente carga la dirección de su comercio Funcional
```

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Todo es urgente: «lo quiero todo para fin de mes» | Mostrás qué depende de qué (sin clientes cargados no hay recibos ni planilla) y cuánto entra en cada ciclo. Ordenar es elegir qué va primero, no qué se hace | La gerente, que ordena la lista |
| Un ítem técnico no se entiende: «¿para qué una cola, si yo pedí una planilla?» | Lo explicás con el requisito que lo pide: la planilla grande en segundo plano, sin trabar el portal (§1.6). Si no hay requisito que lo pida, no va | La gerente decide el orden; el equipo explica por qué hace falta |
| Una historia aprobada es demasiado grande para un ciclo | Se parte en historias más chicas, cada una con valor propio, y vuelve al paso 4 del análisis | Quien sabe del tema confirma las partes; la gerente las ordena |
| Una pregunta abierta frena un ítem del tope: la planilla depende de cuántos clientes hay (P5) | El ítem baja hasta que se responda, o se construye con el valor provisorio, dicho en voz alta | La gerente, sabiendo qué riesgo toma |

#### En el campo: la reunión para ordenar la lista

Este paso ocurre en una reunión con quien decide (en el ejercicio, la gerente), con el equipo cerca para decir el tamaño de cada ítem, y en las reuniones de refinamiento que siguen.

**Qué escenario vas a encontrar** (**Opinión**):

- **Todo parece urgente,** y lo más visible se quiere primero.
- **Lo técnico no se ve:** nadie pide la base de datos ni la cola de trabajos, pero sin ellas nada anda.
- **Las historias aprobadas tienen tamaños muy distintos:** algunas entran en un día, otras en un mes.

**Qué pedir.** Una hora con la gerente para ordenar; al equipo, el tamaño de los ítems del tope; y el acta de validación a mano, para no ordenar lo que no se aprobó.

**Qué preguntás:**

1. A la gerente: «¿qué necesitás ver funcionando primero?» y «¿qué pasa si esto llega un mes después?».
2. Al equipo: «¿esto entra en un ciclo?» y «¿qué hace falta antes, técnicamente?».
3. A vos mismo: «¿cada ítem técnico tiene un requisito que lo pida?».

**Cómo ordenás lo que juntás.** La lista es una hoja más, ahora en la carpeta del proceso (`docs/proceso/backlog.md`), con versión. Cada cambio de orden lleva su porqué y quién lo decidió, igual que el registro de cambios del análisis. El ejemplo es la lista de la formalización, la hoja 36 del 30/3. Para imprimir: F21, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Una sola lista, fuente única del trabajo (*Product Backlog*) | Una sola hoja, con lo funcional y lo técnico |
| La ordena el *Product Owner* | La columna «orden» y quién decidió cada cambio |
| El refinamiento | Las reuniones con el equipo para partir y detallar los ítems del tope |
| La meta del producto (*Product Goal*) | El renglón de arriba de la lista |
| El requisito derivado (ISO/IEC/IEEE 29148) | Cada ítem técnico, con el requisito que lo pide |

**Cuando terminás: a dónde va la lista.** Al paso siguiente, PL2, que elige del tope lo que entra en el ciclo.

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Llevaste a la reunión lo aprobado en el acta de validación, y nada más. → [Preparar el escenario](#preparar-el-escenario-7)
2. Sabés que la lista es una sola, con lo funcional y lo técnico, y que la ordena quien decide el producto. → [Lo esencial](#lo-esencial-7) y [Más a fondo](#más-a-fondo-una-sola-lista-ordenada)
3. Cada ítem técnico tiene el requisito que lo pide. → [Más a fondo](#más-a-fondo-una-sola-lista-ordenada) y [Los casos difíciles](#los-casos-difíciles-7)
4. Los ítems del tope están refinados: criterios claros, tamaño chico y sin preguntas abiertas. → [Más a fondo](#más-a-fondo-una-sola-lista-ordenada) y [En el campo](#en-el-campo-la-reunión-para-ordenar-la-lista)
5. Dejaste la lista ordenada, con su objetivo y su versión. → [En el campo](#en-el-campo-la-reunión-para-ordenar-la-lista)

### 2.2 El *sprint* (paso de planificación PL2)

**De qué se trata.** Con la lista ordenada, el trabajo se hace en ciclos cortos, de pocas semanas, y cada uno termina con algo que funciona. Este paso planifica un ciclo: por qué vale la pena (su objetivo), qué ítems del tope entran y cómo se va a hacer cada uno, partido en tareas. Se trabaja con la lista de trabajo, el tamaño que dio el equipo y la definición de terminado. Lo que dejás es el plan del ciclo, que se construye en los capítulos 3 a 5 y se muestra al final, en el paso siguiente. Cada día, el equipo revisa si va hacia el objetivo y ajusta el plan; y al terminar el ciclo, se planifica el siguiente.

**Cómo leer el Diagrama 16.** Es la zona del proceso, con el paso PL2 abierto: las tres preguntas de la planificación y su resultado. Las flechas punteadas son los ciclos: el control de cada día y la vuelta a la lista para el ciclo siguiente.

**Diagrama 16. El proceso, paso a paso: estás en el ciclo de trabajo**

```mermaid
flowchart TB
    PL1["PL1 La lista de trabajo<br/>(ordenada, con el tope listo)"] --> P
    subgraph PL2["PL2 El ciclo de trabajo · estás acá"]
        direction TB
        P["Por qué: el objetivo del ciclo<br/>(Sprint Goal)"] --> Q["Qué: los ítems del tope<br/>que se pueden terminar"]
        Q --> C["Cómo: cada ítem, partido<br/>en tareas de un día o menos"]
        C --> SB["El plan del ciclo (Sprint Backlog)<br/>y la definición de terminado"]
    end
    SB --> CON["Construir: capítulos 3 a 5"]
    CON --> EN1["EN1 Lo construido, usable"]
    EN1 --> EN2["EN2 Mostrárselo al cliente"]
    CON -.->|"cada día: ¿vamos hacia el objetivo?<br/>(Daily Scrum)"| SB
    EN2 -.->|"el ciclo siguiente"| PL1
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del paso PL1, con la lista ordenada y los ítems del tope listos |
| **Qué tener listo** | La lista, el tamaño de cada ítem del tope y una propuesta de definición de terminado. El plan del ciclo se imprime del Anexo D (F22) |
| **A quién pedir** | Una reunión con el equipo y con quien ordena la lista (la gerente), al empezar el ciclo |
| **Qué leer antes** | Los criterios de aceptación de los ítems del tope: lo que hay que mostrar al final |
| **Qué puede salir mal** | Que el objetivo no entre en el ciclo, que algo no se pueda estimar o que lleguen pedidos en el medio. Está en «Los casos difíciles» |
| **Cuándo estás listo** | El objetivo se dice en una frase, y cada ítem elegido tiene sus tareas |

#### Lo esencial

**El caso evidente.** Para el primer ciclo, la gerente quiere ver algo funcionando en dos semanas. El objetivo, en una frase: «administración puede cargar clientes y verlos en una lista». Entran la carga de un cliente (H1) y la lista de clientes (H4), y cada una se parte en tareas de un día o menos.

**En una línea.** Un **ciclo** (*sprint*) tiene un objetivo, unos ítems del tope de la lista y un plan para hacerlos; al final, lo construido tiene que funcionar y cumplir la definición de terminado.

Con esto ya podés planificar un ciclo. Pero el plan es de quienes construyen, se ajusta cada día, y un ciclo sólo de infraestructura no cumple la definición: eso es lo que sigue, más a fondo.

#### Más a fondo: el ciclo y su plan

**Contexto.** El *backlog* está ordenado. Empieza el primer *sprint*. ¿Qué entra? ¿Se juntan ítems técnicos hasta que alcance el tiempo? ¿Con qué criterio se agrupa?

**Concepto.** El *sprint* es el latido de Scrum: todo el trabajo pasa adentro de él. Se planifica en la ***Sprint Planning***, con tres temas:

1. **Por qué:** el *Product Owner* propone cómo puede ganar valor el producto en este *sprint*. Sale el ***Sprint Goal***, el único objetivo del *sprint*.
2. **Qué:** los *Developers* eligen, con el *Product Owner*, ítems del tope del *backlog*.
3. **Cómo:** por cada ítem, los *Developers* planifican el trabajo, a menudo partiéndolo en tareas de un día o menos.

El resultado es el ***Sprint Backlog***: el objetivo, los ítems y el plan. Es un plan de los *Developers* y se actualiza a medida que aprenden. Al final hay un ***Increment*** que tiene que ser usable y cumplir la ***Definition of Done***.

<details>
<summary>Evidencia: el <em>sprint</em>, su planificación y el <em>Sprint Backlog</em> (Scrum Guide [61]; Wake [34])</summary>

- *"Sprints are the heartbeat of Scrum, where ideas are turned into value."* («los *Sprints* son el latido de Scrum, donde las ideas se convierten en valor.»)
- *"Topic One: Why is this Sprint valuable?"* — *"The Product Owner proposes how the product could increase its value and utility in the current Sprint."* («el *Product Owner* propone cómo el producto podría aumentar su valor y su utilidad en el *Sprint* actual.»)
- *"Topic Two: What can be Done this Sprint?"* — *"Through discussion with the Product Owner, the Developers select items from the Product Backlog"* («conversando con el *Product Owner*, los *Developers* eligen ítems del *Product Backlog*»), para incluirlos en el *sprint*.
- *"Topic Three: How will the chosen work get done?"* — *"For each selected Product Backlog item, the Developers plan the work necessary to create an Increment"* («por cada *Product Backlog item* elegido, los *Developers* planifican el trabajo necesario para crear un *Increment*»), que cumpla la *Definition of Done*. *"This is often done by decomposing Product Backlog items into smaller work items of one day or less."* («esto suele hacerse partiendo los *Product Backlog items* en unidades de trabajo más chicas, de un día o menos.»)
- *"The Sprint Goal is the single objective for the Sprint."* («el *Sprint Goal* es el único objetivo del *Sprint*.»); *"The Sprint Goal also creates coherence and focus, encouraging the Scrum Team to work together"* («el *Sprint Goal* también da coherencia y foco, y alienta al *Scrum Team* a trabajar junto»), en lugar de en iniciativas separadas.
- *"The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how)."* («el *Sprint Backlog* se compone del *Sprint Goal* (por qué), los *Product Backlog items* elegidos para el *Sprint* (qué) y un plan accionable para entregar el *Increment* (cómo).»); *"The Sprint Backlog is a plan by and for the Developers."* («el *Sprint Backlog* es un plan de los *Developers* y para ellos.»); *"Consequently, the Sprint Backlog is updated throughout the Sprint as more is learned."* («por eso, el *Sprint Backlog* se actualiza durante todo el *Sprint*, a medida que se aprende más.»)
- *"The purpose of the Daily Scrum is to inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary, adjusting the upcoming planned work."* («el propósito de la *Daily Scrum* es revisar el avance hacia el *Sprint Goal* y adaptar el *Sprint Backlog* si hace falta, ajustando el trabajo planificado que viene.»)
- *"The Definition of Done is a formal description of the state of the Increment when it meets the quality measures required for the product."* («la *Definition of Done* es una descripción formal del estado del *Increment* cuando cumple las medidas de calidad que requiere el producto.»)
- *"In order to provide value, the Increment must be usable."* («para dar valor, el *Increment* tiene que ser usable.»)
- Wake, sobre las tareas [34]: *"(There are a lot of variations in what the letters stand for.) These are good characteristics for tasks as well."* («hay muchas variantes de lo que significan las letras. Son buenas características también para las tareas.») La medida clave de una tarea: *"The key measure is, "can we mark it as done?""* («la medida clave es: “¿podemos marcarla como terminada?”»)

</details>

**Análisis: el primer *sprint* del ejercicio.**

- **Por qué:** «administración puede cargar clientes y verlos en una lista». Es el *Sprint Goal* (hipotético).
- **Qué:** H1 y H4, los dos primeros ítems del *backlog*.
- **Cómo:** cada historia se parte en tareas de un día o menos. **Ese desglose es el «backlog técnico» que uno imagina al empezar**: lo técnico al servicio de lo funcional, adentro del *sprint*.
- **El caso dudoso: un *sprint* sólo técnico.** «Primero armamos toda la infraestructura y después las historias». No cumple la definición: al final no hay un *Increment* usable que mostrar. La alternativa es una rebanada delgada de H1 que atraviese todas las capas: el esqueleto se construye mientras se construye la carga de un cliente.

**Preguntas de juicio:**

- *Si sobra tiempo en el sprint, ¿se agregan ítems técnicos sueltos?* Sólo si sirven al *Sprint Goal* o son el ítem siguiente del *backlog*. El objetivo da el foco.
- *Si una tarea dura tres días, ¿está bien?* Es una señal de que hay que partirla: la guía habla de unidades de un día o menos, y Wake pide que una tarea se pueda marcar como terminada.
- *Si al final del sprint H1 anda pero no tiene pruebas, ¿está terminada?* Depende de la *Definition of Done* del equipo. Si exige pruebas, no lo está, y no forma parte del *Increment*.

**Cómo reconocerlo en tu entorno.** Si en la revisión del *sprint* sólo se muestran diagramas o tablas creadas, no hubo un *Increment* usable. Si nadie puede decir en una frase el objetivo del *sprint*, no hubo *Sprint Goal*.

**Formalización: el *Sprint Backlog* del *sprint* 1 y la *Definition of Done*** (hipotéticos; las tareas se detallan en §3.4 y §3.5):

```text
Hoja 37 · 31/3          Plan del ciclo 1 (del 31/3 al 13/4)

Sprint Goal: administración puede cargar clientes y verlos en una lista

H1 Cargar un cliente nuevo
  [ ] Crear la solución con los proyectos que fije el ADR-0001 (§3.3 y §3.4)
  [ ] Pruebas de E1 a E4, que fallan (§3.6)
  [ ] Entidad Cliente con R1 y R2
  [ ] La carga de un cliente (CargarCliente) con R3, y el acceso a los clientes, con la estructura que fije el ADR-0001
  [ ] Repositorio con EF Core e índice único por DNI (§3.6), y su migración (capítulo 5)
  [ ] Endpoint POST /api/v1/clientes, sólo para administración (R6)
  [ ] Componente Clientes.razor: cargar y listar clientes
H4 Ver la lista de clientes
  [ ] Caso de uso ListarClientes y su prueba
  [ ] Endpoint GET /api/v1/clientes

Definición de terminado
  - los criterios de la historia son pruebas automáticas y pasan
  - el código está integrado en la rama principal y compila
  - la migración se aplica sobre una base vacía sin errores
  - el Product Owner vio la historia funcionando
```

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| El objetivo no entra en el ciclo | Se achica el objetivo, no la calidad: menos ítems, cada uno terminado | El equipo dice qué entra; la gerente elige qué queda afuera |
| Algo no se puede estimar, porque el equipo nunca lo hizo | Se separa una tarea corta para aprender lo necesario, con su resultado escrito, y se estima después | El equipo |
| La gerente pide sumar algo en medio del ciclo | Va a la lista, no al ciclo. Si de verdad no puede esperar, se renegocia el alcance del ciclo: entra algo y sale algo | La gerente, con el equipo |
| Una tarea dura más de un día | Se parte, hasta que cada parte se pueda marcar como terminada | El equipo |

#### En el campo: la reunión de planificación del ciclo

Este paso ocurre en una reunión al empezar cada ciclo, con el equipo y con quien ordena la lista, y sigue cada día en el control corto del equipo.

**Qué escenario vas a encontrar** (**Opinión**):

- **Las ganas de meter todo:** el ciclo se llena hasta el último día y no queda lugar para lo imprevisto.
- **Tareas grandes,** como «hacer la carga», que nadie puede marcar como terminadas.
- **Una definición de terminado que no está escrita,** y cada uno entiende otra cosa.

**Qué pedir.** Dos horas al empezar el ciclo; la lista con el tope refinado; y que la definición de terminado se escriba y se apruebe en la reunión.

**Qué preguntás:**

1. «¿Qué queremos poder mostrar al final?»: el objetivo, en una frase.
2. «¿Qué ítems del tope hacen falta para eso?».
3. «¿Cómo hacemos cada uno?», hasta tener tareas de un día o menos.
4. «¿Cuándo está terminado?»: la definición de terminado.

**Cómo ordenás lo que juntás.** El plan del ciclo es una hoja de la carpeta del proceso (`docs/proceso/sprints/sprint-01.md`). El ejemplo es el de la formalización, la hoja 37 del 31/3: el objetivo, los ítems con sus tareas y la definición de terminado. Para imprimir: F22, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Las tres preguntas de la planificación: por qué, qué, cómo | El orden de la reunión |
| El objetivo del ciclo (*Sprint Goal*) | La frase de arriba del plan |
| El plan es de quienes construyen (*Sprint Backlog*) | Las tareas las escribe el equipo, y las ajusta cada día |
| La definición de terminado (*Definition of Done*) | El renglón del plan que todos firmaron |

**Cuando terminás: a dónde va el plan.** A la construcción, en los capítulos 3 a 5, y al paso siguiente, donde lo construido se muestra.

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Llegaste con el tope de la lista listo y una propuesta de definición de terminado. → [Preparar el escenario](#preparar-el-escenario-8)
2. El ciclo tiene un objetivo que se dice en una frase. → [Lo esencial](#lo-esencial-8)
3. Elegiste ítems del tope y los partiste en tareas de un día o menos. → [Más a fondo](#más-a-fondo-el-ciclo-y-su-plan)
4. Sabés que un ciclo sólo de infraestructura no cumple: tiene que terminar en algo usable. → [Más a fondo](#más-a-fondo-el-ciclo-y-su-plan)
5. Lo que llega en medio del ciclo va a la lista, no al ciclo. → [Los casos difíciles](#los-casos-difíciles-8)
6. Dejaste el plan del ciclo, con la definición de terminado escrita. → [En el campo](#en-el-campo-la-reunión-de-planificación-del-ciclo)

### 2.3 Entrega y revisión (pasos de entrega EN1 y EN2)

**De qué se trata.** Al final de cada ciclo, lo construido se entrega y se muestra funcionando a quien lo va a usar. No se muestran diagramas ni tablas creadas: se muestra algo que anda y que cumple la definición de terminado. Se trabaja con lo construido, el plan del ciclo y los criterios de aceptación. Lo que dejás es el acta de la revisión, con lo que se mostró, lo que dijo cada uno y lo que cambia en la lista. De ahí sale el ciclo siguiente: la lista se ajusta, y si aparece una necesidad nueva, el recorrido vuelve al análisis.

**Cómo leer el Diagrama 17.** Es la zona del proceso, con los pasos EN1 y EN2 abiertos: lo construido, mostrarlo y decidir qué sigue. Las flechas punteadas son las dos salidas de la revisión: la lista se ajusta, o una necesidad nueva vuelve al capítulo 1.

**Diagrama 17. El proceso, paso a paso: estás en entregar y revisar**

```mermaid
flowchart TB
    PL1["PL1 La lista de trabajo"] --> PL2["PL2 El ciclo de trabajo"]
    PL2 --> CON["Construir: capítulos 3 a 5"]
    CON --> I
    subgraph EN["EN1 y EN2 Entregar y revisar · estás acá"]
        direction TB
        I["EN1 Lo construido: usable y terminado,<br/>según la definición de terminado"] --> M["EN2 Mostrarlo funcionando<br/>a quien lo va a usar"]
        M --> D["Decidir qué sigue:<br/>qué cambia en la lista"]
        D --> AR["El acta de la revisión"]
    end
    AR -.->|"la lista se ajusta"| PL1
    AR -.->|"una necesidad nueva:<br/>vuelve al análisis"| CAP1(["Capítulo 1, paso 1"])
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del ciclo que termina, con lo construido y su plan |
| **Qué tener listo** | Lo construido, andando, con los ejemplos de los criterios de aceptación para mostrarlo. El acta de la revisión se imprime del Anexo D (F23) |
| **A quién pedir** | La reunión de revisión con quien ordena la lista y con quienes usan lo construido: en el primer ciclo, la gerente y administración |
| **Qué leer antes** | El objetivo del ciclo y la definición de terminado: qué se prometió y qué cuenta como terminado |
| **Qué puede salir mal** | Que algo no esté terminado, que la gerente no venga o que pida algo nuevo. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Lo que vas a mostrar cumple la definición de terminado, y sabés qué ejemplo usar para cada historia |

#### Lo esencial

**El caso evidente.** Termina el primer ciclo. Administración carga a Ana con su DNI, la ve en la lista, prueba cargarla de nuevo y el sistema lo rechaza. La gerente lo ve funcionando: eso es la revisión. Y ahí mismo dice que la planilla es urgente, y la lista cambia.

**En una línea.** **Entregar** es tener algo usable y terminado; **revisar** es mostrarlo funcionando a quien lo va a usar y decidir, con lo que se aprendió, qué sigue.

Con esto ya podés revisar. Pero cambiar la prioridad no es un fracaso del análisis, y no todo lo que se pide en la revisión entra en el ciclo siguiente: eso es lo que sigue, más a fondo.

#### Más a fondo: entregar y revisar

**Contexto.** Termina el *sprint*. La gerente ve funcionando la carga de clientes y dice: «Perfecto. Ahora, lo de la planilla de contabilidad es urgente: el cierre se adelantó».

**Concepto.** La ***Sprint Review*** revisa lo que salió del *sprint* y decide las adaptaciones. Con esa información se acuerda qué sigue, y el *backlog* se puede ajustar. Durante el *sprint*, el alcance se puede aclarar y renegociar con el *Product Owner*.

<details>
<summary>Evidencia: la revisión y el ajuste del <em>backlog</em> (Scrum Guide [61])</summary>

- *"The purpose of the Sprint Review is to inspect the outcome of the Sprint and determine future adaptations."* («el propósito de la *Sprint Review* es revisar el resultado del *Sprint* y decidir las adaptaciones futuras.»)
- *"Based on this information, attendees collaborate on what to do next."* («con esa información, los asistentes colaboran para decidir qué hacer después.»); *"The Product Backlog may also be adjusted to meet new opportunities."* («el *Product Backlog* también se puede ajustar para aprovechar nuevas oportunidades.»)
- *"Scope may be clarified and renegotiated with the Product Owner as more is learned."* («el alcance se puede aclarar y renegociar con el *Product Owner* a medida que se aprende más.»)

</details>

**Análisis.** El pedido de la gerente no rompe nada: es el *backlog* ajustándose. H5 sube al tope. Como su ASR obliga a decidir la cola de trabajos, el ítem técnico T1 sube con ella. Si en la revisión aparece algo que nadie había nombrado, por ejemplo «¿y si un mayorista quiere ver sus recibos?», es una necesidad nueva: el recorrido vuelve a AN1 (§1.1).

**Preguntas de juicio:**

- *Si el cliente cambia la prioridad en la revisión, ¿fallamos en el análisis?* No. Para eso está la revisión: decidir las adaptaciones con lo que se aprendió.
- *Si el cliente pide algo nuevo, ¿entra en el sprint siguiente?* Entra en el *backlog*. Que llegue al *sprint* siguiente depende de dónde lo ordene el *Product Owner*.

**Formalización.** Un acta breve de cada revisión: qué se mostró, qué dijo cada interesado, qué cambió en la lista y qué necesidades nuevas aparecieron. Las necesidades nuevas vuelven al capítulo 1.

```text
Hoja 40 · 13/4                Acta de la revisión del ciclo 1

Vinieron:      la gerente y administración
Se mostró:     H1, la carga de un cliente (E1 a E4, con Ana), y H4, la lista
Terminado:     H1 y H4 cumplen la definición de terminado
Dijeron:       [DICHO] la gerente: «Ahora, lo de la planilla de contabilidad es urgente:
               el cierre se adelantó»
Cambia:        H5 sube al primer lugar de la lista, y con ella el ítem técnico T1
               (lista de trabajo, versión 2)
Nuevo:         [DICHO] administración: «¿y si un mayorista quiere ver sus recibos?»:
               necesidad nueva, vuelve al análisis (paso 1)
Análisis tocado: P5 sigue abierta (el número del cierre de marzo no llegó; se vuelve a pedir);
               sin cambios en el mapa versión 3 ni en el objetivo y el alcance versión 2
Sigue:         el ciclo 2, del 14/4 al 27/4
```

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Algo anda, pero no cumple la definición de terminado (no tiene pruebas) | No se muestra como terminado: vuelve a la lista, con lo que le falta | El equipo dice si está terminado; la definición no se negocia en la reunión |
| La gerente no viene a la revisión | Se muestra a quien usa lo construido, y a ella se le manda lo mostrado con sus ejemplos. Su ausencia no aprueba nada | La gerente, cuando lo vea |
| En la revisión se pide algo nuevo | Va a la lista, con su origen anotado. Si es una necesidad nueva, vuelve al análisis | La gerente lo ordena en la lista |
| El cliente rechaza algo que había aprobado en el análisis | Se trata como un cambio sobre el *baseline*: es un C en el registro de cambios del análisis, con su impacto; si se aprueba, entra a la lista de trabajo con «Sale de: C__» (§1.7, después del *baseline*) | La gerente, con el control de cambios |

#### En el campo: la reunión de revisión

Este paso ocurre en una reunión al final de cada ciclo, con quien ordena la lista y con quienes usan lo construido, frente a lo construido andando.

**Qué escenario vas a encontrar** (**Opinión**):

- **La tentación de mostrar diapositivas** en lugar de lo construido.
- **Pedidos nuevos,** que aparecen al ver algo funcionando.
- **Cambios de prioridad,** porque el negocio también se mueve.

**Qué pedir.** Una hora al final del ciclo; que vengan quienes usan lo construido; y que alguien del equipo lo maneje mientras los demás miran.

**Qué preguntás:**

1. Por cada historia, con un ejemplo: «¿es lo que esperabas?».
2. «¿Qué cambió en el negocio desde el ciclo anterior?».
3. «¿Qué necesitás ver en el próximo ciclo?».

**Cómo ordenás lo que juntás.** El acta de la revisión es una hoja de la carpeta del proceso (`docs/proceso/revisiones/revision-01.md`); el ejemplo es el de la formalización, la hoja 40 del 13/4. Lo que cambia en la lista hace una versión nueva de la lista, y lo nuevo va al análisis con su número. Para imprimir: F23, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**Qué de la teoría estás aplicando:**

| Concepto | En el campo |
|---|---|
| Lo construido tiene que ser usable (*Increment*) | Se muestra andando, no en diapositivas |
| La revisión decide las adaptaciones (*Sprint Review*) | La línea «Cambia» del acta |
| El alcance se aclara y se renegocia | La versión nueva de la lista |

**Cuando terminás: a dónde va el acta.** A la lista (el paso PL1), que se ajusta para el ciclo siguiente, y al análisis, si apareció una necesidad nueva.

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Mostraste lo construido andando, con los ejemplos de los criterios de aceptación. → [Lo esencial](#lo-esencial-9) y [En el campo](#en-el-campo-la-reunión-de-revisión)
2. Sólo contó como terminado lo que cumple la definición de terminado. → [Los casos difíciles](#los-casos-difíciles-9)
3. Lo que cambió en la revisión hizo una versión nueva de la lista. → [Más a fondo](#más-a-fondo-entregar-y-revisar)
4. Lo nuevo fue a la lista, y las necesidades nuevas, al análisis. → [Los casos difíciles](#los-casos-difíciles-9)
5. Dejaste el acta de la revisión. → [Más a fondo](#más-a-fondo-entregar-y-revisar), la formalización

### 2.4 El *spec*, sumado al camino: GitHub Spec Kit

**De qué se trata.** No es otro camino (**Opinión**, §1.3): es una forma de escribir lo de este tramo que se suma al camino elegido, una vez por funcionalidad (§1.3). Si el equipo trabaja con asistentes de código con IA, la especificación puede ser la fuente de la que sale el código. Lo que dejó el análisis (historias, criterios y reglas) se lleva a las plantillas de una herramienta, GitHub Spec Kit, además de a la lista de trabajo: cada ítem que entra en un *sprint* se especifica ahí. Se trabaja con la carpeta del análisis; lo que dejás es un *spec* por funcionalidad, que el asistente usa para planificar y generar. Las decisiones de diseño siguen siendo tuyas: van al plan, no al *spec*.

#### Lo esencial

**El caso evidente.** La historia de la carga de un cliente (H1), con sus criterios y sus reglas, escrita en la plantilla de Spec Kit: qué hace la funcionalidad y por qué, sin decir con qué tecnología.

**En una línea.** El ***spec*** es la especificación de una funcionalidad, el qué y el porqué, de la que salen el plan, las tareas y el código.

**Requisito y *spec*.** Un requisito es un enunciado; el *spec* es la colección de requisitos de una funcionalidad (**Opinión**; la norma, en §1.8, y el desarrollo, más abajo).

#### Más a fondo: el flujo del *spec*

**Contexto.** Tu equipo trabaja con asistentes de código con IA. En lugar de pasarles historias sueltas, quiere que una especificación guíe la generación del código, y que el código se pueda contrastar contra ella.

**Concepto.** El ***spec-driven development*** (SDD) invierte la relación de siempre: la especificación no se descarta cuando empieza el código, sino que es la fuente de la que sale la implementación. GitHub Spec Kit lo lleva a un flujo de comandos para agentes de código:

| Paso | Comando | Qué hace |
|---|---|---|
| Principios | `/speckit.constitution` | Fija los principios del proyecto contra los que se evalúa todo lo demás. Se escribe una vez |
| Especificar | `/speckit.specify` | Define los requisitos y las historias: el qué y el porqué, sin tecnología |
| Aclarar | `/speckit.clarify` | Opcional: pregunta lo que quedó ambiguo antes de planificar |
| Planificar | `/speckit.plan` | El plan técnico: acá va la tecnología, la arquitectura y las restricciones técnicas |
| Revisar | `/speckit.checklist` y `/speckit.analyze` | Opcionales: listas de control de los requisitos y consistencia entre *spec*, plan y tareas |
| Partir en tareas | `/speckit.tasks` | Tareas ordenadas por dependencias y agrupadas por historia |
| Implementar | `/speckit.implement` y `/speckit.converge` | Ejecuta las tareas y agrega lo que falte construir |

La plantilla del *spec* trae historias priorizadas (P1, P2…) (P, de prioridad: no son las preguntas P1… del análisis), cada una se puede probar por separado, con escenarios Dado / Cuando / Entonces; requisitos funcionales numerados (FR-001…); entidades clave; y criterios de éxito medibles e independientes de la tecnología (SC-001…).

**Requisito y *spec*: cómo se relacionan.** La norma de §1.8 [100] define el requisito como un «enunciado que traduce o expresa una necesidad y sus *constraints* y *conditions* asociadas» (3.1.19). No define una especificación sola: define cuatro, una por nivel, del negocio al software (3.1.4, 3.1.29, 3.1.33 y 3.1.27; §1.8). La del software es una «colección estructurada de los requisitos esenciales del software (funciones, rendimiento, *design constraints* y *attributes*) y de sus interfaces externas» (3.1.27). La norma no usa la palabra *spec*: es el nombre de Spec Kit. **Opinión:** el *spec* es una colección de requisitos de una sola funcionalidad, a mitad de camino entre dos niveles. Sus historias dicen lo que necesita el usuario, cerca de la especificación del *stakeholder* (3.1.29), y sus requisitos funcionales (FR-001…) dicen qué tiene que hacer el sistema, cerca de la del software (3.1.27). Del rendimiento, el *spec* guarda sólo lo medible que ve el usuario, como criterio de éxito; las metas técnicas (*Performance Goals*) y las *design constraints*, que la del software incluye, van al plan. Junta las historias y los FR, que son requisitos; los escenarios Dado / Cuando / Entonces, que son los ejemplos que los comprueban (§1.4); las entidades, que nombran los conceptos del dominio; y los criterios de éxito, que dicen cómo se mide. Por eso no reemplaza a las historias: las contiene, como dice más abajo.

<details>
<summary>Evidencia: GitHub Spec Kit [108] y su presentación [109]</summary>

- *"Spec-Driven Development **flips the script** on traditional software development. For decades, code has been king — specifications were just scaffolding we built and discarded once the "real work" of coding began. Spec-Driven Development changes this: **specifications become executable**, directly generating working implementations rather than just guiding them."* («el *Spec-Driven Development* da vuelta el guion del desarrollo de software tradicional. Durante décadas, el código fue el rey: las especificaciones eran un andamio que se armaba y se descartaba en cuanto empezaba el “trabajo real” de programar. El *Spec-Driven Development* cambia eso: las especificaciones se vuelven ejecutables y generan directamente implementaciones que funcionan, en lugar de sólo guiarlas.»)
- *"Define what to build and why, then turn the specification into a plan, tasks, and working code."* («definí qué construir y por qué; después convertí la especificación en un plan, en tareas y en código que funciona.»); *"Create a constitution once per project and repeat the remaining steps for each feature."* («creá una *constitution* una vez por proyecto y repetí los demás pasos para cada *feature*.»)
- El flujo: *"/speckit.constitution -> /speckit.specify -> /speckit.clarify -> /speckit.plan -> /speckit.checklist -> /speckit.tasks -> /speckit.analyze -> /speckit.implement -> /speckit.converge"*. *"The commands are designed to run in order, but only `/speckit.specify` is strictly required before `/speckit.plan`. The clarify, checklist, and analyze commands are quality gates you add for anything with meaningful ambiguity."* («los comandos están pensados para correr en orden, pero sólo `/speckit.specify` es obligatorio antes de `/speckit.plan`. *Clarify*, *checklist* y *analyze* son controles de calidad que se agregan cuando hay ambigüedad significativa.»)
- La *constitution*: *"Creates or updates the project **constitution** — the guiding principles that every later phase is evaluated against — and keeps dependent templates in sync. Run it once up front and update it whenever your principles change."* («crea o actualiza la *constitution* del proyecto, los principios guía contra los que se evalúa cada fase posterior, y mantiene sincronizadas las plantillas que dependen de ella. Se corre una vez al principio y se actualiza cuando cambian los principios.»)
- El *spec*: *"Focus on the **what** and **why** — the user-facing behavior and goals — not the tech stack, which belongs in `/speckit.plan`."* («concentrate en el qué y el porqué, el comportamiento que ve el usuario y los objetivos, no en la tecnología, que va en `/speckit.plan`.»)
- Las historias del *spec*: *"IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance. Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them, you should still have a viable MVP (Minimum Viable Product) that delivers value."* («importante: las *user stories* tienen que estar priorizadas, como recorridos ordenados por importancia. Cada una tiene que poder probarse por separado: si se implementa sólo una, tiene que quedar un MVP viable que dé valor.»)
- Los criterios de éxito: *"These must be technology-agnostic and measurable."* («tienen que ser medibles e independientes de la tecnología.»)
- El plan: *"This is where implementation detail belongs — provide your tech stack, architecture, and technical constraints as arguments."* («acá va el detalle de implementación: se le pasan como argumentos la tecnología, la arquitectura y las restricciones técnicas.») Su investigación previa registra *"- Decision: [what was chosen] - Rationale: [why chosen] - Alternatives considered: [what else evaluated]"* («decisión: qué se eligió; justificación: por qué; alternativas consideradas: qué más se evaluó»).
- Las tareas: *"**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story."* («las tareas se agrupan por *user story*, para poder implementar y probar cada historia por separado.»)
- Del documento de la metodología: *"Domain concepts become data models. User stories become API endpoints. Acceptance scenarios become tests."* («los conceptos del dominio se vuelven modelos de datos. Las *user stories* se vuelven *endpoints* de la API. Los escenarios de aceptación se vuelven pruebas.»)
- La presentación de GitHub [109]: *"This is a contract for how your code should behave and becomes the source of truth your tools and AI agents use to generate, test, and validate code."* («es un contrato de cómo tiene que comportarse el código, y se vuelve la fuente de verdad que tus herramientas y tus agentes de IA usan para generar, probar y validar código.»)

</details>

**Análisis: lo que ya tenés, en las plantillas de Spec Kit.** No hay que empezar de nuevo: casi todo lo del capítulo 1 tiene su lugar.

| Del capítulo 1 | En Spec Kit |
|---|---|
| H1 y su valor | *User Story 1 (Priority: P1)*, con *Why this priority* |
| Criterios E1 a E4 | *Acceptance Scenarios*: Dado / Cuando / Entonces |
| Las reglas del negocio (R1 a R6) | *Functional Requirements*, numerados en cada *spec*: el de H1 lleva las que cita, R1, R2, R3 y R6, como FR-001 a FR-004 |
| `Cliente`, su tipo, `Domicilio`, `ReciboCompra` | *Key Entities*, sin detalles de implementación |
| ASR de H5 | *Success Criteria* medibles; y en el plan, *Performance Goals* y *Constraints* |
| Preguntas rojas de Example Mapping | Las marcas *NEEDS CLARIFICATION* y el paso `/speckit.clarify` |
| La decisión de la cola de trabajos | La investigación del plan (*Decision*, *Rationale*, *Alternatives considered*): **Opinión**, cumple la función de un ADR |
| Las tareas del *Sprint Backlog* | `tasks.md`, agrupadas por historia |

**Cómo llegás al *spec* de una funcionalidad** (**Opinión**: son cuatro pasos con lo que ya tiene la carpeta; Spec Kit no los numera así):

1. **Elegís la funcionalidad.** En Scrum + XP suele ser un ítem de la lista de trabajo; en el ejemplo, H1, la carga de un cliente, que es una sola historia. En el Proceso Unificado, un caso de uso, partido en historias. Cada historia de adentro tiene que valer por sí sola: si se implementa sólo esa, «tiene que quedar un MVP viable que dé valor».
2. **Juntás sus hojas.** La historia y sus criterios (hoja 27), las reglas que cita (hoja 30), las palabras del negocio que nombra (el glosario, §1.2), los requisitos que pesan en la arquitectura que la tocan (hoja 32) y sus preguntas abiertas (hoja 6).
3. **Llenás la plantilla, cada hoja en su sección**, como en la tabla de arriba, y sin tecnología: el qué y el porqué.
4. **Lo que falta no se inventa.** Se marca *NEEDS CLARIFICATION* y se pregunta con `/speckit.clarify`, igual que una pregunta abierta del análisis. Para H1, la hoja 27 dice «ninguna abierta»; lo que falta es una medida para el criterio de éxito, y por eso va marcada.

Recién con el *spec* completo siguen el plan, que trae la tecnología, las tareas y el código. Para H1, el resultado es la formalización de más abajo: los cuatro criterios, las cuatro reglas que H1 cita y la medida que falta, marcada.

**Preguntas de juicio:**

- *¿El spec reemplaza a las historias?* No: las contiene. Las historias, sus escenarios y las reglas siguen ahí, con otro formato.
- *¿Spec Kit reemplaza a Scrum?* No responden a lo mismo. **Opinión:** Spec Kit ordena cómo se especifica y se genera cada *feature*; Scrum ordena el trabajo del equipo en el tiempo. Un equipo puede correr el flujo de Spec Kit para cada ítem que entra en un *sprint*.
- *Si la tecnología aparece en el spec, ¿está mal?* Según Spec Kit, sí: el *spec* dice el qué y el porqué; la tecnología va en el plan. Es la misma separación entre necesidad y solución de §1.2.

**Cómo reconocerlo en tu entorno.** Si tu repositorio tiene `spec.md`, `plan.md` y `tasks.md` por *feature*, y una `constitution.md`, el equipo le sumó el *spec* a su camino.

**Una advertencia.** Spec Kit cambia rápido: entre 2025 y 2026 cambió los nombres de sus comandos (`/specify`, después `/speckit.specify`, y `/speckit-specify` en el modo de *skills* de Copilot). Este documento cita el *commit* que se leyó [108].

**Formalización: H1 en la plantilla del *spec*** (ilustrativo):

```text
# Feature Specification: Cargar un cliente nuevo

## User Scenarios & Testing
### User Story 1 - Cargar un cliente nuevo (Priority: P1)
Como persona de administración, quiero cargar un cliente nuevo con su DNI, nombre, teléfono y email,
para que pueda pedir por internet.
Why this priority: sin clientes cargados no hay pedidos.
Independent Test: cargar a Ana y verla activa.
Acceptance Scenarios:
1. Given no hay ningún cliente con DNI 30111222, When administración carga a Ana con ese DNI y datos válidos, Then Ana queda cargada y activa.
2. Given ya existe un cliente con DNI 30111222, When administración intenta cargar otro con ese DNI,
   Then se rechaza con «El DNI ya está registrado.»
3. Given cualquier estado, When administración ingresa el DNI «30A11222»,
   Then se rechaza con «El DNI debe tener 7 u 8 dígitos.»
4. Given cualquier estado, When administración deja el nombre vacío,
   Then se rechaza con «El nombre es obligatorio.»

## Requirements
- FR-001: System MUST rechazar un DNI que no tenga 7 u 8 dígitos (R1).
- FR-002: System MUST exigir el nombre (R2).
- FR-003: System MUST impedir dos clientes con el mismo DNI (R3).
- FR-004: System MUST permitir la carga sólo a una persona de administración autorizada (R6).
Key Entities: Cliente (DNI, nombre, teléfono, email, activo).

## Success Criteria
- SC-001: [NEEDS CLARIFICATION: ¿en cuánto tiempo tiene que poder cargar un cliente administración? No está en la carpeta]
```

#### Repaso del paso

Al terminar el paso tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés cuándo conviene sumar el *spec* al camino: con asistentes de código con IA y una especificación que se revisa antes de generar. → [Lo esencial](#lo-esencial-10)
2. El *spec* dice qué y por qué; la tecnología va al plan. → [Más a fondo](#más-a-fondo-el-flujo-del-spec)
3. Cada pieza del análisis tiene su lugar en las plantillas de Spec Kit. → [Más a fondo](#más-a-fondo-el-flujo-del-spec)

### 2.5 La bifurcación del Proceso Unificado: el plan de iteración

**De qué se trata.** Es el otro camino iterativo para este tramo: si el elegido fuera el Proceso Unificado, en lugar de una lista y ciclos cortos, el trabajo se organiza en fases con hitos e iteraciones planificadas.

En el Proceso Unificado no hay *backlog* ni *sprint*: hay fases con hitos e iteraciones planificadas, cada una un miniproyecto que termina en un incremento (§1.3). En el ejercicio, la iteración 1 de *elaboration* implementaría CU-01 y el listado, y su hito sería la carga funcionando de punta a punta sobre la arquitectura elegida: la *architecture baseline*. La diferencia con Scrum no está en lo que se construye, sino en cuánto se planifica de antemano y en quién decide el orden: el plan del proyecto en el Proceso Unificado; el *Product Owner*, *sprint* a *sprint*, en Scrum.

### Qué entregás al capítulo 3

Todo está en la carpeta del proceso (`docs/proceso/`), al lado de la del análisis, con sus hojas numeradas y fechadas.

- **El *Product Backlog* ordenado**, con su *Product Goal* (§2.1).
- **El *Sprint Backlog* del primer *sprint***: objetivo, ítems y tareas (§2.2).
- **La *Definition of Done*** (§2.2).
- Si le sumaste el *spec*: **`spec.md` de H1**, listo para el plan (§2.4).

### Preguntas de repaso del capítulo 2

1. **¿Cuántos *backlogs* hay en Scrum?** Uno: el *Product Backlog*, con ítems funcionales y técnicos. El desglose técnico de cada ítem va en el *Sprint Backlog* (§2.1, §2.2).
2. **¿Quién ordena el *backlog*?** El *Product Owner* (§2.1).
3. **¿Con qué criterio se arma un *sprint*?** Un objetivo (por qué), los ítems del tope que se pueden terminar (qué) y el plan de cada uno (cómo) (§2.2).
4. **¿Sirve un *sprint* sólo de infraestructura?** No cumple la definición: el *Increment* tiene que ser usable. Mejor una rebanada delgada de una historia que atraviese todas las capas (§2.2).
5. **El cliente cambia la prioridad en la revisión. ¿Qué hacés?** Ajustar el *backlog*: la revisión existe para eso (§2.3).
6. **En Spec Kit, ¿dónde va la tecnología?** En el plan, no en el *spec* (§2.4).

## Capítulo 3. Del requisito al código

> **Estás acá:** la zona de diseño y código del mapa (Diagrama 1, §I.3), pasos de diseño (DI1 a DI3) y de implementación (IM1, IM2 e IM4).
> **Venís de:** el capítulo 2, con la carpeta del proceso (la lista de trabajo ordenada y el plan del primer ciclo: la carga de un cliente, H1, y la lista de clientes, H4), y del capítulo 1, con la carpeta del análisis y sus requisitos que pesan en la arquitectura.
> **Vas a:** entregar los ADR, el esqueleto del proyecto, las clases con sus pruebas y el núcleo funcionando. El capítulo 4 decide cómo se despliega; el capítulo 5, cómo se guarda.

**En este tramo del viaje cambiás otra vez de sombrero: diseñás y construís.** Llegás con las carpetas del análisis y del proceso en la mano, y eso es lo que evita inventar. Lo que no está en la carpeta se pregunta, no se supone: es el antídoto del clavo ardiente (§1.1).

**Los pasos del diseño y la implementación, y qué vas a lograr en cada uno.** En el mapa se llaman DI (diseño) e IM (implementación). El despliegue (DI4) es el capítulo 4. La persistencia (IM3) empieza con el repositorio de §3.6 y sigue en el 5.

| Paso | Qué vas a lograr | Sección |
|---|---|---|
| La puerta del capítulo | Ver adónde va cada cosa que definiste y en qué orden se trabaja | [El recorrido del código](#el-recorrido-del-código-adónde-va-cada-requisito-qué-hacés-una-vez-y-qué-repetís), abajo |
| Antes de los pasos | Reconocer la hexagonal, Onion y Clean en un proyecto, entender el puerto (por qué hace falta y cómo se aplica) y la regla que ordena todo | §3.1 y §3.2 |
| DI1 Decidir la arquitectura | Decidir la arquitectura y dejarla registrada en un ADR | §3.3 |
| DI2 El esqueleto | Armar los proyectos de la solución y sus referencias | §3.4 |
| DI3 El traslado | Llevar historias, criterios y reglas a clases, métodos y pruebas | §3.5 |
| IM1 e IM2 Pruebas, dominio y casos de uso | Escribir primero la prueba de cada criterio, y después el código que la hace pasar | §3.6 |
| IM4 Las aplicaciones | Construir la API y la herramienta de administración sobre el mismo núcleo | §3.7 |
| Un puente | Si venís del esquema entidad–DAO–servicio–controlador, ver a dónde va cada pieza | §3.8 |
| Otra forma de ordenar | Si trabajás con Clean y rebanadas verticales, ordenar adentro por funcionalidad: una carpeta por caso de uso | §3.9 |

### El recorrido del código: adónde va cada requisito, qué hacés una vez y qué repetís

**De qué se trata.** Es la puerta del capítulo. Terminaste el análisis, tenés la lista de trabajo y el plan del primer ciclo, y vas a crear el proyecto de código. Acá está adónde va, en la arquitectura, cada cosa que definiste, por el camino de las historias y por el de los casos de uso, y en qué orden se trabaja. Se lee de corrido; la tabla del final es para consultar. El detalle está en cada paso, de §3.3 a §3.7, y los formularios, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**El software empieza a existir acá.** En los capítulos 1 y 2, todo fue carpeta: treinta y cinco hojas al terminar el análisis, el 27/3, y después la lista de trabajo y el plan del primer ciclo. Ni una clase. Recién ahora «el diseño y el código empiezan con el primer ciclo, el 31/3» (Anexo D, Diagrama 47). No es demora, es el antídoto que dice la apertura: con las carpetas en la mano, cada clase sale de una hoja.

**La respuesta corta a «qué hacés una vez y qué repetís».** Una vez por proyecto, decidís la estructura (el ADR-0001) y armás el esqueleto de la solución. En cada ciclo, hacés un plan al empezar y una revisión al terminar. Y por cada historia o caso de uso, de a uno y de punta a punta, repetís la misma cadena: la ficha de traslado, las pruebas, el dominio y el caso de uso, la persistencia y la aplicación. (**Opinión**: es una síntesis de §2.2, de §3.3 a §3.7 y del Diagrama 47.)

#### El mapa: adónde va cada cosa, por las dos entradas

**Trasladar es asignar responsabilidades** (§3.5): cada cosa que definiste va al lugar de la solución que tiene con qué cumplirla. Los lugares son los cinco proyectos del esqueleto (§3.4), la carpeta de las pruebas y la de las decisiones.

**Cómo leer la tabla.** La primera columna dice qué es cada lugar. Las otras dos, qué llega ahí según lo que escribiste en el análisis: historias con criterios, o casos de uso. El ejemplo es la carga de un cliente, H1 y CU-01 (§1.4). Tres aclaraciones antes de leerla:

- **El núcleo** es Domain más Application. Un **puerto** es su borde, escrito en su idioma: el de entrada es lo que la aplicación ofrece (la clase del caso de uso, `CargarCliente`), y el de salida, lo que necesita de afuera (una interfaz, `IClienteRepositorio`). Los **adaptadores** están afuera: los de entrada lo llaman (Api, Web, una prueba) y los de salida lo cumplen (`ClienteRepositorio`) (§3.1).
- **Los *hosts*** son las aplicaciones, Api y Web: reciben el pedido y llaman al núcleo (§3.7).
- ***Boundary*, *control* y *entity*** son las tres clases de análisis del Proceso Unificado: la que habla con el entorno, la que coordina un caso de uso y la que guarda la información con sus reglas (§3.5).

| El lugar de la solución | Si escribiste historias (Scrum + XP) | Si escribiste casos de uso (Proceso Unificado) |
|---|---|---|
| **Domain.** Lo que el negocio define: las entidades, con sus reglas adentro. `Cliente` | El glosario le da los nombres. Las reglas que la entidad cumple sola, con sus datos: R1, R2, R4 y R5 | Lo mismo. La clase *entity* |
| **Application.** Lo que el sistema hace: una clase por caso de uso, `CargarCliente`, y los puertos | La historia H1. Las reglas que necesitan mirar a otros: R3, el DNI único | El caso de uso CU-01: la clase *control*. Los pasos del escenario principal son las líneas de su método |
| **Infrastructure.** Lo que necesita de afuera: la base, la cola. Los adaptadores que cumplen los puertos | Lo que hay que guardar, las tareas largas: el repositorio de clientes, con el índice único que refuerza R3, y la cola de la planilla (T1) | Lo mismo |
| **Api y Web,** los *hosts*. Quién entra y por dónde: el *endpoint* y el componente | El «Como persona de administración» y la regla R6: la política de autorización | La clase *boundary* y la precondición (**Opinión**) |
| **`tests/`.** Cómo se confirma | Un criterio, una prueba: de E1 a E4 | Un escenario, una prueba: la prueba del DNI repetido verifica la extensión 3a |
| **`docs/decisiones/`.** Lo que obliga a decidir: los ADR | Los requisitos que pesan en la arquitectura (hoja 32) | Lo mismo: el ADR sirve a cualquier proceso iterativo (§3.3) |

**Adónde va cada regla** es la regla práctica de §3.5 (**Opinión**, allá y acá): la que la entidad cumple con sus datos va a la entidad; la que necesita mirar a otros, al caso de uso, por un puerto; y la que dice quién puede hacer qué (R6), al *host*. Las demás reglas propias de esta aplicación van al caso de uso, como RF6 en `EmitirRecibo`.

**Dónde convergen las dos entradas.** En el diseño, antes de la primera clase. Con historias, la historia, sus criterios y sus reglas se reparten directamente; con casos de uso, el reparto pasa antes por las clases de análisis (Diagrama 25). De ahí en más el recorrido es uno solo: `CargarCliente` en Application, `Cliente` en Domain, la misma prueba del DNI repetido y el mismo ADR-0001. Con la entrada cambia la hoja de la que sale cada pieza, no la pieza. Es lo que dice §3.5: «Hay dos entradas, según cómo escribiste los requisitos (con historias o con casos de uso), y un solo destino: las capas de Clean.» El ejercicio usa las dos a la vez: arriba de `CargarCliente` dice `// CU-01 Cargar un cliente nuevo`, y su prueba dice `// E2 → R3` (§3.6).

**Si le sumaste el *spec*,** llegás al mismo destino por el plan, que es donde entra la arquitectura (§2.4; **Opinión**: §2.4 no lleva el *spec* hasta el código).

**Mucho no va al código, y sirve igual.** Las entrevistas, el mapa de interesados, el objetivo y el alcance, el acta y el *baseline* no se vuelven clases: dicen quién valida, qué rol da permisos, qué queda afuera y contra qué versión se prueba. La lista de trabajo y el plan del ciclo tampoco: dicen qué se traslada primero.

#### La ficha de traslado: la hoja donde se decide

**El mapa se aplica de a una historia, en una hoja: la ficha de traslado** (F25, §3.5). Es el puente entre las carpetas y el código: la abrís con la hoja de la historia, la lista de reglas y el glosario al lado, y en cada línea decidís un destino. Va en `docs/diseno/traslado/`, antes de programar, y las pruebas y el código la siguen «al pie de la letra».

| Línea de la ficha | Qué decidís | Con H1 (la tabla de traslado de §3.5) |
|---|---|---|
| Historia | De qué hoja sale | H1, cargar un cliente nuevo (hoja 27) |
| Caso de uso | La clase de Application | `CargarCliente` |
| Entidades | Las clases de Domain | `Cliente` |
| Reglas → dónde | Quién tiene los datos para cumplir cada regla | R1 y R2, el constructor de `Cliente`; R3, el caso de uso; R6, el *host* |
| Criterios → pruebas | Qué prueba confirma cada criterio | De E1 a E4, una prueba por criterio |
| Puertos | Qué necesita el caso de uso de afuera | `IClienteRepositorio`; su adaptador, en Infrastructure |
| ADR | Qué decisión la condiciona | ADR-0001 (en la ficha de H8, el ADR-0003) |
| Lo que la carpeta no responde | Qué vuelve al análisis | Una pregunta, P__ |

El ejercicio muestra llena la ficha de H8 (hoja 42, del ciclo 3). La de H1 es de las hojas que el ejemplo no numera (Anexo D): su contenido es la tabla de traslado de §3.5, y en una carpeta real toma el número siguiente.

**Con casos de uso, la misma ficha anota el reparto** (**Opinión**: el F25 está escrito para una historia): donde dice «Historia» va CU-01, y donde dice «Criterios», sus escenarios.

**Con la ficha va el plan de pruebas** (F26, §3.6): qué prueba cumple cada criterio, y que falle antes de escribir el código. El de H1 es la hoja 39.

**Si la carpeta no responde, se vuelve al análisis.** Una palabra que nadie definió, o una regla que ninguna hoja dice, no se resuelven en el código: van como pregunta a la hoja de preguntas abiertas (F7) o, si cambian algo aprobado, al registro de cambios (F18) (§3.5, «Los casos difíciles»). Es la última línea de la ficha.

#### El tiempo: qué hacés una vez y qué repetís

**El mapa dice adónde; esta tabla dice cuándo** (**Opinión**: ordena en el tiempo lo que dicen §2.2, §3.3 a §3.7 y el Diagrama 47). Las hojas y las fechas son las del ejercicio, hipotético. La sección de cada paso de este capítulo está en la tabla de la apertura.

| Cuándo | Qué hacés | Qué dejás | Formulario |
|---|---|---|---|
| **Una vez por proyecto**, al empezar el primer ciclo | DI1. El ADR que fija la estructura | El ADR-0001, Clean Architecture (hoja 38, 1/4) | F24 |
| | DI2. El esqueleto | `Distribuidora.sln` con sus cinco proyectos; compila vacía | — |
| **En cada ciclo** (o iteración) | PL2, al empezar. El plan del ciclo (§2.2) | El objetivo, las tareas de cada ítem y la *Definition of Done* (ciclo 1: hoja 37, 31/3) | F22 |
| | EN1 y EN2, al terminar. Entregar y revisar (§2.3) | El acta de la revisión (ciclo 1: hoja 40, 13/4) | F23 |
| | PL1. La lista se ajusta (§2.1) | Una versión nueva de la lista de trabajo | F21 |
| **Por cada historia** (o caso de uso) | DI3. El traslado | La ficha de traslado | F25 |
| | IM1. Las pruebas primero | El plan de pruebas y las pruebas, que fallan | F26 |
| | IM2. El dominio y el caso de uso | Las clases de Domain y de Application; las pruebas pasan | — |
| | IM3. La persistencia (sigue en el capítulo 5) | El repositorio, su mapeo y su migración, en Infrastructure | F28 |
| | IM4. Las aplicaciones | El *endpoint* y el componente, sin reglas propias | — |
| **Cuando toca decidir** | DI1 otra vez. Una decisión que no fija la estructura | Otro ADR: en el ejercicio, el 0002 y el 0003 | F24 |
| | DI4. El despliegue (capítulo 4): una vez, cuando ya hay núcleo y aplicaciones que lo usan | La lista de control (hoja 41, 20/4) y el ADR-0004 | F27 |
| **Cuando la carpeta no responde** | Volver al análisis (§1.1 y §3.5) | Una pregunta o un cambio | F7 o F18 |

**La tabla agrupa por frecuencia, no por fecha.** En el ciclo 1, el orden es: el plan del ciclo, el ADR-0001, el esqueleto y la cadena de H1. Son los pasos de «Cómo arranca el ciclo 1», más abajo.

**El esqueleto no es un ciclo aparte.** Se arma una sola vez, pero adentro del ciclo 1 y con la primera historia: un *sprint* sólo de infraestructura no deja nada usable que mostrar. §2.2 propone «una rebanada delgada de H1 que atraviese todas las capas: el esqueleto se construye mientras se construye la carga de un cliente» (esa rebanada es lo que se entrega en un ciclo; la rebanada vertical de §3.9 es otra cosa: dónde vive el código). Por eso la primera tarea de H1 en el plan es crear la solución. El ejercicio no le da hoja ni fecha: el Diagrama 47 lo pone entre el ADR-0001 y la primera prueba, los dos del 1/4.

**Los demás ADR se escriben cuando toca decidir, no todos al principio** (§3.3). El ADR-0002 dice cómo se hace la cola de trabajos (T1), que ya estaba en la lista por el requisito de la planilla; el ejercicio no le da fecha ni hoja. El ADR-0003, la herencia de los recibos, sale de las reglas de H8, y lo nombra su ficha de traslado en el ciclo 3 (hoja 42, 28/4). El ADR-0004, el despliegue, quedó abierto desde el ADR-0001; se trabaja en el ciclo 2, con la lista de control del 20/4, y sigue propuesto.

#### Cómo arranca el ciclo 1: H1, de la hoja a la aplicación

**Es el ciclo 1 del ejercicio, del 31/3 al 13/4, con H1 (cargar un cliente nuevo) y H4 (ver la lista de clientes).** En cada paso: qué abrís, qué escribís y dónde queda. El código está en §3.6 y §3.7; acá no se repite.

| En el ciclo 1 | Qué abrís | Qué escribís | Dónde queda |
|---|---|---|---|
| 1. El plan del ciclo 1 (PL2; hoja 37, 31/3) | La lista de trabajo (hoja 36): H1 y H4 son los dos primeros ítems | El objetivo, las tareas de cada historia y la *Definition of Done* | `docs/proceso/sprints/` |
| 2. El ADR-0001 (DI1; hoja 38, 1/4) | Los requisitos que pesan en la arquitectura (hoja 32): dos aplicaciones que comparten clientes y reglas | La decisión: Clean Architecture, con las dependencias hacia adentro | `docs/decisiones/` |
| 3. El esqueleto (DI2) | El ADR-0001 | La solución, con Domain, Application, Infrastructure, Api y Web; compila vacía | `Distribuidora.sln` y `src/` |
| 4. La ficha de traslado de H1 (DI3) | La hoja de H1 (hoja 27), la lista de reglas (hoja 30) y el glosario | Adónde va cada pieza: la tabla de «La ficha de traslado», más arriba | `docs/diseno/traslado/` |
| 5. Las pruebas, que fallan (IM1; su plan es la hoja 39, 1/4) | Los criterios, de E1 a E4 | El plan de pruebas y las cuatro pruebas, con un repositorio falso en memoria. Fallan: todavía no hay código | `docs/diseno/pruebas/` y `tests/` |
| 6. La entidad y el caso de uso (IM2) | La ficha de traslado | `Cliente`, que valida R1 y R2: pasan E3 y E4. Después `CargarCliente`, que verifica R3 por el puerto `IClienteRepositorio`: pasan E2 y E1 | Domain y Application |
| 7. El repositorio (IM3) | La ficha de traslado, en el puerto y en R3 | `ClienteRepositorio`, con EF Core, el índice único por DNI y su migración | Infrastructure |
| 8. Las aplicaciones (IM4) | La lista de reglas, en R6 | El *endpoint* `POST /api/v1/clientes`, sólo para administración, y el componente `Clientes.razor`. Llaman a `CargarCliente`, sin reglas propias | Api y Web |

**Los pasos 3 y 5 a 8 son las siete tareas de H1 en el plan** (hoja 37). El ADR, la ficha de traslado y el plan de pruebas son hojas del diseño, que el plan no lista como tareas. Las fechas son las del ejercicio: el 31/3, el plan; el 1/4, el ADR-0001 y el plan de pruebas; los demás pasos no tienen fecha.

**Después viene H4, con la misma cadena** (`ListarClientes` y `GET /api/v1/clientes`), y el 13/4, la revisión (hoja 40): la gerente y administración ven las dos historias funcionando.

**Si escribiste casos de uso, cambian cuatro pasos:**

- **En el 1,** el plan es el de la iteración (§2.5): en el ejercicio, la iteración 1 de *elaboration*, con CU-01 y el listado.
- **En el 4,** abrís CU-01 (§1.4) y repartís su comportamiento en *boundary*, *control* y *entity* (Diagrama 25); el diagrama de secuencia baja sus pasos a mensajes (Diagrama 28).
- **En el 5,** hay una prueba por escenario: la del DNI repetido verifica la extensión 3a.
- **En el 6,** las líneas del método siguen los pasos 2 a 5 del escenario principal. Con historias nadie te da ese orden: lo fijás vos en la ficha (**Opinión**).

El ADR, el esqueleto, el repositorio y las aplicaciones no cambian.

#### El ciclo siguiente, y la vuelta del código a la hoja

**En el ciclo 2, del 14/4 al 27/4, el esqueleto ya existe.** Cada historia nueva suma sus clases a los proyectos que ya están. Lo que se repite es la cadena, de la ficha a la aplicación. El plan elige del tope de la lista, que la revisión del 13/4 ajustó: H5 subió al primer lugar, y con ella el ítem técnico T1 (§2.3).

**Del código se vuelve a la hoja.** La prueba `Dni_repetido_se_rechaza` lleva el comentario `// E2 → R3`. El plan de pruebas de H1 (hoja 39) dice que cumple E2. Y E2 está en la hoja de H1 (hoja 27), que dice de qué ficha de requisito y de qué entrevista sale. Es la cadena del Diagrama 13 (§1.7), recorrida al revés.

**Opinión: tres marcas alcanzan** para que esa vuelta exista, y los formularios del Anexo D ya las prevén:

- **el código del criterio, de la regla o del caso de uso,** en un comentario, al lado de la línea que lo cumple (`// E2 → R3`, `// R1`, `// CU-01`);
- **la ficha de traslado y el plan de pruebas** de cada historia (F25 y F26);
- **la línea «Lo pide» de cada ADR** (F24). El ADR-0001 del ejercicio sigue la plantilla de Nygard, que no la trae.

Si una regla aparece en dos lugares del código, o un criterio no tiene prueba, el traslado no se hizo (§3.5).

#### Para consultar: los productos de las carpetas, y adónde va cada uno

**Para cuando tengas una hoja en la mano y quieras saber qué se hace con ella.** Los productos van agrupados; la hoja y la fecha de cada uno en el ejercicio están en el Diagrama 47 del [Anexo D](Anexo-D-Formularios-Y-Repositorio.md). La matriz de trazabilidad de §1.7 ya lo anticipa para H1, H5 y H8, en su columna «Va a ser (capítulo 3)».

| Producto de la carpeta (formulario) | Adónde va |
|---|---|
| La portada, la lista para antes de salir, la carátula y el índice, el pedido de reunión, el plan del análisis y el cierre del paso (F0 a F3, F19 y F8) | **No van al código.** Ordenan el trabajo: el número de hoja es el que nombran una ficha o un ADR |
| Las entrevistas, las observaciones, las guías y la encuesta (F4, F17 y F29) | **No van directo.** Llegan por una ficha de requisito, una historia o una regla, que dice de qué hoja sale |
| El inventario, las fichas de los documentos y la descripción de un proceso (F6, F15 y F20) | **No van directo.** Dan los campos de los requisitos y de las reglas: el código de importación del recibo termina en `CodigoImportacion` |
| El mapa de interesados (F5) | **No va al código.** Dice quién valida y qué roles hay; el rol con permisos propios llega por la regla R6 |
| El objetivo y el alcance (F16) | **No va al código.** La meta vuelve en el *Product Goal*; lo que «no incluye» no tiene caso de uso (**Opinión**) |
| Las preguntas abiertas y el registro de cambios (F7 y F18) | **Sólo cuando se cierran.** P3, respondida, es la propiedad `Activo` de `Cliente`; C1, aprobado, volvió como la historia H7 |
| La ficha de requisito (F9) | **Se reparte.** El requisito, a la historia; las *conditions* con números, a los requisitos que pesan; las *constraints* impuestas se respetan sin decidirlas |
| El glosario y la tabla de traducción | **Domain:** los nombres de las clases |
| La decisión del camino (F10) | **No va al código.** Dice por cuál de las dos columnas del mapa llegás |
| La historia o el caso de uso (F11) | **Application:** la clase del caso de uso. El «para…» no va: ordena la lista |
| Los criterios o los escenarios de un caso de uso | **`tests/`:** una prueba por cada uno |
| Las tarjetas de Example Mapping | **Como lo que son:** las azules, reglas o criterios; las verdes, los datos de las pruebas; las rojas, preguntas abiertas |
| La lista de reglas (F12) | **Domain, Application o el *host*,** según quién tiene los datos para cumplir cada una |
| Los requisitos que pesan en la arquitectura (F13) | **A un ADR** (F24), y de ahí al esqueleto o a un adaptador de Infrastructure |
| El acta de validación y el *baseline* (F14) | **No van al código.** Fijan la versión contra la que se prueba |
| La lista de trabajo (F21) | **No va al código.** Dice qué se traslada primero; el ítem técnico T1 termina en Infrastructure |
| El plan del ciclo, o de la iteración, y la *Definition of Done* (F22) | **Las tareas son las piezas,** en el orden en que se construyen; la *Definition of Done* dice cuándo una pieza cuenta |
| El acta de la revisión (F23) | **No va al código.** Ajusta la lista y manda lo nuevo al análisis |

#### Para seguir: las preguntas de cada paso

**Las preguntas para crear las clases están en cada paso**, en su parte «En el campo»: «¿qué requisito pide esta decisión?» ([§3.3](#en-el-campo-la-mesa-de-diseño)); «¿el nombre dice de qué negocio se trata?» ([§3.4](#en-el-campo-el-repositorio)); «¿de qué hoja de la carpeta sale esto?», «¿qué clase tiene la información para cumplir esta regla?» y «¿cómo se prueba este criterio?» ([§3.5](#en-el-campo-la-mesa-de-diseño-con-la-carpeta-abierta)); y «¿qué criterio prueba esta prueba?» ([§3.6](#en-el-campo-el-repositorio-y-la-integración)).

### 3.1 Hexagonal, Onion y Clean, y qué es un puerto

**De qué se trata.** Antes de decidir la arquitectura conviene reconocer las tres que vas a encontrar en proyectos .NET: la hexagonal, Onion y Clean. Comparten una regla, las dependencias apuntan hacia adentro, y una pieza, el puerto: el borde del núcleo, escrito en su idioma, que dice lo que la aplicación ofrece y lo que necesita, sin saber quién está del otro lado. No es un paso del diseño ni del código: es lo que hay que saber para darlos. Vas a ver la misma solución bajo cada una, cómo reconocerlas y el puerto a fondo: por qué hace falta y cómo se aplica.

#### Lo esencial

**El caso evidente.** La carga de un cliente necesita saber si el DNI ya existe y guardar el cliente. Si el caso de uso se lo pregunta directo a la base, R3 queda atada a EF Core: probarla pide una base, y cambiar la base es tocar la regla. Con un puerto, el caso de uso dice «necesito algo que guarde clientes» (una interfaz), y la base es uno de los que pueden cumplirlo; una prueba, otro.

**En una línea.** Un **puerto** es el borde del núcleo, escrito en su idioma. El de entrada es lo que la aplicación ofrece (en §3.6, la clase del caso de uso); el de salida, lo que necesita de afuera (una interfaz, como `IClienteRepositorio`). Los **adaptadores** están afuera: los de entrada lo llaman (Api, Web, la prueba) y los de salida lo cumplen (`ClienteRepositorio`). Las tres arquitecturas lo usan igual: cambian en cuánto ordenan el adentro.

#### Más a fondo: tres arquitecturas, una regla

**Contexto.** Conocés las capas: la vista llama al servicio, el servicio al DAO, el DAO a la base (§3.8). Con el código asistido por IA se impone Clean Architecture (observación de quien escribe el documento), que reúne propuestas anteriores; dos te las vas a cruzar con su nombre.

| | Hexagonal (*Ports and Adapters*) | Onion | Clean |
|---|---|---|---|
| Quién y cuándo | Alistair Cockburn, 2005 [87] | Jeffrey Palermo, 2008 [88] | Robert C. Martin, 2012 [28] |
| Qué define | Un adentro, la aplicación, que habla por puertos con lo de afuera; cada tecnología se enchufa con un adaptador, de uno de dos lados | Capas concéntricas dentro del núcleo, el *application core*: el *Domain Model* en el centro y, alrededor, *Domain Services* y *Application Services*, como las nombra su diagrama. *"Only the interface is in the application core."* («en el núcleo de la aplicación sólo está la interfaz.») | Cuatro círculos con nombre, de las entidades a los *frameworks*, y la regla que los ordena (§3.2) |
| Qué deja abierto | Cómo se ordena el adentro: el artículo trata a la aplicación como un todo (**Opinión**: lectura de quien escribe) | Cuántas capas: *"The number of layers in the application core will vary"* («la cantidad de capas del *application core* varía») | Cuántos círculos: *"the circles are schematic"* (§3.2) |

**La regla común: las dependencias apuntan hacia adentro.** Cockburn la dice con el adentro y el afuera: *"The rule to obey is that code pertaining to the inside part should not leak into the outside part."* («la regla que hay que respetar es que el código que pertenece a la parte de adentro no se filtre a la de afuera.») [87] Palermo, con las capas: *"code cannot depend on layers further out from the core."* («el código no puede depender de capas más alejadas del núcleo.») [88] Martin la llama *Dependency Rule* (§3.2). El mecanismo también es el mismo, la inversión de dependencias: *"The Onion Architecture relies heavily on the Dependency Inversion principle."* («la *Onion Architecture* se apoya mucho en el *Dependency Inversion principle*.») [88]

**Cómo se relacionan.**

- **Clean reúne a las otras dos.** Martin las pone primeras en la lista de propuestas que reúne, que sigue con *Screaming Architecture*, DCI y BCE (§3.2), y concluye: *"Though these architectures all vary somewhat in their details, they are very similar."* («aunque estas arquitecturas varían algo en sus detalles, son muy parecidas.») [28]
- **Onion reconoce a la hexagonal:** *"Hexagonal architecture and Onion Architecture share the following premise: Externalize infrastructure and write adapter code so that the infrastructure does not become tightly coupled."* («la *Hexagonal architecture* y la *Onion Architecture* comparten esta premisa: sacar la infraestructura afuera y escribir código adaptador para que la infraestructura no quede acoplada.») [88]
- **Opinión.** Toda solución Clean es hexagonal en sus bordes: sus adaptadores cumplen puertos. Al revés no: una solución hexagonal puede tener el adentro sin ordenar, con las reglas de la entidad y las del caso de uso en la misma clase. Onion y Clean ordenan ese adentro; Clean, además, le pone nombre a cada círculo. Este documento usa Clean, y de la hexagonal toma el puerto y el adaptador.

#### La misma solución, en tres árboles

**Ilustrativo.** Ni Cockburn ni Palermo ni Martin prescriben una estructura de carpetas para .NET: los tres árboles son una lectura de quien escribe (**Opinión**). Es la misma solución del ejercicio (§3.6), con la prueba de E2 y su falso en memoria; cambia dónde cae cada pieza y cómo se llama lo que la contiene. A la derecha, qué es cada parte en el vocabulario de esa arquitectura.

**Hexagonal: un adentro y puertos de los dos lados.**

```text
src/
├─ Distribuidora.Application          la aplicación: el adentro del hexágono
│  ├─ Cliente                         adentro, sin un orden que el patrón fije
│  ├─ CargarCliente                   el caso de uso, detrás del puerto de entrada
│  └─ Ports/
│     ├─ Driving/ICargarCliente       puerto que maneja la aplicación (primario)
│     └─ Driven/IClienteRepositorio   puerto que la aplicación maneja (secundario)
├─ Distribuidora.Adapters.Api         adaptador primario: el endpoint POST
├─ Distribuidora.Adapters.Web         adaptador primario: Clientes.razor
└─ Distribuidora.Adapters.SqlServer   adaptador secundario: ClienteRepositorio, con EF Core
tests/
├─ CargarClienteTests                 adaptador primario: la prueba
└─ RepositorioEnMemoria               adaptador secundario: el falso, en memoria
```

**Onion: el núcleo en capas, con la interfaz cerca del centro.**

```text
src/
├─ Distribuidora.Core                       el application core
│  ├─ Domain.Model/Cliente                  el centro: estado y comportamiento
│  ├─ Domain.Services/IClienteRepositorio   primera capa alrededor: repository interfaces
│  └─ Application.Services/CargarCliente    una capa más afuera, todavía en el núcleo
├─ Distribuidora.Infrastructure             afuera (Infrastructure): ClienteRepositorio
├─ Distribuidora.UI.Api                     afuera (UI): el endpoint POST
└─ Distribuidora.UI.Web                     afuera (UI): Clientes.razor
tests/                                      afuera (Tests)
├─ CargarClienteTests
└─ RepositorioEnMemoria
```

**Clean: los círculos con nombre, como en el ejercicio (§3.4 y el árbol del [Anexo D](Anexo-D-Formularios-Y-Repositorio.md)).**

```text
src/
├─ Distribuidora.Domain           entidades
│  └─ Cliente
├─ Distribuidora.Application      casos de uso, con sus puertos
│  ├─ CargarCliente
│  └─ IClienteRepositorio
├─ Distribuidora.Infrastructure   adaptador; EF Core es el framework
│  └─ ClienteRepositorio
├─ Distribuidora.Api              adaptador: el endpoint POST; ASP.NET Core es el framework
└─ Distribuidora.Web              adaptador: Clientes.razor; Blazor es el framework
tests/                            afuera: las pruebas
├─ CargarClienteTests
└─ RepositorioEnMemoria
```

**Qué mirar.** `IClienteRepositorio` está siempre adentro, y `ClienteRepositorio`, siempre afuera. Cambia dónde cae la interfaz: en los puertos del lado manejado, en la hexagonal; en Onion, en *"The first layer around the Domain Model"* («la primera capa alrededor del *Domain Model*») [88]; en Clean, con los casos de uso. `Cliente` tiene lugar propio, en el centro, en Onion y en Clean. `ICargarCliente` es ilustrativo: en §3.6 el puerto de entrada es la clase del caso de uso.

#### Cómo reconocer cada una en un proyecto

**Las señales** (**Opinión**: son las que suelen aparecer; ninguna es obligatoria):

| Señal | Hexagonal | Onion | Clean | Capas (§3.8) |
|---|---|---|---|---|
| Nombres de proyectos o carpetas | `Ports` y `Adapters`; a veces `Driving` y `Driven`, o `In` y `Out` | `Core`, con `Domain.Model`, `Domain.Services` y `Application.Services` | `Domain`, `Application` e `Infrastructure` | `UI` o `Web`, `BLL` o `Services`, `DAL` o `Data`; clases `ClienteService` y `ClienteDao` |
| Dónde está la interfaz del repositorio | En `Ports`, del lado manejado | En `Core`, en la capa que rodea al modelo | En `Application` | En la DAL, al lado de su implementación, o no hay interfaz |
| Hacia dónde apuntan las referencias | De los adaptadores a la aplicación | De todo hacia `Core` | De todo hacia `Domain`; `Infrastructure` referencia a `Application` | De arriba hacia abajo: UI, BLL, DAL |

**Lo que decide son las referencias, no los nombres** (**Opinión**). En la práctica los nombres se mezclan: hay soluciones Clean con una carpeta `Ports` y esquemas en capas con un proyecto `Core`. Para saber cuál tenés delante, abrí el `.csproj` del proyecto que tiene las reglas:

- si tiene un `ProjectReference` al proyecto de datos, o si Domain tiene un `PackageReference` a EF Core, las dependencias apuntan hacia afuera: es el esquema en capas, se llame como se llame (§3.8);
- si sólo Application referencia a EF Core, sin un puerto de repositorio, es una variante de Clean, como la plantilla de Taylor, con su precio (§3.9);
- si no los tiene, y es el proyecto de datos el que referencia al de las reglas, es una de las tres; los nombres y cuánto se ordena el adentro te dicen cuál.

#### El puerto: por qué hace falta y cómo se aplica

**La necesidad: sin puerto, las reglas quedan atadas a la base.** Así se vería `CargarCliente` hablándole directo a EF Core (*código ilustrativo, no se compiló*):

```csharp
// Application, sin puerto: el caso de uso usa el DbContext de Infrastructure
public sealed class CargarCliente(AppDbContext db)
{
    public async Task<int> EjecutarAsync(CargarClienteComando cmd, CancellationToken ct = default)
    {
        var cliente = new Cliente(cmd.Dni, cmd.Nombre, cmd.Telefono, cmd.Email);
        if (await db.Clientes.AnyAsync(u => u.Dni == cliente.Dni, ct))   // R3, escrita en EF Core
            throw new ReglaDeNegocioException("El DNI ya está registrado.");
        db.Clientes.Add(cliente);
        await db.SaveChangesAsync(ct);
        return cliente.Id;
    }
}
```

Funciona, y se rompen tres cosas:

1. **La flecha sale hacia afuera.** Application referencia a Infrastructure para conocer `AppDbContext`, contra la regla de §3.2.
2. **Para probar R3 necesitás una base.** La prueba de E2, `Dni_repetido_se_rechaza`, ya no puede usar un repositorio en memoria: es la dificultad que Microsoft señala en el esquema en capas (§3.8) [2].
3. **Cambiar la base es tocar la regla.** Si mañana los clientes se guardan en otra base, o los da otro sistema por una API (hipotético), hay que reescribir `CargarCliente`, donde vive R3.

Cockburn ve el mismo problema del lado de la pantalla y del lado de la base, y le encuentra una sola causa: *"the entanglement between the business logic and the interaction with external entities"* («el entrelazado entre la lógica del negocio y la interacción con entidades externas») [87]. De ahí sale el propósito del patrón: *"Allow an application to equally be driven by users, programs, automated test or batch scripts, and to be developed and tested in isolation from its eventual run-time devices and databases."* («permitir que una aplicación sea manejada por igual por usuarios, programas, pruebas automáticas o *batch scripts*, y que se desarrolle y se pruebe aislada de los dispositivos y las bases con que va a correr.»)

- *Ejemplo en el ABM:* `CargarCliente` se puede ejecutar desde el componente Blazor, desde la API, desde una prueba o desde un proceso nocturno que importe clientes de un archivo (hipotético). Sin puerto, los cuatro necesitan la base de verdad.

**Qué es: una conversación con un propósito.** El nombre viene de los puertos de una computadora: *"any device that adheres to the protocols of a port can be plugged into it"* («cualquier dispositivo que respete los protocolos de un *port* se puede enchufar en él») [87].

- **El puerto:** *"A port identifies a purposeful conversation."* («un *port* identifica una conversación con un propósito.»); *"The protocol takes the form of an application program interface (API)."* («el protocolo toma la forma de una *application program interface (API)*.») *Ejemplo en el ABM:* `IClienteRepositorio` es la conversación «consultar y guardar clientes». Su protocolo son los cinco métodos que tiene en §3.6.
- **El adaptador:** *"For each external device there is an adapter that converts the API definition to the signals needed by that device"* («por cada dispositivo externo hay un *adapter* que convierte la definición de la API en las señales que ese dispositivo necesita»), y *"There will typically be multiple adapters for any one port"* («normalmente hay varios *adapters* para un mismo *port*») [87]. *Ejemplo en el ABM:* `ClienteRepositorio` convierte `AgregarAsync` en un `INSERT`, con EF Core; `RepositorioEnMemoria`, en un agregado a una lista. Del otro lado, el endpoint convierte un `POST` con JSON en un `CargarClienteComando`.
- **En Clean, el mismo concepto:** *"So we have the use case call an interface (Shown here as Use Case Output Port) in the inner circle, and have the presenter in the outer circle implement it."* («hacemos que el *use case* llame a una interfaz (acá, *Use Case Output Port*) del círculo de adentro, y que el *presenter* del círculo de afuera la implemente.») [28]

**En el idioma de la aplicación, no en el de la tecnología.** Por eso lo define Application: describe lo que el caso de uso necesita, `ExisteDniAsync(dni, ct)`, y no lo que la base sabe hacer, como un `EjecutarEscalarAsync(sql, parametros)` que obligaría al caso de uso a saber SQL (ilustrativo). Schuchert: *"The interface should comprise methods that make sense to goals of a user in a domain, not to a database."* («la interfaz debería tener métodos que tengan sentido para los objetivos de un usuario en un dominio, no para una base de datos.») [91]

**Hay puertos de los dos lados:** *"A primary actor is an actor that drives the application"* («un *primary actor* es un actor que maneja la aplicación»); *"A secondary actor is one that the application drives"* («un *secondary actor* es uno al que la aplicación maneja»); *"They could be also called driving adapters and driven adapters."* («también se los podría llamar *driving adapters* y *driven adapters*.») [87] En el ABM, la persona de administración y la prueba son *primary actors*; la base, un *secondary actor*. Y el hexágono es sólo el dibujo: *"The hexagon is not a hexagon because the number six is important"* («el hexágono no es un hexágono porque el número seis sea importante»).

**Diagrama 18. Los dos lados del hexágono en el ABM**

```mermaid
flowchart LR
    subgraph ENT["Lado que maneja (driving)"]
        EP["Endpoint de la API"]
        BZ["Componente Blazor"]
        TE["Prueba automática"]
    end
    subgraph APP["Application"]
        CU["Casos de uso<br/>CargarCliente, DarDeBajaCliente…<br/>(puerto de entrada)"]
        PR["IClienteRepositorio<br/>(puerto de salida)"]
        CU --> PR
    end
    subgraph SAL["Lado manejado (driven)"]
        RE["ClienteRepositorio<br/>adaptador con EF Core"]
        DB[("Base")]
        RE --> DB
    end
    EP --> CU
    BZ --> CU
    TE --> CU
    RE -.->|"implementa"| PR
```

- **Puerto de entrada:** lo que la aplicación ofrece. Lo manejan el endpoint, el componente y la prueba. En §3.6 son las clases de caso de uso; también podría ser una interfaz.
- **Puerto de salida:** lo que la aplicación necesita. Lo define Application (`IClienteRepositorio`) y lo implementa un adaptador de Infrastructure (`ClienteRepositorio`).

**Cómo se aplica, paso a paso, en el ejercicio.** Es el camino del ejemplo de Cockburn, que pasa el adaptador, el de verdad o el falso, *"into the constructor of the application itself"* («en el constructor de la aplicación misma») [87].

1. **Lo define quien lo necesita: Application.** Partís del caso de uso, no de la base: `CargarCliente` necesita `ExisteDniAsync` y `AgregarAsync`; la baja y el listado suman los otros tres métodos (§3.6).
2. **Lo implementa un adaptador de afuera: Infrastructure.** `ClienteRepositorio` lo cumple con EF Core (§3.6). Infrastructure referencia a Application, y no al revés (Diagrama 23, §3.4).
3. **Se conecta en un solo lugar, el host.** `AddInfraestructura` registra `AddScoped<IClienteRepositorio, ClienteRepositorio>()`, y la llama el `Program.cs` de cada host, el *composition root* (§3.4 y §3.7). `CargarCliente` recibe el puerto por el constructor, sin saber cuál le tocó.
4. **Se prueba con otro adaptador.** La prueba de E2 le pasa `RepositorioEnMemoria`, un falso que guarda en una lista (§3.6), el que Cockburn llama *"an adapter to a "mock" database, one that sits in memory"* («un *adapter* a una base *mock*, que vive en memoria») [87]. §3.6 lo usa sin mostrarlo; así podría ser (*ilustrativo, no se compiló*):

   ```csharp
   // tests/: otro adaptador del mismo puerto, para probar los casos de uso sin base
   sealed class RepositorioEnMemoria : IClienteRepositorio
   {
       private readonly List<Cliente> clientes = [];
       private int ultimoId;
       public Task<bool> ExisteDniAsync(string dni, CancellationToken ct) =>
           Task.FromResult(clientes.Any(c => c.Dni == dni));
       public Task<Cliente?> ObtenerAsync(int id, CancellationToken ct) =>
           Task.FromResult(clientes.FirstOrDefault(c => c.Id == id));
       public Task<IReadOnlyList<Cliente>> ListarActivosAsync(CancellationToken ct) =>
           Task.FromResult<IReadOnlyList<Cliente>>(clientes.Where(c => c.Activo).ToList());
       public Task AgregarAsync(Cliente cliente, CancellationToken ct)
       {
           // Le da un Id, como la base. Id tiene private set: el falso lo asigna por reflexión (ilustrativo)
           typeof(Cliente).GetProperty(nameof(Cliente.Id))!.SetValue(cliente, ++ultimoId);
           clientes.Add(cliente);
           return Task.CompletedTask;
       }
       public Task ActualizarAsync(Cliente cliente, CancellationToken ct) => Task.CompletedTask;   // la lista ya tiene el objeto
   }
   ```

5. **Si mañana la base es otra, cambia un adaptador.** Otro adaptador del mismo puerto y una línea del registro; `Cliente`, `CargarCliente` y sus pruebas no se tocan. Si la base cambia, *"the conversation across the API should not change."* («la conversación a través de la API no debería cambiar.») [87]

**Inyección de dependencias no es lo mismo que inversión de dependencias.** El paso 3 inyecta; lo que da vuelta la dependencia es el paso 1: **dónde vive la interfaz**. En el esquema en capas también se inyectaba el DAO con un contenedor. Schuchert lo resume: *"DI is about wiring, IoC is about direction, and DIP is about shape."* («la DI es el cableado, la IoC es la dirección y el DIP es la forma.») [91] En el ABM, el cableado es el registro en `Program.cs`; la dirección, que ASP.NET Core llama al endpoint cuando llega el `POST`; la forma, los métodos de `IClienteRepositorio`, que salen de lo que necesita `CargarCliente` y no de lo que ofrece EF Core. El nombre *Dependency Injection* nació para precisar *Inversion of Control*, *"too generic a term"* («un término demasiado genérico») [92]; en .NET, la DI es una técnica para lograr la IoC entre las clases y sus dependencias [93].

**Diagrama 19. La misma inyección, con la interfaz en dos lugares**

```mermaid
flowchart LR
    subgraph IN["Capas con inyección: la interfaz vive en la DAL"]
        S1["Servicio (BLL)"] -->|"referencia de compilación"| I1["IClienteDao (DAL)"]
        D1["ClienteDao (DAL)"] -.->|"implementa"| I1
    end
    subgraph DIP["Clean: la interfaz vive en Application"]
        S2["CargarCliente (Application)"] --> I2["IClienteRepositorio (Application)"]
        D2["ClienteRepositorio (Infrastructure)"] -.->|"implementa y referencia"| I2
    end
```

**Opinión.** Con la interfaz en la DAL, la inyección desacopla en tiempo de ejecución: el servicio no crea el DAO. Pero el proyecto del servicio sigue referenciando a la DAL para compilar. Con la interfaz en Application, la referencia se da vuelta: la DAL (Infrastructure) conoce a Application, y Application no sabe que existe una base. Si en tu esquema clásico la interfaz del DAO vivía en la capa de servicios, ya estabas aplicando la inversión, aunque no le pusieras ese nombre.

**Los errores típicos** (**Opinión**; los ejemplos son hipotéticos):

- **El puerto en el idioma de la tecnología.** Un `IRepository<T>` genérico que devuelve `IQueryable<T>` le deja la consulta al caso de uso: la arma con LINQ, la traduce EF Core, y la regla vuelve a depender de la base. El puerto dice qué se necesita (`ExisteDniAsync`), no cómo se busca.
- **El puerto que la aplicación no necesita.** Una interfaz «por las dudas», como un `ICliente` para la entidad, es una pieza sin enchufe: nadie más la va a cumplir. Cockburn elige pocos: *"My selection tends to favor a small number, two, three or four ports"* («mi elección tiende a un número chico: dos, tres o cuatro *ports*») [87].
- **La interfaz al lado de su implementación.** Con `IClienteRepositorio` en Infrastructure, la inyección funciona, pero Application tiene que referenciar a Infrastructure para conocerla: la referencia no se da vuelta. Es la mitad de arriba del Diagrama 19.

**Cuándo no hace falta un puerto** (**Opinión**). Cada puerto es una pieza más. Hace falta donde hay algo afuera que cambia o que querés reemplazar en una prueba: la base, un servidor de correo, otro sistema. Para lo de adentro, no: `CargarCliente` crea el `Cliente` con `new`. Y si las reglas son pocas y cada una vive en un solo lugar, alcanza el esquema en capas (§3.8). Palermo, de su propia propuesta: *"This architecture is not appropriate for small websites."* («esta arquitectura no es apropiada para sitios web chicos.») [88]

#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés qué comparten la hexagonal, Onion y Clean, y en qué se distinguen. → [Más a fondo](#más-a-fondo-tres-arquitecturas-una-regla)
2. Ante un proyecto, sabés cuál de las tres es, o si es el esquema en capas, por sus referencias. → [Los tres árboles](#la-misma-solución-en-tres-árboles) y [Cómo reconocerla](#cómo-reconocer-cada-una-en-un-proyecto)
3. Sabés por qué hace falta un puerto y qué es. → [Lo esencial](#lo-esencial-11) y [El puerto](#el-puerto-por-qué-hace-falta-y-cómo-se-aplica)
4. Sabés aplicarlo: quién lo define, quién lo implementa, dónde se conecta, cómo se prueba y cuándo sobra. → [El puerto](#el-puerto-por-qué-hace-falta-y-cómo-se-aplica)

### 3.2 La regla que ordena todo

**De qué se trata.** Clean Architecture se sostiene en una sola regla: las dependencias del código apuntan hacia adentro, hacia las reglas del negocio. Tampoco es un paso: es la regla que va a ordenar cada decisión de los pasos que siguen.

#### Lo esencial

**En una línea.** El código de adentro (el dominio y los casos de uso) no conoce al de afuera (la base, la API, las pantallas); el de afuera sí conoce al de adentro.

#### Más a fondo: los círculos

Robert C. Martin la llama *Dependency Rule*: *"source code dependencies can only point inwards. Nothing in an inner circle can know anything at all about something in an outer circle."* («las *source code dependencies* sólo pueden apuntar hacia adentro. Nada de un *inner circle* puede saber absolutamente nada de algo de un *outer circle*.») [28]

Martin dibuja cuatro círculos, de adentro hacia afuera [28]:

| Círculo | Qué contiene, según Martin | En el ABM |
|---|---|---|
| Entidades | *"Entities encapsulate Enterprise wide business rules."* («las *Entities* encapsulan las *Enterprise wide business rules*.») | `Cliente` y sus reglas |
| Casos de uso | *"application specific business rules"*; *"These use cases orchestrate the flow of data to and from the entities"* («estos *use cases* orquestan el flujo de datos hacia las *entities* y desde ellas») | `CargarCliente`, `DarDeBajaCliente`, `ListarClientes` |
| Adaptadores de interfaz | Convierten datos *"from the format most convenient for the use cases and entities"* («desde el formato más conveniente para los *use cases* y las *entities*») al formato de agentes externos, como la base o la web | endpoints de la API, componentes Blazor, repositorio |
| Frameworks y drivers | *"frameworks and tools such as the Database, the Web Framework, etc."* («*frameworks* y herramientas como la *Database*, el *Web Framework*, etc.») | ASP.NET Core, Blazor, EF Core, SQL Server |

- Martin aclara que *"the circles are schematic. You may find that you need more than just these four."* («los círculos son esquemáticos. Puede que necesites más que estos cuatro.») [28] Por eso la correspondencia con los proyectos .NET (§3.4) no es uno a uno.
- El mismo artículo lista las propuestas que reúne: Hexagonal (*Ports and Adapters*) de Alistair Cockburn, Onion de Jeffrey Palermo, Screaming Architecture, DCI y BCE. BCE es de Ivar Jacobson, autor de *Object-Oriented Software Engineering: A Use Case Driven Approach* [28] [29].

**Diagrama 20. Los círculos aplicados al ABM**

```mermaid
flowchart TB
    subgraph FD["Frameworks y drivers: ASP.NET Core, Blazor, EF Core, SQL Server"]
        subgraph IA["Adaptadores de interfaz: endpoints, componentes, repositorio"]
            subgraph CU["Casos de uso: CargarCliente, DarDeBajaCliente, ListarClientes"]
                subgraph EN["Entidades"]
                    U["Cliente y sus reglas"]
                end
            end
        end
    end
```


#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés la regla: las dependencias apuntan hacia adentro. → [Lo esencial](#lo-esencial-12)
2. Conocés los círculos y qué va en cada uno. → [Más a fondo](#más-a-fondo-los-círculos)

### 3.3 Decidir y registrar la arquitectura: el ADR (paso de diseño DI1)

**De qué se trata.** Antes de escribir código hay que decidir cómo se arma el sistema, y dejar escrita esa decisión con su porqué. Los requisitos que pesan en la arquitectura, que el análisis separó en el paso 6, son los que obligan a decidir. Se trabaja con esa hoja, las reglas y la lista de trabajo. Lo que dejás es un registro de decisión de arquitectura (ADR) por cada decisión, que el esqueleto (el paso siguiente) pone en práctica. No todas las decisiones se toman al principio: las que fijan la estructura van al empezar el primer ciclo, antes de la primera línea de código, y las demás, cuando aparecen.

**Cómo leer el Diagrama 21.** Es la zona del diseño y el código, con el paso DI1 abierto: de los requisitos que pesan en la arquitectura a los ADR. La flecha punteada es la vuelta: una decisión nueva que aparece más adelante también se registra.

**Diagrama 21. El diseño y el código, paso a paso: estás en decidir la arquitectura**

```mermaid
flowchart TB
    ENT(["De las carpetas del análisis<br/>y del proceso"]) --> IN
    subgraph DI1["DI1 Decidir la arquitectura (ADR) · estás acá"]
        direction TB
        IN["Los requisitos que pesan en la<br/>arquitectura (paso 6 del análisis)"] --> OP["Las opciones, con sus<br/>consecuencias"]
        OP --> DE["La decisión"]
        DE --> OUT["Un ADR por decisión:<br/>contexto, decisión, consecuencias"]
    end
    DI2["DI2 El esqueleto"]
    OUT --> DI2
    DI3["DI3 El traslado"]
    DI2 --> DI3
    IM12["IM1 e IM2 Pruebas,<br/>dominio y casos de uso"]
    DI3 --> IM12
    IM4["IM4 Las aplicaciones:<br/>API y administración"]
    IM12 --> IM4
    IM4 --> CAP45(["Capítulos 4 y 5:<br/>despliegue y persistencia"])
    IM12 -.->|"una decisión nueva"| OP
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | De las carpetas del análisis y del proceso: la hoja de los requisitos que pesan en la arquitectura, las reglas y la lista de trabajo |
| **Qué tener listo** | Esa hoja, con la decisión que provoca cada requisito, y la plantilla del ADR, que se imprime del Anexo D (F24) |
| **A quién pedir** | Al equipo, una mesa de diseño; a quien mantiene el servidor, lo que sepa de dónde va a correr el sistema |
| **Qué leer antes** | Los requisitos que pesan en la arquitectura, uno por uno, y la regla de dependencias (§3.2) |
| **Qué puede salir mal** | Decidir sin requisito que lo pida, o querer decidirlo todo al principio. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Cada requisito que pesa en la arquitectura tiene su decisión pendiente o tomada, y sabés cuáles van al empezar el primer ciclo, antes de la primera línea de código |

#### Lo esencial

**El caso evidente.** Hay dos aplicaciones (el portal de los clientes y la herramienta de administración) que comparten clientes y reglas. Eso obliga a decidir dónde viven las reglas para no escribirlas dos veces. La decisión, con su porqué y sus consecuencias, queda escrita: es el ADR-0001.

**En una línea.** Un **ADR** (registro de decisión de arquitectura) deja escrita una decisión que pesa en el sistema: su contexto, la decisión y sus consecuencias.

Con esto ya podés registrar una decisión. Pero hay plantillas, estados y un orden para escribirlos: eso es lo que sigue, más a fondo.

#### Más a fondo: el ADR y las decisiones del ejercicio

**Contexto.** El capítulo 1 dejó dos ASR: el volumen de la planilla de H5 y las dos aplicaciones que comparten clientes y reglas. Antes de escribir clases hay que decidir cómo se resuelve lo significativo, y dejar escrito por qué. Dentro de seis meses, nadie va a recordar por qué se eligió una cola de trabajos.

**Las decisiones de diseño se registran en un ADR** (*architecture decision record*). Michael Nygard lo propuso en 2011 [64]:

- **Para qué:** *"One of the hardest things to track during the life of a project is the motivation behind certain decisions."* («una de las cosas más difíciles de seguir durante la vida de un proyecto es el motivo detrás de ciertas decisiones.»)
- **Qué es:** *"An architecture decision record is a short text file in a format similar to an Alexandrian pattern."* («un *architecture decision record* es un archivo de texto corto, con un formato parecido al de un *Alexandrian pattern*.»)
- **Qué decisiones van:** las *architecturally significant*, que Nygard define como *"those that affect the structure, non-functional characteristics, dependencies, interfaces, or construction techniques."* («las que afectan la estructura, las características no funcionales, las dependencias, las interfaces o las técnicas de construcción.»)
  - *Ejemplo en el ABM:* elegir entre los esquemas A, B o C (§4.7) afecta la estructura; usar una fábrica de `DbContext` (§3.6) afecta las dependencias; elegir TPH (§5.4), las técnicas de construcción.
- **Sus secciones:**
  - *Context*: *"This section describes the forces at play, including technological, political, social, and project local."* («describe las fuerzas en juego: tecnológicas, políticas, sociales y propias del proyecto.»)
  - *Decision*: *"This section describes our response to these forces."* («describe nuestra respuesta a esas fuerzas.»)
  - *Status*: *"A decision may be 'proposed' if the project stakeholders haven't agreed with it yet, or 'accepted' once it is agreed."* («una decisión puede estar *proposed*, si los *stakeholders* todavía no la acordaron, o *accepted*, una vez acordada.»); *"If a later ADR changes or reverses a decision, it may be marked as 'deprecated' or 'superseded' with a reference to its replacement."* («si un ADR posterior cambia o revierte una decisión, se la puede marcar como *deprecated* o *superseded*, con una referencia a la que la reemplaza.»)
  - *Consequences*: *"This section describes the resulting context, after applying the decision."* («describe el contexto que resulta después de aplicar la decisión.»); *"All consequences should be listed here, not just the 'positive' ones."* («hay que listar todas las consecuencias, no sólo las “positivas”.»)
- **Reglas de manejo:**
  - *"ADRs will be numbered sequentially and monotonically. Numbers will not be reused."* («los ADR se numeran en forma secuencial y creciente. Los números no se reutilizan.»)
  - *"If a decision is reversed, we will keep the old one around, but mark it as superseded."* («si una decisión se revierte, la vieja se conserva, marcada como *superseded*.»)
  - *"We will keep ADRs in the project repository under doc/arch/adr-NNN.md"* («los ADR se guardan en el repositorio del proyecto, en doc/arch/adr-NNN.md»)
  - Nygard lo escribió pensando en equipos ágiles: *"Agile methods are not opposed to documentation, only to valueless documentation."* («los métodos ágiles no se oponen a la documentación, sólo a la documentación sin valor.»)

**Cómo lo retoma la industria.**

- Microsoft (Azure Well-Architected) [89]:
  - *"Your architecture is the accumulation of its decisions, so the ADR is effectively a record of how and why the system came to be its current shape."* («la arquitectura es la acumulación de sus decisiones, así que el ADR es, en la práctica, el registro de cómo y por qué el sistema llegó a su forma actual.»)
  - *"The ADR serves as an append-only log. Don't go back and edit accepted records."* («el ADR funciona como un registro en el que sólo se agrega. No vuelvas a editar los registros aceptados.»)
  - Pide registrar *"Problem statement with context"* («el planteo del problema, con su contexto»), *"Options considered"* («las opciones consideradas») y *"Decision outcome"* («la decisión tomada»), y agrega: *"Always include context and rationale."* («incluí siempre el contexto y la justificación.»)
- Hay varias plantillas [90]:
  - la de Nygard: *"An ADR consists of title, status, context, decision, and consequences"* («un ADR tiene título, *status*, *context*, *decision* y *consequences*»);
  - MADR, que pone el foco en las alternativas: *"the considered options with their pros and cons are crucial to understand the reasons"* («las opciones consideradas, con sus pros y contras, son clave para entender los motivos»);
  - el *Y-statement*, una sola oración: *"we decided for <option> to achieve <quality>, accepting <downside>."* («decidimos por <opción> para lograr <cualidad>, aceptando <desventaja>.»)

**Ejemplo, con una decisión de este documento.** *Ilustrativo:* la opinión de §5.4 sobre la herencia de recibos, escrita como ADR con la plantilla de Nygard.

```text
ADR-0003 Herencia de recibos con TPH

Status: proposed

Context
  Los recibos minoristas y mayoristas comparten todos los datos menos
  CodigoImportacion. La consulta más común, «todos los recibos de un cliente», mezcla los dos tipos. EF Core ofrece TPH, TPT y TPC (§5.4).

Decision
  Guardar la jerarquía con TPH: una tabla Recibos con la columna discriminadora Tipo.

Consequences
  + Una sola tabla y sin JOIN para listar los recibos de un cliente.
  - CodigoImportacion admite nulos en la base: la obligatoriedad la garantiza la regla RF3 en el dominio, no la base.
  - Si aparecen más subtipos con muchas columnas propias, revisar TPC.
```

La misma decisión, como *Y-statement*: «decidimos por TPH para lograr una sola tabla y consultas sin JOIN, aceptando que `CodigoImportacion` admita nulos en la base».

**Opinión: cuatro artefactos, cuatro preguntas.**

| Artefacto | Pregunta que responde | Quién lo escribe | Dónde vive |
|---|---|---|---|
| Historia de usuario | ¿Qué necesita quién, y para qué? | Negocio y equipo, en conversación | *Backlog* |
| Caso de uso | ¿Cómo es la interacción completa, con sus desvíos? | Analista o equipo | Documento de requisitos |
| Regla de negocio | ¿Qué tiene que cumplirse siempre? | Negocio | Enunciado propio; en el código, entidad o caso de uso |
| ADR | ¿Por qué el sistema es así y no de otra forma? | Quien decide la arquitectura | Repositorio del código |

**¿El ADR es parte de la corriente ágil, como las historias?** No del todo. Nació en el ambiente ágil, pero no forma parte de ningún método ágil: es una práctica de la arquitectura.

- **Nació para proyectos ágiles.** Nygard abre su propuesta así [64]: *"Architecture for agile projects has to be described and defined differently."* («la arquitectura de los proyectos ágiles se tiene que describir y definir de otra manera.») *"Not all decisions will be made at once, nor will all of them be done when the project begins."* («no todas las decisiones se toman de una vez, ni se toman todas cuando empieza el proyecto.») Y explica por qué no usar un documento grande: *"Large documents are never kept up to date."* («los documentos grandes nunca se mantienen al día.») *"Nobody ever reads large documents, either."* («y tampoco nadie lee nunca los documentos grandes.»)
- **Pero ningún método ágil lo incluye.** La guía de Scrum no menciona la arquitectura ni los registros de decisiones; se buscó en su texto completo [61].
- **Es una práctica de arquitectura.** adr.github.io [65] la define a partir de la decisión:
  - *"An Architectural Decision (AD) is a justified design choice that addresses a functional or non-functional requirement that is architecturally significant."* («una *Architectural Decision* (AD) es una elección de diseño justificada que responde a un requisito funcional o no funcional que es *architecturally significant*.»)
  - *"An Architecturally Significant Requirement (ASR) is a requirement that has a measurable effect on the architecture and quality of a software and/or hardware system."* («un *Architecturally Significant Requirement* (ASR) es un requisito que tiene un efecto medible sobre la arquitectura y la calidad de un sistema de software o de hardware.»)
  - *"An Architectural Decision Record (ADR) captures a single AD and its rationale;"* («un *Architectural Decision Record* (ADR) registra una sola AD y su *rationale*;»).
- **Sirve a cualquier proceso iterativo.** Entre los objetivos de la comunidad que mantiene adr.github.io está fortalecer las herramientas de los ADR *"in support of agile practices as well as iterative and incremental engineering processes."* («en apoyo de las prácticas ágiles, y también de los procesos de ingeniería iterativos e incrementales.») [65] El Proceso Unificado es iterativo e incremental (§1.3), así que el ADR le sirve igual.
- La misma página lista un artículo cuyo título nombra la relación: *"Love Unrequited: The Story of Architecture, Agile, and How Architecture Decision Records Brought Them Together"* (Michael Keeling, *IEEE Software*, 2022). Se cita sólo el título; el artículo no se leyó.

**Ejemplo con el caso del Excel** (hipotético; ver §1.2 y §1.6):

- El requisito «hasta 50 000 filas en menos de 10 segundos; si son más, en segundo plano» es un ASR, porque tiene un efecto medible sobre la arquitectura.
- La AD es «generar el archivo con una cola de trabajos y avisarle a quien la pidió cuando esté lista».
- El ADR la registra con su *context* (el *operator* no tolera picos de carga en horario de atención), la *decision* y sus *consequences* (hacen falta una cola y un canal de aviso).

**Opinión: por qué la historia y el ADR viajan juntos.**

- Se parecen en la forma. Los dos son cortos, se escriben de a uno cuando hacen falta y viven cerca del equipo: la historia en el *backlog*, el ADR en el repositorio. Por eso se los ve juntos en los equipos ágiles.
- Responden a ejes distintos (§1.3). La historia es un requisito, del eje «cómo se trabaja». El ADR es una decisión de arquitectura, del eje «cómo se organiza el código».
- El puente entre los dos es el ASR: un requisito que obliga a tomar una decisión de arquitectura.

**De la historia al ADR: en qué orden, y qué es «técnico».**

- **El orden es historia → ASR → ADR.** El ASR no es un documento que se escribe después del ADR. Es un requisito que ya existe, muchas veces un criterio de la historia, y que se reconoce como significativo para la arquitectura. Ese reconocimiento dispara la decisión, y el ADR la registra.
- **Lo que acompaña al ADR.** arc42, una plantilla de documentación de arquitectura, se define así: *"arc42 answers two questions in a pragmatic way: what should you document and communicate about your architecture, and how."* («arc42 responde de manera pragmática dos preguntas: qué documentar y comunicar sobre la arquitectura, y cómo.») [105] Pone las decisiones y los requisitos de calidad en secciones vecinas:
  - sección 9, *Architecture decisions*: *"Important, expensive, large scale or risky architecture decisions including rationales."* («decisiones de arquitectura importantes, caras, de gran escala o riesgosas, con su *rationale*.») Recomienda escribirlas como ADR, con la estructura de Nygard;
  - sección 10, *Quality requirements*, porque *"quality requirements will have a lot of influence on architectural decisions"* («los requisitos de calidad van a influir mucho en las decisiones de arquitectura»);
  - los requisitos de calidad se vuelven concretos con *quality scenarios*: *"Quality scenarios make quality requirements concrete and allow to decide whether they are fulfilled"* («los *quality scenarios* hacen concretos los requisitos de calidad y permiten decidir si se cumplen»). Su forma larga tiene seis partes: *source*, *stimulus*, *environment*, *artifact*, *response* y *response measure* [105].

El *quality scenario* de H5, con sus seis partes, está en §1.6.

**¿La historia es lo funcional y el ADR lo técnico?** Casi, con dos ajustes.

- **La historia no es sólo funcional.** Como requisito, trae la necesidad, sus reglas, sus *conditions* y sus *constraints*, y también sus requisitos de calidad. El criterio de las 50 000 filas está en la historia y no es funcional.
- **El ADR no registra todo el «cómo».** Registra sólo las decisiones significativas para la arquitectura: las que afectan la estructura, las características no funcionales, las dependencias, las interfaces o las técnicas de construcción [64]. arc42 dice lo mismo: las importantes, caras, de gran escala o riesgosas [105]. El resto del cómo va en el plan del *Sprint Backlog* y en el código.
- **La tecnología puede estar en los dos lados.** Si viene impuesta desde afuera («la empresa usa .NET», «se usa el servidor que ya existe»), es una *constraint* del requisito. Si la elige el equipo entre alternativas («una cola de trabajos con tal biblioteca»), es una decisión y va a un ADR.

**Opinión: los niveles del qué y del cómo.**

| Nivel | Responde | Dónde vive |
|---|---|---|
| Necesidad | ¿Qué problema hay y para qué resolverlo? | La conversación; el *concept of operations* |
| Requisito: historia, criterios y reglas | ¿Qué tiene que hacer el sistema, con qué *conditions* y *constraints*? | *Product Backlog* |
| ASR | ¿Cuál de esos requisitos pesa en la arquitectura? | Los criterios de la historia; los *quality scenarios* |
| ADR | ¿Cómo se resolvió lo significativo, con qué tecnología y por qué? | El repositorio |
| Plan del *sprint* | ¿Cómo se construye este incremento? | *Sprint Backlog* |
| Código y pruebas | ¿Cómo se hace, en detalle? | El repositorio |

**La sigla.** ADR es *Architecture Decision Record*, el nombre que le dio Nygard [64]: registro de una decisión de arquitectura. adr.github.io escribe *Architectural Decision Record* [65]; es lo mismo.

**Formalización: los ADR del ejercicio.** Se numeran en el orden en que se anotan en esta lista. El número queda reservado aunque el ADR se escriba después: el 0004 se escribe el 20/4 (capítulo 4), y el 0003, con H8, más tarde.

| ADR | Decisión | Sale de | Dónde se desarrolla |
|---|---|---|---|
| ADR-0001 | Clean Architecture: Domain, Application, Infrastructure y hosts | Las dos aplicaciones (ASR) y las reglas compartidas | Este capítulo |
| ADR-0002 | Exportaciones grandes con una cola de trabajos | El volumen de H5 (ASR) | §3.3, arriba; el ítem técnico T1 del *backlog* (§2.1) |
| ADR-0003 | Herencia de recibos con TPH | Las reglas de H8 y la consulta más común | §5.4 |
| ADR-0004 | Cómo se despliega: núcleo compartido, backend con API o un solo host | Las dos aplicaciones y la página pública (ASR) | Capítulo 4 |

El primero, con la plantilla de Nygard (ilustrativo):

```text
Hoja 38 · 1/4 · docs/decisiones/0001-clean-architecture.md

ADR-0001 Clean Architecture para el portal

Status: accepted

Context
  El portal de compras y la herramienta de administración comparten clientes y reglas (R1 a R6, RF1 a RF6). Más adelante se suma una página pública. Las reglas tienen que probarse sin base de datos y sin interfaz.

Decision
  Organizar el código en Domain, Application e Infrastructure, con los hosts en el borde. Las dependencias apuntan hacia adentro (§3.2).

Consequences
  + Las reglas viven en un solo lugar y se prueban solas.
  + Un host nuevo reutiliza el núcleo.
  - Más proyectos y más interfaces que en el esquema en capas.
  - Cómo se reparten los hosts queda abierto: ADR-0004.
```

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Una decisión que ningún requisito pide («usemos microservicios») | Preguntás qué requisito la pide. Si ninguno, no se toma; si aparece uno, se registra con él | El equipo, con el requisito a la vista |
| Querer decidirlo todo antes del primer ciclo | Se deciden sólo las que fijan la estructura (ADR-0001), al empezar el primer ciclo, antes de la primera línea de código; las demás, cuando aparecen | El equipo |
| Una decisión depende de algo que no se sabe (cuántos clientes hay: P5) | Se registra como propuesta, con lo que falta saber, y se revisa cuando llegue el dato | El equipo propone; el dato lo da el negocio |
| Una decisión cambia el costo o el plazo | Se lleva a quien decide el producto, con las opciones y sus consecuencias | La gerente |

#### En el campo: la mesa de diseño

Este paso ocurre en una mesa con el equipo, con la carpeta del análisis abierta en la hoja de los requisitos que pesan en la arquitectura.

**Qué escenario vas a encontrar** (**Opinión**): decisiones que ya vienen tomadas por costumbre («siempre usamos esto»), discusiones sobre tecnología sin requisito a la vista y decisiones importantes que nadie escribió.

**Qué preguntás:** «¿qué requisito pide esta decisión?», «¿qué otras opciones hay y qué cuesta cada una?», «¿qué pasa si después hay que cambiarla?».

**Cómo ordenás lo que juntás.** Un ADR por decisión, numerado y fechado, en `docs/decisiones/`. El ejemplo es el ADR-0001 de la formalización, la hoja 38 del 1/4. Para imprimir: F24, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**Cuando terminás: a dónde va cada ADR.** Al esqueleto (§3.4), que pone en práctica el ADR-0001, y a la lista de trabajo, si la decisión pide o precisa un ítem técnico: la cola de trabajos (T1) ya estaba en la lista por el ASR de H5, y el ADR-0002 dice cómo se hace.


#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Llegaste con la hoja de los requisitos que pesan en la arquitectura. → [Preparar el escenario](#preparar-el-escenario-10)
2. Sabés qué es un ADR: contexto, decisión y consecuencias. → [Lo esencial](#lo-esencial-13) y [Más a fondo](#más-a-fondo-el-adr-y-las-decisiones-del-ejercicio)
3. Cada decisión tiene el requisito que la pide. → [Los casos difíciles](#los-casos-difíciles-10)
4. Decidiste al empezar el primer ciclo, antes de la primera línea de código, sólo lo que fija la estructura. → [Los casos difíciles](#los-casos-difíciles-10)
5. Dejaste un ADR por decisión, numerado y fechado. → [En el campo](#en-el-campo-la-mesa-de-diseño)

### 3.4 El esqueleto del proyecto (paso de diseño DI2)

**De qué se trata.** Con la arquitectura decidida, se arma la estructura del código: qué proyectos tiene la solución, quién referencia a quién y dónde se arma todo al arrancar. Se trabaja con el ADR-0001 y la regla de dependencias. Lo que dejás es la solución creada en el repositorio, vacía pero con la forma correcta, sobre la que el traslado y las pruebas van a poner las clases. Si al armarlo aparece una duda que el ADR no responde, se vuelve al paso anterior.

**Cómo leer el Diagrama 22.** Es la zona del diseño y el código, con el paso DI2 abierto: del ADR a la solución creada. La flecha punteada es la vuelta al ADR, si el esqueleto destapa una duda.

**Diagrama 22. El diseño y el código, paso a paso: estás en el esqueleto**

```mermaid
flowchart TB
    ENT(["De las carpetas del análisis<br/>y del proceso"]) --> DI1
    DI1["DI1 Decidir la arquitectura<br/>(ADR)"]
    subgraph DI2["DI2 El esqueleto · estás acá"]
        direction TB
        IN["El ADR-0001: qué capas hay"] --> PR["Los proyectos: Domain,<br/>Application, Infrastructure y hosts"]
        PR --> RF["Quién referencia a quién:<br/>hacia adentro"]
        RF --> OUT["La solución creada<br/>en el repositorio"]
    end
    DI1 --> IN
    DI3["DI3 El traslado"]
    OUT --> DI3
    IM12["IM1 e IM2 Pruebas,<br/>dominio y casos de uso"]
    DI3 --> IM12
    IM4["IM4 Las aplicaciones:<br/>API y administración"]
    IM12 --> IM4
    IM4 --> CAP45(["Capítulos 4 y 5:<br/>despliegue y persistencia"])
    OUT -.->|"una duda que el ADR no responde"| DI1
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del paso DI1, con el ADR-0001 |
| **Qué tener listo** | El ADR-0001, el árbol del repositorio del Anexo D y el SDK de .NET instalado |
| **A quién pedir** | Al equipo, que esté de acuerdo con los nombres de los proyectos antes de crearlos |
| **Qué leer antes** | La regla de dependencias (§3.2) y lo que pone Microsoft en cada proyecto (abajo) |
| **Qué puede salir mal** | Que un proyecto de adentro termine referenciando a uno de afuera. Está en «Los casos difíciles» |
| **Cuándo estás listo** | La solución compila vacía y las referencias apuntan hacia adentro |

#### Lo esencial

**El caso evidente.** La solución `Distribuidora.sln` tiene cinco proyectos: Domain, Application, Infrastructure, Api y Web. Las referencias apuntan hacia adentro: los hosts conocen a Application; Application, a Domain; Domain no conoce a nadie.

**En una línea.** El **esqueleto** es la estructura de proyectos y referencias que pone en práctica la arquitectura decidida.

#### Más a fondo: los proyectos y sus referencias

**Contexto.** ADR-0001 dice qué capas hay. Ahora toca crearlas: qué proyectos, quién referencia a quién y dónde se arma todo.

```text
Distribuidora.sln
├─ Distribuidora.Domain          entidades y reglas de toda la empresa
├─ Distribuidora.Application     casos de uso, puertos (interfaces) y DTO
├─ Distribuidora.Infrastructure  EF Core: DbContext, migraciones, repositorios
├─ Distribuidora.Api             host 1: API REST
└─ Distribuidora.Web             host 2: Blazor Interactive Server
```

| Proyecto | Círculo de Martin | Qué pone ahí Microsoft [2] | En el ABM |
|---|---|---|---|
| Domain | Entidades | *"Entities"*, *"Aggregates"*, *"Domain Services"*, *"Specifications"*, *"Custom Exceptions and Guard Clauses"*, *"Domain Events and Handlers"* | `Cliente`, `ReglaDeNegocioException` |
| Application | Casos de uso | *"Interfaces"*; los datos que cruzan límites *"can be defined as simple Data Transfer Objects (DTOs)"* («pueden definirse como simples *Data Transfer Objects (DTOs)*») | `CargarCliente`, `DarDeBajaCliente`, `ListarClientes`, `IClienteRepositorio`, `ClienteDto` |
| Infrastructure | Adaptadores (acceso a datos) y frameworks | *"EF Core types (`DbContext`, `Migration`)"* («tipos de EF Core (`DbContext`, `Migration`)»), *"Data access implementation types (Repositories)"* («tipos que implementan el acceso a datos (*Repositories*)») | `AppDbContext`, `ClienteRepositorio` |
| Api / Web | Adaptadores (entrada y presentación) y frameworks | *"Controllers"*, *"Views"*, *"ViewModels"* y `Program.cs` | endpoints, `Clientes.razor` |

- Microsoft junta Domain y Application en un solo proyecto, el *Application Core* [2]. Acá se separan para que se vea la diferencia entre los dos tipos de regla de Martin (§1.5).
- **El host sí referencia a Infrastructure, pero sólo en un lugar.** Microsoft: *"developers should limit actual references to types in the Infrastructure project to the app's composition root"* («los desarrolladores deberían limitar las referencias reales a tipos del proyecto *Infrastructure* al *composition root* de la aplicación») [2]. Mark Seemann define ese lugar: *"A Composition Root is a (preferably) unique location in an application where modules are composed together"* («un *Composition Root* es un lugar (preferentemente) único de la aplicación donde se componen los módulos»), ubicado *"As close as possible to the application's entry point."* («lo más cerca posible del *entry point* de la aplicación.») [30] En .NET, ese lugar es `Program.cs`.

**Diagrama 23. Referencias entre proyectos** (las flechas apuntan hacia adentro)

```mermaid
flowchart LR
    API["Distribuidora.Api<br/>host REST"] --> APP["Distribuidora.Application<br/>casos de uso + puertos"]
    WEB["Distribuidora.Web<br/>host Blazor Server"] --> APP
    INF["Distribuidora.Infrastructure<br/>EF Core + repositorio"] --> APP
    APP --> DOM["Distribuidora.Domain<br/>entidades + reglas"]
    API -.->|"sólo Program.cs"| INF
    WEB -.->|"sólo Program.cs"| INF
```

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Domain necesita algo de la base, como «cuántos clientes hay con este DNI» | No lo referencia: lo pide por un puerto, y lo resuelve un caso de uso (R3, §3.5) | La regla de dependencias, que no se negocia |
| Alguien propone juntar Domain y Application en un solo proyecto | Es lo que hace Microsoft (*Application Core*); se puede, y se anota como decisión | El equipo, con un ADR si cambia lo decidido |
| No hay dónde compilar | No se avanza a ciegas: se acuerda primero el entorno con el SDK de .NET | El equipo, con quien administra los equipos |

#### En el campo: el repositorio

Este paso ocurre en el repositorio del proyecto: se crea la solución con sus proyectos, al lado de las carpetas `docs/` del análisis y del proceso (el árbol está en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md)).

**Qué escenario vas a encontrar** (**Opinión**): una plantilla de proyecto que mezcla todo en uno, referencias agregadas «para que compile» y nombres que salen de la técnica y no del negocio.

**Qué preguntás:** «¿este proyecto puede conocer a este otro, según la regla?», «¿el nombre dice de qué negocio se trata?».

**Cuando terminás: a dónde va el esqueleto.** Al traslado (§3.5), que decide qué clase va en cada proyecto, y a las pruebas (§3.6).


#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Llegaste con el ADR-0001. → [Preparar el escenario](#preparar-el-escenario-11)
2. La solución tiene sus proyectos, y las referencias apuntan hacia adentro. → [Lo esencial](#lo-esencial-14) y [Más a fondo](#más-a-fondo-los-proyectos-y-sus-referencias)
3. Lo que el dominio necesita de afuera lo pide por un puerto. → [Los casos difíciles](#los-casos-difíciles-11)
4. La solución compila vacía, en el repositorio. → [En el campo](#en-el-campo-el-repositorio)

### 3.5 El traslado: de los requisitos a clases y métodos (paso de diseño DI3)

**De qué se trata.** Es la pregunta central de este documento: cómo pasa lo que escribiste en el análisis (historias, criterios, reglas o casos de uso) a clases, métodos y pruebas. Trasladar es asignar responsabilidades: decidir qué clase sabe qué y qué clase hace qué. Se trabaja con la carpeta del análisis (cada historia con sus criterios, la lista de reglas y el glosario) y con el esqueleto. Lo que dejás es una ficha de traslado por historia, que las pruebas y el código del paso siguiente siguen al pie de la letra. Si la carpeta no responde algo, se vuelve al análisis a preguntar: no se inventa.

**Cómo leer el Diagrama 24.** Es la zona del diseño y el código, con el paso DI3 abierto: cada pieza del análisis va a su lugar en el código. La flecha punteada es la vuelta al análisis cuando la carpeta no responde algo.

**Diagrama 24. El diseño y el código, paso a paso: estás en el traslado**

```mermaid
flowchart TB
    ENT(["De las carpetas del análisis<br/>y del proceso"]) --> DI1
    DI1["DI1 Decidir la arquitectura<br/>(ADR)"]
    DI2["DI2 El esqueleto"]
    DI1 --> DI2
    subgraph DI3["DI3 El traslado · estás acá"]
        direction TB
        IN["La carpeta del análisis: historias,<br/>criterios, reglas y glosario"] --> RE["Cada regla, a la clase<br/>que tiene los datos"]
        IN --> CU["Cada historia o caso de uso,<br/>a un caso de uso del código"]
        IN --> PRU["Cada criterio,<br/>a una prueba"]
        RE --> OUT["La ficha de traslado<br/>de cada historia"]
        CU --> OUT
        PRU --> OUT
    end
    DI2 --> IN
    IM12["IM1 e IM2 Pruebas,<br/>dominio y casos de uso"]
    OUT --> IM12
    IM4["IM4 Las aplicaciones:<br/>API y administración"]
    IM12 --> IM4
    IM4 --> CAP45(["Capítulos 4 y 5:<br/>despliegue y persistencia"])
    OUT -.->|"la carpeta no responde:<br/>volver a preguntar"| ENT
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del esqueleto, con los proyectos creados, y de la carpeta del análisis, con las historias que entran en el ciclo |
| **Qué tener listo** | Por cada historia del ciclo: su hoja, sus criterios, las reglas que nombra y el glosario. La ficha de traslado se imprime del Anexo D (F25) |
| **A quién pedir** | A quien escribió el análisis (si no fuiste vos), que esté cerca para responder dudas; y, si hace falta, a quien sabe del negocio |
| **Qué leer antes** | Las reglas de la historia en la lista de reglas: dicen para quién valen, y eso decide dónde viven en el código |
| **Qué puede salir mal** | Una palabra de la historia que nadie definió, o una regla que no se sabe dónde va. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Cada historia del ciclo tiene su ficha, y cada pieza de la ficha dice de qué hoja de la carpeta sale |

#### Lo esencial

**El caso evidente.** La historia de la carga de un cliente (H1) se reparte así: el caso de uso `CargarCliente` (en Application) hace los pasos; la entidad `Cliente` (en Domain) valida lo que es suyo, como el formato del DNI (R1) y el nombre obligatorio (R2); la regla de no repetir el DNI (R3) la verifica el caso de uso, porque necesita mirar a los demás clientes; y cada criterio, de E1 a E4, es una prueba.

**En una línea.** **Trasladar** es asignar cada responsabilidad del análisis a la clase que tiene la información para cumplirla.

Con esto ya podés trasladar una historia. Pero hay una entrada por historias y otra por casos de uso, y un error típico: un método por historia en un servicio gordo. Eso es lo que sigue, más a fondo.

#### Más a fondo: asignar responsabilidades

**Contexto.** Esta es la pregunta que queda colgada en casi todos los cursos. Tenés H1 con sus criterios E1 a E4 y las reglas R1 a R6, o CU-01 si seguiste el Proceso Unificado. Tenés el esqueleto vacío. ¿A qué clase va cada cosa que escribiste, y qué método la cumple?

**Concepto.** Trasladar es **asignar responsabilidades**: decidir qué clase sabe qué y qué clase hace qué. Hay dos entradas, según cómo escribiste los requisitos (con historias o con casos de uso), y un solo destino: las capas de Clean.

- **El destino.** Martin distingue las reglas de toda la empresa, que viven en las entidades, de las reglas propias de la aplicación, que viven en los casos de uso [28]. Cada caso de uso es una clase de Application; cada entidad, una clase de Domain que protege sus reglas. Ojo con la palabra: Martin llama *use cases* a las clases de Application [28]; en este capítulo, «el caso de uso `CargarCliente`» es esa clase. CU-01 (§1.4) sigue siendo el relato de Jacobson: la clase lo realiza, como el *design model* de §1.3.
- **La entrada de los casos de uso (Proceso Unificado).** El *analysis model* reparte el comportamiento de cada caso de uso entre clases *boundary*, *control* y *entity*, y el diagrama de secuencia baja ese reparto a mensajes entre objetos [66] [94] [72] [73].
- **La entrada de las historias (Scrum + XP).** La historia, sus criterios y sus reglas se trasladan directamente: los criterios se vuelven pruebas antes que código (TDD), y las reglas, métodos de la entidad o validaciones del caso de uso.

- **Lo que dice la academia.** Larman llama a esto asignar responsabilidades y lo considera la habilidad central del diseño orientado a objetos. Lo ordena en nueve principios, GRASP [110]. Tres sirven acá (resumen, no cita):
  - ***Information Expert***: cumple una responsabilidad la clase que tiene la información para cumplirla.
  - ***Creator***: crea un objeto la clase que lo agrega, lo contiene o lo registra.
  - ***Controller***: el primer objeto que recibe un evento del sistema representa al sistema o a un escenario de caso de uso. Cuando hay muchas operaciones, Larman prefiere un *controller* por caso de uso, para que cada uno quede chico y cohesivo [111].
- Para Larman, los casos de uso más el análisis y diseño orientados a objetos dan un mapa de punta a punta, de los requisitos al código: los mensajes de un diagrama de interacción se vuelven las sentencias de los métodos [110].

<details>
<summary>Evidencia: asignar responsabilidades (Larman [110] [111], Wirfs-Brock [112])</summary>

- Larman, 3.ª ed., cap. 1: *"A critical ability in OO development is to skillfully assign responsibilities to software objects."* («una habilidad crítica del desarrollo orientado a objetos es asignar con destreza las responsabilidades a los objetos de software.»); *"Nine fundamental principles in object design and responsibility assignment are presented and applied. They are organized in a learning aid called GRASP of principles with names such as Information Expert and Creator."* («se presentan y aplican nueve principios fundamentales del diseño de objetos y de la asignación de responsabilidades. Se organizan en una ayuda de aprendizaje llamada GRASP, con principios de nombres como *Information Expert* y *Creator*.»)
- Larman, 2.ª ed., cap. 17 [111]: *"Information Expert suggests that the object that has the information required to fulfill the responsibility should do it."* («*Information Expert* sugiere que cumpla la responsabilidad el objeto que tiene la información necesaria para cumplirla.»); *"the GRASP Creator pattern suggests assigning the responsibility for creation to a class that aggregates, contains, or records the object to be created."* («el patrón *Creator* de GRASP sugiere asignar la responsabilidad de crear a una clase que agrega, contiene o registra el objeto que hay que crear.»); *"Choosing a use-case controller is suitable when there are many system operations and we wish to distribute responsibilities in order to keep each controller class lightweight and focused (in other words, cohesive)."* («elegir un *use-case controller* conviene cuando hay muchas operaciones del sistema y queremos repartir las responsabilidades para que cada clase *controller* quede liviana y enfocada, es decir, cohesiva.»)
- Larman, 2.ª ed., cap. 17, sobre los nombres: *"Please note that the GRASP patterns as such or by name are not the important thing; they are just a learning aid to help talk about and methodically do fundamental object design."* («los patrones GRASP, como tales o por su nombre, no son lo importante: son sólo una ayuda de aprendizaje para hablar del diseño fundamental de objetos y hacerlo con método.»)
- Larman, 2.ª ed., cap. 17, del caso de uso al diseño: *"The use case suggests the system events that are explicitly shown in system sequence diagrams."* («el *use case* sugiere los eventos del sistema que se muestran en los *system sequence diagrams*.»); *"The system events represent messages that initiate interaction diagrams, which illustrate how objects interact to fulfill the required tasks—the use case realization."* («los eventos del sistema son mensajes que inician los *interaction diagrams*, que muestran cómo interactúan los objetos para cumplir las tareas: la *use case realization*.»)
- Larman, 3.ª ed., cap. 6: *"Use-case realizations drive the design. That is, the team designs collaborating objects and subsystems in order to perform or realize the use cases."* («las *use-case realizations* guían el diseño: el equipo diseña objetos y subsistemas que colaboran para cumplir los *use cases*.»); *"Functional or system testing corresponds to the scenarios of use cases."* («las pruebas funcionales o de sistema corresponden a los escenarios de los *use cases*.»)
- Larman, 3.ª ed., §20.4: *"The sequence of the messages in an interaction diagram translates to a series of statements in the method definitions."* («la secuencia de mensajes de un *interaction diagram* se traduce en una serie de sentencias en las definiciones de los métodos.») §20.10: *"As demonstrated, there is a translation process from UML class diagrams to class definitions, and from interaction diagrams to method bodies. There is still lots of room for creativity, evolution, and exploration during programming work."* («hay un proceso de traducción de los diagramas de clases de UML a las definiciones de clases, y de los *interaction diagrams* a los cuerpos de los métodos. Igual queda mucho lugar para la creatividad, la evolución y la exploración mientras se programa.») §20.1: *"A strength of use cases plus OOA/D plus OO programming is that they provide an end-to-end roadmap from requirements through to code."* («una fortaleza de los *use cases* más el análisis y diseño orientados a objetos más la programación orientada a objetos es que dan un mapa de punta a punta, desde los requisitos hasta el código.»)
- Larman, 3.ª ed., cap. 1: *"Note that a domain model is not a description of software objects; it is a visualization of the concepts or mental models of a real-world domain."* («un *domain model* no es una descripción de objetos de software: es una visualización de los conceptos o modelos mentales de un dominio del mundo real.»)
- Wirfs-Brock y McKean [112]: *"To start, identify distinct objects that have clear roles. Next, decide what candidates should know and do (their responsibilities) and whom they work with (their collaborators)."* («para empezar, identificá objetos distintos con roles claros. Después, decidí qué tienen que saber y hacer esos candidatos (sus responsabilidades) y con quién trabajan (sus colaboradores).»); *"Today, we don’t advocate underlining nouns and simplistically modeling things in the real world."* («hoy no recomendamos subrayar sustantivos y modelar de manera simplista las cosas del mundo real.»)

</details>

**Análisis: la entrada de las historias (Scrum + XP), con H1.** Cada pieza de lo que escribiste tiene un destino:

| Lo que escribiste | Dónde va | Qué forma toma |
|---|---|---|
| H1, «quiero cargar un cliente nuevo…» | Application | El caso de uso `CargarCliente`, con su método `EjecutarAsync(CargarClienteComando)` |
| «…con DNI, nombre, teléfono y email» | Domain y Application | Las propiedades de `Cliente`; los campos de `CargarClienteComando` |
| «…para que pueda pedir por internet» | En ningún lado del código | Es el valor: justifica la historia y su lugar en el *backlog* |
| E1, la carga válida | Pruebas | Una prueba que carga a Ana y verifica que queda activa |
| E2, el DNI repetido | Pruebas | `CargarClienteTests.Dni_repetido_se_rechaza` |
| E3 y E4, datos inválidos | Pruebas | `ClienteTests.Dni_con_letras_se_rechaza` y la del nombre vacío |
| R1 y R2, formato del DNI y nombre obligatorio | Domain | Las validaciones del constructor de `Cliente`, que lanzan `ReglaDeNegocioException` |
| R3, DNI único | Application e Infrastructure | `CargarCliente` pregunta por el puerto `IClienteRepositorio.ExisteDniAsync`; la base suma un índice único |
| R4, baja lógica | Domain | El método `Cliente.DarDeBaja()` |
| R5, no modificar un cliente dado de baja | Domain | La guarda al principio de `Cliente.Modificar(...)` |
| R6, sólo administración | Host | La política de autorización del *endpoint* o del componente |
| El ASR de H5 | Infrastructure y un ADR | La cola de trabajos de ADR-0002, detrás de un puerto |

**Una regla práctica, contrastada con la evidencia.** La tentación es «subrayar los sustantivos y hacerlos clases, y los verbos, métodos». Sirve para encontrar candidatos, pero Wirfs-Brock advierte que no es un método: ya no recomiendan subrayar sustantivos y modelar de manera simplista el mundo real [112]. Lo que decide es la responsabilidad (**Opinión**, a partir de la tabla y de GRASP):

- la regla que la clase puede cumplir con sus propios datos va en la clase (*Information Expert*): R1, R2, R4 y R5 en `Cliente`;
- la que necesita ver a otros objetos va en quien los coordina, el caso de uso, a través de un puerto: R3 en `CargarCliente`; y la base la refuerza con un índice único, por si llegan dos cargas al mismo tiempo;
- la autorización (R6) puede ir en el host o dentro del caso de uso; acá va en el host, porque así la resuelve ASP.NET Core, en cada *endpoint* o componente;
- cada historia tiene su clase de caso de uso, chica y cohesiva, como el *use-case controller* de Larman;
- los criterios son pruebas, y el «para…» es el orden del *backlog*.

**Análisis: la entrada de los casos de uso (Proceso Unificado), con CU-01.** Si escribiste casos de uso, el traslado pasa antes por las clases de análisis:

**Las clases de análisis: *boundary*, *control* y *entity*.** Son los estereotipos con que la línea de Jacobson reparte el comportamiento de un caso de uso. Martin cita esta propuesta, BCE, como una de las fuentes de Clean [28]. La guía de RUP las define así [94]:

- *"A boundary class is a class used to model interaction between the system's surroundings and its inner workings."* («una *boundary class* modela la interacción entre el entorno del sistema y su funcionamiento interno.»)
  - *Ejemplo en el ABM:* el formulario `Clientes.razor` y el endpoint `POST /api/v1/clientes`: del lado de afuera está la persona de administración. Si el sistema mandara un correo de bienvenida (hipotético), la clase que habla con el servidor de correo también sería *boundary*.
- *"A control class is a class used to model control behavior specific to one or a few use cases."* («una *control class* modela el comportamiento de control propio de uno o pocos *use cases*.»)
  - *Ejemplo en el ABM:* `CargarCliente`: pide crear el `Cliente`, pregunta si el DNI ya existe y ordena guardarlo. Es propia de un solo caso de uso, CU-01.
- *"An entity class is a class used to model information and associated behavior that must be stored."* («una *entity class* modela información, y el comportamiento asociado, que hay que guardar.»)
  - *Ejemplo en el ABM:* `Cliente`: su DNI, nombre, teléfono y email hay que guardarlos, y su comportamiento asociado son las reglas R1, R2, R4 y R5.
- *"Control classes effectively de-couple boundary and entity objects from one another,"* («las *control classes* desacoplan entre sí a los objetos *boundary* y *entity*»)
  - *Ejemplo en el ABM:* el formulario no toca a `Cliente` ni a la base. Si la carga llega por la API en lugar del formulario, cambia la *boundary* y la *control* sigue igual (Diagrama 25).

**Diagrama 25. Las clases de análisis en la carga de un cliente**

```mermaid
flowchart LR
    ADM(["Administrador"]) --> B1["«boundary»<br/>Formulario de carga<br/>(en el esquema clásico: la vista)"]
    CLI(["Otro sistema"]) --> B2["«boundary»<br/>Endpoint de la API"]
    B1 --> C["«control»<br/>CargarCliente<br/>(en el esquema clásico: un método del service)"]
    B2 --> C
    C --> E["«entity»<br/>Cliente, con sus reglas<br/>(en el esquema clásico: la entidad plana)"]
```

Las dos *boundaries* cambian según quién llega; la *control* y la *entity* son las mismas.

**Opinión: la equivalencia con Clean es casi directa.** La *boundary* es el adaptador del host (el endpoint o el componente). La *control* es el caso de uso (`CargarCliente`). La *entity* es la entidad de Domain. La diferencia está en la regla de dependencias de Clean, que BCE no impone.

**¿La *control class* es el *service* del esquema clásico? ¿Y el *controller* de MVC?**

*Control* y *service* cumplen la misma función: coordinar. La capa de servicios *"coordinates the application's response in each operation"* («coordina la respuesta de la aplicación en cada operación») [81]. Pero difieren en dos cosas:

- **El tamaño.** La *control class* es *"specific to one or a few use cases"* («propia de uno o pocos *use cases*») [94]. **Opinión:** en el esquema clásico, un `ClienteService` reúne todas las operaciones de la entidad (carga, modificación, baja y listado), así que cada uno de sus métodos equivale a una *control class*. La guía de arquitectura del repositorio llega a lo mismo desde .NET: el método `Add(...)` del servicio pasa a ser una clase propia, el *Handler* ([§7.4](../Guia-Interactiva/Dot-NET-Arquitectura-Guide.md#74-cómo-se-traduce-el-vocabulario-de-siempre-al-de-esta-guía)).
- **Dónde quedan las reglas.** En BCE, la *entity* tiene *"information and associated behavior"* («información y el comportamiento asociado») [94]: las reglas de la entidad son suyas. En el esquema clásico, con entidades planas, el *service* también se queda con esas reglas. Es el *Anemic Domain Model* de §3.8 [78].

**El *controller* de MVC no es la *control class*.** Microsoft describe MVC así [95]:

- *"The Model-View-Controller (MVC) architectural pattern separates an application into three main groups of components: Models, Views, and Controllers."* («el patrón arquitectónico *Model-View-Controller (MVC)* separa una aplicación en tres grupos principales de componentes: *Models*, *Views* y *Controllers*.»)
- *"Controllers are the components that handle user interaction, work with the model, and ultimately select a view to render."* («los *Controllers* son los componentes que manejan la interacción con el usuario, trabajan con el *model* y, al final, eligen qué *view* mostrar.»)
- *"The Model in an MVC application represents the state of the application and any business logic or operations that should be performed by it."* («en una aplicación MVC, el *Model* representa el estado de la aplicación y toda la lógica de negocio u operaciones que deba realizar.»)
- *"To keep controller logic from becoming overly complex, push business logic out of the controller and into the domain model."* («para que la lógica del *controller* no se vuelva demasiado compleja, sacá la lógica de negocio del *controller* y llevala al *domain model*.»)

**Opinión.** El *controller* de MVC maneja la interacción y elige la vista: es parte de la presentación, el lado *boundary*. La *control class* coordina un caso de uso sin saber nada de pantallas. MVC no tiene una pieza propia para esa coordinación: la manda al *Model*. Por eso, cuando a un MVC se le suma un *service* con el DAO inyectado, y ese *service* se inyecta en la vista o en el *controller*, el *service* ocupa justamente el lugar de la *control class*. Es lo que describís de tu esquema.

| BCE (Jacobson) | MVC | Esquema clásico: vista, *service* y DAO | Clean (§3) |
|---|---|---|---|
| *boundary* | *View* y *Controller* | La vista o el controlador REST | El host: componente o endpoint |
| *control* | No tiene pieza propia: la lógica va al *Model* | Cada método del *service* | El caso de uso (`CargarCliente`) |
| *entity* | *Model* | La entidad plana; sus reglas, en el *service* | La entidad de Domain, con sus reglas |
| No es parte de la tríada | No es parte de la tríada | El DAO | Un puerto de salida y su adaptador (§3.1) |

**El diagrama de secuencia es la herramienta para bajar un caso de uso al diseño.** *"A sequence diagram is a Unified Modeling Language (UML) diagram that illustrates the sequence of messages between objects in an interaction."* («un *sequence diagram* es un diagrama de UML que muestra la secuencia de mensajes entre objetos en una *interaction*.») [72] *"One of the primary uses of sequence diagrams is in the transition from requirements expressed as use cases"* («uno de los usos principales de los *sequence diagrams* es la transición desde requisitos expresados como *use cases*»); *"use cases are often refined into one or more sequence diagrams."* («los *use cases* suelen refinarse en uno o más *sequence diagrams*.») [73] Los Diagramas 28, 34 y 37 de este documento son de ese tipo. Diagrama 28, por ejemplo, refina CU-01: los pasos 2 a 4 del escenario principal son los mensajes de `CargarCliente` a `Cliente` y al repositorio.

**El caso dudoso: «un método por historia en `ClienteService`».** Es lo que sale naturalmente si venís de las capas: H1, H2, H3 y H4 terminan como cuatro métodos de un mismo servicio, y las reglas quedan adentro de esos métodos. Funciona, pero es el *Transaction Script* con un modelo anémico (§3.8): la regla R2 vive en la carga y en la modificación, dos veces. En Clean, cada historia es una clase de caso de uso y cada regla vive una sola vez, en la entidad. Si además le das a cada caso de uso su carpeta, es la rebanada vertical de [§3.9](#39-clean-con-rebanadas-verticales).

**Preguntas de juicio:**

- *Si una regla la puede verificar la entidad sola, ¿dónde va?* En la entidad. Si necesita ver a otros objetos (R3, el DNI único), va en el caso de uso, a través de un puerto.
- *Si un criterio no se puede convertir en prueba, ¿qué hago?* Volver al capítulo 1: no es un criterio, es una intención (§1.4).
- *Si el traslado me da una clase con veinte métodos, ¿está bien?* Es la señal de que la clase junta responsabilidades de varios casos de uso: es el `ClienteService` de siempre.
- *Si la historia nombra una pantalla, ¿la pantalla es una clase del núcleo?* No: es una *boundary*, un adaptador del host. El núcleo no sabe de pantallas.

**Cómo reconocerlo en tu entorno.** Buscá una regla de negocio en el código: si aparece en más de un lugar, el traslado no se hizo. Buscá una prueba por cada criterio de aceptación: si no está, el criterio no llegó al código.

**Formalización: la tabla de traslado.** Para cada historia que entra al *sprint*, antes de programar:

```text
Hoja 42 · 28/4 (ciclo 3)        Ficha de traslado de H8

Historia:        H8 Emitir recibo con impuesto
Caso de uso:     EmitirRecibo (Application) — RF6: sólo a un cliente mayorista se le emiten recibos mayoristas
Entidades:       ReciboCompra (abstracta), ReciboMinorista, ReciboMayorista (Domain)
Reglas → métodos:
  RF1, RF2       CalcularImpuesto() en cada subtipo
  RF3            validación de CodigoImportacion en ReciboMayorista
  RF4            validación del importe en ReciboCompra
  RF5            el impuesto se calcula y se guarda al emitir
Criterios → pruebas:
  EF1 a EF4      una prueba por criterio, sobre las entidades
Puertos:         IReciboRepositorio (Application) y su adaptador (Infrastructure)
ADR:             ADR-0003, la herencia en la base (§5.4)
```

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Una palabra de la historia nadie la definió (¿qué es un cliente «activo»?) | No la definís en el código. Buscás en la carpeta (P3, la tabla de traducción); si no está, la pregunta vuelve al análisis | Quien sabe del negocio; en el ejercicio, contabilidad |
| No se sabe dónde va una regla | La regla va con quien tiene los datos para cumplirla: si basta la entidad, en la entidad; si hace falta mirar a otros, en el caso de uso | El equipo, con la regla de §3.5 |
| La historia pide algo que ninguna regla dice («el cliente mayorista no puede comprar menos de…») | No se agrega: es una regla nueva, y va a la lista de reglas con su origen, para que la confirme quien la fija | Quien fija la regla |
| Un servicio empieza a tener un método por historia | Se parte en casos de uso, uno por cosa que el usuario logra | El equipo |

#### En el campo: la mesa de diseño, con la carpeta abierta

Este paso ocurre en la mesa de diseño, con la carpeta del análisis abierta en la hoja de cada historia, en la lista de reglas y en el glosario. Es donde se gana o se pierde la batalla contra el clavo ardiente: el diseñador tiene a mano lo que el análisis entendió, y lo que no está, lo pregunta.

**Qué escenario vas a encontrar** (**Opinión**): historias sin glosario a mano, reglas que se escriben dentro de una pantalla y dudas que se resuelven «como parece lógico».

**Qué preguntás:** «¿de qué hoja de la carpeta sale esto?», «¿qué clase tiene la información para cumplir esta regla?», «¿cómo se prueba este criterio?».

**Cómo ordenás lo que juntás.** Una ficha de traslado por historia, en la carpeta del diseño (`docs/diseno/traslado/`), antes de programar. El ejemplo es la de la formalización, la hoja 42. Para imprimir: F25, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**Cuando terminás: a dónde va cada ficha.** A las pruebas y al código (§3.6), que la siguen pieza por pieza.


#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Llegaste con la ficha de cada historia del ciclo, sus reglas y el glosario. → [Preparar el escenario](#preparar-el-escenario-12)
2. Sabés que trasladar es asignar responsabilidades. → [Lo esencial](#lo-esencial-15) y [Más a fondo](#más-a-fondo-asignar-responsabilidades)
3. Cada regla está con quien tiene los datos para cumplirla. → [Los casos difíciles](#los-casos-difíciles-12)
4. Lo que la carpeta no responde se pregunta, no se inventa. → [Los casos difíciles](#los-casos-difíciles-12) y [En el campo](#en-el-campo-la-mesa-de-diseño-con-la-carpeta-abierta)
5. Dejaste una ficha de traslado por historia. → [En el campo](#en-el-campo-la-mesa-de-diseño-con-la-carpeta-abierta)

### 3.6 Pruebas, dominio y casos de uso (pasos de implementación IM1 e IM2)

**De qué se trata.** Con la ficha de traslado, se construye: primero la prueba de cada criterio de aceptación, que falla, y después el código mínimo que la hace pasar, en el dominio y en los casos de uso. Se trabaja con la ficha de traslado, los criterios y el esqueleto. Lo que dejás es el núcleo del sistema funcionando y probado, que las aplicaciones del paso siguiente van a usar. Si una prueba no se puede escribir porque el criterio es vago, se vuelve al análisis: el criterio está mal escrito.

**Cómo leer el Diagrama 26.** Es la zona del diseño y el código, con los pasos IM1 e IM2 abiertos: de cada criterio a una prueba que falla, y de ahí al código que la hace pasar. La flecha punteada es la vuelta al análisis si un criterio no se puede probar.

**Diagrama 26. El diseño y el código, paso a paso: estás en las pruebas, el dominio y los casos de uso**

```mermaid
flowchart TB
    ENT(["De las carpetas del análisis<br/>y del proceso"]) --> DI1
    DI1["DI1 Decidir la arquitectura<br/>(ADR)"]
    DI2["DI2 El esqueleto"]
    DI1 --> DI2
    DI3["DI3 El traslado"]
    DI2 --> DI3
    subgraph IM12["IM1 e IM2 Pruebas, dominio y casos de uso · estás acá"]
        direction TB
        IN["La ficha de traslado:<br/>cada criterio, una prueba"] --> PF["La prueba, que falla"]
        PF --> CO["El código mínimo que la hace pasar:<br/>entidades y casos de uso"]
        CO --> ME["Mejorar el código,<br/>con las pruebas en verde"]
        ME --> OUT["El núcleo, funcionando<br/>y probado"]
    end
    DI3 --> IN
    IM4["IM4 Las aplicaciones:<br/>API y administración"]
    OUT --> IM4
    IM4 --> CAP45(["Capítulos 4 y 5:<br/>despliegue y persistencia"])
    PF -.->|"un criterio vago:<br/>volver al análisis"| ENT
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del traslado, con una ficha por historia del ciclo |
| **Qué tener listo** | La ficha de traslado, los criterios con sus ejemplos con números y el plan de pruebas, que se imprime del Anexo D (F26) |
| **A quién pedir** | Al equipo, la definición de terminado del ciclo: dice cuándo una historia está terminada |
| **Qué leer antes** | Los criterios de aceptación, uno por uno: cada uno va a ser una prueba |
| **Qué puede salir mal** | Un criterio que no se puede probar, o la tentación de escribir el código primero. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Cada criterio del ciclo tiene el nombre de su prueba |

#### Lo esencial

**El caso evidente.** El criterio E2 dice: «dado que ya existe un cliente con DNI 30111222, cuando administración intenta cargar otro con ese DNI, entonces se rechaza». Primero se escribe la prueba `Dni_repetido_se_rechaza`, que falla porque todavía no hay código. Después, en `CargarCliente`, el código mínimo que la hace pasar.

**En una línea.** Se construye **desde la prueba**: cada criterio de aceptación es una prueba automática que se escribe antes que el código que la cumple.

#### Más a fondo: TDD, el dominio y los casos de uso

**Contexto.** La tabla de traslado está. El orden que propone XP es escribir primero la prueba de cada criterio, verla fallar y recién después escribir el código que la hace pasar.

**Concepto.** TDD (*Test-Driven Development*) lo desarrolló Kent Beck a fines de los noventa, como parte de XP: escribir una prueba para la próxima porción de funcionalidad, escribir el código hasta que pase y después mejorar la estructura [114]. Pensar primero la prueba obliga a pensar primero la interfaz. Los criterios Dado / Cuando / Entonces se vuelven pruebas casi sin traducción: el *given* prepara el estado, el *when* ejecuta lo que se especifica y el *then* verifica el resultado. Es el patrón *Arrange, Act, Assert* [115].

<details>
<summary>Evidencia: TDD y del escenario a la prueba (Fowler [114] [115], Beck [113], Jeffries [104])</summary>

- Fowler [114]: *"Test-Driven Development (TDD) is a technique for building software that guides software development by writing tests. It was developed by Kent Beck in the late 1990's as part of Extreme Programming."* («el *Test-Driven Development* (TDD) es una técnica para construir software que guía el desarrollo escribiendo pruebas. La desarrolló Kent Beck a fines de los noventa, como parte de *Extreme Programming*.») Sus pasos: *"Write a test for the next bit of functionality you want to add."* («escribí una prueba para la próxima porción de funcionalidad que querés agregar.»); *"Write the functional code until the test passes."* («escribí el código funcional hasta que la prueba pase.»); *"Refactor both new and old code to make it well structured."* («refactorizá el código nuevo y el viejo para que quede bien estructurado.») Y: *"The second benefit is that thinking about the test first forces us to think about the interface to the code first."* («el segundo beneficio es que pensar primero la prueba nos obliga a pensar primero la interfaz del código.»)
- Beck, «Canon TDD» [113]: *"Test-driven development is a programming workflow."* («el *test-driven development* es un flujo de trabajo de programación.») Sus pasos: *"Write a list of the test scenarios you want to cover"* («escribí la lista de escenarios de prueba que querés cubrir»); *"Turn exactly one item on the list into an actual, concrete, runnable test"* («convertí exactamente un ítem de la lista en una prueba real, concreta y ejecutable»); *"Change the code to make the test (& all previous tests) pass (adding items to the list as you discover them)"* («cambiá el código para que pase esa prueba y todas las anteriores, agregando ítems a la lista a medida que los descubrís»); *"Optionally refactor to improve the implementation design"* («si hace falta, refactorizá para mejorar el diseño de la implementación»); *"Until the list is empty, go back to #2"* («hasta que la lista quede vacía, volvé al paso 2»).
- Jeffries [104]: *"Top XP teams practice “test-driven development”, working in very short cycles of adding a test, then making it work."* («los mejores equipos XP practican el “*test-driven development*”, en ciclos muy cortos de agregar una prueba y después hacerla funcionar.»); *"As part of presenting each desired feature, the XP Customer defines one or more automated acceptance tests to show that the feature is working."* («al presentar cada *feature* que quiere, el *XP Customer* define una o más pruebas de aceptación automáticas que muestran que la *feature* funciona.»)
- Fowler, «Given When Then» [115]: *"The given part describes the state of the world before you begin the behavior you're specifying in this scenario. You can think of it as the pre-conditions to the test."* («la parte *given* describe el estado del mundo antes de empezar el comportamiento que se especifica en el escenario. Se la puede pensar como las precondiciones de la prueba.»); *"The when section is that behavior that you're specifying."* («la sección *when* es el comportamiento que se especifica.»); *"Finally the then section describes the changes you expect due to the specified behavior."* («por último, la sección *then* describe los cambios que se esperan por ese comportamiento.»); *"Bill Wake came up with the formulation as Arrange, Act, Assert."* («Bill Wake propuso la formulación *Arrange, Act, Assert*.»)

</details>

**Análisis: E2 como prueba.** El criterio «Dado que ya existe un cliente con DNI 30111222, Cuando administración intenta cargar otro con ese DNI, Entonces se rechaza con “El DNI ya está registrado.”» se traslada así:

| Criterio | Patrón | En la prueba `CargarClienteTests.Dni_repetido_se_rechaza` |
|---|---|---|
| Dado que ya existe el DNI 30111222 | *Arrange* | Un repositorio falso en memoria y una carga previa con ese DNI |
| Cuando se intenta otra carga | *Act* | `CargarCliente.EjecutarAsync` con ese DNI |
| Entonces se rechaza con el mensaje | *Assert* | Se espera `ReglaDeNegocioException`. El mensaje «El DNI ya está registrado.» lo arma el caso de uso; la prueba de abajo no lo compara, y se le podría agregar |

El código de esa prueba, y el del núcleo que la hace pasar, es el que sigue.

**Domain.** La entidad protege sus propias reglas: no hay forma de crear un `Cliente` inválido.

```csharp
namespace Distribuidora.Domain;

public sealed class Cliente
{
    public int Id { get; private set; }
    public string Dni { get; private set; }
    public string Nombre { get; private set; }
    public string? Telefono { get; private set; }
    public string? Email { get; private set; }
    public bool Activo { get; private set; } = true;

    public Cliente(string dni, string nombre, string? telefono, string? email)
    {
        Dni = ValidarDni(dni);            // R1
        Nombre = ValidarNombre(nombre);   // R2
        Telefono = telefono;
        Email = email;
    }

    public void Modificar(string nombre, string? telefono, string? email)
    {
        if (!Activo)                                                       // R5
            throw new ReglaDeNegocioException("Un cliente dado de baja no se puede modificar.");
        Nombre = ValidarNombre(nombre);                                    // R2
        Telefono = telefono;
        Email = email;
    }

    public void DarDeBaja() => Activo = false;                             // R4: baja lógica

    private static string ValidarDni(string dni) =>
        dni is { Length: 7 or 8 } && dni.All(char.IsAsciiDigit)
            ? dni
            : throw new ReglaDeNegocioException("El DNI debe tener 7 u 8 dígitos.");

    private static string ValidarNombre(string nombre) =>
        string.IsNullOrWhiteSpace(nombre)
            ? throw new ReglaDeNegocioException("El nombre es obligatorio.")
            : nombre.Trim();
}

public sealed class ReglaDeNegocioException(string mensaje) : Exception(mensaje);
```

**Application.** Define el puerto que necesita y un caso de uso por clase. No sabe nada de EF Core, de HTTP ni de Blazor.

```csharp
namespace Distribuidora.Application;

// Puerto: lo define Application y lo implementa Infrastructure (qué es un puerto: §3.1)
public interface IClienteRepositorio
{
    Task<bool> ExisteDniAsync(string dni, CancellationToken ct);
    Task<Cliente?> ObtenerAsync(int id, CancellationToken ct);
    Task<IReadOnlyList<Cliente>> ListarActivosAsync(CancellationToken ct);
    Task AgregarAsync(Cliente cliente, CancellationToken ct);
    Task ActualizarAsync(Cliente cliente, CancellationToken ct);
}

public sealed record CargarClienteComando(string Dni, string Nombre, string? Telefono, string? Email);
public sealed record ClienteDto(int Id, string Dni, string Nombre, string? Telefono, string? Email);

// CU-01 Cargar un cliente nuevo
public sealed class CargarCliente(IClienteRepositorio repo)
{
    public async Task<int> EjecutarAsync(CargarClienteComando cmd, CancellationToken ct = default)
    {
        // Paso 2: R1 y R2 las valida la entidad al construirse
        var cliente = new Cliente(cmd.Dni, cmd.Nombre, cmd.Telefono, cmd.Email);

        // Paso 3: R3 necesita mirar a los demás clientes, así que la verifica el caso de uso
        if (await repo.ExisteDniAsync(cliente.Dni, ct))
            throw new ReglaDeNegocioException("El DNI ya está registrado.");

        await repo.AgregarAsync(cliente, ct);   // paso 4
        return cliente.Id;                      // paso 5: el host arma la confirmación
    }
}

// H3 Dar de baja a un cliente
public sealed class DarDeBajaCliente(IClienteRepositorio repo)
{
    public async Task<bool> EjecutarAsync(int id, CancellationToken ct = default)
    {
        var cliente = await repo.ObtenerAsync(id, ct);
        if (cliente is null) return false;

        cliente.DarDeBaja();                    // R4 vive en la entidad
        await repo.ActualizarAsync(cliente, ct);
        return true;
    }
}

// H4 Ver la lista de clientes
public sealed class ListarClientes(IClienteRepositorio repo)
{
    public async Task<IReadOnlyList<ClienteDto>> EjecutarAsync(CancellationToken ct = default) =>
        (await repo.ListarActivosAsync(ct))
            .Select(u => new ClienteDto(u.Id, u.Dni, u.Nombre, u.Telefono, u.Email))
            .ToList();
}

public static class RegistroAplicacion
{
    public static IServiceCollection AddAplicacion(this IServiceCollection services) =>
        services.AddScoped<CargarCliente>()
                .AddScoped<DarDeBajaCliente>()
                .AddScoped<ListarClientes>();
}
```

**Infrastructure.** Implementa el puerto con EF Core.

El repositorio usa una fábrica de `DbContext`, por una razón que viene de Blazor. En Blazor del lado servidor, *"scoped service registrations can be problematic because the instance is shared across components within the user's circuit"* («registrar servicios como *scoped* puede traer problemas, porque la instancia se comparte entre los componentes del *circuit* del usuario»). Microsoft recomienda *"inject a factory and make a new instance per operation"* («inyectar una *factory* y crear una instancia nueva por operación») cuando varios hilos pueden usar el mismo código [37]. Con la fábrica, el mismo repositorio sirve para los dos hosts.

```csharp
namespace Distribuidora.Infrastructure;

public sealed class AppDbContext(DbContextOptions<AppDbContext> options) : DbContext(options)
{
    public DbSet<Cliente> Clientes => Set<Cliente>();

    protected override void OnModelCreating(ModelBuilder modelBuilder) =>
        modelBuilder.Entity<Cliente>(e =>
        {
            e.Property(u => u.Dni).HasMaxLength(8);
            e.HasIndex(u => u.Dni).IsUnique();   // R3 también en la base: cubre dos cargas simultáneas
            e.Property(u => u.Nombre).HasMaxLength(100);
        });
}

// Cada operación abre y cierra su propio DbContext
public sealed class ClienteRepositorio(IDbContextFactory<AppDbContext> fabrica) : IClienteRepositorio
{
    public async Task<bool> ExisteDniAsync(string dni, CancellationToken ct)
    {
        await using var db = await fabrica.CreateDbContextAsync(ct);
        return await db.Clientes.AnyAsync(u => u.Dni == dni, ct);
    }

    public async Task<Cliente?> ObtenerAsync(int id, CancellationToken ct)
    {
        await using var db = await fabrica.CreateDbContextAsync(ct);
        return await db.Clientes.FindAsync(new object[] { id }, ct);
    }

    public async Task<IReadOnlyList<Cliente>> ListarActivosAsync(CancellationToken ct)
    {
        await using var db = await fabrica.CreateDbContextAsync(ct);
        return await db.Clientes.AsNoTracking()
            .Where(u => u.Activo)
            .OrderBy(u => u.Nombre)
            .ToListAsync(ct);
    }

    public async Task AgregarAsync(Cliente cliente, CancellationToken ct)
    {
        await using var db = await fabrica.CreateDbContextAsync(ct);
        db.Clientes.Add(cliente);
        await db.SaveChangesAsync(ct);
    }

    public async Task ActualizarAsync(Cliente cliente, CancellationToken ct)
    {
        await using var db = await fabrica.CreateDbContextAsync(ct);
        db.Clientes.Update(cliente);
        await db.SaveChangesAsync(ct);
    }
}

public static class RegistroInfraestructura
{
    public static IServiceCollection AddInfraestructura(this IServiceCollection services, string conexion)
    {
        services.AddDbContextFactory<AppDbContext>(o => o.UseSqlServer(conexion));
        services.AddScoped<IClienteRepositorio, ClienteRepositorio>();
        return services;
    }
}
```

**Pruebas.** Cada criterio de aceptación termina en una prueba, y ninguna necesita levantar un host:

- E3 prueba la entidad sola.
- E2 prueba el caso de uso con un repositorio falso en memoria, sin base.

```csharp
public class ClienteTests
{
    [Fact]   // E3 → R1
    public void Dni_con_letras_se_rechaza() =>
        Assert.Throws<ReglaDeNegocioException>(() => new Cliente("30A11222", "Ana", null, null));
}

public class CargarClienteTests
{
    [Fact]   // E2 → R3
    public async Task Dni_repetido_se_rechaza()
    {
        var carga = new CargarCliente(new RepositorioEnMemoria());   // falso: guarda en una lista
        await carga.EjecutarAsync(new("30111222", "Ana", null, null));

        await Assert.ThrowsAsync<ReglaDeNegocioException>(() =>
            carga.EjecutarAsync(new("30111222", "Otra", null, null)));
    }
}
```

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Un criterio no se puede probar («que sea fácil de usar») | No se inventa una prueba: el criterio vuelve al análisis para que tenga un ejemplo con números | Quien sabe del negocio |
| La prueba necesita la base de datos | Se prueba el núcleo con un repositorio falso, en memoria; la base se prueba aparte, con pruebas de integración contra una base de prueba; este documento no las desarrolla | El equipo |
| Hay apuro y se escribe el código sin prueba | No cumple la definición de terminado: no cuenta como terminado | La definición de terminado del ciclo |
| Una prueba pasa, pero el criterio decía otra cosa | La prueba se corrige contra el criterio, no al revés | El criterio, que aprobó el cliente |

#### En el campo: el repositorio y la integración

Este paso ocurre en el repositorio, ciclo de prueba en ciclo de prueba, e integrando el código en la rama principal varias veces por día.

**Qué escenario vas a encontrar** (**Opinión**): pruebas escritas al final, «si queda tiempo»; criterios que nadie tradujo a pruebas; y reglas probadas a través de la pantalla, lento y frágil.

**Qué preguntás:** «¿qué criterio prueba esta prueba?», «¿falló antes de escribir el código?», «¿se puede probar sin la base?».

**Cómo ordenás lo que juntás.** Un plan de pruebas por historia, en la carpeta del diseño, que dice qué prueba cumple cada criterio (hipotético):

```text
Hoja 39 · 1/4                 Plan de pruebas de H1 (ciclo 1)

E1  carga válida, Ana queda activa       → una prueba de CargarCliente
E2  DNI repetido, se rechaza (R3)        → Dni_repetido_se_rechaza
E3  DNI con letras, se rechaza (R1)      → Dni_con_letras_se_rechaza
E4  nombre vacío, se rechaza (R2)        → una prueba de la entidad Cliente
Orden: primero fallan; después, el código mínimo que las hace pasar
```

Para imprimir: F26, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**Cuando terminás: a dónde va el núcleo.** A las aplicaciones (§3.7), que lo usan, y a la persistencia (capítulo 5), que afina el mapeo, las relaciones, la herencia, las consultas y las migraciones del repositorio sobre EF Core.


#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Cada criterio tiene el nombre de su prueba. → [Preparar el escenario](#preparar-el-escenario-13)
2. Escribiste primero la prueba, que falló, y después el código. → [Lo esencial](#lo-esencial-16) y [Más a fondo](#más-a-fondo-tdd-el-dominio-y-los-casos-de-uso)
3. Probaste el núcleo sin la base de datos. → [Los casos difíciles](#los-casos-difíciles-13)
4. Lo que no tiene prueba no cuenta como terminado. → [Los casos difíciles](#los-casos-difíciles-13)
5. Dejaste el plan de pruebas y el núcleo en verde. → [En el campo](#en-el-campo-el-repositorio-y-la-integración)

### 3.7 Los hosts: API REST y Blazor (paso de implementación IM4)

**De qué se trata.** El núcleo funciona, pero nadie lo usa todavía. Este paso construye las aplicaciones que lo usan: una API, para otros programas, y la herramienta de administración, para las personas. Las dos comparten el mismo núcleo; sólo cambia el adaptador de entrada. Se trabaja con el núcleo probado y con las historias del ciclo. Lo que dejás es lo construido, usable de punta a punta, que se muestra en la revisión del ciclo (§2.3). Cómo se despliegan las dos aplicaciones lo decide el capítulo 4.

**Cómo leer el Diagrama 27.** Es la zona del diseño y el código, con el paso IM4 abierto: el mismo núcleo, con dos adaptadores de entrada. La flecha punteada lleva lo construido a la revisión del ciclo.

**Diagrama 27. El diseño y el código, paso a paso: estás en las aplicaciones**

```mermaid
flowchart TB
    ENT(["De las carpetas del análisis<br/>y del proceso"]) --> DI1
    DI1["DI1 Decidir la arquitectura<br/>(ADR)"]
    DI2["DI2 El esqueleto"]
    DI1 --> DI2
    DI3["DI3 El traslado"]
    DI2 --> DI3
    IM12["IM1 e IM2 Pruebas,<br/>dominio y casos de uso"]
    DI3 --> IM12
    subgraph IM4["IM4 Las aplicaciones: API y administración · estás acá"]
        direction TB
        IN["El núcleo, probado"] --> API["La API REST:<br/>para otros programas"]
        IN --> WEB["La herramienta de administración<br/>(Blazor): para las personas"]
        API --> OUT["Lo construido, usable<br/>de punta a punta"]
        WEB --> OUT
    end
    IM12 --> IN
    OUT --> CAP45(["Capítulos 4 y 5:<br/>despliegue y persistencia"])
    OUT -.->|"se muestra en la revisión (§2.3)"| ENT
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | De las pruebas, con el núcleo funcionando |
| **Qué tener listo** | El núcleo, las historias del ciclo con sus criterios y la política de acceso de administración (R6) |
| **A quién pedir** | A administración, quince minutos para probar la pantalla antes de la revisión |
| **Qué leer antes** | El ADR-0001 y el ADR-0004 abierto: dicen qué comparten las dos aplicaciones y qué queda por decidir |
| **Qué puede salir mal** | Que una regla se escriba en la pantalla o en el *endpoint* en lugar del núcleo. Está en «Los casos difíciles» |
| **Cuándo estás listo** | Cada historia del ciclo se puede hacer de punta a punta, desde la pantalla o la API |

#### Lo esencial

**El caso evidente.** Administración carga a Ana desde la pantalla de la herramienta, y otro programa podría hacer lo mismo con `POST /api/v1/clientes`. Por detrás, los dos llaman al mismo caso de uso, `CargarCliente`, con las mismas reglas.

**En una línea.** Las **aplicaciones** (*hosts*) son adaptadores de entrada: reciben el pedido y llaman al núcleo, sin reglas propias.

#### Más a fondo: la API y Blazor sobre el mismo núcleo

**Contexto.** El núcleo funciona y está probado. Falta que alguien lo use: la herramienta de administración y, más adelante, el portal de los clientes. Los dos hosts comparten el núcleo; sólo cambia el adaptador de entrada.

#### API REST

El host traduce HTTP a comandos y resultados a respuestas HTTP. No contiene reglas.

```csharp
// Distribuidora.Api/Program.cs
using Distribuidora.Application;
using Distribuidora.Domain;
using Distribuidora.Infrastructure;

var builder = WebApplication.CreateBuilder(args);

// Composition root: el único lugar del host que conoce a Infrastructure
builder.Services.AddAplicacion();
builder.Services.AddInfraestructura(builder.Configuration.GetConnectionString("Clientes")!);

var app = builder.Build();

var clientes = app.MapGroup("/api/v1/clientes")
                  .RequireAuthorization("Administrador");   // R6 (autenticación y política omitidas)

clientes.MapGet("/", async (ListarClientes cu, CancellationToken ct) =>
    Results.Ok(await cu.EjecutarAsync(ct)));

clientes.MapPost("/", async (CargarClienteComando cmd, CargarCliente cu, CancellationToken ct) =>
{
    try
    {
        var id = await cu.EjecutarAsync(cmd, ct);
        return Results.Created($"/api/v1/clientes/{id}", new { id });       // E1
    }
    catch (ReglaDeNegocioException ex)                                        // E2, E3, E4
    {
        return Results.UnprocessableEntity(new { error = ex.Message });
    }
});

clientes.MapDelete("/{id:int}", async (int id, DarDeBajaCliente cu, CancellationToken ct) =>
    await cu.EjecutarAsync(id, ct) ? Results.NoContent() : Results.NotFound());

app.Run();
```

**Diagrama 28. Recorrido de la carga de un cliente por las capas**

```mermaid
sequenceDiagram
    participant CLI as Cliente HTTP
    participant EP as Endpoint POST (Api)
    participant CU as CargarCliente (Application)
    participant U as Cliente (Domain)
    participant REP as ClienteRepositorio (Infrastructure)
    participant DB as Base
    CLI->>EP: POST /api/v1/clientes (dni, nombre…)
    EP->>CU: EjecutarAsync(comando)
    CU->>U: new Cliente(...) valida R1 y R2
    CU->>REP: ExisteDniAsync(dni) para R3
    REP->>DB: SELECT
    CU->>REP: AgregarAsync(cliente)
    REP->>DB: INSERT
    CU-->>EP: id
    EP-->>CLI: 201 Created
```

Martin describe el recorrido así: *"It begins in the controller, moves through the use case, and then winds up executing in the presenter."* («empieza en el *controller*, pasa por el *use case* y termina ejecutándose en el *presenter*.») [28] En su esquema, el caso de uso entrega el resultado a un presentador por un puerto de salida. Acá se simplifica: el caso de uso devuelve un valor, y el endpoint hace de controlador y de presentador a la vez.

#### Blazor Interactive Server

`Program.cs` registra lo mismo que la API, más lo propio de Blazor:

```csharp
// Distribuidora.Web/Program.cs
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddRazorComponents().AddInteractiveServerComponents();

// Composition root: las mismas dos líneas que en la API
builder.Services.AddAplicacion();
builder.Services.AddInfraestructura(builder.Configuration.GetConnectionString("Clientes")!);

var app = builder.Build();
app.UseAntiforgery();
app.MapStaticAssets();
app.MapRazorComponents<App>().AddInteractiveServerRenderMode();
app.Run();
```

El componente hace el mismo trabajo que el endpoint: arma el comando, llama al caso de uso y muestra el resultado o el mensaje de la regla.

```razor
@* Distribuidora.Web/Components/Pages/Clientes.razor *@
@page "/clientes"
@rendermode InteractiveServer
@using Distribuidora.Application
@using Distribuidora.Domain
@inject ListarClientes Listar
@inject CargarCliente Carga
@inject DarDeBajaCliente Baja
@* R6: @attribute [Authorize(Policy = "Administrador")] (configuración omitida) *@

<h3>Clientes</h3>

<EditForm Model="nuevo" OnValidSubmit="DarDeAltaAsync">
    <InputText @bind-Value="nuevo.Dni" placeholder="DNI" />
    <InputText @bind-Value="nuevo.Nombre" placeholder="Nombre" />
    <InputText @bind-Value="nuevo.Telefono" placeholder="Teléfono" />
    <InputText @bind-Value="nuevo.Email" placeholder="Email" />
    <button type="submit">Cargar cliente</button>
</EditForm>

@if (error is not null)
{
    <p class="error">@error</p>   @* E2, E3, E4: el mensaje viene de la regla *@
}

<ul>
    @foreach (var u in clientes)
    {
        <li>
            @u.Dni · @u.Nombre
            <button @onclick="() => DarDeBajaAsync(u.Id)">Dar de baja</button>
        </li>
    }
</ul>

@code {
    private sealed class Formulario
    {
        public string Dni { get; set; } = "";
        public string Nombre { get; set; } = "";
        public string? Telefono { get; set; }
        public string? Email { get; set; }
    }

    private Formulario nuevo = new();
    private IReadOnlyList<ClienteDto> clientes = [];
    private string? error;

    protected override async Task OnInitializedAsync() =>
        clientes = await Listar.EjecutarAsync();

    private async Task DarDeAltaAsync()
    {
        try
        {
            await Carga.EjecutarAsync(new CargarClienteComando(
                nuevo.Dni, nuevo.Nombre, nuevo.Telefono, nuevo.Email));
            nuevo = new();
            error = null;
            clientes = await Listar.EjecutarAsync();
        }
        catch (ReglaDeNegocioException ex)
        {
            error = ex.Message;
        }
    }

    private async Task DarDeBajaAsync(int id)
    {
        await Baja.EjecutarAsync(id);
        clientes = await Listar.EjecutarAsync();
    }
}
```

**Opinión:** se puede sumar validación en el formulario para avisar antes, por ejemplo con DataAnnotations. Pero la regla que manda sigue en la entidad: si alguien llama al caso de uso desde otro lado, la regla se cumple igual.

#### Qué muestra el ejemplo

- **Mismas capas, dos hosts.** Entre la API y Blazor sólo cambia el adaptador de entrada: un endpoint o un componente. Las reglas y los casos de uso son los mismos.
- **Tal como está, es el esquema A de §4.3.** Los dos hosts referencian Application e Infrastructure y comparten la base. Si fueran un solo host, sería la opción C de §4.7.
- **Para pasar al esquema B,** el host Blazor deja de referenciar Application e Infrastructure y consume la API:

```csharp
// Esquema B: el componente inyecta este cliente en lugar de los casos de uso
public sealed class ClientesApi(HttpClient http)
{
    public async Task<IReadOnlyList<ClienteDto>> ListarAsync() =>
        await http.GetFromJsonAsync<List<ClienteDto>>("api/v1/clientes") ?? new List<ClienteDto>();
}
```

  Las reglas y la base quedan sólo detrás de la API. `ClienteDto` pasa a ser parte del contrato entre los dos: se mueve a un proyecto de contratos compartido o se duplica del lado de la vista. Desde ese momento rige lo de §4.5.2.

---

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Una regla aparece en la pantalla («el DNI no puede tener letras») | Se saca de ahí: la regla vive en el núcleo, y la pantalla sólo muestra el mensaje | La regla de dependencias |
| Administración pide un cambio en la pantalla al probarla | Va a la lista de trabajo, con su origen; no se hace en el momento | La gerente, que ordena la lista |
| Alguien sin permiso podría cargar clientes | La política de acceso (R6) se aplica en el borde, en cada aplicación, con la cuenta de usuario de quien entra | La regla R6 |

#### En el campo: la prueba con quien la va a usar

Este paso ocurre en el repositorio y, antes de la revisión, frente a quien va a usar la herramienta: quince minutos con administración, cargando un cliente de verdad.

**Qué preguntás:** «¿podés cargar a este cliente sin ayuda?», «¿el mensaje del error dice qué pasó?», «¿falta algo para tu trabajo de todos los días?». Lo que falta va a la lista, no a la pantalla.

**Cuando terminás: a dónde va lo construido.** A la revisión del ciclo (§2.3), y al capítulo 4, que decide cómo se despliegan las dos aplicaciones.


#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés que las aplicaciones son adaptadores, sin reglas propias. → [Lo esencial](#lo-esencial-17)
2. La API y la herramienta de administración usan el mismo núcleo. → [Más a fondo](#más-a-fondo-la-api-y-blazor-sobre-el-mismo-núcleo)
3. Las reglas no están en la pantalla. → [Los casos difíciles](#los-casos-difíciles-14)
4. Probaste con quien la va a usar antes de la revisión. → [En el campo](#en-el-campo-la-prueba-con-quien-la-va-a-usar)

### 3.8 Si venís del esquema entidad–DAO–servicio–controlador

**De qué se trata.** Es un puente para quien ya programa con el esquema clásico de capas: entidad, DAO, servicio y controlador. No es un paso: muestra a dónde va cada pieza conocida en Clean Architecture y por qué cambia el sentido de las dependencias, con la misma carga de un cliente escrita en los dos esquemas.

#### Lo esencial

**En una línea.** Las piezas son casi las mismas; lo que cambia es **hacia dónde apuntan las dependencias**: en Clean, el núcleo define las interfaces y la base las cumple.

#### Más a fondo: pieza por pieza

Esta sección es para quien viene de organizar el código en entidad, DAO, servicio y controlador, con entidades que son objetos planos mapeados a tablas. Muestra cómo se llama ese esquema, qué cambia de fondo y a dónde va cada pieza en las capas de §3.

#### Cómo se llama el esquema de origen

**No es cliente-servidor.** Cliente-servidor describe cómo se reparte el sistema entre dos aplicaciones: *"Segregates the system into two applications, where the client makes requests to the server."* («separa el sistema en dos aplicaciones, donde el *client* le hace pedidos al *server*.») [75] El esquema entidad–DAO–servicio–controlador organiza el código **dentro** de la aplicación servidor.

*Ejemplo en el ABM:* el navegador (cliente) que le pide páginas al servidor web, o la app móvil que le pide datos a la API.

**Es una arquitectura en capas** (*layered*, *N-Layer*):

- *"Layered architecture focuses on the grouping of related functionality within an application into distinct layers that are stacked vertically on top of each other."* («la *layered architecture* agrupa la funcionalidad relacionada de una aplicación en *layers* distintas, apiladas una sobre otra.») [75]
  - *Ejemplo en el ABM:* en el esquema clásico de §3.8, `ClientesController` es la presentación, `ClienteService` el negocio y `ClienteDao` los datos.
- En .NET se la describe con tres capas: *"These layers are frequently abbreviated as UI, BLL (Business Logic Layer), and DAL (Data Access Layer)."* («estas *layers* suelen abreviarse UI, BLL (*Business Logic Layer*) y DAL (*Data Access Layer*).») [2]
- En Java, Spring les pone nombre a los mismos papeles: *"`@Repository`, `@Service`, and `@Controller` are specializations of `@Component` for more specific use cases (in the persistence, service, and presentation layers, respectively)."* («`@Repository`, `@Service` y `@Controller` son especializaciones de `@Component` para usos más específicos (en las *persistence*, *service* y *presentation layers*, respectivamente).») Y sobre el primero: *"The `@Repository` annotation is a marker for any class that fulfills the role or stereotype of a repository (also known as Data Access Object or DAO)."* («la anotación `@Repository` marca a cualquier clase que cumple el papel o el *stereotype* de un *repository* (también llamado *Data Access Object* o DAO).») [84]

**Capas no es lo mismo que niveles** (*tiers*): *"Layers represent logical separation within the application. In the event that application logic is physically distributed to separate servers or processes, these separate physical deployment targets are referred to as *tiers*."* («las *layers* son una separación lógica dentro de la aplicación. Si la lógica se distribuye físicamente en servidores o procesos separados, esos destinos de despliegue físicos se llaman *tiers*.») [2] Por eso «tres capas» y «tres niveles» no son sinónimos: un sistema puede tener tres capas y correr en un solo proceso.

*Ejemplo en el ABM:* `Distribuidora.Web`, con Domain, Application e Infrastructure compiladas adentro, corre en un solo proceso: tres capas, un nivel. El navegador, el servidor web y el servidor de la base en máquinas distintas son tres niveles.

**La entidad del esquema clásico es un POJO.** El término lo acuñaron Martin Fowler, Rebecca Parsons y Josh MacKenzie: *"The term was coined while Rebecca Parsons, Josh MacKenzie and I were preparing for a talk at a conference in September 2000."* («el término se acuñó mientras Rebecca Parsons, Josh MacKenzie y yo preparábamos una charla para una conferencia, en septiembre de 2000.») El motivo: *"We wondered why people were so against using regular objects in their systems and concluded that it was because simple objects lacked a fancy name. So we gave them one, and it's caught on very nicely."* («nos preguntamos por qué la gente se resistía tanto a usar objetos comunes en sus sistemas, y concluimos que era porque a los objetos simples les faltaba un nombre vistoso. Así que les dimos uno, y prendió muy bien.») [77] En C#, una clase con propiedades `{ get; set; }` cumple el mismo papel.

*Ejemplo en el ABM:* la clase `Cliente` de §3.8, con sus propiedades `{ get; set; }` y sin reglas.

**La forma de organizar la lógica tiene nombre en Fowler.** Cuando la entidad sólo lleva datos y el servicio tiene todas las reglas, Fowler lo llama *Anemic Domain Model* [78]:

- las entidades son *"little more than bags of getters and setters"* («poco más que bolsas de *getters* y *setters*»), y *"there is hardly any behavior on these objects"* («casi no hay comportamiento en estos objetos»);
- *"Instead there are a set of service objects which capture all the domain logic, carrying out all the computation and updating the model objects with the results."* («en cambio, hay un conjunto de *service objects* que concentran toda la lógica del dominio, hacen todos los cálculos y actualizan los objetos del modelo con los resultados.»);
- para él es *"really just a procedural style design"* («en realidad, un diseño de estilo procedural»).

El estilo procedural también tiene su patrón, el *Transaction Script*: *"Organizes business logic by procedures where each procedure handles a single request from the presentation."* («organiza la lógica de negocio en procedimientos, cada uno de los cuales atiende un solo pedido de la presentación.») [79] Su alternativa es el *Domain Model*: *"An object model of the domain that incorporates both behavior and data."* («un modelo de objetos del dominio que incorpora comportamiento y datos.») [80]

*Ejemplo en el ABM:* `ClienteService.Cargar` de §3.8 es un *Transaction Script*: un procedimiento por pedido, con todas las reglas adentro. El `Cliente` de §3.6, con su constructor que valida, es un *Domain Model*.

**Opinión:** un DAO con una clase por tabla se parece al *Table Data Gateway* de Fowler: *"An object that acts as a gateway to a database table. One instance handles all the rows in the table."* («un objeto que funciona como puerta de entrada a una tabla de la base. Una instancia maneja todas las filas de la tabla.») [83]

*Ejemplo en el ABM:* `ClienteDao` de §3.8: una clase para la tabla `Clientes`, que maneja todas sus filas.

#### Lo que cambia de fondo: hacia dónde apuntan las dependencias

**En capas, las dependencias van de arriba hacia abajo:** *"the UI layer depends on the BLL, which depends on the DAL."* («la *UI layer* depende de la BLL, que depende de la DAL.») [2] El costo que señala Microsoft:

- *"This means that the BLL, which usually holds the most important logic in the application, is dependent on data access implementation details (and often on the existence of a database)."* («esto significa que la BLL, que suele tener la lógica más importante de la aplicación, depende de detalles de implementación del acceso a datos (y muchas veces, de que exista una base).»)
- *"Testing business logic in such an architecture is often difficult, requiring a test database."* («probar la lógica de negocio en una arquitectura así suele ser difícil, y requiere una base de prueba.») [2]

**En Clean, esa dependencia se invierte:** *"Instead of having business logic depend on data access or other infrastructure concerns, this dependency is inverted: infrastructure and implementation details depend on the Application Core."* («en lugar de que la lógica de negocio dependa del acceso a datos o de otras cuestiones de infraestructura, esa dependencia se invierte: la infraestructura y los detalles de implementación dependen del *Application Core*.») [2] Inyectar el DAO con un contenedor no alcanza para esto: la diferencia entre inyección e inversión está en [§3.1](#31-hexagonal-onion-y-clean-y-qué-es-un-puerto). Es el principio de inversión de dependencias: *"The direction of dependency within the application should be in the direction of abstraction, not implementation details."* («la dirección de las dependencias dentro de la aplicación debería ir hacia la abstracción, no hacia los detalles de implementación.») [76]

**Diagrama 29. Las dependencias en los dos esquemas**

```mermaid
flowchart LR
    subgraph CL["Esquema en capas (N-Layer)"]
        direction TB
        C["Controlador"] --> S["Servicio (BLL)<br/>todas las reglas"]
        S --> D["DAO (DAL)"]
        D --> DB1[("Base")]
        E1["Entidad (POJO)<br/>getters y setters"]
        C -.-> E1
        S -.-> E1
        D -.-> E1
    end
    subgraph CA["Clean Architecture"]
        direction TB
        H["Host: endpoint o componente"] --> A["Application<br/>casos de uso + puertos"]
        A --> DO["Domain<br/>entidades con sus reglas"]
        I["Infrastructure<br/>repositorio + EF Core"] --> A
        I --> DB2[("Base")]
    end
```

En el esquema en capas, todo termina apuntando a la base. En Clean, todo apunta a Domain, y la base queda en el borde, detrás de Infrastructure.

#### A dónde va cada pieza

**Diagrama 30. Cada pieza del esquema clásico y su lugar en Clean**

```mermaid
flowchart LR
    subgraph CL["Esquema en capas"]
        P["Entidad (POJO)<br/>datos + anotaciones del ORM"]
        DAO["DAO"]
        SV["Servicio"]
        CT["Controlador"]
    end
    subgraph CA["Clean Architecture (§3)"]
        EN["Domain: Cliente<br/>con R1, R2, R4 y R5"]
        MAP["Infrastructure: mapeo<br/>con Fluent API"]
        PU["Application: puerto<br/>IClienteRepositorio"]
        RE["Infrastructure:<br/>ClienteRepositorio"]
        CU["Application: caso de uso<br/>CargarCliente, con R3"]
        EP["Host: endpoint<br/>+ CargarClienteComando"]
    end
    P -->|"datos y reglas"| EN
    P -->|"anotaciones"| MAP
    DAO -->|"la interfaz"| PU
    DAO -->|"la implementación"| RE
    SV -->|"reglas de una sola entidad"| EN
    SV -->|"orquestación y R3"| CU
    CT --> EP
```

| Esquema en capas | Qué hacía | En Clean (§3) | Cómo se piensa ahora |
|---|---|---|---|
| Entidad (POJO) con *getters*, *setters* y anotaciones del ORM | Representaba una fila | `Cliente` en Domain, con constructor que valida y métodos (§3.6) | Protege sus reglas: no se puede crear un `Cliente` inválido. El mapeo sale de la clase y va a Infrastructure, con la Fluent API (§5.1) |
| DAO | Leía y escribía una tabla | Se parte en dos: el puerto `IClienteRepositorio` en Application y la clase `ClienteRepositorio` en Infrastructure | La interfaz la define quien la usa, el caso de uso, no la base. Se piensa por agregado, no por tabla |
| Servicio (BLL) | Tenía todas las reglas, más la orquestación | Las reglas de una sola entidad bajan a Domain. El caso de uso (`CargarCliente`) queda delgado: orquesta y verifica lo que la entidad sola no puede ver (R3) | El servicio deja de ser el dueño de las reglas |
| Controlador | Traducía HTTP y llamaba al servicio | Endpoint del host (§3.7) o componente Blazor (§3.7) | Casi igual: traduce y no tiene reglas. Recibe un comando, no la entidad |
| DTO, si lo había | Transportaba datos | `CargarClienteComando` y `ClienteDto`, en Application | Es lo único que cruza las fronteras |
| Arranque del contenedor de dependencias | Armaba los objetos | *Composition root* en `Program.cs` (§3.4) | Es el único lugar que conoce a Infrastructure |

Las ideas que sostienen la tabla:

- **La entidad deja de ser una fila.** Microsoft: *"Domain entities must implement behavior in addition to implementing data attributes."* («las *domain entities* tienen que implementar comportamiento, además de atributos de datos.»); *"A domain model entity implements behaviors through methods, that is, it's not an 'anemic' model."* («una *domain model entity* implementa comportamientos con métodos; es decir, no es un modelo “anemic”.») [85] Y no depende de cómo se guarda. Es la *persistence ignorance*: *"Persistence ignorance (PI) refers to types that need to be persisted, but whose code is unaffected by the choice of persistence technology."* («la *Persistence ignorance (PI)* se refiere a tipos que hay que persistir, pero cuyo código no cambia según la tecnología de persistencia que se elija.») [76]
- **Un matiz de Martin:** *"An entity can be an object with methods, or it can be a set of data structures and functions."* («una *entity* puede ser un objeto con métodos, o un conjunto de estructuras de datos y funciones.») [28] **Opinión:** Clean no prohíbe que los datos y las funciones estén separados. Lo que exige es que las reglas de la empresa estén en el círculo de adentro, no en el servicio que llama a la base.
- **El servicio se adelgaza.** Fowler cita a Evans sobre la capa de aplicación: *"This layer is kept thin. It does not contain business rules or knowledge, but only coordinates tasks and delegates work to collaborations of domain objects in the next layer down."* («esta *layer* se mantiene delgada. No contiene reglas ni conocimiento del negocio: sólo coordina tareas y delega el trabajo en colaboraciones de *domain objects* de la capa de abajo.») [78] La capa de servicios sigue existiendo, con otra función: *"Defines an application's boundary with a layer of services that establishes a set of available operations and coordinates the application's response in each operation."* («define el límite de la aplicación con una capa de servicios que establece las operaciones disponibles y coordina la respuesta de la aplicación en cada una.») [81]
- **El DAO pasa a ser un repositorio por agregado.** El *Repository* *"Mediates between the domain and data mapping layers using a collection-like interface for accessing domain objects."* («media entre el dominio y las capas de *data mapping* con una interfaz parecida a una colección, para acceder a los *domain objects*.») [82] Microsoft marca la diferencia con el DAL clásico:
  - *"A typical DAL object directly performs data access and persistence operations against storage, often at the level of a single table and row."* («un objeto DAL típico hace el acceso a datos y la persistencia directamente contra el almacenamiento, muchas veces al nivel de una sola tabla y fila.»)
  - *"For each aggregate or aggregate root, you should create one repository class."* («por cada *aggregate* o *aggregate root*, conviene crear una clase *repository*.») [86]
  - Spring, en cambio, usa «repositorio» y «DAO» como sinónimos [84]. El nombre es el mismo, pero la idea de DDD es otra: por agregado y con forma de colección.
- **Lo que cruza las fronteras son estructuras simples:** *"Typically the data that crosses the boundaries is simple data structures."* («normalmente, los datos que cruzan los límites son estructuras de datos simples.»); *"We don’t want to cheat and pass Entities or Database rows."* («no queremos hacer trampa y pasar *Entities* ni filas de la base.») [28] Por eso el controlador recibe un comando y no la entidad.

#### La misma carga de un cliente, en los dos esquemas

*Código ilustrativo, no se compiló. Es la carga de un cliente de §3.6 escrita como en el esquema en capas, para comparar línea por línea.*

```csharp
// Entidad: una fila con getters y setters, anotada para el ORM
[Table("Clientes")]
public class Cliente
{
    [Key] public int Id { get; set; }
    [MaxLength(8)] public string Dni { get; set; } = "";
    public string Nombre { get; set; } = "";
    public string? Telefono { get; set; }
    public string? Email { get; set; }
    public bool Activo { get; set; } = true;
}

// DAO: las operaciones sobre la tabla
public class ClienteDao(AppDbContext db)
{
    public bool ExisteDni(string dni) => db.Clientes.Any(u => u.Dni == dni);
    public void Insertar(Cliente u) { db.Clientes.Add(u); db.SaveChanges(); }
}

// Servicio: todas las reglas viven acá
public class ClienteService(ClienteDao dao)
{
    public int Cargar(Cliente u)
    {
        if (u.Dni is not { Length: 7 or 8 } || !u.Dni.All(char.IsAsciiDigit))   // R1
            throw new ArgumentException("El DNI debe tener 7 u 8 dígitos.");
        if (string.IsNullOrWhiteSpace(u.Nombre))                           // R2
            throw new ArgumentException("El nombre es obligatorio.");
        if (dao.ExisteDni(u.Dni))                                          // R3
            throw new ArgumentException("El DNI ya está registrado.");

        u.Activo = true;
        dao.Insertar(u);
        return u.Id;
    }
}

// Controlador: recibe la entidad y llama al servicio
[ApiController, Route("api/clientes")]
public class ClientesController(ClienteService servicio) : ControllerBase
{
    [HttpPost]
    public IActionResult Post(Cliente u)
    {
        try { return Ok(new { id = servicio.Cargar(u) }); }
        catch (ArgumentException ex) { return UnprocessableEntity(new { error = ex.Message }); }
    }
}
```

**Dónde queda cada línea en la versión de §3.6:**

| Línea del esquema en capas | Dónde queda en Clean | Por qué |
|---|---|---|
| `[Table]`, `[Key]`, `[MaxLength]` en la entidad | `OnModelCreating` o una clase de configuración, en Infrastructure (§5.1) | La entidad no depende del ORM [76] |
| Validación del DNI (R1) y del nombre (R2) en `ClienteService.Cargar` | Constructor de `Cliente`, en Domain | Son reglas de la entidad: se cumplen la cree quien la cree |
| `dao.ExisteDni` (R3) | `CargarCliente`, por el puerto `IClienteRepositorio` | La entidad no ve a los demás clientes (§3.5) |
| `dao.Insertar` | `ClienteRepositorio.AgregarAsync`, en Infrastructure | Es un detalle de persistencia |
| `ClienteService(ClienteDao dao)`: una clase concreta | `CargarCliente(IClienteRepositorio repo)`: una interfaz | Se prueba con un repositorio falso, sin base (§3.6) [2] |
| `Post(Cliente u)`: entra la entidad | `MapPost` con `CargarClienteComando` | Que el cliente no pueda fijar `Id` ni `Activo` [28] |

**Opinión: lo que se gana y lo que cuesta.**

- En el esquema en capas, R1 y R2 se cumplen sólo si todos pasan por `ClienteService.Cargar`. Una modificación escrita en otro servicio tiene que repetir R2. En Clean, la entidad la hace cumplir siempre.
- `ClienteService` depende de `ClienteDao`, que es concreto. Probar R3 exige una base, que es la dificultad que describe [2].
- A cambio, Clean tiene más piezas: un puerto, un comando y un caso de uso por operación.

#### ¿Cuándo alcanza el esquema en capas?

- **Para un CRUD simple, Microsoft lo acepta:** *"Regardless, if your microservice or Bounded Context is very simple (a CRUD service), the anemic domain model in the form of entity objects with just data properties might be good enough"* («de todos modos, si tu microservicio o *Bounded Context* es muy simple (un *CRUD service*), el *anemic domain model*, con entidades que sólo tienen propiedades de datos, puede alcanzar»); *"If the microservice you are creating is simple enough (for example, a CRUD service), following the anemic domain model it is not an anti-pattern."* («si el microservicio que estás creando es lo bastante simple (por ejemplo, un *CRUD service*), seguir el *anemic domain model* no es un *anti-pattern*.») [85]
- **Sobre DDD, la guía de Microsoft advierte el costo:** *"Consequently, a system based on Domain Driven Design can come at a relatively high cost."* («por eso, un sistema basado en *Domain Driven Design* puede tener un costo relativamente alto.»); y conviene aplicarlo *"only to complex domains where the model and the linguistic processes provide clear benefits"* («sólo en dominios complejos, donde el modelo y los procesos lingüísticos aportan beneficios claros») [75].
- **Fowler es más duro:** *"In essence the problem with anemic domain models is that they incur all of the costs of a domain model, without yielding any of the benefits."* («en esencia, el problema de los *anemic domain models* es que pagan todos los costos de un *domain model* sin obtener ninguno de sus beneficios.»); *"If all your logic is in services, you've robbed yourself blind."* («si toda tu lógica está en los servicios, te robaste a vos mismo.») [78]

**Opinión: criterio práctico.** Si las reglas son pocas y cada una vive en un solo lugar, el esquema en capas alcanza: es un *Transaction Script* [79] y no hay nada que proteger. La señal para pasar a Clean es que **la misma regla aparece en dos servicios**, o que hace falta probar las reglas sin levantar una base.

**Otra alternativa: ordenar por funcionalidad.** Las capas no son la única forma de repartir el código. Las rebanadas verticales lo ordenan por pedido, no por capa [125], y se combinan con Clean: los proyectos y la regla de dependencias quedan, y adentro cada caso de uso tiene su carpeta ([§3.9](#39-clean-con-rebanadas-verticales)).

**Lectura relacionada en este repositorio.** La [guía de arquitectura .NET](../Guia-Interactiva/Dot-NET-Arquitectura-Guide.md) desarrolla este paso con código compilado:
- [§7.4](../Guia-Interactiva/Dot-NET-Arquitectura-Guide.md#74-cómo-se-traduce-el-vocabulario-de-siempre-al-de-esta-guía): cómo se traduce el vocabulario de siempre (clase plana, servicio, DTO, `DbContext`);
- [§7.5](../Guia-Interactiva/Dot-NET-Arquitectura-Guide.md#75-por-qué-no-alcanza-con-una-sola-clase-plana): por qué no alcanza una sola clase plana;
- [§7.6](../Guia-Interactiva/Dot-NET-Arquitectura-Guide.md#76-cuándo-la-clase-única-es-la-correcta-y-cuál-es-el-término-medio): cuándo la clase única es la correcta y cuál es el término medio.

---


#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés a dónde va cada pieza del esquema clásico. → [Más a fondo](#más-a-fondo-pieza-por-pieza)
2. Sabés qué cambia de fondo: hacia dónde apuntan las dependencias. → [Lo esencial](#lo-esencial-18)

### 3.9 Clean con rebanadas verticales

**De qué se trata.** Si trabajás con Clean y rebanadas verticales juntas, acá ves qué pone cada una y cómo queda el ejercicio. Clean pone los proyectos y la regla de dependencias (§3.2 y §3.4); las rebanadas ordenan por funcionalidad lo que hay adentro. No es otro código: son las clases de §3.6 y §3.7, en otras carpetas.

#### Lo esencial

**En una línea.** Una **rebanada vertical** junta por funcionalidad lo propio de un caso de uso bajo su nombre: su carpeta en Application y, en cada host, su archivo; **Clean** sigue diciendo hacia dónde apuntan las dependencias.

#### Más a fondo: qué es una rebanada y por qué existe

**Jimmy Bogard la define por el pedido, no por la capa:** *"In this style, my architecture is built around distinct requests, encapsulating and grouping all concerns from front-end to back."* («en este estilo, la arquitectura se construye alrededor de pedidos distintos, y encapsula y agrupa todo lo que les concierne, del *front-end* al *back*.») Su regla: *"Minimize coupling between slices, and maximize coupling in a slice."* («minimizá el acoplamiento entre rebanadas y maximizalo dentro de una rebanada.») [125]

**Existe por dos costos de ordenar sólo por tipo de archivo:**

- **Un cambio chico toca todas las capas.** *"When adding or changing a feature in an application, I'm typically touching many different "layers" in an application."* («cuando agrego o cambio una funcionalidad de una aplicación, por lo general toco muchas “capas” distintas de la aplicación.») [125] Microsoft propone *"to organize application code by feature instead of by file type"* («organizar el código por funcionalidad en lugar de por tipo de archivo») [126].
- **Las funcionalidades se acoplan en un servicio gordo.** Es el caso dudoso de §3.5: H1 a H4 como cuatro métodos de `ClienteService`. Clean lo parte en un caso de uso por historia; la rebanada le da a cada uno su carpeta.

Es la imagen de §2.2, «una rebanada delgada de H1 que atraviese todas las capas»: allá, lo que entregás en un ciclo; acá, dónde vive su código.

#### Cómo se combina con Clean

**Bogard presenta las rebanadas como alternativa a las capas, a Onion y a Clean [125]; dos plantillas de Clean para .NET las usan adentro.** La de Jason Taylor: *"Features are organised as vertical slices inside each layer."* («las funcionalidades se organizan como rebanadas verticales dentro de cada capa.») [127] La de Steve Smith ordena igual sus casos de uso [128].

**Clean por afuera, rebanadas por adentro:**

| Qué | Lo decide | En el ejercicio |
|---|---|---|
| Los proyectos y sus referencias | Clean (§3.4) | Domain, Application, Infrastructure, Api y Web, sin cambios |
| Las carpetas de Application | Las rebanadas | `Clientes/` y, adentro, una por caso de uso: su comando, su caso de uso y su DTO |
| Las carpetas de los hosts (opcional) | Las rebanadas | `Api/Clientes/`, un *endpoint* por caso de uso |
| Lo que comparten | Clean | `Cliente` y sus reglas, en Domain; el puerto, en `Clientes/`; `ClienteRepositorio`, en Infrastructure |

**Dos tensiones** (**Opinión**, salvo las citas):

- **Una regla que comparten varias rebanadas no se copia: va adonde están sus datos** (§3.5). R2 vale en la carga (H1) y en la modificación (H2), y `Cliente` la cumple con sus datos: vive en la entidad. R3, el DNI único, también vale en las dos, pero tiene que mirar a los demás clientes: va al caso de uso, por el puerto. R6 vale de H1 a H4 y dice quién puede: va al *host*. Ninguna rebanada copia una regla ni llama a otra. Copiar R2 en cada rebanada es tener la regla dos veces. Steve Smith, en su plantilla de un solo proyecto: *"Feature slices don't depend on each other. Anything they share belongs in the domain."* («las rebanadas no dependen unas de otras. Todo lo que comparten pertenece al dominio.») [128] Para R2 es así; R6 es de esta aplicación, no del dominio, y va al *host*.
- **Saltear una capa tiene precio.** La plantilla de Taylor no tiene repositorio, y su ADR anota el costo: *"Functional tests must run against a real database."* («las pruebas funcionales tienen que correr contra una base real.») [127] Es la consecuencia del primer error típico de §3.1 (la regla vuelve a depender de la base), pero elegida a sabiendas y anotada. El mismo ADR aclara que, si se combina Clean con DDD, el repositorio vuelve a ser la elección. En el ejercicio, el puerto se queda: deja probar R3 sin base (§3.6).

#### El ejercicio, organizado por rebanadas

**Los dos árboles** (ilustrativos: los archivos de §3.6 y §3.7, a la izquierda por tipo de archivo, sueltos como en §3.6, y a la derecha por funcionalidad). H1 lleva el mismo nombre en tres lugares: la carpeta `CargarCliente/` del caso de uso en Application, el archivo `CargarClienteEndpoint.cs` de su *endpoint* en `Api/Clientes/` y la carpeta `CargarCliente/` de su prueba en `tests/`.

```text
Por tipo de archivo (§3.4 a §3.7)      Clean con rebanadas
src/                                   src/
├─ Distribuidora.Domain/               ├─ Distribuidora.Domain/
│  ├─ Cliente.cs                       │  ├─ Cliente.cs
│  └─ ReglaDeNegocioException.cs       │  └─ ReglaDeNegocioException.cs
├─ Distribuidora.Application/          ├─ Distribuidora.Application/
│  ├─ CargarCliente.cs                 │  ├─ Clientes/
│  ├─ CargarClienteComando.cs          │  │  ├─ IClienteRepositorio.cs     lo usan las tres
│  ├─ ClienteDto.cs                    │  │  ├─ CargarCliente/              H1
│  ├─ DarDeBajaCliente.cs              │  │  │  ├─ CargarClienteComando.cs
│  ├─ IClienteRepositorio.cs           │  │  │  └─ CargarCliente.cs
│  ├─ ListarClientes.cs                │  │  ├─ ListarClientes/             H4
│  └─ RegistroAplicacion.cs            │  │  │  ├─ ClienteDto.cs
│                                      │  │  │  └─ ListarClientes.cs
│                                      │  │  └─ DarDeBajaCliente/           H3
│                                      │  │     └─ DarDeBajaCliente.cs
│                                      │  └─ RegistroAplicacion.cs
├─ Distribuidora.Infrastructure/       ├─ Distribuidora.Infrastructure/
│  ├─ AppDbContext.cs                  │  ├─ AppDbContext.cs
│  └─ ClienteRepositorio.cs            │  └─ ClienteRepositorio.cs
├─ Distribuidora.Api/                  ├─ Distribuidora.Api/
│  └─ Program.cs    con los endpoints  │  ├─ Program.cs                     el grupo y R6
│                                      │  └─ Clientes/
│                                      │     ├─ CargarClienteEndpoint.cs
│                                      │     ├─ ListarClientesEndpoint.cs
│                                      │     └─ DarDeBajaClienteEndpoint.cs
└─ Distribuidora.Web/                  └─ Distribuidora.Web/
   └─ Components/Pages/Clientes.razor     └─ Components/Pages/Clientes.razor
tests/                                 tests/
├─ ClienteTests.cs                     ├─ Domain/ClienteTests.cs
├─ CargarClienteTests.cs               ├─ Clientes/CargarCliente/CargarClienteTests.cs
└─ RepositorioEnMemoria.cs             └─ Clientes/RepositorioEnMemoria.cs
```

**Opinión: el puerto queda en la carpeta de la funcionalidad mientras lo use una sola.** Hoy `IClienteRepositorio` lo usan sólo las rebanadas de clientes. En el capítulo 5 lo usa también `EmitirRecibo`: entonces pasa a una carpeta compartida de Application (por ejemplo, `Application/Comun/`), no a una rebanada, para que una funcionalidad no dependa de la carpeta de otra.

**El código de la rebanada** (ilustrativo, no se compiló): el de §3.6 y §3.7, repartido en archivos, con los mismos cuerpos. `Clientes.razor` junta tres rebanadas y se queda donde está, con `@using Distribuidora.Application.Clientes`.

```csharp
// Application/Clientes/CargarCliente/: el comando y el caso de uso de §3.6
// El espacio de nombres es el de la funcionalidad: el de la carpeta se llamaría igual que la clase
namespace Distribuidora.Application.Clientes;

public sealed record CargarClienteComando(string Dni, string Nombre, string? Telefono, string? Email);
public sealed class CargarCliente(IClienteRepositorio repo) { /* EjecutarAsync, el de §3.6 */ }

// Api/Clientes/CargarClienteEndpoint.cs: el MapPost de §3.7, en la carpeta de la funcionalidad
using Distribuidora.Application.Clientes;

namespace Distribuidora.Api.Clientes;

public static class CargarClienteEndpoint
{
    public static RouteGroupBuilder MapCargarCliente(this RouteGroupBuilder clientes)
    {
        clientes.MapPost("/", async (CargarClienteComando cmd, CargarCliente cu, CancellationToken ct) =>
        { /* el try/catch de §3.7: E1 a E4 */ });
        return clientes;
    }
}

// Api/Program.cs: el grupo y R6, como en §3.7; cada rebanada suma una línea
var clientes = app.MapGroup("/api/v1/clientes").RequireAuthorization("Administrador");
clientes.MapListarClientes();
clientes.MapCargarCliente();
clientes.MapDarDeBajaCliente();
```

**No hace falta ninguna biblioteca** (**Opinión**). Las dos plantillas despachan los comandos con un mediador [127] [128]: es una opción, con un paquete más y un salto que no se ve al leer el código. La [guía de arquitectura .NET](../Guia-Interactiva/Dot-NET-Arquitectura-Guide.md) del repositorio (§4.9) llega a lo mismo y registra el cambio de licencia de MediatR.

#### De la historia a la rebanada

**Cada historia, o cada caso de uso, da una rebanada.** Es el traslado de §3.5, con una carpeta como destino. El reparto es el de la ficha de traslado del recorrido; lo nuevo es la carpeta, y qué queda dentro de la rebanada y qué fuera:

| Del análisis | Dónde queda, en H1 |
|---|---|
| La historia o el caso de uso | Dentro de la rebanada: `Application/Clientes/CargarCliente/` |
| Las reglas que miran a otros | Dentro: R3, en `CargarCliente`, por el puerto |
| Sus criterios | Dentro: E1 y E2, en `tests/Clientes/CargarCliente/` |
| Las reglas que la entidad cumple con sus datos | Fuera de la rebanada: R1 y R2, en `Cliente`; sus pruebas, E3 y E4, en `tests/Domain/` |
| Quién puede | Fuera: R6, en el grupo de *endpoints* de `Program.cs` |

**La ficha de traslado (F25) es el plano de la rebanada:** «Caso de uso» es la carpeta; «Reglas → dónde», qué queda adentro y qué va a la entidad; «Criterios → pruebas», sus pruebas. **Opinión:** anotá la carpeta en «Caso de uso». Cuando entre H2, se suma `ModificarCliente/`.

#### Las pruebas, por rebanada

- **No cambia:** un criterio, una prueba escrita antes que el código, con los mismos nombres; el núcleo se prueba sin base, con el repositorio en memoria (§3.6).
- **Cambia dónde viven** (**Opinión**): las del caso de uso, en la carpeta de su rebanada; las de la entidad, aparte, porque sus reglas sirven a todas.

#### Cuándo conviene y cuándo no

- **El límite lo pone Bogard:** *"If your team does not understand when a "service" is doing too much to push logic to the domain, this pattern is likely not for you."* («si tu equipo no se da cuenta de cuándo un “servicio” hace demasiado y hay que llevar la lógica al dominio, este patrón probablemente no sea para vos.») [125]
- **Se decide al empezar, en el ADR-0001.** Ordenar por rebanadas es parte de la estructura, y el ADR que la fija se escribe al empezar el ciclo 1 (§3.3). El ADR-0001 del ejercicio no las nombra, y el documento muestra el ejercicio por tipo de archivo (§3.4 a §3.7); esta sección lo reorganiza.
- **Opinión:** si el equipo las adopta, conviene hacerlo desde el primer ciclo, porque cada historia ya es una clase (§3.5). No conviene como permiso para copiar reglas: R2 en dos rebanadas es el servicio gordo partido en carpetas (§3.8).

#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés qué pone Clean y qué ponen las rebanadas. → [Cómo se combina con Clean](#cómo-se-combina-con-clean)
2. Podés armar el árbol del ejercicio por funcionalidad. → [El ejercicio, organizado por rebanadas](#el-ejercicio-organizado-por-rebanadas)
3. Cada historia da una carpeta, y cada regla va adonde están sus datos: a la entidad, a la rebanada o al *host*. → [De la historia a la rebanada](#de-la-historia-a-la-rebanada)

### Qué entregás a los capítulos 4 y 5

- **ADR-0001 y ADR-0002**, y la lista de los ADR pendientes (§3.3).
- **El esqueleto**: la solución con sus proyectos y referencias (§3.4).
- **La tabla de traslado** de cada historia del *sprint* (§3.5).
- **El núcleo**: `Cliente`, `CargarCliente`, `DarDeBajaCliente`, `ListarClientes`, el puerto `IClienteRepositorio` y sus pruebas (§3.6).
- **Dos hosts** sobre el mismo núcleo (§3.7). El capítulo 4 decide si así se quedan.
- **Las entidades** `Cliente`, `Rol`, `Domicilio` y `ReciboCompra`, que el capítulo 5 mapea a la base.

### Preguntas de repaso del capítulo 3

1. **¿Hacia dónde apuntan las dependencias en Clean?** Hacia adentro: los hosts e Infrastructure dependen de Application y de Domain, nunca al revés (§3.2).
2. **¿Qué es un puerto?** El borde del núcleo, escrito en su idioma. El de entrada es lo que la aplicación ofrece (la clase del caso de uso); el de salida, lo que necesita de afuera (una interfaz, como `IClienteRepositorio`). Los adaptadores están afuera: Api, Web y la prueba llaman al de entrada, y `ClienteRepositorio` cumple el de salida (§3.1).
3. **¿Toda decisión técnica va a un ADR?** No; sólo las significativas para la arquitectura. El resto va al plan del *sprint* y al código (§3.3).
4. **La historia H1, ¿en qué clase termina?** En el caso de uso `CargarCliente`, en Application. Sus criterios, en pruebas; sus reglas, en `Cliente` o en el caso de uso (§3.5).
5. **¿Dónde va R3, el DNI único, y por qué no en la entidad?** En el caso de uso, a través del puerto, porque la entidad no ve a los demás clientes. La base lo refuerza con un índice único (§3.5).
6. **¿La *control class* del Proceso Unificado es un `Service`?** Cumple la misma función de coordinar, pero es propia de uno o pocos casos de uso; en Clean es la clase del caso de uso (§3.5).
7. **¿Qué se escribe primero, la prueba o el código?** En TDD, la prueba de cada criterio, y se la ve fallar (§3.6).
8. **Con Clean y rebanadas verticales, ¿dónde va H1 y dónde va R2?** H1, en su carpeta, `Clientes/CargarCliente/`, dentro de Application; R2, en la entidad `Cliente`: la comparten la carga y la modificación, y no se copia en cada rebanada, sino que va adonde están sus datos, como R3 va al caso de uso por el puerto y R6 al *host* (§3.9).

## Capítulo 4. Despliegue: núcleo compartido o backend con API

> **Estás acá:** la zona de diseño del mapa (Diagrama 1, §I.3), paso de diseño del despliegue (DI4).
> **Venís de:** el capítulo 3, con el núcleo Clean funcionando y dos *hosts* que lo comparten; y del capítulo 1, con el requisito de las dos aplicaciones, que pesa en la arquitectura (ASR, §1.6).
> **Vas a:** entregar la decisión de despliegue, registrada como ADR-0004, con el contrato entre las partes y su versionado.

**En este tramo del viaje, el sombrero es el de quien diseña, sentado con quien mantiene el servidor.** La pregunta ya no es qué clases hay, sino cómo se reparten las aplicaciones en las máquinas y qué contrato las une. Es la pregunta que dio origen a este documento.

**El paso y dónde está cada parte.** El capítulo entero es un solo paso, el DI4.

| Parte | Dónde |
|---|---|
| De qué se trata, el mapa, preparar el escenario y lo esencial | Al empezar, en «La decisión de despliegue» |
| Más a fondo: el análisis original | §4.1 a §4.8 |
| Los casos difíciles, en el campo y el repaso | Al final, en «Cerrar la decisión de despliegue» |

### La decisión de despliegue (paso de diseño DI4)

#### De qué se trata

Con el núcleo funcionando y dos aplicaciones que lo usan, falta decidir cómo se despliegan: si cada aplicación lleva el núcleo adentro, si hay un solo servidor con una API que todas consumen o si todo va en una sola aplicación. Se trabaja con el requisito de las aplicaciones que comparten clientes y reglas (paso 6 del análisis), el ADR-0001 y lo que sepa quien mantiene el servidor. Lo que dejás es el ADR-0004, con la decisión o, si todavía falta saber algo, con las preguntas que la cierran. De esta decisión depende cómo se versiona lo que comparten las aplicaciones, y la persistencia del capítulo 5.

**Cómo leer el Diagrama 31.** Es la zona del diseño, con el paso DI4 abierto: de lo que comparten las aplicaciones a las tres opciones y a la decisión. La flecha punteada es la vuelta: las preguntas abiertas se responden con el negocio y con quien mantiene el servidor.

**Diagrama 31. El despliegue, paso a paso: estás en la decisión de despliegue**

```mermaid
flowchart TB
    C3["Capítulo 3: el núcleo y dos aplicaciones<br/>(ADR-0001)"] --> IN
    subgraph DI4["DI4 La decisión de despliegue · estás acá"]
        direction TB
        IN["Lo que comparten las aplicaciones:<br/>clientes y reglas (paso 6 del análisis)"] --> OP["Tres opciones: A, el núcleo en cada aplicación;<br/>B, un servidor con API; C, una sola aplicación"]
        OP --> CT["El contrato que une a las piezas<br/>y cómo se cambia sin romper"]
        CT --> OUT["El ADR-0004:<br/>la decisión o sus preguntas abiertas"]
    end
    OUT --> C5(["Capítulo 5: la persistencia"])
    OUT -.->|"preguntas abiertas: al negocio<br/>y a quien mantiene el servidor"| IN
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del capítulo 3, con el núcleo y dos aplicaciones, y del análisis, con el requisito de las aplicaciones que comparten clientes y reglas |
| **Qué tener listo** | El ADR-0001, la hoja de los requisitos que pesan en la arquitectura y la lista de control del despliegue, que se imprime del Anexo D (F27) |
| **A quién pedir** | Una reunión con quien mantiene el servidor; y a la gerente, lo que se planea sumar (una app, la página de novedades) |
| **Qué leer antes** | §4.1 (el planteo en una línea) y §4.8 (las preguntas abiertas) |
| **Qué puede salir mal** | Decidir por moda, o sin saber qué aguanta el servidor. Está en «Los casos difíciles», al final del capítulo |
| **Cuándo estás listo** | Sabés qué contrato une a las piezas en cada opción, y qué preguntas faltan responder |

#### Lo esencial

**El caso evidente.** El portal de los clientes y la herramienta de administración usan las mismas reglas. Si cada aplicación lleva el núcleo adentro, el contrato entre ellas es la base de datos: un cambio en una tabla que rompe obliga a coordinar el despliegue de las dos. Si hay un solo servidor con una API, el contrato es la API: cada aplicación se actualiza por su lado, pero la API hay que versionarla.

**En una línea.** Desplegar es decidir **cómo se reparten las aplicaciones en las máquinas**, y la pregunta de fondo es **qué contrato las une**.

#### Más a fondo: el análisis original (§4.1 a §4.8)

**Contexto.** Del análisis salieron tres públicos: los clientes, que van a pedir por internet; las dos personas de administración, que cargan a los clientes y hoy lo hacen en un sistema propio; y, más adelante, quienes lean las novedades. El capítulo 1 lo marcó como un ASR: dos aplicaciones que comparten clientes y reglas, y más adelante una página pública. El capítulo 3 dejó el núcleo listo y dos hosts que lo usan. Queda la pregunta que dio origen a este documento: ¿cada aplicación es un servicio que reutiliza las capas como bibliotecas, o hay un solo backend con API que todas consumen? Las secciones 4.1 a 4.8 son el análisis original de esa pregunta.

### 4.1 El planteo en una línea

Hay dos esquemas, y debajo de los dos está la misma pregunta: **¿qué contrato une a las piezas que se despliegan por separado?**

- En **A**, el contrato es el **esquema de la base**, más la versión de las DLL compartidas que tenga cada host.
- En **B**, el contrato es la **API HTTP**, más los mensajes de SignalR.

El resto del análisis sale de esa diferencia.

---

### 4.2 Términos, para no mezclarlos

| Término | Qué es | Fuente |
|---|---|---|
| Clean Architecture | Organización del **código** en capas concéntricas: *"dependencies flow toward the innermost circle"* («las dependencias fluyen hacia el *innermost circle*»). No dice cómo se despliega. Los dos esquemas pueden usarla. | [1] [2] |
| Monolito | Una sola unidad de despliegue. Microsoft lo trata como opción válida cuando los costos de distribuir superan los beneficios. | [2] |
| Microservicio | Cada servicio es dueño de sus datos: *"If multiple services were accessing the same data, schema updates would require coordinated updates to all the services."* («si varios servicios accedieran a los mismos datos, cada cambio de esquema obligaría a actualizar todos los servicios en forma coordinada.») | [3] |
| Monolito distribuido | Varios servicios que, de todos modos, hay que desplegar juntos. | [5] |
| Monolito modular | Un solo despliegue dividido en módulos con límites claros. | [5] |
| BFF (Backend for Frontend) | Un backend por cada experiencia de usuario o tipo de cliente: *"one backend per user experience"* («un *backend* por cada *user experience*»). | [6] [4] |

**Consecuencia:** **ninguno de los dos esquemas es de microservicios.** A comparte la base entre varios hosts. B tiene un solo backend. Conviene llamarlos por lo que son: A es *varios hosts sobre un núcleo y una base compartidos*; B es *un backend único con varios clientes de presentación*.

---

### 4.3 Los dos esquemas

**Diagrama 32. Esquema A: varios hosts sobre un núcleo compartido**

*Núcleo* = Domain + Application + Infrastructure (EF Core). Cada host lleva su propia copia compilada, y esa copia puede quedar en una versión distinta a la de los otros hosts.

```mermaid
flowchart TB
    subgraph HP["Host Portal"]
        UP["UI Portal"] --> NP["Núcleo (copia)"]
    end
    subgraph HA["Host Admin"]
        UA["UI Admin"] --> NA["Núcleo (copia)"]
    end
    subgraph HL["Host Landing"]
        UL["UI Landing"] --> NL["Núcleo (copia)"]
    end
    NP -->|"EF Core"| DB[("Base<br/>un esquema, 3 aplicaciones")]
    NA -->|"EF Core"| DB
    NL -->|"EF Core"| DB
```

**Diagrama 33. Esquema B: un backend con API y hosts de vistas**

```mermaid
flowchart TB
    subgraph VIS["Hosts de vistas"]
        P["Portal"]
        A["Admin"]
        L["Landing"]
    end
    MOV["App móvil (futura)"]
    subgraph BE["Backend (Clean Architecture adentro)"]
        API["API HTTP /v1"]
        HUB["Hub SignalR"]
        N["Domain · Application · Infrastructure"]
        API --> N
        HUB --- N
    end
    P -->|"HTTP"| API
    A -->|"HTTP"| API
    L -->|"HTTP"| API
    MOV -.->|"HTTP"| API
    HUB -.->|"eventos"| P
    HUB -.->|"eventos"| A
    N -->|"EF Core"| DB[("Base<br/>un solo dueño")]
```

Referencia concreta de Microsoft: **eShopOnWeb** [7]. El repositorio está archivado desde el 13/01/2025 y sigue como versión comunitaria. Su carpeta `src` tiene `ApplicationCore`, `Infrastructure`, `Web`, `PublicApi`, `BlazorAdmin` y `BlazorShared`: un núcleo compartido con más de un host, y uno de esos hosts es una API. Es un híbrido de A y B y vale la pena mirarlo como ejemplo real.

---

### 4.4 Contraste

| Dimensión | A: núcleo compartido | B: backend + API |
|---|---|---|
| Contrato entre piezas | Esquema de la base y versión de las DLL | API HTTP y mensajes del hub |
| Cambio de esquema que rompe | Lo ven los 3 hosts: hay que coordinar el despliegue [3] | Lo ve sólo el backend, mientras la API no rompa |
| Reglas de negocio | Cada host lleva su copia. Si los hosts quedan desfasados, conviven dos versiones de la misma regla (**Opinión**) | Hay una sola copia, en el backend |
| Versionado | Implícito: qué DLL tiene cada host. La técnica documentada es expand/contract [9] [8] | Explícito, con prácticas publicadas [10] [11] [12] |
| Tiempo real (SignalR) | Cada host tiene sus hubs. Un evento del Admin que deba llegar al Portal cruza procesos, así que igual hace falta un canal entre ellos (§4.5.3, Diagrama 38) | El hub vive en el backend (§4.5.3, Diagrama 36) |
| Nuevos clientes (app móvil, terceros) | Hay que construir una API de todos modos | La API ya existe |
| Costo inicial | Bajo: la vista llama al servicio de aplicación en el mismo proceso | Más alto: DTO de transporte, cliente HTTP, autenticación entre vista y API, versionado |
| Latencia | Una llamada dentro del proceso | Un salto de red más por operación |
| Acceso a la base | Los 3 hosts tienen credenciales, incluso el landing | Sólo el backend toca la base |
| Desarrollo local | Un proceso por host, más la base | Backend, vistas y base: más piezas que levantar |

---

### 4.5 Los problemas del planteo, uno por uno

#### 4.5.1 Cambio de esquema y despliegue (esquema A)

- La premisa «un cambio de esquema me obliga a desplegar todo» **es cierta para los cambios que rompen**. Microsoft lo dice para cualquier conjunto de servicios que comparten datos [3].
- **No todo cambio rompe.** El patrón *parallel change*, también llamado *expand and contract*, tiene tres pasos [9]:
  1. **Expandir:** agregar lo nuevo sin quitar lo viejo, por ejemplo una columna que admite nulos o una tabla nueva.
  2. **Migrar:** desplegar los hosts de a uno.
  3. **Contraer:** quitar lo viejo, o dejar que la base acepte sólo lo nuevo (por ejemplo, una columna que pasa a obligatoria), cuando ya nadie usa lo viejo.

  El diseño evolutivo de bases de datos desarrolla esta idea con detalle [8]. Con este patrón, los hosts no tienen que desplegarse en el mismo instante.

**Diagrama 34. Expand/contract: un cambio de esquema sin desplegar todo junto**

```mermaid
sequenceDiagram
    participant MIG as Migraciones (un solo dueño)
    participant DB as Base
    participant POR as Host Portal
    participant ADM as Host Admin
    MIG->>DB: 1. Expandir: agrega la columna nueva (admite nulos)
    Note over POR,ADM: Los dos hosts siguen en la versión vieja y funcionan
    POR->>DB: 2. Migrar: el Portal se despliega y usa la columna nueva
    ADM->>DB: 2. Migrar: el Admin se despliega otro día
    MIG->>DB: 3. Contraer: quita la columna vieja cuando nadie la usa
```

- **Migraciones de EF: un solo dueño.**
  - La documentación recomienda un *migration bundle* para el despliegue automatizado, o un script SQL cuando haya que revisarlo antes [13].
  - Sobre aplicar migraciones al arrancar, dice: *"Carefully consider before using this approach in production"* («pensalo bien antes de usar este enfoque en producción»). Desde EF Core 9 hay un bloqueo que protege la ejecución concurrente, pero la recomendación sigue siendo *"don't make every application replica run migrations from its entrypoint"* («no hagas que cada réplica de la aplicación corra las *migrations* desde su *entrypoint*») [13].
  - En A eso significa que las migraciones son de un solo proyecto o de un job aparte, no de los tres hosts.
- **Opinión:** en A, lo caro no es «desplegar tres veces», porque un pipeline lo hace solo desde el mismo commit. Lo caro es el **desfase de versiones**: un host que quedó con la DLL vieja mantiene el modelo y las reglas viejas. Si siempre se despliegan juntos desde el mismo commit, el riesgo baja, pero se pierde la independencia que justificaba separarlos. Eso es justamente un monolito distribuido [5].
- En B el problema no desaparece: se muda a la API. La diferencia es que para las API sí hay prácticas maduras (§4.5.2).

La mecánica de las migraciones de EF Core, con los ejemplos del email y del tipo de cliente, está en §5.9.

#### 4.5.2 Versionado de la API (esquema B)

- La premisa «un cambio en el backend obliga a todos los servicios» **es cierta sólo si el cambio rompe el contrato.**
  - Google AIP-180: agregar campos o métodos es compatible dentro de la misma versión mayor. Quitar algo no lo es, y renombrar equivale a quitar y agregar [10].
  - Google AIP-185: la versión mayor va al principio de la ruta (`/v1/`, `/v2/`) [11].

**Diagrama 35. ¿El cambio de la API rompe?** (según [10] y [11])

```mermaid
flowchart TD
    Q{"¿El cambio quita o renombra<br/>un campo, método o recurso?"}
    Q -->|"No: sólo agrega"| S["Misma versión mayor (/v1)<br/>los clientes ignoran lo nuevo"]
    Q -->|"Sí: rompe"| V["Publicar /v2 en paralelo"]
    V --> M["Pasar los clientes a /v2"]
    M --> R["Retirar /v1"]
```

- **Del lado del consumidor:** el patrón *Tolerant Reader* [14] consiste en leer sólo los campos que se usan e ignorar los desconocidos. Así un campo nuevo no rompe la vista.
- **Contratos dirigidos por el consumidor** (*consumer-driven contracts*) [15]: cada vista declara qué usa de la API y el backend lo verifica en CI.
- **En .NET:** `Asp.Versioning.*` resuelve el versionado [12] y OpenAPI publica el contrato.
- **Opinión práctica:** si las tres vistas son propias y salen del mismo repositorio, al principio alcanza con una regla simple: sólo cambios aditivos, y `v2` cuando haya que romper. El versionado formal empieza a pesar cuando aparece un cliente que no controlás. El caso típico es una app móvil publicada: el usuario la actualiza cuando quiere.

#### El mismo ejemplo en la API (esquema B)

En B, la base tiene un solo dueño, el backend. Los pasos de §4.5.1 quedan adentro del backend y hay un solo proceso que coordinar. Si el backend corre en varias instancias con despliegue gradual, la versión vieja y la nueva conviven unos minutos y los pasos siguen valiendo, pero sólo dentro del backend. Lo que hay que cuidar hacia afuera es el **JSON**.

**Ejemplo 1, el email: cambio aditivo, se queda en `/v1`.**

Antes:

```json
{ "dni": "30111222", "nombre": "Ana", "telefono": 1123456789 }
```

Después, en la misma `/v1`:

```json
{ "dni": "30111222", "nombre": "Ana", "telefono": 1123456789, "email": "ana@gmail.com" }
```

Una vista que todavía no conoce `email` sigue funcionando: System.Text.Json, por defecto, ignora las propiedades del JSON que su clase no tiene. Es el *Tolerant Reader* [14] sin hacer nada.

**Ejemplo 2, el teléfono: cambio que rompe.** Pasar `"telefono": 1123456789` a `"telefono": "+54 11 2345-6789"` rompe a toda vista que espera un número. Hay dos salidas:

- **Seguir en `/v1` con un campo nuevo:** se agrega `"telefonoTexto"`, que es un cambio aditivo, y `"telefono"` queda como estaba, marcado como obsoleto en la documentación. Es el expand/contract aplicado al JSON.
- **Publicar `/v2`** con `telefono` como texto, y mantener `/v1` mientras tenga clientes (Diagrama 35):

```csharp
// v1 queda congelado: sólo se le suman campos
public record ClienteV1(string Dni, string Nombre, int Telefono, string? Email);

// v2: el teléfono es texto
public record ClienteV2(string Dni, string Nombre, string Telefono, string? Email);

var v1 = app.MapGroup("/api/v1/clientes");
var v2 = app.MapGroup("/api/v2/clientes");

v1.MapGet("/{id:int}", async (int id, AppDbContext db) =>
    await db.Clientes.FindAsync(id) is { } u
        ? Results.Ok(new ClienteV1(u.Dni, u.Nombre,
              int.TryParse(u.Telefono, out var n) ? n : 0,   // lo que cuesta sostener v1
              u.Email))
        : Results.NotFound());

v2.MapGet("/{id:int}", async (int id, AppDbContext db) =>
    await db.Clientes.FindAsync(id) is { } u
        ? Results.Ok(new ClienteV2(u.Dni, u.Nombre, u.Telefono ?? "", u.Email))
        : Results.NotFound());
```

Para que se vea sólo el versionado, los endpoints leen la base directamente. En el ejercicio, la lectura iría por un caso de uso de Application, y el host conocería a Infrastructure sólo en el composition root (§3.4 y §3.7).

Los dos grupos leen la misma entidad, la de §3.6, con el teléfono como texto. La diferencia está sólo en la forma del JSON. `Asp.Versioning` [12] formaliza esto: declara las versiones y permite marcar las obsoletas.

**Con SignalR pasa lo mismo:** agregarle `Email` al objeto que viaja en un mensaje del hub no rompe [17]. Cambiarle el tipo al teléfono sí rompe, por la misma razón que en el JSON.

#### 4.5.3 Dónde encaja SignalR

**Hechos:**

- **El hub vive en el backend, al lado de la API.** Desde cualquier servicio registrado en DI se puede enviar a los clientes con `IHubContext` [16].
- **Opinión (diseño):** para respetar la regla de dependencias [1] [2], la capa de aplicación publica por una interfaz propia, por ejemplo `INotificador`, y la capa web o de infraestructura la implementa con `IHubContext`.
- **Los mensajes del hub también son contrato.** Agregar parámetros a un método de hub, del lado del cliente o del servidor, es un cambio que rompe. La recomendación oficial es usar un objeto como parámetro, porque agregarle propiedades no rompe [17]. Por eso el §4.5.2 vale también para SignalR.
- **Con más de una instancia** hacen falta dos cosas [18]:
  - ***Sticky sessions*** (también *session affinity*, afinidad de sesión): *"SignalR requires the same server process handle all HTTP requests for a specific connection"* («SignalR necesita que todas las solicitudes HTTP de una misma conexión las atienda el mismo proceso servidor»). Hay dos excepciones: Azure SignalR Service, o todos los clientes sólo con WebSockets y `SkipNegotiation`.
  - **Un *backplane***, la pieza que reparte los mensajes entre los servidores: *"The backplane knows all connected clients and which servers they're on"* («el *backplane* conoce a todos los clientes conectados y en qué servidor está cada uno»). Sin él, un mensaje para todos los clientes llega sólo a los que están conectados al servidor que lo manda. En infraestructura propia, el recomendado es Redis.
- **Navegador conectado a un hub de otro origen:**
  - Hace falta CORS con credenciales [19].
  - El token viaja por query string (`access_token`), porque el navegador no permite encabezados en WebSockets ni en SSE. Los clientes .NET lo mandan en el encabezado `Authorization` [20].

**Cómo llega el evento a la pantalla, según el tipo de vista:**

| Tipo de vista | Camino del evento |
|---|---|
| SPA o Blazor WebAssembly | El navegador se conecta directo al hub del backend. |
| MVC o Razor Pages con JS | Igual que una SPA: el JS de la página se conecta al hub del backend. |
| Blazor Interactive Server | El navegador ya está conectado por SignalR a **su** host de vistas: es el circuito [21]. Para que un evento del backend llegue hay dos caminos: el host de vistas se conecta como cliente .NET al hub del backend [22] y reenvía a sus circuitos, o los dos se suscriben a un bus común (Redis pub/sub, RabbitMQ). |

**Diagrama 36. El hub en el backend y sus tres tipos de cliente**

```mermaid
flowchart LR
    subgraph BE["Backend"]
        SVC["Servicio de aplicación"] -->|"INotificador"| HUB["Hub<br/>(IHubContext)"]
    end
    HUB <-->|"WebSocket directo"| SPA["Navegador<br/>SPA / WASM"]
    HUB <-->|"WebSocket directo"| MVC["Navegador<br/>MVC + JS"]
    subgraph VS["Host de vistas Blazor Server"]
        CLI["Cliente .NET de SignalR"] --> CIR["Circuitos"]
    end
    HUB -->|"WebSocket"| CLI
    CIR <-->|"circuito SignalR"| NAV["Navegador"]
```

**Diagrama 37. Un evento del Admin hasta el Portal, con vistas Blazor Server**

```mermaid
sequenceDiagram
    actor ADM as Administrador
    participant VA as Host Admin (Blazor Server)
    participant API as Backend: API
    participant HUB as Backend: Hub
    participant VP as Host Portal (Blazor Server)
    actor USR as Cliente en el portal
    ADM->>VA: Acción en la UI (circuito SignalR)
    VA->>API: POST /v1/... (HTTP)
    API->>HUB: INotificador → IHubContext
    HUB-->>VP: Evento (cliente .NET de SignalR)
    VP-->>USR: Actualiza la UI (su circuito SignalR)
```

- **Opinión:** con Blazor Interactive Server en las vistas quedan **dos saltos SignalR** hasta el usuario: backend → host de vistas y host de vistas → navegador (Diagrama 37). Funciona, pero es el caso en que B más cuesta.
- **Opinión:** en A pasa algo equivalente. Si el Admin cambia algo que el Portal tiene que mostrar en vivo, son procesos distintos y también necesitan un canal entre ellos (Diagrama 38). **El tiempo real entre aplicaciones separadas pide un canal compartido en los dos esquemas.** Esa necesidad sólo desaparece si todo vive en un mismo proceso.

**Diagrama 38. Tiempo real entre hosts en el esquema A**

```mermaid
flowchart LR
    subgraph HA["Host Admin"]
        ACC["Acción del admin"]
    end
    BUS[("Canal compartido<br/>Redis pub/sub, RabbitMQ…")]
    subgraph HP["Host Portal"]
        SUS["Suscriptor"] --> HUBP["Hub del Portal"]
    end
    ACC -->|"publica"| BUS
    BUS -->|"entrega"| SUS
    HUBP --> NAV["Navegador del usuario"]
```

#### 4.5.4 Separación entre front y back, y autenticación

- **B obliga a resolver cómo se autentica la vista ante la API.**
  - Para apps de navegador, la IETF (*OAuth 2.0 for Browser-Based Applications*) presenta los patrones *"in decreasing order of security"* («en orden decreciente de seguridad»). El primero es el BFF, sobre el que dice *"This architecture is strongly recommended for business applications"* («esta arquitectura se recomienda enfáticamente para aplicaciones de negocio») [23].
  - En un BFF, el token queda del lado servidor y el navegador sólo recibe una cookie. Los hosts de vistas de B pueden cumplir ese papel.
- **Opinión:** con vistas renderizadas en el servidor (Blazor Interactive Server, MVC), el host de vistas ocupa ese lugar en forma natural.
- **En A este problema no existe:** la vista llama al servicio de aplicación dentro del mismo proceso.

#### 4.5.5 Mantenibilidad

- **DORA:** *"effective organizational and technical structures are predictors for achieving continuous delivery"* («las estructuras organizacionales y técnicas efectivas permiten predecir si se logra *continuous delivery*»). Las estructuras de las que habla son las que permiten probar y desplegar sin coordinar con otros. También dice que se puede fallar en lograrlo *"even when using the latest, most trendy technologies"* («aun usando las tecnologías más nuevas y de moda») [24]. Lo que pesa no es la etiqueta (monolito o microservicio) sino **poder cambiar y desplegar una pieza sin arrastrar a las demás.**
- **Fowler (Monolith First, 2015):** *"you shouldn't start a new project with microservices"* («no deberías empezar un proyecto nuevo con *microservices*»). Él mismo aclara que esa postura no es unánime [25].
- **Google (Ghemawat et al., HotOS 2023):** propone escribir la aplicación como un monolito lógico modular y decidir por separado dónde corre cada componente [26]. La recepción fue mixta. Igual sirve como argumento de que **el límite de un módulo y el límite de un despliegue son dos decisiones distintas.**
- **Conway (1968):** la estructura de un sistema tiende a copiar la estructura de comunicación de la organización que lo construye [27].
- **Opinión:** con un equipo chico, partir el sistema en muchas unidades de despliegue suele costar más de lo que aporta.

---

### 4.6 Matices a las conclusiones del planteo original

| Tu conclusión | Matiz |
|---|---|
| «El segundo abre posibilidades para otras vistas» | **De acuerdo.** Cualquier cliente que no corra dentro del proceso .NET necesita una API: una app móvil, una integración. En A, el primer cliente así obliga a construir esa API igual, y el resultado es un híbrido como eShopOnWeb [7]. |
| «El primero me obliga a construir un servicio nuevo por aplicación» | **Parcial.** Un host nuevo que reutiliza las DLL es barato de crear. Lo caro es que cada host nuevo es una aplicación más usando el mismo esquema. |
| «En B un cambio del backend obliga a todos» | **Sólo si el cambio rompe el contrato** (§4.5.2, Diagrama 35 y el ejemplo en la API). Con cambios aditivos y lectores tolerantes, el backend se despliega solo. |
| «En A un cambio de esquema obliga a desplegar todo» | **Sólo si el cambio rompe.** Con expand/contract no hace falta desplegar todo a la vez (§4.5.1, Diagrama 34 y los ejemplos del email y del tipo de cliente de §5.9). El desfase de reglas de negocio entre hosts sigue siendo un riesgo. |

---

### 4.7 Opinión

*Toda esta sección es juicio propio. Las fuentes que cito sostienen cada paso, no la conclusión.*

1. **«Monolito o semi-microservicio» no es la pregunta útil acá.** Los dos esquemas son monolíticos en los datos. Las preguntas útiles son **quién es dueño del esquema** y **qué contrato hay entre lo que se despliega por separado.**
2. **Me inclino por B, con un backend que sea un monolito modular en Clean Architecture.** Da un solo dueño del esquema, un solo lugar para las reglas y para el hub, y un contrato explícito (la API y los mensajes del hub) que se versiona con prácticas publicadas. Cada paso tiene sustento:
   - compartir datos obliga a coordinar despliegues [3];
   - las reglas de compatibilidad están publicadas [10] [11] [17];
   - el hub encaja en el backend [16] [18].
3. **B cobra un precio fijo:** DTO, cliente HTTP, autenticación entre vista y API, y dos saltos SignalR si las vistas son Blazor Server. Ese precio se justifica si se cumple al menos una de estas condiciones:
   - (a) va a haber un cliente que no sea la web propia, por ejemplo una app móvil;
   - (b) las vistas tienen que escalar o desplegarse por separado;
   - (c) querés que el proceso que toca la base no quede expuesto al público. En B, si las vistas se renderizan en el servidor, el backend puede quedar en una red interna detrás de ellas.
4. **Si hoy no se cumple ninguna, hay una tercera opción más simple.** La opción **C** es un solo host, un monolito modular, con Portal, Admin y Landing como áreas: un despliegue, un esquema y SignalR dentro del mismo proceso (Diagrama 39).
   - Va en la línea de [2] y [25].
   - Si los módulos respetan la regla de dependencias desde el principio, se puede pasar a B extrayendo la API cuando aparezca la necesidad.
   - Si hace falta aislar el Admin (otro dominio, otra red), el mismo artefacto se puede desplegar dos veces con distinta configuración, sin duplicar código ni desfasar versiones.
5. **El landing es el que menos necesita el núcleo:** sólo muestra noticias e información. Puede consumir la API, en B, o ser un sitio estático o cacheado. En ningún esquema necesita credenciales de la base.

**Diagrama 39. Opción C: un solo host**

```mermaid
flowchart TB
    subgraph H["Un solo host (monolito modular)"]
        P["Área Portal"]
        A["Área Admin"]
        L["Área Landing"]
        HUB["Hub SignalR<br/>(mismo proceso)"]
        N["Domain · Application · Infrastructure"]
        P --> N
        A --> N
        L --> N
        HUB --- N
    end
    N -->|"EF Core"| DB[("Base")]
```

**Diagrama 40. ¿B o C?** (resume los puntos 3 y 4)

```mermaid
flowchart TD
    Q1{"¿Habrá un cliente que no sea<br/>la web propia? (app móvil)"}
    Q2{"¿Las vistas tienen que escalar<br/>o desplegarse por separado?"}
    Q3{"¿El proceso que toca la base<br/>debe quedar fuera del público?"}
    B["Esquema B<br/>backend modular + API + hub"]
    C["Opción C<br/>un host, monolito modular"]
    Q1 -->|"Sí"| B
    Q1 -->|"No"| Q2
    Q2 -->|"Sí"| B
    Q2 -->|"No"| Q3
    Q3 -->|"Sí"| B
    Q3 -->|"No"| C
    C -.->|"cuando aparezca alguna de las tres"| B
```

---

### 4.8 Preguntas abiertas

1. ¿Va a haber una app móvil u otro cliente fuera de la web propia? ¿Para cuándo?
2. ¿Todas las vistas van a ser Blazor Interactive Server? La respuesta cambia el costo de SignalR en B (§4.5.3, Diagrama 37).
3. ¿Qué eventos en tiempo real hacen falta, y entre quiénes? Por ejemplo, Admin → Portal o backend → usuario.
4. ¿Cuántas instancias va a tener cada pieza? Con más de una hacen falta *sticky sessions* y *backplane* (§4.5.3) [18].
5. ¿Uno o varios equipos?
6. ¿El Admin tiene que quedar aislado en la red, separado de lo público?

---


### Cerrar la decisión de despliegue (paso de diseño DI4)

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| «Hagamos microservicios, como todos» | Preguntás qué requisito lo pide. Si ninguno, no se toma: la opción más simple que cumple los requisitos es C | El equipo, con el requisito a la vista |
| Todavía no se sabe si habrá una app móvil (pregunta 1 de §4.8) | El ADR queda *proposed*, con la pregunta escrita, y se elige lo que no cierra la puerta | La gerente responde; el equipo decide con la respuesta |
| Quien mantiene el servidor no puede tener dos aplicaciones andando | Es una limitación que viene de afuera (*constraint*): se anota en el ADR y pesa en la decisión | Quien mantiene el servidor da el dato; el equipo decide |
| El aislamiento de la herramienta de administración en la red (pregunta 6) | Se trata como un requisito de seguridad: va a la hoja de los requisitos que pesan en la arquitectura, con quien lo pide | La gerente, con quien mantiene el servidor |

#### En el campo: la reunión de despliegue

Este paso ocurre en una reunión con quien mantiene el servidor (P9 se respondió en el ciclo 2: un técnico externo, que la distribuidora contrata por horas; hipotético), con las preguntas de §4.8 como guía.

**Qué escenario vas a encontrar** (**Opinión**): un servidor que ya existe y que nadie quiere tocar, decisiones de despliegue que se toman por costumbre y preguntas del negocio («¿va a haber una app?») que nadie hizo todavía.

**Qué preguntás:** las seis preguntas de §4.8, más tres para quien mantiene el servidor: «¿qué aguanta el servidor hoy?», «¿cuándo se puede actualizar sin cortar el servicio?» y «¿cómo se hace hoy un respaldo de la base?».

**Cómo ordenás lo que juntás.** Una lista de control del despliegue, con las respuestas y quién las dio, y el ADR-0004 con su estado (hipotético):

```text
Hoja 41 · 20/4 (ciclo 2)       Lista de control del despliegue

Con quién:       quien mantiene el servidor (un técnico externo, por horas) y la gerente
Qué aguanta:     un servidor; dos aplicaciones andando, sí; dos bases, no
Cuándo actualizar: los domingos a la mañana, con aviso
Respaldo:        uno por noche, de la base entera
§4.8, 1. App móvil:        no, por ahora (la gerente)
§4.8, 4. Instancias:       una por aplicación
§4.8, 6. Admin aislado:    no hace falta en la red interna (la gerente)
Lo que falta:    §4.8, 2, 3 y 5
Estado del ADR-0004: proposed; con estas respuestas, la opción C gana terreno
```

Para imprimir: F27, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md). El ADR usa el F24.

**Cuando terminás: a dónde va la decisión.** Al ADR-0004, en `docs/decisiones/0004-como-se-despliega.md`, y al capítulo 5, que guarda los datos según cómo se despliegue.

#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés las tres opciones: el núcleo en cada aplicación, un servidor con API o una sola aplicación. → [Lo esencial](#lo-esencial-20) y [§4.3](#43-los-dos-esquemas)
2. Sabés qué contrato une a las piezas en cada opción: la base o la API. → [§4.1](#41-el-planteo-en-una-línea)
3. Sabés cómo se cambia el contrato sin romper: *expand/contract* en la base, versiones en la API. → [§4.5](#45-los-problemas-del-planteo-uno-por-uno)
4. No decidiste por moda: cada opción tiene su requisito. → [Los casos difíciles](#los-casos-difíciles-15)
5. Hablaste con quien mantiene el servidor y llenaste la lista de control. → [En el campo](#en-el-campo-la-reunión-de-despliegue)
6. Dejaste el ADR-0004, con la decisión o con sus preguntas abiertas. → [§4.8](#48-preguntas-abiertas) y «Qué entregás», abajo

### Qué entregás

**ADR-0004, en estado *proposed*.** La decisión no se cierra todavía: depende de las preguntas de §4.8. El ADR deja escrito lo que ya se sabe (ilustrativo):

```text
ADR-0004 Cómo se despliegan el portal de los clientes, la herramienta de administración y la página de novedades

Status: proposed

Context
  Dos aplicaciones comparten clientes y reglas, y más adelante se suma una página pública de novedades (ASR de §1.6). El núcleo Clean ya existe (ADR-0001).
  Las respuestas del 20/4 (hoja 41): el servidor aguanta dos aplicaciones andando, no dos bases; no habrá app móvil por ahora (§4.8, 1);
  una instancia por aplicación (§4.8, 4); el Admin no hace falta aislarlo en la red interna (§4.8, 6).
  Opciones: A, varios hosts sobre el núcleo compartido; B, un backend con API que consumen las vistas; C, un solo host (§4.3, §4.7).

Decision
  Pendiente. Se decide al responder las preguntas 2, 3 y 5 de §4.8. La 1 ya tiene respuesta (no habrá app móvil por ahora):
  C gana terreno, y pasa a B si aparece un cliente externo.

Consequences
  A: un cambio de esquema que rompe obliga a coordinar despliegues (§4.5.1).
  B: hay un contrato que versionar y una autenticación entre vista y API (§4.5.2, §4.5.4).
  C: lo más simple, mientras no aparezca un cliente externo.
```

### Preguntas de repaso del capítulo 4

1. **En el esquema A, ¿qué contrato une a los hosts?** El esquema de la base, más la versión de las DLL compartidas que tenga cada host (§4.1).
2. **¿Todo cambio de esquema obliga a desplegar todo junto?** No: sólo los que rompen. Con *expand and contract* se despliega por partes (§4.5.1).
3. **En el esquema B, ¿cuándo un cambio del backend obliga a cambiar las vistas?** Sólo si rompe el contrato de la API (§4.5.2).
4. **¿Dónde va el *hub* de SignalR en el esquema B?** En el backend, junto a las reglas (§4.5.3).
5. **¿Por qué ADR-0004 queda *proposed*?** Porque la decisión depende de datos que todavía no se tienen (§4.8). Un ADR también registra lo que falta saber.

## Capítulo 5. Persistencia con Entity Framework Core

> **Estás acá:** la zona de implementación del mapa (Diagrama 1, §I.3), paso de persistencia (IM3).
> **Venís de:** el capítulo 3, con las entidades del dominio; y del capítulo 1, con el tipo de cliente (H6), el domicilio (H7), los recibos (H8) y la regla de acceso de administración (R6).
> **Vas a:** entregar el modelo persistido: el mapeo, las migraciones y los scripts.

**En este tramo del viaje, el sombrero es el de quien construye, con quien administra la base.** Las entidades del capítulo 3 ya se guardan en la base; ahora el modelo crece, y la base tiene que poder cambiar sin perder datos y sin cortar el servicio.

**El paso y dónde está cada parte.** El capítulo entero es un solo paso, el IM3.

| Parte | Dónde |
|---|---|
| De qué se trata, el mapa, preparar el escenario y lo esencial | Al empezar, en «La persistencia» |
| Más a fondo: el mapeo, la herencia, las consultas y las migraciones | §5.1 a §5.9 |
| Los casos difíciles, en el campo y el repaso | Al final, en «Cerrar la persistencia» |

### La persistencia (paso de implementación IM3)

#### De qué se trata

El núcleo del sistema ya tiene sus entidades, y ya guarda en la base desde el capítulo 3 (§3.6, el repositorio sobre EF Core). Este paso afina esa persistencia: decide cómo se mapea cada relación y cada herencia a tablas, cómo se escriben las consultas y cómo la base acompaña los cambios del modelo sin perder datos. Se trabaja con las entidades del capítulo 3, las reglas que tocan a los datos (como el DNI único) y la decisión de despliegue del capítulo 4, que dice cuántas aplicaciones comparten la base. Lo que dejás es el modelo persistido: el mapeo, las migraciones versionadas y los scripts revisados para aplicar en producción. Si un cambio del modelo rompe a una aplicación que todavía no se actualizó, se vuelve al capítulo 4: hay que coordinar el despliegue.

**Cómo leer el Diagrama 41.** Es la zona de la implementación, con el paso IM3 abierto: del modelo al mapeo, a las migraciones y a los scripts. La flecha punteada viene del capítulo 4: un cambio que rompe obliga a coordinar el despliegue.

**Diagrama 41. La persistencia, paso a paso: estás en guardar el modelo**

```mermaid
flowchart TB
    C3["Capítulo 3: las entidades del dominio"] --> IN
    subgraph IM3["IM3 La persistencia · estás acá"]
        direction TB
        IN["El modelo: el cliente, su domicilio,<br/>sus recibos y las cuentas con sus roles"] --> MA["El mapeo: relaciones,<br/>herencia y composición"]
        MA --> MI["Las migraciones: cada cambio<br/>del modelo, versionado"]
        MI --> SC["Los scripts revisados,<br/>para aplicar en producción"]
        SC --> OUT["La base, al día con el modelo"]
    end
    C4(["Capítulo 4: cómo se despliega<br/>(ADR-0004)"]) -.->|"un cambio que rompe obliga<br/>a coordinar el despliegue"| MI
    OUT --> FIN(["Lo construido, completo:<br/>a la revisión del ciclo (§2.3)"])
```

#### Preparar el escenario

| | En este paso |
|---|---|
| **De dónde venís** | Del capítulo 3, con las entidades, y del 4, con la decisión de despliegue y la lista de control (cuándo se puede actualizar, cómo se hace el respaldo) |
| **Qué tener listo** | Las entidades, las reglas que tocan a los datos (R3, el DNI único; R4, la baja lógica) y la ficha de migración, que se imprime del Anexo D (F28) |
| **A quién pedir** | A quien mantiene el servidor y administra la base: el respaldo y la ventana para aplicar cambios |
| **Qué leer antes** | §5.2 a §5.4 (relaciones y herencia) y §5.9 (migraciones), sobre todo el cambio que rompe |
| **Qué puede salir mal** | Una migración que rompe a una aplicación vieja, o que pierde datos. Está en «Los casos difíciles», al final del capítulo |
| **Cuándo estás listo** | Cada entidad tiene su mapeo, y cada cambio del modelo, su migración revisada |

#### Lo esencial

**El caso evidente.** El cliente tiene un domicilio (uno a uno), muchos recibos (uno a muchos) y, si entra al sistema, una cuenta de usuario con sus roles (la cuenta y los roles, muchos a muchos). Los recibos son de dos tipos, minoristas y mayoristas: una herencia. EF Core lleva todo eso a tablas, y cada cambio posterior del modelo, como agregarle el email al cliente, se guarda como una migración.

**En una línea.** **Persistir** es guardar el modelo en la base con un mapeo explícito, y hacer que la base cambie con el modelo, en migraciones versionadas.

#### Más a fondo: el mapeo, la herencia, las consultas y las migraciones (§5.1 a §5.9)

**Contexto.** El núcleo del capítulo 3 tiene a `Cliente`. Las historias H6, H7 y H8 le suman el tipo (minorista o mayorista), el domicilio y los recibos con impuesto; y la regla R6 pide que quien entra al sistema tenga una cuenta con sus permisos. Este capítulo amplía el modelo con tres relaciones y una jerarquía:

- **Usuario ⟷ Rol:** muchos a muchos. El usuario es la cuenta con la que alguien entra al sistema (una persona de administración o un cliente que pide por internet); una cuenta tiene muchos roles, y un rol, muchas cuentas.
- **Cliente → Domicilio:** uno a uno.
- **Cliente → Recibos de compra fiscal:** uno a muchos. Cada recibo tiene un `Id` entero y un `Numero` de tipo `Guid`.
- **Recibos:** herencia. Hay recibos minoristas y mayoristas, cada uno con su forma de calcular el impuesto.

*El código es ilustrativo y no se compiló. Las reglas fiscales son **inventadas** para el ejemplo: no corresponden a ninguna normativa real.*

**Diagrama 42. Modelo de dominio: herencia, composición y asociaciones**

```mermaid
classDiagram
    class Cliente {
        +int Id
        +string Dni
        +string Nombre
        +TipoCliente Tipo
    }
    class Usuario {
        +int Id
        +string Nombre
    }
    class Rol {
        +int Id
        +string Nombre
    }
    class Domicilio {
        +string Calle
        +string Numero
        +string Localidad
        +string CodigoPostal
    }
    class ReciboCompra {
        <<abstract>>
        +int Id
        +Guid Numero
        +decimal ImporteUsd
        +decimal ImpuestoUsd
        #CalcularImpuesto() decimal
    }
    class ReciboMinorista {
        #CalcularImpuesto() decimal
    }
    class ReciboMayorista {
        +string CodigoImportacion
        #CalcularImpuesto() decimal
    }
    Cliente "1" *-- "0..1" Domicilio : composición
    Cliente "1" --> "*" ReciboCompra : emite
    Cliente "0..1" --> "0..1" Usuario : su cuenta
    Usuario "*" -- "*" Rol : asociación
    ReciboCompra <|-- ReciboMinorista : herencia
    ReciboCompra <|-- ReciboMayorista : herencia
```

### 5.1 Tres formas de mapear

EF Core arma el modelo con un conjunto de *convenciones*, y después se puede ajustar *"using mapping attributes (also known as data annotations) and/or calls to the ModelBuilder methods (also known as fluent API)"* («con *mapping attributes* (también llamados *data annotations*) y/o con llamadas a los métodos de *ModelBuilder* (también llamadas *fluent API*)») [43]. Las tres formas conviven, con este orden de prioridad:

- *"Fluent API configuration has the highest precedence and will override conventions and data annotations."* («la configuración con *Fluent API* tiene la mayor precedencia y se impone a las *conventions* y a las *data annotations*.») [43]
- *"Data annotations will override conventions, but will be overridden by Fluent API configuration."* («las *data annotations* se imponen a las *conventions*, pero la configuración con *Fluent API* se impone a ellas.») [43]

| Forma | Ejemplo para el DNI | Dónde queda el mapeo |
|---|---|---|
| Convención | una propiedad `Id` es la clave; `ClienteId` junto a una navegación es una clave foránea | en ningún lado: EF la deduce |
| Data annotations | `[MaxLength(8)] public string Dni { get; private set; }` | en la entidad, dentro de Domain |
| Fluent API | `e.Property(u => u.Dni).HasMaxLength(8);` | en una clase de configuración, dentro de Infrastructure |

- **Opinión, para Clean Architecture:** conviene la Fluent API. Las anotaciones dejan detalles de la base dentro de Domain, y algunas, como `[Index]`, obligan a Domain a referenciar un paquete de EF Core.
- **Una clase de configuración por entidad.** Toda la configuración de una entidad *"can be extracted to a separate class implementing `IEntityTypeConfiguration<TEntity>`"* («se puede extraer a una clase aparte que implemente `IEntityTypeConfiguration<TEntity>`»), y se registran todas juntas con `ApplyConfigurationsFromAssembly` [43]. La documentación aclara: *"The order in which the configurations will be applied is undefined"* («el orden en que se aplican las configuraciones no está definido») [43].

```csharp
public sealed class AppDbContext(DbContextOptions<AppDbContext> options) : DbContext(options)
{
    public DbSet<Cliente> Clientes => Set<Cliente>();
    public DbSet<Usuario> Usuarios => Set<Usuario>();
    public DbSet<Rol> Roles => Set<Rol>();
    public DbSet<ReciboCompra> Recibos => Set<ReciboCompra>();
    public DbSet<ReciboMinorista> RecibosMinoristas => Set<ReciboMinorista>();
    public DbSet<ReciboMayorista> RecibosMayoristas => Set<ReciboMayorista>();

    protected override void OnModelCreating(ModelBuilder modelBuilder) =>
        modelBuilder.ApplyConfigurationsFromAssembly(typeof(AppDbContext).Assembly);
}
```

Los `DbSet` de los tipos derivados no son decorativos: *"By convention, EF will not automatically scan for base or derived types"* («por *convention*, EF no busca automáticamente los tipos base ni los derivados»), así que cada tipo de la jerarquía tiene que estar declarado en el modelo [46].

### 5.2 Relaciones: uno a uno, uno a muchos y muchos a muchos

**Las entidades.** A la entidad `Cliente` de §3.6 se le suman su tipo, su domicilio y sus recibos, y aparece una entidad nueva: la cuenta de acceso, `Usuario`, con sus roles. Que sean dos entidades distintas es la regla de §1.2: un cliente no es un usuario; puede tener una cuenta, si entra al sistema.

```csharp
public sealed class Cliente
{
    // Id, Dni, Nombre, Telefono, Email, Activo, constructor y reglas: como en §3.6
    public TipoCliente Tipo { get; private set; }        // minorista o mayorista (H6)
    public Domicilio? Domicilio { get; private set; }    // uno a uno (opcional)
    public List<ReciboCompra> Recibos { get; } = [];     // uno a muchos
    public int? UsuarioId { get; private set; }          // su cuenta, si entra al sistema
    public bool EsMayorista => Tipo == TipoCliente.Mayorista;   // RF6
}

public enum TipoCliente { Minorista, Mayorista }

// La cuenta con la que alguien entra al sistema: una persona de administración o un cliente
public sealed class Usuario
{
    public const string Administracion = "Administración";   // R6
    public int Id { get; private set; }
    public string Nombre { get; private set; } = "";          // con el que entra
    public List<Rol> Roles { get; } = [];                     // muchos a muchos
}

public sealed class Rol
{
    public int Id { get; private set; }
    public string Nombre { get; private set; } = "";          // Administración, Contabilidad…
    public List<Usuario> Usuarios { get; } = [];
}

public sealed class Domicilio
{
    public int Id { get; private set; }
    public int ClienteId { get; private set; }   // FK: el domicilio es el lado dependiente
    public string Calle { get; private set; } = "";
    public string Numero { get; private set; } = "";
    public string Localidad { get; private set; } = "";
    public string CodigoPostal { get; private set; } = "";
}
```

**El mapeo de las relaciones:**

```csharp
public sealed class ClienteConfig : IEntityTypeConfiguration<Cliente>
{
    public void Configure(EntityTypeBuilder<Cliente> e)
    {
        e.ToTable("Clientes");
        e.Property(c => c.Dni).HasMaxLength(8);
        e.HasIndex(c => c.Dni).IsUnique();

        // Uno a uno: Cliente es el principal; Domicilio, el dependiente que lleva la FK
        e.HasOne(c => c.Domicilio)
         .WithOne()
         .HasForeignKey<Domicilio>(d => d.ClienteId)
         .OnDelete(DeleteBehavior.Cascade);

        // Uno a muchos: un cliente tiene muchos recibos
        e.HasMany(c => c.Recibos)
         .WithOne()
         .HasForeignKey(r => r.ClienteId)
         .OnDelete(DeleteBehavior.Restrict);

        // Uno a uno opcional: la cuenta del cliente, si la tiene
        e.HasOne<Usuario>()
         .WithOne()
         .HasForeignKey<Cliente>(c => c.UsuarioId);
    }
}

public sealed class UsuarioConfig : IEntityTypeConfiguration<Usuario>
{
    public void Configure(EntityTypeBuilder<Usuario> e)
    {
        e.ToTable("Usuarios");
        // Muchos a muchos: EF crea la tabla de unión; acá sólo se le da nombre
        e.HasMany(u => u.Roles)
         .WithMany(r => r.Usuarios)
         .UsingEntity(j => j.ToTable("UsuarioRoles"));
    }
}
```

**Uno a uno (Cliente → Domicilio).**
- La relación se configura indicando cuál es el lado dependiente, el que lleva la clave foránea: *"This is typically done with a call to `HasForeignKey`"* («esto se hace normalmente con una llamada a `HasForeignKey`») [45]. En 1 a 1 se usa la forma genérica, `HasForeignKey<Domicilio>`, porque desde la expresión sola EF no puede saber de qué lado está la FK.
- `Domicilio.ClienteId` no admite nulos, y la documentación explica que eso hace a la relación *"required"* [45]: no puede existir un domicilio sin cliente. Al revés, un cliente puede no tener domicilio, porque la navegación `Domicilio?` admite nulos.
- Con `Cascade`, borrar el cliente borra su domicilio [56]. Es lo esperable en una composición (§5.5).

**Uno a muchos (Cliente → Recibos).**
- La FK `ClienteId` está en cada recibo.
- `Restrict` impide borrar un cliente que tiene recibos. En SQL Server se genera `ON DELETE NO ACTION`, porque *"SQL Server doesn't support `ON DELETE RESTRICT`"* («SQL Server no soporta `ON DELETE RESTRICT`») [56].
- **Opinión:** un recibo fiscal no se borra en cascada, nunca. Además, el cliente de §3 tiene baja lógica, así que no debería borrarse.

**Muchos a muchos (la cuenta de usuario ⟷ Rol).**
- Sin una clase para la tabla de unión, EF la crea por convención. En el ejemplo de la documentación, la tabla se llama `PostTag` y sus columnas, `PostsId` y `TagsId` [44]. Acá se le da un nombre propio con `UsingEntity` [44].
- **Si la asignación necesita datos propios**, como la fecha en que se asignó el rol, la documentación indica: *"it is best to define a type for the join entity and add the 'association payload' properties to this type"* («lo mejor es definir un tipo para la *join entity* y agregarle a ese tipo las propiedades del *association payload*») [44]:

```csharp
public sealed class UsuarioRol
{
    public int UsuarioId { get; private set; }
    public int RolId { get; private set; }
    public DateTime AsignadoElUtc { get; private set; }   // dato propio de la asignación
}

// en UsuarioConfig, en lugar de UsingEntity(j => j.ToTable(...)):
e.HasMany(u => u.Roles)
 .WithMany(r => r.Usuarios)
 .UsingEntity<UsuarioRol>();
```

### 5.3 Herencia: recibos minoristas y mayoristas

Las reglas RF1 a RF6 y los criterios EF1 a EF4 salen del análisis de H8: la ambigüedad de RF1 se resolvió en §1.4 y las reglas están en §1.5.

**El dominio.** La clase base tiene lo común y deja el cálculo del impuesto a cada subtipo:

```csharp
public abstract class ReciboCompra
{
    public int Id { get; private set; }             // clave interna
    public Guid Numero { get; private set; }        // identificador público
    public int ClienteId { get; private set; }
    public DateTime FechaUtc { get; private set; }
    public decimal ImporteUsd { get; private set; }
    public decimal ImpuestoUsd { get; private set; }
    public decimal TotalUsd => ImporteUsd + ImpuestoUsd;

    protected ReciboCompra() { }   // para EF

    protected ReciboCompra(int clienteId, decimal importeUsd)
    {
        if (importeUsd <= 0)                                                     // RF4
            throw new ReglaDeNegocioException("El importe debe ser mayor que cero.");

        Numero = Guid.CreateVersion7();
        ClienteId = clienteId;
        FechaUtc = DateTime.UtcNow;
        ImporteUsd = importeUsd;
    }

    // Cada subtipo sabe qué impuesto le corresponde
    protected abstract decimal CalcularImpuesto();

    // RF5: se calcula una vez, al emitir, y queda guardado.
    // La llama el constructor de cada subtipo, cuando ya tiene todos sus datos.
    protected void Emitir() =>
        ImpuestoUsd = Math.Round(CalcularImpuesto(), 2, MidpointRounding.AwayFromZero);
}

public sealed class ReciboMinorista : ReciboCompra
{
    public const decimal TopeSinImpuestoUsd = 1000m;
    public const decimal TasaSiExcede = 0.50m;

    private ReciboMinorista() { }   // para EF

    public ReciboMinorista(int clienteId, decimal importeUsd) : base(clienteId, importeUsd) => Emitir();

    protected override decimal CalcularImpuesto() =>                             // RF1
        ImporteUsd > TopeSinImpuestoUsd ? ImporteUsd * TasaSiExcede : 0m;
}

public sealed class ReciboMayorista : ReciboCompra
{
    public const decimal Tasa = 0.05m;

    public string CodigoImportacion { get; private set; } = "";

    private ReciboMayorista() { }   // para EF

    public ReciboMayorista(int clienteId, decimal importeUsd, string codigoImportacion)
        : base(clienteId, importeUsd)
    {
        CodigoImportacion = ValidarCodigo(codigoImportacion);                     // RF3
        Emitir();
    }

    protected override decimal CalcularImpuesto() => ImporteUsd * Tasa;           // RF2

    private static string ValidarCodigo(string codigo) =>
        Regex.IsMatch(codigo, "^IMP-[0-9]{6}$")
            ? codigo
            : throw new ReglaDeNegocioException("El código de importación debe tener el formato IMP-000000.");
}
```

Por qué `Emitir()` lo llama cada subtipo y no la base: si el constructor de la base llamara a `CalcularImpuesto()`, el método del subtipo correría antes de que el subtipo asignara sus propios datos, como `CodigoImportacion`.

**`Id` y `Numero`, dos identificadores con roles distintos.**
- **Opinión:** el `Id` entero es la clave primaria y la que usan las claves foráneas. El `Numero` (`Guid`) es el que sale hacia afuera: en la API, en una URL o impreso en el recibo, para no exponer un número correlativo.
- Para garantizar que el `Numero` no se repita alcanza con un índice único. La documentación lo aconseja así: *"If you just want to enforce uniqueness on a column, define a unique index rather than an alternate key"* («si sólo querés garantizar que los valores de una columna no se repitan, definí un *unique index* en lugar de una *alternate key*») [51].
- `Guid.CreateVersion7()` (.NET 9 o posterior) genera un GUID que incluye la marca de tiempo.

**El caso de uso aplica RF6** con el tipo del cliente (`Cliente.EsMayorista`, §5.2):

```csharp
public sealed record EmitirReciboComando(int ClienteId, decimal ImporteUsd, string? CodigoImportacion);

public sealed class EmitirRecibo(IClienteRepositorio clientes, IReciboRepositorio recibos)
{
    public async Task<Guid> EjecutarAsync(EmitirReciboComando cmd, CancellationToken ct = default)
    {
        var cliente = await clientes.ObtenerAsync(cmd.ClienteId, ct)
            ?? throw new ReglaDeNegocioException("El cliente no existe.");

        ReciboCompra recibo = cliente.EsMayorista                                 // RF6
            ? new ReciboMayorista(cliente.Id, cmd.ImporteUsd, cmd.CodigoImportacion ?? "")
            : new ReciboMinorista(cliente.Id, cmd.ImporteUsd);

        await recibos.AgregarAsync(recibo, ct);
        return recibo.Numero;   // hacia afuera se devuelve el Guid, no el Id
    }
}
```

**Las pruebas salen de los criterios EF1 a EF4:**

```csharp
public class RecibosTests
{
    [Theory]                       // EF1 y EF2 → RF1
    [InlineData(1000, 0)]
    [InlineData(1200, 600)]
    public void Minorista_paga_50_por_ciento_si_supera_el_tope(int importe, int impuesto) =>
        Assert.Equal((decimal)impuesto, new ReciboMinorista(1, importe).ImpuestoUsd);

    [Fact]                         // EF3 → RF2
    public void Mayorista_paga_5_por_ciento() =>
        Assert.Equal(50m, new ReciboMayorista(1, 1000m, "IMP-123456").ImpuestoUsd);

    [Fact]                         // EF4 → RF3
    public void Mayorista_sin_codigo_valido_se_rechaza() =>
        Assert.Throws<ReglaDeNegocioException>(() => new ReciboMayorista(1, 1000m, "123"));
}
```

### 5.4 Estrategias de mapeo de la herencia: TPH, TPT y TPC

La jerarquía de recibos se puede guardar de tres maneras. Las reglas de dominio de §5.3 no cambian: cambia sólo la forma de las tablas.

**TPH (*table per hierarchy*): una tabla para toda la jerarquía.** *"By default, EF maps the inheritance using the table-per-hierarchy (TPH) pattern"* («por defecto, EF mapea la herencia con el patrón *table-per-hierarchy (TPH)*») [46]. Una columna discriminadora dice de qué tipo es cada fila. Por defecto se llama `Discriminator` [46]; acá se la llama `Tipo` y se fijan sus valores:

```csharp
public sealed class ReciboConfig : IEntityTypeConfiguration<ReciboCompra>
{
    public void Configure(EntityTypeBuilder<ReciboCompra> e)
    {
        e.ToTable("Recibos");
        e.HasIndex(r => r.Numero).IsUnique();             // el Guid: único, sin ser clave
        e.Property(r => r.ImporteUsd).HasPrecision(18, 2);
        e.Property(r => r.ImpuestoUsd).HasPrecision(18, 2);
        e.Ignore(r => r.TotalUsd);                        // calculado: no se guarda

        e.HasDiscriminator<string>("Tipo")
         .HasValue<ReciboMinorista>("Minorista")
         .HasValue<ReciboMayorista>("Mayorista");
    }
}

public sealed class ReciboMayoristaConfig : IEntityTypeConfiguration<ReciboMayorista>
{
    public void Configure(EntityTypeBuilder<ReciboMayorista> e) =>
        e.Property(r => r.CodigoImportacion).HasMaxLength(10);
}
```

`HasPrecision(18, 2)` fija el tipo de la columna en `decimal(18,2)` [54].

**Diagrama 43. Tablas con herencia TPH** (todo el modelo del capítulo 5)

```mermaid
erDiagram
    Clientes ||--o| Domicilios : "tiene"
    Clientes |o--o| Usuarios : "su cuenta"
    Usuarios ||--o{ UsuarioRoles : "recibe"
    Roles ||--o{ UsuarioRoles : "se asigna en"
    Clientes ||--o{ Recibos : "emite"
    Clientes {
        int Id PK
        string Dni UK
        string Nombre
        int Tipo "minorista o mayorista"
        int UsuarioId FK "NULL si no tiene cuenta"
    }
    Usuarios {
        int Id PK
        string Nombre
    }
    Domicilios {
        int Id PK
        int ClienteId FK, UK
        string Calle
        string Numero
        string Localidad
        string CodigoPostal
    }
    Roles {
        int Id PK
        string Nombre
    }
    UsuarioRoles {
        int RolesId PK, FK
        int UsuariosId PK, FK
    }
    Recibos {
        int Id PK
        guid Numero UK
        int ClienteId FK
        string Tipo "discriminador"
        datetime FechaUtc
        decimal ImporteUsd
        decimal ImpuestoUsd
        string CodigoImportacion "NULL en minoristas"
    }
```

Los nombres de las columnas de `UsuarioRoles` siguen la convención que muestra la documentación con `PostsId` y `TagsId` [44].

**TPT (*table per type*): una tabla por cada tipo.** Hay una tabla para la base y una por cada subtipo. Se activa con `UseTptMappingStrategy()` [46]:

```csharp
// en ReciboConfig, en lugar del discriminador:
e.UseTptMappingStrategy();

// y en la configuración de cada subtipo:
//   ReciboMinorista → e.ToTable("RecibosMinoristas");
//   ReciboMayorista → e.ToTable("RecibosMayoristas");
```

**Diagrama 44. Recibos con herencia TPT**

```mermaid
erDiagram
    Clientes ||--o{ Recibos : "emite"
    Recibos ||--o| RecibosMinoristas : "es un"
    Recibos ||--o| RecibosMayoristas : "es un"
    Recibos {
        int Id PK
        guid Numero UK
        int ClienteId FK
        datetime FechaUtc
        decimal ImporteUsd
        decimal ImpuestoUsd
    }
    RecibosMinoristas {
        int Id PK, FK
    }
    RecibosMayoristas {
        int Id PK, FK
        string CodigoImportacion
    }
```

**TPC (*table per concrete type*): una tabla completa por cada tipo concreto.** No hay tabla para la base abstracta. Se activa con `UseTpcMappingStrategy()` [46], con el mismo `ToTable` por subtipo que en TPT.
- **La clave cambia.** Un `Id` no se puede repetir entre las dos tablas, y *"standard Identity columns don't work with TPC"* («las columnas *Identity* estándar no funcionan con TPC») [46].
- En SQL Server, EF usa por defecto una secuencia compartida (en el ejemplo de la documentación, `AnimalSequence`) [46].

**Diagrama 45. Recibos con herencia TPC**

```mermaid
erDiagram
    Clientes ||--o{ RecibosMinoristas : "emite"
    Clientes ||--o{ RecibosMayoristas : "emite"
    RecibosMinoristas {
        int Id PK "de una secuencia compartida"
        guid Numero UK
        int ClienteId FK
        datetime FechaUtc
        decimal ImporteUsd
        decimal ImpuestoUsd
    }
    RecibosMayoristas {
        int Id PK "de la misma secuencia"
        guid Numero UK
        int ClienteId FK
        datetime FechaUtc
        decimal ImporteUsd
        decimal ImpuestoUsd
        string CodigoImportacion
    }
```

**Comparación:**

| | TPH | TPT | TPC |
|---|---|---|---|
| Tablas para los recibos | 1 | 3: base + 2 subtipos | 2: una por subtipo |
| Columna discriminadora | sí (`Tipo`) | no | no |
| `CodigoImportacion` | admite nulos: *"Database columns are automatically made nullable as necessary when using TPH mapping"* («con el mapeo TPH, las columnas de la base pasan a ser *nullable* automáticamente cuando hace falta») [46]; la base no puede exigirlo, lo exige RF3 en el dominio | puede ser obligatoria en `RecibosMayoristas` | puede ser obligatoria en `RecibosMayoristas` |
| Clave `Id` | identity | la de la tabla base | secuencia compartida [46] |
| Rendimiento, según Microsoft | la referencia | *"In many cases, TPT shows inferior performance when compared to TPH."* («en muchos casos, TPT rinde peor que TPH.») [46] | *"similar performance characteristics to TPH, but is slightly slower when selecting entities of all types"* («un rendimiento parecido al de TPH, pero es algo más lento al seleccionar *entities* de todos los tipos») [46]; *"really excels when querying for entities of a single leaf type"* («se luce de verdad al consultar *entities* de un solo *leaf type*») [47] |
| Benchmark publicado [47] | 149,0 ms | 312,9 ms | 158,2 ms |

- La documentación recomienda *"Use TPT only if constrained to do so by external factors"* («usá TPT sólo si factores externos te obligan») [46], y *"it's recommended to carefully measure before committing to a choice"* («se recomienda medir con cuidado antes de comprometerse con una opción») [47].
- **Opinión:** para los recibos conviene TPH. Son dos subtipos que se diferencian en una sola columna, y la consulta más común, «todos los recibos de un cliente», mezcla los dos tipos.

### 5.5 Composición

El principio clásico es *"Favor object composition over class inheritance"* («preferí la *object composition* antes que la *class inheritance*») [57]. Las dos relaciones expresan cosas distintas:

- **Herencia: «es un».** Un `ReciboMayorista` *es un* `ReciboCompra`. Conviene cuando los subtipos tienen datos o comportamiento propios: acá, `CodigoImportacion` y su forma de calcular el impuesto.
- **Composición: «tiene un», y la parte no vive sin el todo.** Un `Cliente` *tiene un* domicilio, y ese domicilio no existe sin el cliente.

**La composición es una idea del dominio. En EF Core se puede guardar de tres maneras:**

```csharp
// El domicilio como valor, sin identidad propia
public sealed record Direccion(string Calle, string Numero, string Localidad, string CodigoPostal);

// En Cliente: public Direccion? Direccion { get; private set; }

// Opción 2, tipo propio (owned): columnas dentro de la tabla Clientes
e.OwnsOne(u => u.Direccion);         // Direccion_Calle, Direccion_Numero, …

// Opción 3, tipo complejo (EF Core 8 o posterior)
e.ComplexProperty(u => u.Direccion);
```

| | 1. Entidad 1 a 1 (§5.2) | 2. Tipo propio (`OwnsOne`) | 3. Tipo complejo (`ComplexProperty`) |
|---|---|---|---|
| Tabla | propia (`Domicilios`) | la del dueño: *"by default reference owned types are mapped to the same table as the owner"* («por defecto, los *reference owned types* se mapean a la misma tabla que su *owner*») [48] | la del dueño |
| Columnas | las de su tabla | patrón `Navegación_Propiedad`, por ejemplo `Direccion_Calle` [48] | en la tabla del dueño |
| Identidad | `Id` propio | depende del dueño | *"doesn't have an identity of its own"* («no tiene identidad propia») [49] |
| Semántica | referencia | referencia | *"Value semantics (properties are copied)"* («*Value semantics* (las propiedades se copian)») [49] |
| Opcional | sí | sí | desde EF Core 10, con al menos una propiedad requerida [49] [50] |
| Cómo la encuentra EF | por convención | con `OwnsOne` | *"complex types are not discovered by convention"* («los *complex types* no se descubren por *convention*») [49] |

- Un tipo complejo puede ser una clase o un `record`; desde EF Core 10, también un `struct` [49].
- **Opinión:** si el domicilio sólo importa por su valor (nadie lo busca por su cuenta ni lo comparte), el tipo complejo expresa mejor la composición. Si se consulta solo o crece con historia propia (domicilios anteriores, validaciones postales), conviene la entidad 1 a 1.

**Opinión: la composición también es una alternativa a la herencia para las reglas.** Si mañana el impuesto variara por fecha o por provincia, sin datos nuevos en el recibo, una política compuesta escalaría mejor que sumar subclases:

```csharp
public interface IPoliticaImpositiva
{
    decimal Calcular(decimal importeUsd);
}

public sealed class PoliticaMinorista : IPoliticaImpositiva
{
    public decimal Calcular(decimal importeUsd) => importeUsd > 1000m ? importeUsd * 0.50m : 0m;
}
```

En este ejemplo gana la herencia, porque los subtipos tienen datos distintos (`CodigoImportacion`) y eso es justo lo que mapean TPH, TPT y TPC.

### 5.6 Consultas sobre el modelo

```csharp
// Cliente con su domicilio, en una sola consulta (carga anticipada)
var cliente = await db.Clientes
    .Include(c => c.Domicilio)
    .SingleAsync(c => c.Id == id, ct);

// Su cuenta con sus roles, si entra al sistema: los roles son de Usuario (§5.2), no de Cliente
var cuenta = await db.Usuarios
    .Include(u => u.Roles)
    .SingleOrDefaultAsync(u => u.Id == cliente.UsuarioId, ct);

// Todos los recibos de un cliente: cada elemento es ReciboMinorista o ReciboMayorista
var recibos = await db.Recibos
    .Where(r => r.ClienteId == id)
    .OrderByDescending(r => r.FechaUtc)
    .ToListAsync(ct);

// Sólo los mayoristas
var mayoristas = await db.RecibosMayoristas.ToListAsync(ct);

// Ver el SQL de una consulta sin ejecutarla
string sql = db.Recibos.Where(r => r.ClienteId == id).ToQueryString();
```

- `Include` sirve *"to specify related data to be included in query results"* («para indicar qué *related data* se incluyen en los resultados de la consulta») [58].
- Para la consulta de mayoristas: *"When querying for derived entities, which use the TPH pattern, EF Core adds a predicate"* («al consultar *derived entities* que usan el patrón TPH, EF Core agrega un *predicate*») sobre la columna discriminadora [46].
- `ToQueryString()` devuelve *"the SQL that the query would execute"* («el SQL que ejecutaría la consulta») [55]. Sirve para comparar el SQL de TPH, TPT y TPC con la misma consulta.

### 5.7 Compilación: del modelo al SQL

**En tiempo de diseño** (al correr `dotnet ef`):
- El proyecto de inicio *"is the one that the tools build and run"* («es el que las herramientas compilan y ejecutan») [40]. Por eso cada comando compila primero, salvo con `--no-build`: *"Intended to be used when the build is up-to-date"* («pensado para cuando el *build* está al día») [40].
- Para obtener el `DbContext`, las herramientas lo piden al proveedor de servicios de la aplicación. Si existe un `IDesignTimeDbContextFactory<TContext>`, *"the tools use it instead of the other creation patterns"* («las herramientas lo usan en lugar de los otros *creation patterns*») [53]. Sirve cuando el proyecto de inicio no puede armar el contexto solo.

**El modelo compilado** (al arrancar la aplicación):
- *"Compiled models can improve EF Core startup time for applications with large models"* («los *compiled models* pueden mejorar el tiempo de arranque de EF Core en aplicaciones con modelos grandes») [52]. Se generan con `dotnet ef dbcontext optimize`, que *"Generates a compiled version of the model used by the DbContext and precompiles queries"* («genera una versión compilada del modelo que usa el *DbContext* y precompila las consultas») [40].
- El costo es que hay que mantenerlo: *"The model must be manually synchronized by regenerating it any time the model definition or configuration change"* («el modelo se tiene que sincronizar a mano, regenerándolo cada vez que cambian su definición o su configuración») [52].
- Tiene limitaciones. La documentación nombra, entre otras, *"Global query filters are not supported"* («los *Global query filters* no están soportados») [52].
- **Opinión:** con un modelo chico como este no hace falta. Conviene medir el arranque antes de agregarlo.

**Las consultas:**
- EF compila cada consulta LINQ y la guarda: *"EF caches queries by the query tree shape"* («EF guarda las consultas en caché según la forma del *query tree*») [52].
- Para una consulta muy usada existe la consulta compilada, que *"bypasses the cache lookup, and provides the most optimized way to execute a query in EF Core"* («se saltea la búsqueda en la caché y es la forma más optimizada de ejecutar una consulta en EF Core») [52]:

```csharp
private static readonly Func<AppDbContext, Guid, Task<ReciboCompra?>> ReciboPorNumero =
    EF.CompileAsyncQuery((AppDbContext db, Guid numero) =>
        db.Recibos.SingleOrDefault(r => r.Numero == numero));

// uso: var recibo = await ReciboPorNumero(db, numero);
```

- La mejora es chica. En el benchmark de la documentación, 564,2 µs contra 671,6 µs, y la propia página pide *"benchmark on your platform before making any decisions"* («hacé un *benchmark* en tu plataforma antes de tomar cualquier decisión») [52].

### 5.8 Generación de scripts

Los comandos de §5.9 aplicados a este modelo (con los mismos `--project` y `--startup-project`):

```bash
# 1. Generar la migración con roles, domicilio y recibos
dotnet ef migrations add RolesDomicilioYRecibos

# 2. SQL de esa migración, para revisar o entregar a un DBA
dotnet ef migrations script <última aplicada> RolesDomicilioYRecibos -o roles-domicilio-recibos.sql

# 3. SQL idempotente: sirve para una base en cualquier punto del historial
dotnet ef migrations script --idempotent -o migraciones.sql

# 4. SQL del modelo completo, sin pasar por las migraciones
dotnet ef dbcontext script -o esquema-completo.sql
```

- `--idempotent` genera *"a script that can be used on a database at any migration"* («un script que se puede usar sobre una base que esté en cualquier *migration*») [40]. Sin `--output`, *"the command writes the script to standard output"* («el comando escribe el script en la salida estándar») [40].
- `dbcontext script` *"Generates a SQL script from the DbContext. Bypasses any migrations."* («genera un script SQL a partir del *DbContext*. Saltea todas las *migrations*.») [40] No sirve para actualizar una base existente, pero sí para mirar el esquema completo.
- **Opinión, como ejercicio:** cambiar la estrategia de la jerarquía (TPH, TPT, TPC), correr `dotnet ef dbcontext script` con cada una y comparar el SQL. Es la forma más directa de ver qué hace cada estrategia.

### 5.9 Migraciones: cómo evoluciona la base

#### Cómo genera y versiona EF Core las migraciones

**Sí hay versionado, en dos lugares:**

- **En el código.** Cada migración es un archivo cuyo nombre empieza con una marca de tiempo: *"The timestamp in the filename helps keep them ordered chronologically so you can see the progression of changes."* («la marca de tiempo en el nombre del archivo ayuda a mantenerlas en orden cronológico, para que se vea cómo fueron avanzando los cambios.») [39] Los archivos van al repositorio, así que cada commit tiene su lista de migraciones.
- **En cada base.** *"EF Core records all applied migrations in a special history table"* («EF Core anota todas las *migrations* aplicadas en una *history table* especial») [38], llamada `__EFMigrationsHistory` [39]. La versión del esquema de una base es la última migración anotada ahí.

No es versionado semántico (1.2.3): es una **secuencia lineal** de cambios. Cada migración se aplica una sola vez por base, en orden.

**Diagrama 46. El ciclo de una migración**

```mermaid
flowchart LR
    M["Cambio en el modelo<br/>(entidad o configuración)"] --> A["dotnet ef migrations add"]
    A --> F["3 archivos en Migrations/<br/>migración, Designer, snapshot"]
    F --> R["Revisión y commit"]
    R --> CI["CI: has-pending-model-changes"]
    CI --> S["script o bundle"]
    S --> AP["Aplicar en la base"]
    AP --> H[("__EFMigrationsHistory")]
```

**Los pasos con `dotnet`.** En el ejemplo, las migraciones viven en `Distribuidora.Infrastructure` y el proyecto de inicio es `Distribuidora.Api`.

1. **Preparar, una sola vez.** La herramienta se puede instalar global (`dotnet tool install --global dotnet-ef`) o como herramienta local, declarada en un manifiesto dentro del repositorio [40]. La local deja la versión fija junto al código:

   ```bash
   dotnet new tool-manifest
   dotnet tool install dotnet-ef --version <la misma versión que EF Core>
   dotnet add Distribuidora.Api package Microsoft.EntityFrameworkCore.Design
   ```

   El último paquete hace falta porque *"Before you can use the tools on a specific project, you'll need to add the `Microsoft.EntityFrameworkCore.Design` package to it."* («antes de poder usar las herramientas en un proyecto, hay que agregarle el paquete `Microsoft.EntityFrameworkCore.Design`.») [40]

2. **Generar la migración** después de cambiar el modelo:

   ```bash
   dotnet ef migrations add AgregarEmail \
     --project Distribuidora.Infrastructure \
     --startup-project Distribuidora.Api
   ```

   `--project` es el proyecto donde están el `DbContext` y las migraciones. `--startup-project` es el proyecto de inicio, de donde EF toma la configuración, por ejemplo la cadena de conexión [40]. *"Three files are added to your project under the Migrations directory"* («se agregan tres archivos al proyecto, en la carpeta *Migrations*») [39]:

   ```text
   Distribuidora.Infrastructure/Migrations/
   ├─ 20260422143000_AgregarEmail.cs            Up() aplica, Down() revierte
   ├─ 20260422143000_AgregarEmail.Designer.cs   metadatos que usa EF
   └─ AppDbContextModelSnapshot.cs              foto del modelo actual
   ```

   (Ilustrativo: los nombres son los del ejemplo 1 de más abajo, que parte de una versión de Cliente sin email.)

   El snapshot es la referencia para la próxima migración: se usa *"to determine what changed when adding the next migration"* («para determinar qué cambió al agregar la próxima *migration*») [39].

3. **Revisar la migración antes del commit.**
   - EF no adivina intenciones: *"EF Core is generally unable to know when the intention is to drop a column and create a new one (two separate changes), and when a column should be renamed."* («en general, EF Core no puede saber cuándo la intención es borrar una columna y crear otra nueva (dos cambios separados) y cuándo hay que renombrarla.») Si se renombra una propiedad y la migración se aplica tal cual, *"all your customer names will be lost"* («se van a perder todos los nombres de tus clientes») [39].
   - Los cambios de datos, como copiar o rellenar una columna, tampoco los genera: se agregan a mano con `migrationBuilder.Sql(...)`, como el relleno del paso 3 del ejemplo 1.
   - Si la migración todavía no se aplicó en ninguna base compartida, se deshace con `dotnet ef migrations remove`. Microsoft advierte: *"Avoid removing any migrations which have already been applied to production databases."* («evitá quitar *migrations* que ya se aplicaron en bases de producción.») [39]

4. **Controlar en CI** que nadie cambió el modelo sin generar su migración: `dotnet ef migrations has-pending-model-changes`, disponible desde EF Core 8.0 [39].

5. **Preparar lo que se va a aplicar** [13]:

   ```bash
   # SQL entre dos migraciones, para revisar o entregar a un DBA
   dotnet ef migrations script Inicial AgregarEmail -o agregar-email.sql

   # SQL idempotente: consulta el historial y aplica sólo lo que falta
   dotnet ef migrations script --idempotent -o migraciones.sql

   # o un ejecutable autónomo (efbundle)
   dotnet ef migrations bundle
   ./efbundle --connection "<cadena de conexión>"
   ```

   Todos los comandos llevan los mismos `--project` y `--startup-project` del paso 2; acá se omiten para que se lean mejor.

6. **Aplicar.**
   - En desarrollo: `dotnet ef database update`.
   - En producción: el script o el bundle, como un paso propio del despliegue [13].
   - Para llevar una base hasta una migración concreta: `dotnet ef database update AgregarEmail`. Según la documentación, *"this can be used to roll back to an earlier migration as well"* («esto también sirve para volver a una *migration* anterior») [13].

**En equipo.** Si dos personas agregan migraciones en ramas distintas, el snapshot de la segunda no incluye los cambios de la primera [41]. Microsoft pide *"Don't resolve parallel migrations by sorting or renaming their files"* («no resuelvas las *parallel migrations* reordenando ni renombrando sus archivos»). Lo que indica es quitar la migración propia, traer los cambios del otro y volver a generarla sobre el snapshot combinado [41].

**Opinión: por qué importa en el esquema A.** Las migraciones viven en Infrastructure y viajan compiladas dentro de cada host. Si cada host las aplicara al arrancar con `Database.Migrate()`, el primer host nuevo aplicaría también la migración de *contraer*, con hosts viejos todavía vivos. Con expand/contract hay que decidir **cuándo** corre cada migración. Por eso conviene aplicarlas como un paso separado del despliegue, como recomienda [13].

#### Ejemplo con la entidad Cliente

*Ejemplo ilustrativo para el esquema A: el Portal y el Admin comparten la entidad y la base.* Se parte de una versión anterior de la entidad del §3: todavía sin email ni tipo de cliente, y sin las reglas, para que se vea sólo el cambio de esquema.

- El código es EF Core estándar.
- El SQL de relleno está escrito para SQL Server; en otro motor cambia la sintaxis.
- Siempre conviene revisar la migración que genera EF antes de aplicarla [13].
- Los comandos `dotnet ef` son los de la subsección anterior. Se omiten `--project` y `--startup-project`, que son siempre los mismos.

**Punto de partida.** La versión 1 del núcleo, que tienen los dos hosts:

```csharp
public class Cliente
{
    public int Id { get; set; }
    public string Dni { get; set; } = "";
    public string Nombre { get; set; } = "";
    public string? Telefono { get; set; }
}
```

**Un dato de EF Core que explica todo lo que sigue.** EF no hace `SELECT *`: cada consulta y cada `INSERT` llevan la lista de columnas que conoce el modelo de ese host. Por eso:

- **al leer**, un host viejo ignora las columnas nuevas, porque no las pide;
- **al insertar**, un host viejo no manda las columnas nuevas. Si una columna nueva es obligatoria y no tiene un valor por defecto en la base, ese `INSERT` falla. Por eso, en el paso de expandir, la columna nueva se agrega admitiendo nulos, o como obligatoria pero con un valor por defecto en la base (`defaultValue:` en la migración);
- un host viejo tampoco tolera que cambie de tipo, se vuelva obligatoria o desaparezca una columna que sí conoce.

Se puede comprobar en el log de SQL, activándolo con `optionsBuilder.LogTo(Console.WriteLine)`.

#### Ejemplo 1: agregar el email (cambio aditivo)

Sobre el nombre: conviene llamar al campo `Email`, porque una dirección de Gmail es un caso particular de email.

**1. Expandir.** En la versión 2 del núcleo, la propiedad nueva admite nulos:

```csharp
public class Cliente
{
    public int Id { get; set; }
    public string Dni { get; set; } = "";
    public string Nombre { get; set; } = "";
    public string? Telefono { get; set; }
    public string? Email { get; set; }   // nueva y opcional
}
```

Se genera la migración con `dotnet ef migrations add AgregarEmail`. EF compara el modelo con el snapshot y escribe algo así:

```csharp
public partial class AgregarEmail : Migration
{
    protected override void Up(MigrationBuilder migrationBuilder)
    {
        migrationBuilder.AddColumn<string>(
            name: "Email",
            table: "Clientes",
            nullable: true);   // clave: los hosts v1 insertan sin Email
    }

    protected override void Down(MigrationBuilder migrationBuilder)
    {
        migrationBuilder.DropColumn(name: "Email", table: "Clientes");
    }
}
```

La migración se aplica **antes** de desplegar cualquier host, porque los hosts v1 no la notan:

```bash
dotnet ef migrations script Inicial AgregarEmail -o agregar-email.sql
```

**¿Y si el email tuviera que ser obligatorio desde el primer día?** Si la columna nueva se agrega como obligatoria y sin valor por defecto, los `INSERT` de los hosts v1 fallan, porque no mandan el email. Hay dos salidas:

- **La de este ejemplo:** opcional ahora y obligatoria en el paso 3, cuando ya no queden hosts v1.
- **Obligatoria, con un valor por defecto en la base:** en el modelo v2 se configura `HasDefaultValue("")`, y la migración agrega la columna con `nullable: false, defaultValue: ""`. Microsoft lo describe así: *"if a row is inserted without a value for that column, the default value will be used"* («si se inserta una fila sin valor para esa columna, se usa el *default value*»); además, las filas que ya existían reciben ese valor [42]. El costo: mientras queden hosts v1, siguen creando clientes con email vacío. La columna es obligatoria, pero el dato no.

**Ojo con las migraciones generadas.** Cuando la propiedad nueva es obligatoria, EF puede escribir un `defaultValue` por su cuenta. En el ejemplo de la documentación, un `DateTime` nuevo llega con `defaultValue: new DateTime(1, 1, 1, ...)` [39]. Es un relleno técnico, no un dato del negocio: conviene revisarlo.

**2. Migrar.** Primero se despliega el Portal v2; el Admin sigue en v1 unos días más. Todo funciona:

- el Admin v1 no pide la columna `Email` en sus consultas;
- cuando el Admin v1 crea un cliente, no manda `Email` y la base guarda `NULL`, que está permitido.

**3. Contraer.** Un campo opcional nuevo no deja nada viejo que quitar, así que el cambio termina en el paso 2. El paso 3 sólo aparece si el negocio decide que el email sea **obligatorio**. Y recién se hace cuando todos los hosts están en v2 y ya escriben el email: si quedara un Admin v1, sus `INSERT` sin email fallarían.

En el modelo, `Email` pasa a `string` (sin `?`) y se genera la migración con `dotnet ef migrations add EmailObligatorio`. EF escribe el `AlterColumn`; conviene revisar si además agregó un `defaultValue`. El `UPDATE` de la línea a) se agrega a mano:

```csharp
protected override void Up(MigrationBuilder migrationBuilder)
{
    // a) completar los clientes viejos; con algún NULL, el ALTER falla
    migrationBuilder.Sql("UPDATE Clientes SET Email = '' WHERE Email IS NULL");

    // b) recién ahora, obligatorio
    migrationBuilder.AlterColumn<string>(
        name: "Email",
        table: "Clientes",
        nullable: false,
        oldClrType: typeof(string),
        oldNullable: true);
}
```

El `''` es un relleno de ejemplo: el valor real lo define el negocio. La migración se aplica recién cuando no queda ningún host v1:

```bash
dotnet ef migrations script AgregarEmail EmailObligatorio -o email-obligatorio.sql
```

| Paso | Base | Migración | Portal | Admin |
|---|---|---|---|---|
| Inicio | sin `Email` | `Inicial`, ya aplicada | v1 | v1 |
| 1. Expandir | `Email` admite nulos | `AgregarEmail` | v1 | v1 |
| 2. Migrar | igual | — | v2: escribe `Email` | v1, después v2 |
| 3. Contraer (sólo si pasa a obligatorio) | `Email` no admite nulos | `EmailObligatorio` | v2 | v2 |

#### Ejemplo 2: el tipo de cliente se vuelve obligatorio (cambio que rompe)

**De dónde sale.** De H6 (§1.4): «Como persona de administración, quiero indicar si un cliente es minorista o mayorista, para habilitar lo que puede comprar». RF6 lo usa: «Sólo a un cliente mayorista se le emiten recibos mayoristas» (§1.5). En la lista del 30/3, H6 va antes que H8, y H8 se construye en el ciclo 3 (hoja 42). Cuando llega H6, la tabla `Clientes` ya tiene en producción los clientes que cargó administración, y ninguno trae su tipo. El modelo del capítulo 5 termina con `Tipo` obligatorio (§5.2).

**Lo que rompe: agregarlo obligatorio de una vez.** Supongamos que se agrega `public TipoCliente Tipo` y se aplica la migración que genera EF:

- EF puede escribir la columna con `defaultValue: 0` («Ojo con las migraciones generadas», más arriba). El 0 es `Minorista`: todos los clientes que ya estaban, y los que dé de alta un host v1, quedan como minoristas. Nada se cae, pero RF6 les niega el recibo mayorista a los mayoristas.
- Sin ese valor por defecto, el `ALTER` falla sobre las filas que ya existen. Y aunque pasara, el Admin v1 no manda `Tipo` en sus `INSERT`: cada alta de un cliente fallaría.

El dato que falta no lo puede inventar una migración: lo sabe administración, cliente por cliente.

**1. Expandir.** Se agrega la columna admitiendo nulos. Los hosts v1 no la notan.

Versión 2 del núcleo:

```csharp
public class Cliente
{
    public int Id { get; set; }
    public string Dni { get; set; } = "";
    public string Nombre { get; set; } = "";
    public string? Telefono { get; set; }
    public string? Email { get; set; }

    public TipoCliente? Tipo { get; set; }   // nueva: NULL mientras nadie indique el tipo

    public bool EsMayorista => Tipo == TipoCliente.Mayorista;   // RF6
}

public enum TipoCliente { Minorista, Mayorista }
```

La migración del paso 1 se genera con `dotnet ef migrations add AgregarTipoCliente`. EF guarda el `enum` como entero:

```csharp
public partial class AgregarTipoCliente : Migration
{
    protected override void Up(MigrationBuilder migrationBuilder)
    {
        // admite nulos: los hosts v1 insertan sin Tipo, y las filas viejas no lo tienen
        migrationBuilder.AddColumn<int>(
            name: "Tipo",
            table: "Clientes",
            nullable: true);
    }

    protected override void Down(MigrationBuilder migrationBuilder)
    {
        migrationBuilder.DropColumn(name: "Tipo", table: "Clientes");
    }
}
```

Se aplica antes de desplegar cualquier host v2. Se supone que la última migración aplicada es `AgregarEmail`:

```bash
dotnet ef migrations script AgregarEmail AgregarTipoCliente -o agregar-tipo.sql
```

**2. Migrar.** Se mueven dos cosas: los hosts y los datos.

- **Los hosts,** de a uno. Primero el Portal v2, que emite los recibos de H8 y lee el tipo; el Admin sigue en v1 unos días y da de alta clientes sin `Tipo`, que queda en `NULL`. Después, el Admin v2, que pide el tipo en cada alta.
- **Los datos.** Administración indica, desde el Admin v2, el tipo de cada cliente que quedó sin él: es H6 misma. Este paso no tiene migración, porque el dato no está en ninguna columna para copiarlo.
- **Al terminar,** no tiene que quedar ningún cliente sin tipo. Se comprueba con `SELECT COUNT(*) FROM Clientes WHERE Tipo IS NULL`, que tiene que dar 0.
- **Ojo:** mientras un cliente no tenga tipo, `EsMayorista` da `false` y el cliente recibiría un recibo minorista. Hay dos defensas: no habilitar los recibos de H8 en el Portal v2 hasta que administración haya indicado, desde el Admin v2, el tipo de todos los clientes, o que el caso de uso rechace a un cliente sin tipo.

**3. Contraer.** Cuando ya no queda ningún host v1 ni ningún cliente sin tipo, `Tipo` pasa a obligatorio. En la versión 3 del núcleo, la propiedad pierde el `?`:

```csharp
public TipoCliente Tipo { get; set; }   // obligatorio, como en el modelo del capítulo 5
```

La migración del paso 3 se genera con `dotnet ef migrations add TipoClienteObligatorio`. EF escribe el `AlterColumn`. Si además agregó un `defaultValue: 0`, hay que sacarlo: completaría como minoristas a los que hayan quedado sin tipo, que es justo lo que este ejemplo evita.

```csharp
protected override void Up(MigrationBuilder migrationBuilder)
{
    // sin defaultValue: si quedó algún NULL, el ALTER falla y avisa que faltó indicar un tipo
    migrationBuilder.AlterColumn<int>(
        name: "Tipo",
        table: "Clientes",
        nullable: false,
        oldClrType: typeof(int),
        oldNullable: true);
}
```

Se aplica antes de desplegar los hosts v3, que ya no saben leer un `NULL` en `Tipo`. Los hosts v2 la toleran: leen el tipo como opcional y lo mandan en cada alta.

```bash
dotnet ef migrations script AgregarTipoCliente TipoClienteObligatorio -o tipo-obligatorio.sql
```

Por eso los hosts no deben aplicar migraciones al arrancar: un host v3 que arrancara con un Admin v1 todavía vivo aplicaría `TipoClienteObligatorio`, y cada alta del Admin v1 fallaría.

| Paso | Base | Migración | Hosts vivos | Condición para dar el paso |
|---|---|---|---|---|
| Inicio | `Clientes` con datos, sin `Tipo` | `AgregarEmail`, ya aplicada | v1 | — |
| 1. Expandir | se agrega `Tipo`, admite nulos | `AgregarTipoCliente` | v1 | ninguna: v1 no nota el cambio |
| 2. Migrar | igual; administración indica el tipo de los clientes que ya estaban | — | v1 y v2 conviven; v2 pide el tipo en cada alta | — |
| 3. Contraer | `Tipo` no admite nulos | se aplica `TipoClienteObligatorio`; después, los hosts v3 | v2, después v3 | no queda ningún v1 ni ningún cliente sin tipo |

**La regla que se repite en los dos ejemplos:** nunca exigir, cambiar ni quitar algo que todavía necesita un host vivo. *Expandir* agrega lo nuevo sin exigirlo; *migrar* mueve los hosts de a uno y completa los datos; *contraer* exige lo nuevo o quita lo viejo cuando ya nadie lo necesita.


### Cerrar la persistencia (paso de implementación IM3)

#### Los casos difíciles

**No completás con lo que suponés, y no decidís por otro** (**Opinión**; los casos son hipotéticos):

| Qué pasa | Qué hacés | Quién decide |
|---|---|---|
| Una migración rompe a una aplicación que todavía no se actualizó (el tipo de cliente pasa a obligatorio) | Se hace en tres pasos, *expand/contract* (§5.9 y §4.5.1): expandir, que agrega lo nuevo sin exigirlo; migrar, que actualiza las aplicaciones y completa los datos; y contraer, que exige lo nuevo o quita lo viejo recién cuando todas las aplicaciones se actualizaron | El equipo, coordinado con el despliegue (ADR-0004) |
| La migración puede perder datos | No se aplica sin respaldo y sin un camino para volver atrás, escritos en la ficha | Quien mantiene el servidor hace el respaldo; el equipo no aplica sin él |
| Alguien quiere borrar clientes «viejos» de la base | No se borran: la baja es lógica (R4), y un recibo fiscal no se borra nunca | La regla R4 y la gerente |
| Un cambio del modelo pide un dato que el negocio no definió (¿el email es obligatorio?) | No se decide en la migración: vuelve al análisis como pregunta | Quien sabe del negocio |

#### En el campo: aplicar una migración en producción

Este paso ocurre en el repositorio, donde se generan y se revisan las migraciones, y en la ventana acordada con quien mantiene el servidor, donde se aplica el script (en el ejercicio, los domingos a la mañana, según la lista de control del capítulo 4).

**Qué escenario vas a encontrar** (**Opinión**): migraciones aplicadas directo desde la máquina de alguien, sin revisar el SQL; respaldos que nadie probó; y aplicaciones de distintas versiones leyendo la misma base.

**Qué preguntás:** «¿este cambio rompe a alguna aplicación que no se actualiza ya?», «¿qué SQL va a correr?», «¿hay respaldo y cómo se vuelve atrás?», «¿quién la aplica y cuándo?».

**Cómo ordenás lo que juntás.** Una ficha por migración que se aplica en producción (hipotética). Esta supone el Portal y el Admin como dos aplicaciones sobre la base (el esquema A de §4.3), con el ADR-0004 todavía proposed en la hoja 41 (**Opinión**):

```text
Hoja 43 · 10/5 (ciclo 3)       Ficha de migración: el tipo de cliente

Migración:       AgregarTipoCliente (§5.9, ejemplo 2, paso 1: expandir); TipoClienteObligatorio
                 (paso 3: contraer) lleva su propia ficha cuando se aplique
Qué cambia:      Clientes suma la columna Tipo (minorista o mayorista, H6), que admite nulos
¿Rompe?:         así, no; obligatoria de una vez, sí: el Admin v1 da de alta sin Tipo
Cómo:            expand/contract en tres pasos: expandir (esta migración); migrar (los hosts
                 pasan a v2 y administración indica el tipo de los clientes que ya estaban);
                 contraer (Tipo obligatorio, cuando no quede ningún host v1 ni cliente sin tipo)
Script:          generado con EF Core y revisado por el equipo antes de aplicar
Respaldo:        el de la noche anterior, comprobado (quien mantiene el servidor)
Ventana:         domingo 10/5, a la mañana
Volver atrás:    el script de reversa, probado en una copia de la base
La aplicó:       quien mantiene el servidor · Verificada: sí, el 10/5
```

Para imprimir: F28, en el [Anexo D](Anexo-D-Formularios-Y-Repositorio.md).

**Cuando terminás: a dónde va.** Lo construido queda completo y va a la revisión del ciclo (§2.3); la ficha queda en la carpeta del diseño, junto a las demás.

#### Repaso del paso

Al terminar tenés que poder decir que sí a cada punto. Si alguno no te suena, la flecha dice a qué parte volver.

1. Sabés que un cliente no es un usuario: el usuario es la cuenta, y en el modelo son dos entidades. → [§5.2](#52-relaciones-uno-a-uno-uno-a-muchos-y-muchos-a-muchos)
2. Mapeaste las relaciones de uno a uno, de uno a muchos y de muchos a muchos. → [Lo esencial](#lo-esencial-21) y [§5.2](#52-relaciones-uno-a-uno-uno-a-muchos-y-muchos-a-muchos)
3. Elegiste cómo se guarda la herencia de los recibos (TPH, TPT o TPC) y lo dejaste en un ADR. → [§5.4](#54-estrategias-de-mapeo-de-la-herencia-tph-tpt-y-tpc)
4. Sabés cuándo un cambio rompe y cómo se hace en tres pasos. → [§5.9](#59-migraciones-cómo-evoluciona-la-base) y [Los casos difíciles](#los-casos-difíciles-16)
5. Ninguna migración se aplica sin script revisado, respaldo y camino de vuelta. → [En el campo](#en-el-campo-aplicar-una-migración-en-producción)

### Qué entregás

- **El modelo de dominio persistido**: clientes, domicilios, recibos y las cuentas de usuario con sus roles (§5.1 a §5.5).
- **ADR-0003**, la herencia de recibos con TPH (§5.4).
- **Las migraciones** y los scripts para revisar o entregar a un DBA (§5.8, §5.9).

### Preguntas de repaso del capítulo 5

1. **¿Qué relación tienen `Usuario` y `Rol`, y cómo la mapea EF Core?** Muchos a muchos, con una tabla de unión (§5.2).
2. **¿Cuándo conviene TPH?** Cuando los subtipos comparten casi todos los datos y la consulta más común los mezcla (§5.4).
3. **¿El domicilio es herencia o composición?** Composición: el domicilio no existe sin el cliente (§5.5).
4. **¿Dónde se ve el versionado de las migraciones?** En la carpeta de migraciones del proyecto y en la tabla de historial de la base (§5.9).
5. **Un cambio que rompe, como una columna que pasa a obligatoria, ¿se aplica de una vez?** No: conviene hacerlo en tres pasos, con *expand and contract* (§4.5.1 y §5.9).

## Anexo A. Referencias

1. Robert C. Martin, *Clean Architecture: A Craftsman's Guide to Software Structure and Design*, Prentice Hall, 2017.
2. Microsoft, "Common web application architectures", en *Architect Modern Web Applications with ASP.NET Core and Azure*. https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures
3. Microsoft, "Data sovereignty per microservice", en *.NET Microservices: Architecture for Containerized .NET Applications*. https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/data-sovereignty-per-microservice
4. Microsoft, "The API gateway pattern versus the direct client-to-microservice communication", en el mismo libro que [3]. https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/direct-client-to-microservice-communication-versus-the-api-gateway-pattern
5. Sam Newman, *Monolith to Microservices*, O'Reilly, 2019. Capítulo 1: monolito modular y monolito distribuido.
6. Sam Newman, "Pattern: Backends For Frontends", 2015. https://samnewman.io/patterns/architectural/bff/
7. Microsoft, eShopOnWeb. Archivado el 13/01/2025; su README remite a la versión comunitaria. https://github.com/dotnet-architecture/eShopOnWeb
8. Scott W. Ambler y Pramod J. Sadalage, *Refactoring Databases: Evolutionary Database Design*, Addison-Wesley, 2006.
9. Danilo Sato, "ParallelChange", martinfowler.com, 2014. https://martinfowler.com/bliki/ParallelChange.html
10. Google, AIP-180, "Backwards compatibility". https://google.aip.dev/180
11. Google, AIP-185, "API Versioning". https://google.aip.dev/185
12. dotnet, aspnet-api-versioning (paquetes `Asp.Versioning.*`). https://github.com/dotnet/aspnet-api-versioning
13. Microsoft, "Applying Migrations" (EF Core). https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying
14. Martin Fowler, "TolerantReader", 2011. https://martinfowler.com/bliki/TolerantReader.html
15. Ian Robinson, "Consumer-Driven Contracts: A Service Evolution Pattern", 2006. https://martinfowler.com/articles/consumerDrivenContracts.html
16. Microsoft, "Send messages from outside a hub" (SignalR). https://learn.microsoft.com/en-us/aspnet/core/signalr/hubcontext
17. Microsoft, "SignalR API design considerations". https://learn.microsoft.com/en-us/aspnet/core/signalr/api-design
18. Microsoft, "ASP.NET Core SignalR hosting and scaling". https://learn.microsoft.com/en-us/aspnet/core/signalr/scale
19. Microsoft, "Security considerations in ASP.NET Core SignalR". https://learn.microsoft.com/en-us/aspnet/core/signalr/security
20. Microsoft, "Authentication and authorization in ASP.NET Core SignalR". https://learn.microsoft.com/en-us/aspnet/core/signalr/authn-and-authz
21. Microsoft, "ASP.NET Core Blazor hosting models". https://learn.microsoft.com/en-us/aspnet/core/blazor/hosting-models
22. Microsoft, "ASP.NET Core SignalR .NET Client". https://learn.microsoft.com/en-us/aspnet/core/signalr/dotnet-client
23. IETF, *OAuth 2.0 for Browser-Based Applications*, publicado como RFC 10017 en 2026 (antes draft-ietf-oauth-browser-based-apps). https://datatracker.ietf.org/doc/draft-ietf-oauth-browser-based-apps/
24. DORA, "Loosely coupled teams". https://dora.dev/capabilities/loosely-coupled-teams/
25. Martin Fowler, "MonolithFirst", 2015. https://martinfowler.com/bliki/MonolithFirst.html
26. S. Ghemawat, R. Grandl, S. Petrovic, M. Whittaker, P. Patel, I. Posva y A. Vahdat, "Towards Modern Development of Cloud Applications", HotOS '23, 2023. https://researchr.org/publication/GhemawatGPWPPV23 · PDF: https://pages.cs.wisc.edu/~rgrandl/papers/ms.pdf
27. Melvin E. Conway, "How Do Committees Invent?", *Datamation*, abril de 1968.

*Referencias agregadas en una versión anterior del documento: las de historias, casos de uso y arquitectura ([28] a [37], hoy citadas en los capítulos 1 a 3) y las de persistencia con EF Core ([38] a [58], capítulo 5). Se numeran a continuación para no renumerar las anteriores.*

28. Robert C. Martin, "The Clean Architecture", 13 de agosto de 2012. https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html
29. Ivar Jacobson et al., *Object-Oriented Software Engineering: A Use Case Driven Approach*, Addison-Wesley, 1992.
30. Mark Seemann, "Composition Root", 28 de julio de 2011. https://blog.ploeh.dk/2011/07/28/CompositionRoot/
31. Agile Alliance, "User Story Template" (glosario). https://agilealliance.org/glossary/user-story-template/
32. Dan North, "What's in a Story?", 11 de febrero de 2007. https://dannorth.net/blog/whats-in-a-story/
33. Ron Jeffries, "Card, Conversation, Confirmation", 30 de agosto de 2001. https://ronjeffries.com/xprog/articles/expcardconversationconfirmation/
34. Bill Wake, "INVEST in Good Stories, and SMART Tasks", 17 de agosto de 2003. https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/
35. Mike Cohn, "User Stories", Mountain Goat Software. https://www.mountaingoatsoftware.com/agile/user-stories
36. Alistair Cockburn, *Writing Effective Use Cases*, Addison-Wesley, 2000 (cap. 7, "Scenarios and Steps", y cap. 8, "Extensions"). https://www.informit.com/store/writing-effective-use-cases-9780201702255
37. Microsoft, "ASP.NET Core Blazor with Entity Framework Core (EF Core)". https://learn.microsoft.com/en-us/aspnet/core/blazor/blazor-ef-core
38. Microsoft, "Migrations Overview" (EF Core). https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/
39. Microsoft, "Managing Migrations" (EF Core). https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/managing
40. Microsoft, "EF Core tools reference (.NET CLI)". https://learn.microsoft.com/en-us/ef/core/cli/dotnet
41. Microsoft, "Migrations in Team Environments" (EF Core). https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/teams
42. Microsoft, "Generated Values" (EF Core, valores por defecto). https://learn.microsoft.com/en-us/ef/core/modeling/generated-properties
43. Microsoft, "Creating and Configuring a Model" (EF Core). https://learn.microsoft.com/en-us/ef/core/modeling/
44. Microsoft, "Many-to-many relationships" (EF Core). https://learn.microsoft.com/en-us/ef/core/modeling/relationships/many-to-many
45. Microsoft, "One-to-one relationships" (EF Core). https://learn.microsoft.com/en-us/ef/core/modeling/relationships/one-to-one
46. Microsoft, "Inheritance" (EF Core, modelado). https://learn.microsoft.com/en-us/ef/core/modeling/inheritance
47. Microsoft, "Modeling for Performance" (EF Core). https://learn.microsoft.com/en-us/ef/core/performance/modeling-for-performance
48. Microsoft, "Owned Entity Types" (EF Core). https://learn.microsoft.com/en-us/ef/core/modeling/owned-entities
49. Microsoft, "Complex types" (EF Core). https://learn.microsoft.com/en-us/ef/core/modeling/complex-types
50. Microsoft, "What's New in EF Core 10". https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-10.0/whatsnew
51. Microsoft, "Keys" (EF Core, sección *Alternate keys*). https://learn.microsoft.com/en-us/ef/core/modeling/keys
52. Microsoft, "Advanced Performance Topics" (EF Core: modelos compilados, consultas compiladas, caché de consultas). https://learn.microsoft.com/en-us/ef/core/performance/advanced-performance-topics
53. Microsoft, "Design-time DbContext Creation" (EF Core). https://learn.microsoft.com/en-us/ef/core/cli/dbcontext-creation
54. Microsoft, "Entity Properties" (EF Core, sección *Precision and scale*). https://learn.microsoft.com/en-us/ef/core/modeling/entity-properties
55. Microsoft, "What's New in EF Core 5.0" (sección sobre `ToQueryString`). https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-5.0/whatsnew
56. Microsoft, "Cascade Delete" (EF Core). https://learn.microsoft.com/en-us/ef/core/saving/cascade-delete
57. Erich Gamma, Richard Helm, Ralph Johnson y John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley, 1994.
58. Microsoft, "Eager Loading of Related Data" (EF Core). https://learn.microsoft.com/en-us/ef/core/querying/related-data/eager

*Referencias agregadas con la sección de corrientes (hoy §1.3).*

59. Kent Beck et al., "Manifesto for Agile Software Development", 2001. https://agilemanifesto.org/
60. Martin Fowler, "User Story", 22 de abril de 2013. https://martinfowler.com/bliki/UserStory.html
61. Ken Schwaber y Jeff Sutherland, *The 2020 Scrum Guide*, noviembre de 2020. https://scrumguides.org/scrum-guide.html
62. Dan North, "Introducing BDD", 20 de septiembre de 2006; publicado antes en *Better Software*, marzo de 2006. https://dannorth.net/blog/introducing-bdd/
63. Business Rules Group, "The Business Rules Manifesto: The Principles of Rule Independence", versión 2.0, 1 de noviembre de 2003, editado por Ronald G. Ross. https://www.businessrulesgroup.org/brmanifesto.htm
64. Michael Nygard, "Documenting Architecture Decisions", 15 de noviembre de 2011. https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
65. "Architectural Decision Records", adr.github.io. https://adr.github.io/
66. Ivar Jacobson, Grady Booch y James Rumbaugh, "The Unified Process", *IEEE Software*, mayo/junio de 1999, pp. 96–102. Adaptado del capítulo 1 del libro *The Unified Software Development Process* (Addison Wesley Longman, ISBN 0-201-57169-2). Copia alojada por la Universidad de Kansas: https://people.eecs.ku.edu/~saiedian/810/Readings/rup-unified-process.pdf
67. IEEE Technology Navigator, "Unified modeling language". https://technav.ieee.org/topic/unified-modeling-language/
68. Martin Fowler, "Use Cases And Stories", 18 de agosto de 2003. https://martinfowler.com/bliki/UseCasesAndStories.html
69. Ivar Jacobson, Ian Spence y Brian Kerr, "Use-Case 2.0: The Hub of Software Development", *ACM Queue* 14(1), enero de 2016. DOI 10.1145/2898442.2912151. https://queue.acm.org/detail.cfm?id=2912151
70. Ivar Jacobson y Alistair Cockburn, "Use Case Foundation", 15 de febrero de 2024. https://alistaircockburn.com/Articles/Use-Case-Foundation-Ivar-Alistair
71. Mountain Goat Software, "Advantages of User Stories over Requirements and Use Cases" (sin firma; actualizada el 23/04/2026). https://www.mountaingoatsoftware.com/articles/advantages-of-user-stories-for-requirements
72. IBM, "Sequence diagrams", documentación de Rational Software Architect 9.5.0. https://www.ibm.com/docs/en/SS8PJ7_9.5.0/com.ibm.xtools.sequence.doc/topics/cseqd_v.html
73. Donald Bell, "Explore the UML sequence diagram", IBM Developer, revisado en 2023. https://developer.ibm.com/articles/the-sequence-diagram/
74. Barry Boehm y Richard Turner, *Balancing Agility and Discipline: A Guide for the Perplexed*, Addison-Wesley, 2003.

*Referencias agregadas con la antigua sección F3 de la v0.13 (hoy §3.8).*

75. Microsoft, "Chapter 3: Architectural Patterns and Styles", en *Microsoft Application Architecture Guide* (patterns & practices). https://learn.microsoft.com/en-us/previous-versions/msp-n-p/ee658117(v=pandp.10)
76. Microsoft, "Architectural principles", en *Architect Modern Web Applications with ASP.NET Core and Azure*. https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles
77. Martin Fowler, "POJO", 8 de diciembre de 2003. https://martinfowler.com/bliki/POJO.html
78. Martin Fowler, "Anemic Domain Model", 25 de noviembre de 2003. https://martinfowler.com/bliki/AnemicDomainModel.html
79. Martin Fowler, "Transaction Script", catálogo en línea de *Patterns of Enterprise Application Architecture*. https://martinfowler.com/eaaCatalog/transactionScript.html
80. Martin Fowler, "Domain Model", mismo catálogo. https://martinfowler.com/eaaCatalog/domainModel.html
81. Randy Stafford, "Service Layer", mismo catálogo. https://martinfowler.com/eaaCatalog/serviceLayer.html
82. Edward Hieatt y Rob Mee, "Repository", mismo catálogo. https://martinfowler.com/eaaCatalog/repository.html
83. Martin Fowler, "Table Data Gateway", mismo catálogo. https://martinfowler.com/eaaCatalog/tableDataGateway.html
84. Spring, "Classpath Scanning and Managed Components", en *Spring Framework Reference*. https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html
85. Microsoft, "Designing a microservice domain model", en el mismo libro que [3]. https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/microservice-domain-model
86. Microsoft, "Designing the infrastructure persistence layer", en el mismo libro que [3]. https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/infrastructure-persistence-layer-design

*Referencias agregadas con la antigua sección F0 de la v0.13 (hoy capítulos 1 y 3).*

87. Alistair Cockburn, "The Hexagonal (Ports & Adapters) Architecture", HaT Technical Report 2005.02, 4 de septiembre de 2005 (v 0.9). https://alistair.cockburn.us/hexagonal-architecture/
88. Jeffrey Palermo, "The Onion Architecture: part 1", 29 de julio de 2008. https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/
89. Microsoft, "Maintain an architecture decision record (ADR)", en *Azure Well-Architected Framework*. https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
90. "ADR Templates", adr.github.io. https://adr.github.io/adr-templates/
91. Brett L. Schuchert, "DIP in the Wild", martinfowler.com, 21 de mayo de 2013. https://martinfowler.com/articles/dipInTheWild.html
92. Martin Fowler, "Inversion of Control Containers and the Dependency Injection pattern", 23 de enero de 2004. https://martinfowler.com/articles/injection.html
93. Microsoft, "Dependency injection" (.NET). https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection
94. IBM, "Guideline: Analysis Class", en *Rational Unified Process* (© IBM Corp. 1987, 2006). Copia alojada por ISCTE-IUL: https://home.iscte-iul.pt/~hro/RUPSmallProjects/core.base_rup/guidances/guidelines/analysis_class_7E97273E.html

*Referencia agregada con la comparación entre BCE y MVC.*

95. Microsoft (Steve Smith), "Overview of ASP.NET Core MVC". https://learn.microsoft.com/en-us/aspnet/core/mvc/overview

*Referencias agregadas con §1.3.*

96. Winston W. Royce, "Managing the Development of Large Software Systems", *Proceedings, IEEE WESCON*, agosto de 1970, pp. 1–9. Copia: https://www.praxisframework.org/files/royce1970.pdf
97. "Principles behind the Agile Manifesto". https://agilemanifesto.org/principles.html

*Referencias agregadas con la distinción entre necesidad, solución y requisito (hoy §1.2) y con el Example Mapping (§1.3 y §1.4).*

98. Julian Sammy, "Needs and Solutions, Requirements and Designs", IIBA, 1 de enero de 2013. https://www.iiba.org/professional-development/knowledge-centre/articles/needs-and-solutions/
99. IIBA, glosario de la *BABOK Guide*. https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/glossary/
100. ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*, segunda edición; cláusula 3, «Terms and definitions». Vista previa pública: https://cdn.standards.iteh.ai/samples/72089/62bb2ea1ef8b4f33a80d984f826267c1/ISO-IEC-IEEE-29148-2018.pdf
101. IEEE Computer Society, *Guide to the Software Engineering Body of Knowledge* (SWEBOK), capítulo 1, "Software Requirements". Versión wiki, editada por última vez el 20/08/2015. https://swebok.wikiworks.com/Chapter_1:_Software_Requirements
102. Matt Wynne, "Introducing Example Mapping", Cucumber, 8 de diciembre de 2015. https://cucumber.io/blog/bdd/example-mapping-introduction/
103. ISO/IEC 25010, modelo de calidad del producto, característica *Performance efficiency*, según iso25000.com; la página no indica la edición de la norma. https://iso25000.com/en/iso-25000-standards/iso-25010

*Referencias agregadas con la estructura de la corriente ágil (§1.3) y «De la historia al ADR» (§3.3).*

104. Ron Jeffries, "What is Extreme Programming?", 16 de marzo de 2011. https://ronjeffries.com/xprog/what-is-extreme-programming/
105. arc42, documentación de la plantilla: "Overview" (https://arc42.org/overview), sección 9 "Architecture decisions" (https://docs.arc42.org/section-9/) y sección 10 "Quality requirements" (https://docs.arc42.org/section-10/).

*Referencias agregadas con la reestructuración en capítulos (26/12/2026).*

106. George T. Doran, "There's a S.M.A.R.T. way to write management's goals and objectives", *Management Review*, noviembre de 1981, pp. 35–36. Copia escaneada: https://www.decisionskills.com/uploads/5/1/6/0/5160560/doran_1981_s.m.a.r.t-way-management-review.pdf · archivada: https://web.archive.org/web/20260216054923/https://www.decisionskills.com/uploads/5/1/6/0/5160560/doran_1981_s.m.a.r.t-way-management-review.pdf
107. Project Management Institute, *PMI Lexicon of Project Management Terms*, versión 4.0, 2024. Copia: https://www.coloradocollege.edu/offices/its/pmi-lexicon-pm-terms-compressed.pdf
108. GitHub, Spec Kit, repositorio github/spec-kit, *commit* 571736d del 22/12/2026 (posterior a la versión 1.5.1): `README.md`, `docs/how-to/sdd.md`, `docs/reference/agentic-sdd.md`, `spec-driven.md` y `templates/`. https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/
109. Den Delimarsky, "Spec-driven development with AI: Get started with a new open source toolkit", *The GitHub Blog*, 2 de septiembre de 2025. https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/
110. Craig Larman, *Applying UML and Patterns*, 3.ª ed., Prentice Hall, 2004. Muestras: cap. 1, https://www.informit.com/content/images/0131489062/samplechapter/0131489062_ch01.pdf · cap. 6, publicado por el autor, https://www.craiglarman.com/wiki/downloads/applying_uml/larman-ch6-applying-evolutionary-use-cases.pdf · §20.1, §20.4 y §20.10, https://www.informit.com/articles/article.aspx?p=1398622
111. Craig Larman, *Applying UML and Patterns*, 2.ª ed., Prentice Hall, 2002, cap. 17, "Design Model: Use-Case Realizations with GRASP Patterns". Muestra: https://ptgmedia.pearsoncmg.com/images/0130925691/samplechapter/0130925691.pdf
112. Rebecca Wirfs-Brock y Alan McKean, *Object Design: Roles, Responsibilities, and Collaborations*, Addison-Wesley, 2003, cap. 3. Muestra: https://www.informit.com/content/images/0201379430/samplechapter/wirfsch03.pdf
113. Kent Beck, "Canon TDD", 11 de diciembre de 2023. https://tidyfirst.substack.com/p/canon-tdd
114. Martin Fowler, "Test Driven Development" (*bliki*). https://martinfowler.com/bliki/TestDrivenDevelopment.html
115. Martin Fowler, "Given When Then", 21 de agosto de 2013. https://martinfowler.com/bliki/GivenWhenThen.html
116. John M. Bryson, "What to do when stakeholders matter", *Public Management Review*, 6(1), 2004, pp. 21–53; pp. 30–31, «Power versus interest grids». Copia: https://www.sog.unc.edu/sites/www.sog.unc.edu/files/course_materials/Bryson%20PMR%202004.pdf
117. Pamela Zave y Michael Jackson, "Four Dark Corners of Requirements Engineering", AT&T Research, versión del 16 de julio de 1996. https://www.pamelazave.com/4dc.pdf
118. Eric Evans, *Domain-Driven Design Reference: Definitions and Pattern Summaries*, Domain Language, 2015. https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf
119. Steven Alter, "Work System Theory: Overview of Core Concepts, Extensions, and Challenges for the Future", *Journal of the Association for Information Systems*, 14(2), febrero de 2013, pp. 72–121. Copia del repositorio de la University of San Francisco: https://repository.usfca.edu/at/35

*Referencias agregadas con la carpeta en el tiempo: versiones, encuestas y productos vivos (29/12/2026).*

120. Scott Chacon y Ben Straub, *Pro Git*, 2.ª ed., Apress, 2014: "Git Basics - Tagging" (https://git-scm.com/book/en/v2/Git-Basics-Tagging), "Git Basics - Viewing the Commit History" (https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History) y "Distributed Git - Contributing to a Project" (https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project). Consultada el 2026-12-29.
121. Ley 25.326, «Protección de los datos personales», sancionada el 4 de octubre de 2000; texto actualizado en InfoLEG. https://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/texact.htm · Consultada el 2026-12-29.
122. Decreto 1558/2001, reglamentación de la Ley 25.326, 29 de noviembre de 2001, en InfoLEG. https://servicios.infoleg.gob.ar/infolegInternet/anexos/70000-74999/70368/norma.htm · Consultada el 2026-12-29.
123. GitHub Docs, "Removing sensitive data from a repository". https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository · Consultada el 2026-12-29.
124. IEEE Computer Society, *Guide to the Software Engineering Body of Knowledge* (SWEBOK), capítulo 6, "Software Configuration Management". Versión wiki, editada por última vez el 26/08/2015. https://swebok.wikiworks.com/Chapter_6:_Software_Configuration_Management · Consultada el 2026-12-29.

*Referencias agregadas con §3.9, Clean con rebanadas verticales (29/12/2026).*

125. Jimmy Bogard, "Vertical Slice Architecture", 19 de abril de 2018. https://www.jimmybogard.com/vertical-slice-architecture/ · Consultada el 2026-12-29.
126. Microsoft (Steve Smith), "Develop ASP.NET Core MVC apps", sección "Feature organization", en el mismo libro que [2]. https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/develop-asp-net-core-mvc-apps#feature-organization · Consultada el 2026-12-29.
127. Jason Taylor, *Clean Architecture Solution Template*: la documentación, "Architecture overview" (https://cleanarchitecture.jasontaylor.dev/docs/architecture/) y "Application layer" (https://cleanarchitecture.jasontaylor.dev/docs/architecture/application-layer/), y el repositorio jasontaylordev/CleanArchitecture en el *commit* daf46a6 del 07/12/2026, con `docs/decisions/ADR-001-Use-EFCore-In-Application-Layer.md` y el `README.md`. https://github.com/jasontaylordev/CleanArchitecture/tree/daf46a6d250f85cf27e0489229f05cd3ccdde891 · Consultada el 2026-12-29.
128. Steve Smith, *Clean Architecture* (plantillas `dotnet new`), repositorio ardalis/CleanArchitecture en el *commit* 871e44b del 23/12/2026: `README.md`, `src/Clean.Architecture.UseCases/README.md` y `docs/content/templates/minimal-clean.md`. https://github.com/ardalis/CleanArchitecture/tree/871e44bb1733ccd087d1ae4d825d1894ab326b09 · Consultada el 2026-12-29.

## Anexo B. Verificación de fuentes

*Las secciones F0 a F3 y 1 a 8 que se nombran en este anexo son las de la versión anterior a la reestructuración (v0.13). F0 pasó a los capítulos 1 y 3; F1, al capítulo 3; F2, al 5; F3, a §3.8; y las secciones 1 a 8, al capítulo 4.*

**Verificación de fuentes (22/12/2026).** Las citas textuales y las afirmaciones atribuidas a [2]–[4], [6], [7], [9]–[13] y [16]–[25] se contrastaron con la página original ese día. [26] se confirmó por búsqueda: autores, congreso y tesis central. Los libros [1], [5], [8] y la nota [27] se citan por referencia bibliográfica, sin una cita textual de su contenido. Las notas [14] y [15] tampoco se abrieron ese día: se citan como referencias conocidas.

Las citas de [28], [30]–[35] y [37]–[42] también se contrastaron con la página original el 22/12/2026. De [36] se confirmaron la editorial, la fecha y los capítulos en la ficha de InformIT. [29] se cita por la mención que hace [28].

Las citas de [43]–[56] y [58] (antigua sección F2, hoy capítulo 5) se contrastaron con la página original el 22/12/2026. [57] se cita por referencia bibliográfica.

Las citas de [59]–[74] (sección de corrientes, hoy §1.3) se contrastaron el 22/12/2026:
- Con la página original: [59]–[65], [67], [68], [70]–[73].
- [66], con el artículo de *IEEE Software* en la copia de la Universidad de Kansas.
- [69], con el resumen del artículo en sus metadatos de Crossref. La página de ACM Queue devolvió 403.
- La ausencia de «user story» en [61] se comprobó buscando en el texto completo de la guía.
- [74] se cita por referencia bibliográfica: la página de la editorial devolvió 403, y los nombres «agile» y «plan-driven» se tomaron de la descripción del libro que muestran los buscadores.
- La página del OMG sobre UML también devolvió 403. Por eso los datos de UML (origen, 1997, versión 2.5.1) se citan por [67].

Las citas de la antigua sección F3 (hoy §3.8) ([75]–[86] y las nuevas de [2] y [28]) se contrastaron con la página original el 22/12/2026. La página de Oracle sobre el patrón DAO (*Core J2EE Patterns*) devolvió 403: por eso el DAO se describe con [84] y [86].

Las citas de la antigua sección F0 (hoy capítulos 1 y 3) se contrastaron el 22/12/2026:
- Con la página original: [87]–[93] y las nuevas de [28] y [64].
- [94], con la copia de la guía de RUP alojada por ISCTE-IUL.
- [95], con la página original.
- §1.3: [97], las nuevas de [32], [33] y [61], con la página original; [96], con la copia escaneada del artículo (se leyeron las páginas 1 a 3, figuras 1 a 4); las de [66], con el artículo de *IEEE Software*.
- La nomenclatura del UP (§1.3) y las citas sobre los planes (§1.3), con el artículo [66].
- No se pudieron abrir: la página de Ivar Jacobson (403), las de IBM sobre estereotipos de análisis (vacía o 404), los artículos de Boehm de 2002 y de Boehm y Turner de 2003 (403 y error de DNS) y la del *Agile Unified Process* (verificación de navegador). Por eso §1.3 no afirma cómo clasifican Boehm y Turner al UP.

Las citas de la distinción entre necesidad, solución y requisito (hoy §1.2) y del Example Mapping (§1.3 y §1.4) se contrastaron así:
- [98] y [99], con la página original, el 22/12/2026. De [99] se verificó sólo la entrada «need»: la de «requirement» no se pudo leer completa.
- [100], el 26/12/2026, con la vista previa pública de la norma, leída como texto del PDF. La vista previa trae la cláusula 3 hasta la entrada 3.1.34; *user* (3.1.35) y la siguiente quedan afuera y no se citan. En las citas se omitieron las remisiones a otras entradas, como «(3.1.7)». En 3.1.31 (*supplier*), el PDF desplaza una línea del texto; la cita la reordena.
- [101], el 26/12/2026, con la versión wiki del capítulo. Se buscó una frase sobre la dificultad de los usuarios para describir sus tareas; no está en ese texto, y por eso no se cita.
- [102], el 26/12/2026, con la página original. La dirección sin `/bdd/` devuelve 404.
- [103], el 26/12/2026, con la página de iso25000.com, que no dice de qué edición de la norma son las definiciones.
- Las citas nuevas de [32], [33] y [35] ya estaban verificadas en §1.4 y §1.3.

Las citas de «¿El ADR es parte de la corriente ágil…?» (§3.3) se contrastaron el 26/12/2026 con la página original: las nuevas de [64] y las de [65]. Que [61] no menciona la arquitectura ni los registros de decisiones se comprobó buscando en su texto completo. El artículo de Keeling se cita sólo por el título que muestra [65].

Las citas de la estructura de la corriente ágil (§1.3) y de «De la historia al ADR» (§3.3) se contrastaron el 26/12/2026 con la página original: las nuevas de [61], [104] y [105]. Las páginas de extremeprogramming.org sobre las reglas de XP y los *spikes* no se pudieron abrir (error de certificado), y por eso no se citan.

Las citas agregadas con la reestructuración en capítulos se contrastaron el 26/12/2026:

- [61], las nuevas (los *sprints*, el refinamiento, la *Sprint Review* y la *Daily Scrum*): con la página original.
- [34]: con la página original, que hoy redirige a https://xp123.com/invest-in-good-stories-and-smart-tasks/.
- [99], las nuevas (meta, objetivo y alcance): con la página original.
- [106]: con el escaneo del artículo, transcripto a ojo porque no tiene capa de texto. La copia la aloja un tercero.
- [107]: con el texto del PDF del *Lexicon* 4.0, alojado por un tercero; el sitio de PMI devolvió 403. El *Lexicon* no define *scope* ni *product scope*: por eso se citan sólo *project scope* y *scope creep*.
- [108]: con los archivos del repositorio en el *commit* citado. La plantilla del *spec* ya no trae la frase del qué y el porqué: está en el comando `/speckit.specify` y en la referencia de comandos. No se usan los textos que `spec-driven.md` atribuye a la plantilla del plan, porque no están en las plantillas.
- [109], [113], [114] y [115]: con la página original.
- [110] a [112]: con los capítulos de muestra citados. Los enunciados *Problem* y *Solution* de GRASP de la 3.ª edición no están en ninguna muestra libre: por eso se resumen sin comillas, y se citan las frases de la 2.ª edición.
- Las citas que se reubicaron en los capítulos son las mismas de antes y no se volvieron a contrastar.

No vienen de una cita, sino del comportamiento conocido de .NET:
- que EF crea un índice único sobre la clave foránea de una relación 1 a 1 (la marca `UK` de `Domicilios.ClienteId` en el Diagrama 43);
- que `Guid.CreateVersion7()` existe desde .NET 9;
- que `UsingEntity<UsuarioRol>()` encuentra por convención las claves foráneas `UsuarioId` y `RolId` de la clase de unión;
- los nombres `RolesId` y `UsuariosId`, deducidos por analogía con el ejemplo de la documentación;
- que un tipo complejo se guarda en columnas de la tabla del dueño;
- que EF Core arma cada consulta y cada `INSERT` con la lista de columnas que conoce el modelo (se comprueba con `LogTo`);
- que System.Text.Json ignora por defecto las propiedades desconocidas;
- que `migrations add` sin cambios en el modelo genera una migración vacía;
- los comandos de manifiesto local de `dotnet tool`.

El código C# no se compiló.

**Verificación del 27/12/2026 (v0.15).** Se contrastaron con el texto original las citas nuevas de §1.1 y §1.2: del SWEBOK [101], la sección 3 (la elicitación y las seis fuentes de requisitos), en su versión wiki; y del glosario de la *BABOK Guide* [99], las entradas *stakeholder*, *elicitation*, *interview*, *observation*, *document analysis*, *requirements workshop*, *stakeholder list*, *functional requirement* y *non-functional requirement*. En la versión wiki, la sección 3.2 del SWEBOK, la de las técnicas de elicitación, aparece sin texto; por eso las técnicas se citan del BABOK.

**Verificación del 27/12/2026 (v0.16).** Las citas de Bryson [116] sobre la grilla de poder e interés se leyeron en la copia completa del artículo (un escaneo con reconocimiento de texto) y los pasajes de las pp. 30 y 31 se compararon con la imagen de la página. La advertencia sobre Mendelow sale de su artículo original: A. L. Mendelow, "Environmental Scanning — The Impact of the Stakeholder Concept", *ICIS 1981 Proceedings*, 20 (https://aisel.aisnet.org/icis1981/20), leído en la copia archivada del PDF; su grilla cruza poder y dinamismo, y la palabra *interest* no aparece en el texto. Las entradas *issue log* y *assumption log* del PMI [107] se contrastaron con la copia guardada del léxico.

**Verificación del 27/12/2026 (v0.17).** Las carpetas de Spec Kit que nombra el Anexo D se contrastaron con los archivos del repositorio en el *commit* citado [108]: `spec-driven.md`, que muestra `specs/003-chat-system/` con `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md` y `tasks.md`; `templates/commands/specify.md`, que crea las carpetas bajo `specs/` con un prefijo de tres dígitos; y `templates/commands/constitution.md`, que escribe `.specify/memory/constitution.md`. El script de andamiaje en bash se ejecutó en un directorio vacío y creó el árbol descripto.

**Verificación del 27/12/2026 (v0.18).** Las citas de Zave y Jackson [117] y de Evans [118] se contrastaron con los PDF de las URL citadas. De Zave y Jackson se leyó la versión del 16/07/1996; su versión de revista no se verificó. Las citas de Alter [119] se contrastaron con la copia del repositorio de la University of San Francisco, leída en su copia archivada; las entradas *solution* y *business process management* del BABOK [99], con la copia guardada del glosario.

**Verificación del 29/12/2026 (mesa 2548).** Las citas nuevas de la carpeta en el tiempo se contrastaron ese día con el texto original:
- del glosario de la *BABOK Guide* [99], las entradas *survey* y *questionnaire*;
- del SWEBOK [101], capítulo 1, en su versión wiki, §7.2 (*Change Management*) y §7.4 (*Requirements Tracing*). En esa versión, §7.1 es *Iterative Nature of the Requirements Process*: la gestión de cambios es §7.2;
- del SWEBOK, capítulo 6 [124], §2.1 (la definición de *software baseline*) y §4 (*status accounting*);
- de Pro Git [120], los pasajes citados de *Tagging*, *Contributing to a Project* y *Viewing the Commit History*;
- de GitHub Docs [123], los dos pasajes citados;
- de la *Scrum Guide* [61], las frases del refinamiento y de la *Sprint Review*;
- de la Ley 25.326 [121] y del decreto 1558/2001 [122], el título, la fecha y el objeto, en InfoLEG y en argentina.gob.ar. Se nombran sólo como ejemplo: no se citan artículos.

No se citan, porque no se pudieron leer en el original: los nombres de las tareas del BABOK v3 (*Prepare for Elicitation*, *Confirm Elicitation Results*) y de su técnica *Survey or Questionnaire*, cuyas fichas en el sitio del IIBA piden iniciar sesión; y los libros de Wiegers y Beatty (2013), Lauesen (2002), Dillman, Smyth y Christian (2014), Kvale y Brinkmann (2009), Mayer (2009) y van Merriënboer y Kirschner (2018). Lo que el texto decía con ellos quedó como **Opinión**.

**Verificación del 29/12/2026 (fase 2560).** Las citas de §3.1 se contrastaron ese día con el texto original:
- de Cockburn [87], la página entera, en su versión actual del sitio del autor: las dieciséis citas de §3.1, entre ellas las nuevas (el *port* como dispositivo que se enchufa, la regla del adentro y el afuera, el entrelazado, los varios *adapters* por *port*, el constructor, la base *mock* en memoria, la conversación que no cambia y los dos, tres o cuatro *ports*);
- de Palermo [88], la parte 1 del artículo: las siete citas, entre ellas las nuevas (la premisa que comparte con la hexagonal, la primera capa alrededor del *Domain Model*, la cantidad de capas que varía y los sitios web chicos). Los nombres *Domain Services* y *Application Services* salen de la figura del artículo;
- de Martin [28], el artículo de 2012: las tres citas de §3.1.

Las de Schuchert [91] y de [92] ya estaban en el documento y se verificaron el 22/12.

**Verificación del 29/12/2026 (fase 2561).** Las citas de §3.9 se contrastaron ese día con el texto original:
- de Bogard [125], la página entera del artículo;
- de Microsoft [126], la sección *Feature organization*, con la página fechada el 30/10/2026;
- de Taylor [127], las dos páginas de la documentación y, en el *commit* citado, el ADR-001, el `README.md` y el árbol de `src/Application/` y `src/Web/Endpoints/`;
- de Smith [128], en el *commit* citado, los tres archivos nombrados y el árbol de `src/Clean.Architecture.UseCases/`. La frase sobre las rebanadas que no dependen unas de otras es de su plantilla de un solo proyecto, y así se dice en §3.9.

No se abrieron, y por eso no se citan: el artículo «Feature Slices for ASP.NET Core MVC» de *MSDN Magazine* que recomienda [126], y la página de DevIQ sobre *Vertical Slices* a la que enlaza. Lo que §3.9 dice del espacio de nombres va como **Opinión**.

## Anexo C. Índice de diagramas

| # | Diagrama | Sección |
|---|---|---|
| 1 | El recorrido completo: de la conversación a la pieza de software | [I.3 El mapa: de la conversación a la pieza de software](#i3-el-mapa-de-la-conversación-a-la-pieza-de-software) |
| 2 | El análisis, paso a paso: estás en escuchar | [1.1 Escuchar: ¿quién más tiene algo que decir? (paso de análisis AN1)](#11-escuchar-quién-más-tiene-algo-que-decir-paso-de-análisis-an1) |
| 3 | El análisis, paso a paso: estás en separar | [1.2 Necesidad, solución y requisito (paso de análisis AN2)](#12-necesidad-solución-y-requisito-paso-de-análisis-an2) |
| 4 | El análisis, paso a paso: estás en elegir el camino | [1.3 Elegir el camino (paso de análisis AN3)](#13-elegir-el-camino-paso-de-análisis-an3) |
| 5 | Las corrientes y sus puentes | [1.3 Elegir el camino (paso de análisis AN3)](#13-elegir-el-camino-paso-de-análisis-an3) |
| 6 | Cómo se estructura la corriente ágil | [1.3 Elegir el camino (paso de análisis AN3)](#13-elegir-el-camino-paso-de-análisis-an3) |
| 7 | Cuándo se plantean los requisitos en cada familia | [1.3 Elegir el camino (paso de análisis AN3)](#13-elegir-el-camino-paso-de-análisis-an3) |
| 8 | El análisis, paso a paso: estás en escribir | [1.4 Escribir los requisitos (paso de análisis AN4)](#14-escribir-los-requisitos-paso-de-análisis-an4) |
| 9 | El análisis, paso a paso: estás en las reglas | [1.5 Reglas de negocio (paso de análisis AN5)](#15-reglas-de-negocio-paso-de-análisis-an5) |
| 10 | El análisis, paso a paso: estás en los requisitos que pesan en la arquitectura | [1.6 Los requisitos que pesan en la arquitectura (paso de análisis AN6)](#16-los-requisitos-que-pesan-en-la-arquitectura-paso-de-análisis-an6) |
| 11 | El análisis, paso a paso: estás en validar | [1.7 Validar con el cliente (paso de análisis AN7)](#17-validar-con-el-cliente-paso-de-análisis-an7) |
| 12 | De la necesidad al requisito validado | [1.7 Validar con el cliente (paso de análisis AN7)](#17-validar-con-el-cliente-paso-de-análisis-an7) |
| 13 | Cadena de trazabilidad: de la historia al código | [1.7 Validar con el cliente (paso de análisis AN7)](#17-validar-con-el-cliente-paso-de-análisis-an7) |
| 14 | Los cuatro documentos de la norma, del negocio al software | [1.8 Vocabulario de la norma: definiciones para el trabajo del analista](#18-vocabulario-de-la-norma-definiciones-para-el-trabajo-del-analista) |
| 15 | El proceso, paso a paso: estás en la lista de trabajo | [2.1 El *Product Backlog* (paso de planificación PL1)](#21-el-product-backlog-paso-de-planificación-pl1) |
| 16 | El proceso, paso a paso: estás en el ciclo de trabajo | [2.2 El *sprint* (paso de planificación PL2)](#22-el-sprint-paso-de-planificación-pl2) |
| 17 | El proceso, paso a paso: estás en entregar y revisar | [2.3 Entrega y revisión (pasos de entrega EN1 y EN2)](#23-entrega-y-revisión-pasos-de-entrega-en1-y-en2) |
| 18 | Los dos lados del hexágono en el ABM | [3.1 Hexagonal, Onion y Clean, y qué es un puerto](#31-hexagonal-onion-y-clean-y-qué-es-un-puerto) |
| 19 | La misma inyección, con la interfaz en dos lugares | [3.1 Hexagonal, Onion y Clean, y qué es un puerto](#31-hexagonal-onion-y-clean-y-qué-es-un-puerto) |
| 20 | Los círculos aplicados al ABM | [3.2 La regla que ordena todo](#32-la-regla-que-ordena-todo) |
| 21 | El diseño y el código, paso a paso: estás en decidir la arquitectura | [3.3 Decidir y registrar la arquitectura: el ADR (paso de diseño DI1)](#33-decidir-y-registrar-la-arquitectura-el-adr-paso-de-diseño-di1) |
| 22 | El diseño y el código, paso a paso: estás en el esqueleto | [3.4 El esqueleto del proyecto (paso de diseño DI2)](#34-el-esqueleto-del-proyecto-paso-de-diseño-di2) |
| 23 | Referencias entre proyectos | [3.4 El esqueleto del proyecto (paso de diseño DI2)](#34-el-esqueleto-del-proyecto-paso-de-diseño-di2) |
| 24 | El diseño y el código, paso a paso: estás en el traslado | [3.5 El traslado: de los requisitos a clases y métodos (paso de diseño DI3)](#35-el-traslado-de-los-requisitos-a-clases-y-métodos-paso-de-diseño-di3) |
| 25 | Las clases de análisis en la carga de un cliente | [3.5 El traslado: de los requisitos a clases y métodos (paso de diseño DI3)](#35-el-traslado-de-los-requisitos-a-clases-y-métodos-paso-de-diseño-di3) |
| 26 | El diseño y el código, paso a paso: estás en las pruebas, el dominio y los casos de uso | [3.6 Pruebas, dominio y casos de uso (pasos de implementación IM1 e IM2)](#36-pruebas-dominio-y-casos-de-uso-pasos-de-implementación-im1-e-im2) |
| 27 | El diseño y el código, paso a paso: estás en las aplicaciones | [3.7 Los hosts: API REST y Blazor (paso de implementación IM4)](#37-los-hosts-api-rest-y-blazor-paso-de-implementación-im4) |
| 28 | Recorrido de la carga de un cliente por las capas | [API REST](#api-rest) |
| 29 | Las dependencias en los dos esquemas | [Lo que cambia de fondo: hacia dónde apuntan las dependencias](#lo-que-cambia-de-fondo-hacia-dónde-apuntan-las-dependencias) |
| 30 | Cada pieza del esquema clásico y su lugar en Clean | [A dónde va cada pieza](#a-dónde-va-cada-pieza) |
| 31 | El despliegue, paso a paso: estás en la decisión de despliegue | [La decisión de despliegue (paso de diseño DI4)](#la-decisión-de-despliegue-paso-de-diseño-di4) |
| 32 | Esquema A: varios hosts sobre un núcleo compartido | [4.3 Los dos esquemas](#43-los-dos-esquemas) |
| 33 | Esquema B: un backend con API y hosts de vistas | [4.3 Los dos esquemas](#43-los-dos-esquemas) |
| 34 | Expand/contract: un cambio de esquema sin desplegar todo junto | [4.5.1 Cambio de esquema y despliegue (esquema A)](#451-cambio-de-esquema-y-despliegue-esquema-a) |
| 35 | ¿El cambio de la API rompe? | [4.5.2 Versionado de la API (esquema B)](#452-versionado-de-la-api-esquema-b) |
| 36 | El hub en el backend y sus tres tipos de cliente | [4.5.3 Dónde encaja SignalR](#453-dónde-encaja-signalr) |
| 37 | Un evento del Admin hasta el Portal, con vistas Blazor Server | [4.5.3 Dónde encaja SignalR](#453-dónde-encaja-signalr) |
| 38 | Tiempo real entre hosts en el esquema A | [4.5.3 Dónde encaja SignalR](#453-dónde-encaja-signalr) |
| 39 | Opción C: un solo host | [4.7 Opinión](#47-opinión) |
| 40 | ¿B o C? | [4.7 Opinión](#47-opinión) |
| 41 | La persistencia, paso a paso: estás en guardar el modelo | [La persistencia (paso de implementación IM3)](#la-persistencia-paso-de-implementación-im3) |
| 42 | Modelo de dominio: herencia, composición y asociaciones | [La persistencia (paso de implementación IM3)](#la-persistencia-paso-de-implementación-im3) |
| 43 | Tablas con herencia TPH | [5.4 Estrategias de mapeo de la herencia: TPH, TPT y TPC](#54-estrategias-de-mapeo-de-la-herencia-tph-tpt-y-tpc) |
| 44 | Recibos con herencia TPT | [5.4 Estrategias de mapeo de la herencia: TPH, TPT y TPC](#54-estrategias-de-mapeo-de-la-herencia-tph-tpt-y-tpc) |
| 45 | Recibos con herencia TPC | [5.4 Estrategias de mapeo de la herencia: TPH, TPT y TPC](#54-estrategias-de-mapeo-de-la-herencia-tph-tpt-y-tpc) |
| 46 | El ciclo de una migración | [Cómo genera y versiona EF Core las migraciones](#cómo-genera-y-versiona-ef-core-las-migraciones) |
| 47 | El proyecto en su evolución: cada paso, su formulario y lo que deja en el repositorio | [El proyecto en su evolución: el mapa](Anexo-D-Formularios-Y-Repositorio.md#el-proyecto-en-su-evolución-el-mapa) |
| 48 | El plan del análisis del ejercicio, como diagrama de Gantt | [Planificar el análisis: la tabla de tareas y el diagrama de Gantt](Anexo-D-Formularios-Y-Repositorio.md#planificar-el-análisis-la-tabla-de-tareas-y-el-diagrama-de-gantt) |
| 49 | El cierre de fin de mes, hoy, con un carril por rol | [Ejemplo: una entrevista que describe un proceso](Anexo-D-Formularios-Y-Repositorio.md#ejemplo-una-entrevista-que-describe-un-proceso) |

## Anexo D. Formularios y repositorio de la carpeta del análisis

El Anexo D está en un archivo aparte, para poder imprimirlo solo: [Anexo D. Formularios y repositorio de la carpeta del análisis](Anexo-D-Formularios-Y-Repositorio.md). Trae el árbol del repositorio del proyecto, el plan del análisis con su diagrama de Gantt, un ejemplo de descripción de un proceso y los formularios F0 a F29, cada uno con su ejemplo lleno.
