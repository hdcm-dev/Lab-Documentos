# Perfil del documento y propuesta de trabajo

> Notas de trabajo · iniciadas el 26/12/2026
> Acompañan a [Analisis-Arquitectura-Dot-NET-General.md](Analisis-Arquitectura-Dot-NET-General.md). Juntan lo que planteó el PO en el diálogo y lo que propone el agente, para darle forma al documento antes de reestructurarlo. No son parte del documento.

## Índice

1. [Perfil: para quién es y qué logra](#1-perfil-para-quién-es-y-qué-logra)
2. [Principios de escritura](#2-principios-de-escritura)
3. [Formato de cada capítulo y de cada tema](#3-formato-de-cada-capítulo-y-de-cada-tema)
4. [La cadena de productos entre capítulos](#4-la-cadena-de-productos-entre-capítulos)
5. [Estructura en capítulos (v2)](#5-estructura-en-capítulos-v2)
6. [Las bifurcaciones: qué camino elegir](#6-las-bifurcaciones-qué-camino-elegir)
7. [El flujo del analista: el planteo del PO, contrastado](#7-el-flujo-del-analista-el-planteo-del-po-contrastado)
8. [Los slices, en sintonía con el documento](#8-los-slices-en-sintonía-con-el-documento)
9. [Decisiones](#9-decisiones)
10. [Plan de trabajo](#10-plan-de-trabajo)
11. [Evidencia ya verificada para lo que falta escribir](#11-evidencia-ya-verificada-para-lo-que-falta-escribir)
12. [El mapa de ruta: dónde estoy](#12-el-mapa-de-ruta-dónde-estoy)
13. [Registro de la reestructuración (26/12/2026, v0.14)](#13-registro-de-la-reestructuración-26122026-v014)
14. [Ningún término sin presentar (27/12/2026, v0.15)](#14-ningún-término-sin-presentar-27122026-v015)
15. [El viaje del analista, las capas y la carpeta (27/12/2026, v0.16)](#15-el-viaje-del-analista-las-capas-y-la-carpeta-27122026-v016)
16. [El lenguaje del negocio y el del sistema (27/12/2026)](#16-el-lenguaje-del-negocio-y-el-del-sistema-27122026)
17. [La técnica de redacción del capítulo modelo (síntesis al 27/12/2026, v0.20)](#17-la-técnica-de-redacción-del-capítulo-modelo-síntesis-al-27122026-v020)
18. [Plan: los capítulos 2 a 5 con la técnica de §17 (27/12/2026)](#18-plan-los-capítulos-2-a-5-con-la-técnica-de-17-27122026)

---

## 1. Perfil: para quién es y qué logra

**El lector.** Alguien que recibe un problema, por ejemplo en un ejercicio después de una presentación, y no sabe por dónde empezar.

**La pregunta que ordena todo** (PO, 26/12): «Planteo un ejercicio, digo "vamos a empezar", y la pregunta es por dónde empiezo». El lector abre el capítulo 1 y encuentra las corrientes y los requisitos. Enuncia los requisitos siguiendo el flujo de la corriente que eligió. Cuando termina, dice «vamos a codificar»: mira la arquitectura Clean, arma el esqueleto del proyecto y empieza por las clases. Ahí aparece la pregunta central: **cómo se traslada lo que elegí como corriente a clases y métodos**.

**Lo que logra el lector** (PO, 26/12): entender cada definición, reconocer lo que lee en el entorno que analiza y replicarlo en el entorno que le interesa. En concreto, según el camino que elija:

- escribir una historia con sus criterios, o un caso de uso;
- reconocer un ASR y escribir su *quality scenario*;
- escribir un ADR;
- armar un *Product Backlog* con ítems funcionales y técnicos y plantear un *sprint*;
- construir un *spec*;
- trasladar todo eso a clases, métodos y pruebas.

**El orden: de menor a mayor densidad** (PO, 26/12). Primero la necesidad; después las corrientes y el proceso; después la arquitectura; al final lo particular, como el ORM.

## 2. Principios de escritura

> La técnica completa, con la forma de cada paso, las reglas, la carpeta y la lista de control para los capítulos 2 a 5, está en [§17](#17-la-técnica-de-redacción-del-capítulo-modelo-síntesis-al-27122026-v020).

- **De la definición a la evidencia y de la evidencia a la definición** (PO, 26/12). El capítulo no sólo da definiciones y citas: propone ejemplos y los contrasta con la definición. Quien lee toma una referencia y puede preguntarse: «si esto es así, entonces esto otro».
- **Preguntas y respuestas que entrenan el juicio** (PO, 26/12). Cada tema cierra con preguntas de ese tipo, con su respuesta.
- **No inventar; basarse en evidencia** de los estándares de la academia y de la industria (regla del prompt). Lo propio va rotulado **Opinión**.
- **Las citas, debajo de la narrativa** (propuesta del agente). El texto principal explica con el ejemplo. La cita en inglés y su traducción van en un bloque desplegable (`<details>`), para quien quiera verificarla.
- **Las frases del PO entran corregidas y mejor redactadas**, sin cambiarles el sentido (PO, 26/12).
- **Ningún término sin presentar** (PO, 27/12). Todo término, sigla o código se presenta la primera vez que aparece: en palabras simples, después con el nombre técnico y, si hace falta, con la definición de la fuente. Si algo se nombra antes de tiempo, se dice dónde se explica. Los títulos van en castellano llano: el término técnico entra en el cuerpo, una vez presentado. Ver §14.
- **Un solo ejercicio atraviesa el documento**, para que cada capítulo consuma lo que produjo el anterior (propuesta del agente; ver §9).

## 3. Formato de cada capítulo y de cada tema

> **Nota del 27/12/2026:** esta sección es el formato de la v0.14. El formato vigente de cada paso, con todas sus partes y sus reglas, está en [§17](#17-la-técnica-de-redacción-del-capítulo-modelo-síntesis-al-27122026-v020).

**Cada capítulo:**

| Parte | Qué tiene |
|---|---|
| Mapa | El slice de mapa: dónde está el capítulo en el recorrido y qué secciones tiene |
| Qué vas a lograr | Los productos que sabrás hacer al terminar |
| Qué traés | Lo que consume del capítulo anterior |
| Los temas | Cada uno con el ciclo de la tabla siguiente |
| El ejercicio | El paso del ejercicio que corresponde a este capítulo, resuelto |
| Qué entregás | Los productos que pasan al capítulo siguiente |
| Preguntas de repaso | Con respuesta, para comprobar el juicio |

**Cada tema sigue la lógica del relato** (PO, 26/12): «lo que siempre he visto: hay un contexto, te describen el entorno y su necesidad; ahí definen la herramienta o el concepto; luego se analiza ese objeto de estudio y finalmente se formaliza». El lector va incorporando los conceptos y, a partir de ellos, reconoce el objeto de estudio que analiza y genera lo que dice el texto.

Son cuatro momentos. Adentro de cada uno van los pasos que había propuesto el agente:

| Momento | Qué hace | Pasos | Ejemplo con «requisito» |
|---|---|---|---|
| 1. Contexto | Describe el entorno y su necesidad, desde el ejercicio | Pregunta disparadora | «El administrador del portal pide exportar los usuarios a Excel. ¿Ya tengo el requisito?» |
| 2. Concepto | Define la herramienta o el concepto | Definición corta; la cita, en un bloque desplegable | Necesidad + *constraints* + *conditions* |
| 3. Análisis del objeto | Aplica el concepto al caso y lo pone a prueba | Ejemplo que lo cumple; caso dudoso contrastado con la definición; preguntas de juicio («si esto es así, entonces…») con respuesta; cómo reconocerlo en tu entorno | «Exportar a Excel» no lo cumple: es una solución. «Si no tiene número, ¿es requisito?» No: es un deseo |
| 4. Formalización | Deja el producto escrito, listo para el capítulo siguiente | Plantilla y pasos; el producto del ejercicio | La historia H5 con sus criterios y su ASR |

## 4. La cadena de productos entre capítulos

Cada capítulo consume los productos del anterior (PO, 26/12).

| Capítulo | Consume | Produce |
|---|---|---|
| 1. Análisis | El enunciado del ejercicio | Necesidad, mapa de *stakeholders*, historias con criterios (o casos de uso), reglas de negocio, ASR con su *quality scenario* |
| 2. Proceso | Historias, reglas, ASR | *Product Backlog* ordenado, con ítems funcionales y técnicos; *sprint* planteado; *Definition of Done*; o un *spec*, según el camino |
| 3. Del requisito al código | *Backlog* o *spec*, ASR | ADR, esqueleto del proyecto, clases y métodos, pruebas a partir de los criterios |
| 4. Despliegue | ADR y arquitectura | ADR de despliegue (A, B o C), contrato de la API, versionado |
| 5. Persistencia | Entidades y reglas | Mapeo de EF Core, migraciones, scripts |

**Para que la cadena cierre, el capítulo 1 tiene que analizar todo el dominio que después se usa** (D-4). Hoy el capítulo de ORM trabaja con usuarios, roles (muchos a muchos), domicilio (composición) y recibos minoristas y mayoristas (herencia), pero el análisis sólo tiene las historias H1 a H4 del ABM. Faltan las historias y las reglas que dan origen a roles, domicilio y recibos, para que el capítulo 5 las consuma en lugar de inventarlas.

## 5. Estructura en capítulos (v2)

Aprobada por el PO el 26/12 («me parece bien»). Las decisiones abiertas están en §9.

| Cap. | Secciones | De dónde sale |
|---|---|---|
| Intro | El recorrido y el ejercicio | Nuevo |
| 1. Análisis: de la necesidad al requisito | 1.1 Dónde nace el software · 1.2 Vocabulario de la norma · 1.3 Alcance y objetivos · 1.4 La conversación con el cliente · 1.5 Las corrientes y la bifurcación: qué camino elegir · 1.6 Reglas de negocio · 1.7 El ABM analizado · 1.8 Resumen | §F0 (con D28), §F1.3 y lo nuevo |
| 2. Proceso: del *backlog* al *sprint* o al *spec* | 2.1 Scrum en la práctica: *backlog*, *sprint* y criterio para armarlo · 2.2 *Spec-driven* con GitHub Spec Kit · 2.3 Cómo se combinan | «¿backlog funcional y técnico?» de §F0.7, §7 de estas notas y lo nuevo |
| 3. Del requisito al código | 3.1 ADR: las decisiones que salen de los ASR · 3.2 De las capas a Clean · 3.3 El esqueleto del proyecto · 3.4 El traslado a clases y métodos · 3.5 El ABM completo en Clean · 3.6 Desde el esquema DAO | §F0.7 (ADR), §F0.8, §F1, §F3 y lo nuevo |
| 4. Despliegue | 4.1 a 4.8 | §1 a §8 |
| 5. Persistencia con EF Core | 5.1 a 5.9 | §F2 y las migraciones de §5.1 |
| Anexos | Referencias · Verificación de fuentes · Diagramas | |

**Cambio respecto de la v2 presentada:** la sección 1.5 suma la estructura de lo ágil (D28) y la elección del camino. El PO la marcó como vital: es donde el lector se ubica, ve la bifurcación y elige. Va en el capítulo 1, y no en el 2, porque la elección decide qué se escribe en el análisis: historias o casos de uso.

## 6. Las bifurcaciones: qué camino elegir

**El planteo del PO** (26/12): la estructura de lo ágil es vital. El lector se ubica donde está parado, ve la bifurcación de los caminos y qué marcos y métodos tiene, y decide: sigo Scrum o XP, por qué uno o el otro, o tal vez los dos. Eso lo tiene que responder el documento.

**La respuesta, con evidencia:**

- Scrum y XP no son alternativas: responden preguntas distintas.
  - Scrum organiza el trabajo: *"a lightweight framework that helps people, teams and organizations generate value through adaptive solutions for complex problems."* [Scrum Guide 2020]. Es incompleto a propósito y admite otras prácticas: *"Various processes, techniques and methods can be employed within the framework."*
  - XP es una disciplina para construir: *"a discipline of software development based on values of simplicity, communication, feedback, courage, and respect."* [Jeffries 2011]. Sus prácticas son de ingeniería (TDD, *pair programming*, integración continua, *refactoring*) y tiene su propia planificación (*Planning Game*, *Small Releases*).
- **Opinión: cuándo cada uno.**

| Situación | Camino | Por qué |
|---|---|---|
| Hay que ordenar un equipo: roles, ritmo, revisión con el cliente | Scrum | Da el marco, pero no dice cómo construir |
| El equipo ya se organiza y le falta disciplina técnica | XP | Da las prácticas de ingeniería y una planificación liviana |
| Un equipo que arranca de cero, como el del ejercicio | Scrum + XP | Scrum para el marco y XP para construir: historias, pruebas del cliente, TDD, integración continua |
| Requisitos estables, contrato cerrado, fases | Proceso Unificado (o cascada) | Casos de uso detallados antes de construir |
| Se trabaja con asistentes de código con IA | *Spec-driven* (Spec Kit) | Pendiente de verificar qué propone y cómo se relaciona con las historias |

- Las bifurcaciones del documento: el camino principal se escribe completo (ágil: Scrum + XP). El Proceso Unificado y el *spec* aparecen donde cambia el producto: caso de uso en lugar de historia, clases de análisis en el traslado y *spec* en el capítulo 2.

## 7. El flujo del analista: el planteo del PO, contrastado

**El planteo del PO** (26/12, redactado):

1. Escribo las historias como práctica ágil: trato lo funcional.
2. Después escribo los ADR con las decisiones: trato lo técnico, la arquitectura del código.
3. Después armo los *backlogs*: los funcionales nacen de las historias; con los ADR, dan origen a los técnicos.
4. Al final armo los *sprints*, juntando lo técnico que hace posible cumplir lo funcional. Seguramente hay un criterio para agruparlos.
5. El ASR es como una historia.

**Contraste con la evidencia:**

| Paso del PO | Qué se mantiene | Qué se ajusta | Evidencia |
|---|---|---|---|
| 1. Historias | Son práctica ágil (XP) y entran al *backlog* a medida que se escriben | No son sólo funcionales: traen también criterios de calidad, de donde salen los ASR | Fowler [60]; Scrum Guide |
| 5. El ASR, como una historia | Está del lado del requisito, como la historia | No suele ser una historia aparte: es un criterio de la historia o un *quality scenario* | adr.github.io [65]; arc42 [105] |
| 2. ADR | Registran las decisiones de arquitectura | No se escriben todos al principio. Las que fijan la estructura van al empezar el primer ciclo, antes de la primera línea de código; las demás, a medida que aparecen | Nygard: *"Not all decisions will be made at once, nor will all of them be done when the project begins."* [64] |
| 3. *Backlogs* | Lo técnico sale de las historias más los ADR | Hay un solo *Product Backlog*, con ítems funcionales y técnicos, y lo ordena el *Product Owner*. El desglose técnico de cada ítem va en el *Sprint Backlog* | *"the single source of work"*; *"Ordering Product Backlog items"* [Scrum Guide] |
| 4. *Sprints* | Lo técnico hace posible lo funcional | El *sprint* no se arma juntando ítems técnicos. Se arma con un objetivo, y cada *sprint* entrega algo usable | Los tres temas de la *Sprint Planning*, el *Sprint Goal* y el *Increment* (§11) |

**El criterio para agrupar un *sprint*** (lo que el PO intuía que existe), según la Scrum Guide:

1. **Por qué:** el *Product Owner* propone cómo el producto puede ganar valor en este *sprint*, y de ahí sale el *Sprint Goal*, *"the single objective for the Sprint."*
2. **Qué:** los *Developers* eligen, con el *Product Owner*, ítems del *Product Backlog* ya ordenado.
3. **Cómo:** por cada ítem, los *Developers* planifican el trabajo, *"often done by decomposing Product Backlog items into smaller work items of one day or less."* **Ese desglose es el «backlog técnico» que imaginaba el PO.**
4. **Condición:** el resultado es un *Increment* usable: *"In order to provide value, the Increment must be usable."*

**El flujo, corregido** (Opinión, armada con esa evidencia):

```text
Historias (XP) ──► Product Backlog (uno solo, ordenado por el PO)
     │                     ▲
     ▼                     │ ítems técnicos derivados
   ASR ──► ADR ────────────┘   (por ejemplo, «montar la cola de trabajos»)
     │
     ▼
Sprint Planning: por qué (Sprint Goal) → qué (ítems) → cómo (tareas de un día o menos)
     │
     ▼
Sprint ──► Increment usable ──► Review ──► el backlog se ajusta ──► (vuelve)
```

Esto entra a la sección 1.5 (la bifurcación), al capítulo 2 (2.1) y a la sección 3.1, con el formato de §3.

## 8. Los slices, en sintonía con el documento

- Los slices presentan cada tema y arman la estructura mental (PO, 26/12). El documento sigue la misma estructura: un slice de mapa abre el documento, cada capítulo abre con el suyo, y cada sección tiene su slice, en el mismo orden.
- El diseño y el backstage están en [Slices/LEEME.md](Slices/LEEME.md). Hoy sólo hay diseños en Markdown; las imágenes se generan con el visto bueno del PO, cuando el documento esté terminado.
- Las imágenes que se inserten en el documento van a `Images/`, y sólo ésas: `Images/` guarda las imágenes internas del documento (PO, 28/12). Los pósteres y los slices sueltos quedan en `Slices/`.
- El slice de la estructura ágil (D28, con la bifurcación) es la pieza central de la sección 1.5: muestra dónde está parado el lector y qué caminos tiene.

## 9. Decisiones

| # | Decisión | Estado |
|---|---|---|
| D-1 | Estructura en cinco capítulos, de menor a mayor densidad | Aprobada (26/12) |
| D-2 | El documento sigue el recorrido de un ejercicio | Aprobada (26/12) |
| D-3 | Formato de capítulo y de tema (§3) | Propuesta del agente, sobre el planteo del PO |
| D-4 | El ejercicio único es el ABM de usuarios, con los ejemplos que ya están en los capítulos de arquitectura y ORM. La exportación a Excel entra como historia H5, continuación del listado H4 | Aprobada (PO, 26/12: «necesitás un ABM de usuarios; ya tenías ejemplos en los capítulos de ORM y arquitectura, podés tomarlos ahí para darle coherencia a todo el documento») |
| D-5 | El ASR va en el capítulo 1 y el ADR en el 3 | Resuelta por la lógica del relato: el ASR aparece al analizar y el ADR al diseñar |
| D-6 | Camino principal ágil (Scrum + XP); Proceso Unificado y Spec Kit en las bifurcaciones | Resuelta por la lógica del relato: un solo relato, y las bifurcaciones a la vista en el mapa |
| D-7 | Las citas van en bloques desplegables debajo de la narrativa | Resuelta por la lógica del relato: la cita respalda el concepto sin cortar el relato |
| D-10 | Cada tema sigue los cuatro momentos: contexto, concepto, análisis del objeto, formalización | Planteo del PO (26/12) |
| D-11 | El documento tiene un mapa de ruta (§12) y cada capítulo, su mapa con «estás acá», de dónde venís y a dónde vas | Planteo del PO (26/12); el diseño es del agente |
| D-12 | El *workflow* es el hilo conductor: el índice del documento, los capítulos y los slices salen de sus nodos | Planteo del PO (26/12); ver §12 |
| D-13 | Los pasos del *workflow* se nombran AN1–AN7, PL1–PL2, DI1–DI4, IM1–IM4 y EN1–EN2, para no confundirlos con los diagramas ni con los criterios E1–E4 | Aplicada en v0.14 |
| D-14 | Los diagramas pasan a llamarse «Diagrama N» y se numeran en orden de aparición (1 a 29) | Aplicada en v0.14 |
| D-15 | Los ADR del ejercicio se numeran en el orden en que se escriben: 0001 Clean, 0002 cola de trabajos, 0003 TPH, 0004 despliegue | Aplicada en v0.14 |
| D-16 | El alcance y los objetivos van dentro de §1.1 (escuchar el contexto), no como sección propia | Aplicada en v0.14 |
| D-17 | Ningún término, sigla o código se usa antes de presentarlo; los títulos, en castellano llano. Un código nunca va solo: lleva su nombre donde aparece, por ejemplo «pasos de análisis (AN1 a AN7)» o «la planilla (H5)». Las tablas de códigos de §I.3 y §I.4 son una ayuda para buscar, no algo que haya que leer antes | Observación del PO (27/12); aplicada en la introducción y el capítulo 1 (v0.15); los capítulos 2 a 5, al llevarlos al formato del modelo |
| D-18 | Cada paso se puede ejecutar con lo que dice: qué hacés, con qué volvés y una plantilla llena con el ejercicio. Si hace falta leer el paso siguiente para hacerlo, el paso está incompleto | Observación del PO (27/12); aplicada en §1.1 (el anotador) |
| D-19 | Cada sección suma un quinto momento, **En el campo**, después de la formalización: qué escenario vas a encontrar, qué pedir, qué preguntar, cómo ordenar lo que juntás y qué de la teoría estás aplicando | Propuesta del PO (27/12); aplicada en §1.1. Falta en §1.2 a §1.7, cuando el PO apruebe la forma de §1.1 |
| D-20 | Cada paso abre con **Preparar el escenario**: una tabla corta con de dónde venís, qué tener listo, a quién pedir, qué leer, qué puede salir mal y cuándo estás listo | Planteo del PO (27/12), aprobado en principio en la consola de BOT2. Aplicada en §1.1 (v0.16) |
| D-21 | **Capas de densidad** adentro de cada paso: lo esencial (el caso evidente y la definición en una línea), más a fondo (los cuatro momentos de D-10, con el preconcepto nombrado) y los casos difíciles (cada excepción con quién decide). Reglas en §15.3 | Planteo del PO (27/12). Reglas aprobadas por el PO el 27/12 («por ahora sí, porque estoy leyendo: aplicalas»). Aplicada en §1.1 y §1.2 |
| D-22 | **El viaje del analista:** el documento cuenta un viaje cuyo protagonista es el lector; cada paso deja hojas en la carpeta del análisis, que tiene índice, hojas numeradas y nada que se borre | Planteo del PO (27/12), aprobado en principio. Aplicada en §I.4 y §1.1 |
| D-23 | Las preguntas abiertas se transcriben en fichas con las marcas [DICHO], [OBSERVADO] e [INFIERO], dónde nacieron, a quién se le hacen, qué depende de ellas y su estado | Propuesta de BOT2 (27/12), aprobada en principio por el PO. Aplicada en §1.1 |
| D-24 | El planteo de necesidad y requisito se actualiza con la versión del PO del 27/12: el requisito expresa la necesidad, con sus reglas y las condiciones en que se cumplen. El contraste con 29148 se reescribe | Planteo del PO (27/12). Aplicada en §1.2 |
| D-25 | **Anexo D, formularios para imprimir:** las hojas de la carpeta, con ejemplos guía adentro, para que el lector arme su carpeta antes de ir a la organización | Planteo del PO (27/12). Aplicado en v0.16, para el paso 1 |
| D-26 | Cada paso abre con **«De qué se trata»**, antes de «Preparar el escenario»: un párrafo menos estructurado que cuenta el paso a grandes rasgos y en general, como en cualquier proyecto. Dice de dónde venís, con qué insumos trabajás, qué dejás para el paso siguiente y qué otros pasos intervienen o te devuelven atrás. No se confunde con el contexto, que describe el escenario concreto del ejercicio. Reemplaza los párrafos «En este paso» de «Lo esencial» | Planteo del PO (27/12): «al abrir cada paso, que cuente a grandes rasgos de qué se trata […] no lo confundas con el contexto, porque el contexto habla de ese paso concreto, describe el escenario en que se desarrolla». Aplicada en §1.1 a §1.7 y en §I.4 (v0.17) |
| D-27 | **El repositorio del proyecto** en el Anexo D: un diagrama de árbol de todo el proyecto (la carpeta del análisis paso por paso, el proceso, los ADR, el código y las pruebas), las reglas de la carpeta llevadas a git, un script de andamiaje (bash probado; PowerShell ilustrativo) y qué cambia según el camino (Scrum + XP, Proceso Unificado, Spec Kit, cascada) | Planteo del PO (27/12): «el novato va al anexo, arma su repositorio, arma el scaffolding con su proyecto de análisis y va creando los documentos a medida que avanza […] ahí podés proponer para los diferentes caminos metodológicos». Aplicada en v0.17. Las carpetas de Spec Kit se verificaron en su repositorio [108] |
| D-28 | **El encargo, en las palabras del negocio** (opción A de §16.3): la gerente cuenta su trabajo («todos los meses perdemos días con las planillas»; dos personas de administración autorizadas cargan a los clientes en un sistema propio que anda a medias; pedidos por teléfono; comprobante con impuesto). «Usuario», «alta» y «panel» los pone el analista en §1.2, con una tabla de traducción y la evidencia de Zave y Jackson [117] y Evans [118]. El sistema actual (su pantalla de carga) se documenta como evidencia (D5). El código sigue diciendo `Usuario`; la opción B se discute en el capítulo 3 | Planteo del PO (27/12). Aplicada en v0.18, en §I.2 y en el capítulo 1 |
| D-29 | **La ficha de cada documento del negocio** (F15): de qué se trata, copia, glosario, cómo se genera y qué le duele. Y **el método del clavo ardiente**, como planteo de quien escribe, contrastado con el Manifiesto [97] y XP [104], en §1.1, con un recordatorio en §1.3 | Planteo del PO (27/12). Aplicada en v0.18 |
| D-30 | **La portada del proyecto** (F0): la primera hoja del bibliorato o el `README.md`, para quien llega después. No es el *project charter* del PMI [107]; si hay acta, la portada dice dónde está. La formalización de §1.1 nombra la plantilla de cada producto (F5, F4 y F16) con un enlace al Anexo D | Planteo del PO (27/12). Aplicada en v0.18 |
| D-31 | **La formalización de §1.1 en cuatro puntos, en orden:** la hoja de entrevista (de la primera sale el mapa), el mapa de interesados, el concepto de operaciones y el objetivo y el alcance, que es el resultado del paso. Cada uno tiene su «qué es», su modelo y su plantilla | Planteo del PO (27/12): «desarrollá y explicá esos cuatro puntos […] en ese orden jerárquico»; «¿o de la entrevista inicial sale el mapa de interesados?». Aplicada en v0.19 |
| D-32 | **El objetivo y el alcance evolucionan con versiones:** el primero es preliminar (primera reunión); cada propuesta de cambio va a un registro (C1, C2…, F18) con quién propone, quién decide y qué; un cambio aprobado hace una versión nueva; al validar se fija el *baseline*. Antes de cada entrevista, una guía (F17) con lo que hay que confirmar. Respaldo: *change request*, *change control* y *baseline* del PMI [107], y *change control* del BABOK [99] | Planteo del PO (27/12): «esta fase se da en muchas reuniones […] eso puede indicar propuestas de modificar alcances y objetivos: esa evolución, ¿cómo se documenta?». Aplicada en v0.19 |
| D-33 | **El mapa del análisis en §1.1**, después de «De qué se trata»: el Diagrama 2 abre la zona de análisis del Diagrama 1, con el paso 1 desplegado en sus cuatro productos, los pasos 2 a 7 en fila y las vueltas atrás punteadas. Los diagramas siguientes se renumeraron (3 a 30), con el Anexo C y los slices | Planteo del PO (27/12): «ya podés ilustrar ahí el mapa del conjunto […] dónde estamos parados». Aplicada en v0.19 |
| D-34 | **El plan del análisis** en el Anexo D: cómo se arma (una tarea por actividad que deja una hoja, dependencias, duración con la espera adentro, hitos, *rolling wave*), la tabla de tareas del ejercicio con las fechas de las hojas, el Diagrama 48 (Gantt, con el camino crítico; era el 31 antes de D-44 y el 47 antes de D-61) y el formulario F19. Vive en `00-plan.md`, versionado, y no lleva número de hoja, como la portada y `preparar.md`. Respaldo: definiciones del PMI [107] | Planteo del PO (27/12): «el usuario al ver eso ya entiende que va a tener actividades y tiene que armar una planificación para estimar tiempos». Aplicada en v0.19 |
| D-35 | **El sistema ya existe, y no es informático:** en §I.2, después del encargo, el planteo de quien escribe (el sistema es el trabajo del negocio; lo informático es un medio sustituible; en un sistema manual, el formulario y los procedimientos escritos son el sistema), contrastado con Alter [119] (sistema de trabajo), el BABOK [99] (solución; procesos manuales y automatizados), Zave y Jackson [117] y Evans [118] | Planteo del PO (27/12): «el error más grande que hay es hablar en términos informáticos y no en términos del negocio en sí […] el sistema informático, sus elementos informáticos, son el medio, pero ese medio se puede sustituir; un sistema manual con formularios: el formulario y los procedimientos escritos son el sistema […] armá una línea narrativa de autor sobre esto en la introducción». Aplicada en v0.20 (fase 2378) |
| D-36 | **Todo es el paso 1, desde el pedido.** El pedido llega corto, por teléfono («quiero mejorar la administración de las planillas»), y abre la carpeta. La primera reunión con la gerente es exploratoria y ya es la entrevista 1 del paso; las siguientes van con su guía. Ajustes en §I.2, «Preparar el escenario» de §1.1, el punto 1 de la formalización y los ejemplos de F1 y F2 | Pregunta del PO (27/12): «¿es una reunión exploratoria antes del 1.1? […] ¿o es todo parte del paso 1.1?». Aplicada en v0.20 (fase 2379) |
| D-37 | **Repaso del paso** al final de cada paso (§1.1 a §1.7): la lista de lo que hay que poder recordar, cada punto con un enlace a la parte a la que volver | Planteo del PO (27/12): «ese resumen agregalo como formato de conclusión al final de cada paso […] cuando llego al final es casi un repaso: leo eso y voy controlando en mi mente cada punto: sí, me acuerdo; no me acuerdo, tengo que volver; este me lo salteé». Aplicada en v0.20 y en §I.4 |
| D-38 | **Dos formatos en la entrevista:** el anotador, que ordena lo que se dijo según las fuentes, y la descripción de un proceso (F20), que ordena lo que se hace, en secuencia. En §1.1, punto 1 de la formalización, con la evidencia del BABOK (*business process*, *process model*, *swimlane*). En el Anexo D, el ejemplo del cierre de fin de mes de contabilidad y su Diagrama 48, con carriles por rol (era el 32 antes de D-44) | Planteo del PO (27/12): «en la entrevista no todo es pregunta: puede ser registrar y describir un proceso; son dos formatos de documentar diferentes; ahí podés dejar en los anexos ejemplos». Aplicada en v0.20 (fase 2379) |
| D-39 | **Cada formulario del Anexo D lleva su ejemplo lleno debajo.** F0 a F3 tienen ejemplos nuevos (portada al terminar el análisis, lista del 2/3, carátula con el pedido corto, pedido de reunión). F4 a F18 llevan una copia textual del ejemplo del capítulo. F19 y F20 enlazan al ejemplo del mismo anexo. **Regla de mantenimiento:** si cambia un ejemplo del capítulo, se vuelve a copiar al anexo | Planteo del PO (27/12): «para acompañar los formularios que vas diseñando en el anexo, podés adjuntar ejemplos concretos de cada uno». Aplicada en v0.20 (fase 2379) |
| D-40 | **Sin cortes de línea dentro de una frase en los bloques de texto.** Las continuaciones de una frase en los ejemplos y los formularios (108) se unieron en una sola línea, para que el visor las ajuste al ancho. Los campos, las fichas, las filas de las tablas en columnas y los índices quedaron como estaban. La prosa ya iba en una línea por párrafo. Regla: al escribir un bloque de texto nuevo, no partir las frases a mano | Planteo del PO (27/12): «sacale los caracteres de nueva línea dentro de los párrafos: te quedan los párrafos cortados cuando lo veo en el visor de Markdown». Aplicada en v0.20 (fase 2379) |
| D-41 | **El objetivo y el alcance, también redactados:** en el punto 4 de la formalización de §1.1, después del modelo y del ejemplo con el modelo lleno, el texto corto que queda en la carpeta (meta, objetivo con su medida y su responsable, alcance que incluye y que no incluye, y lo que todavía no se sabe), listo para que quien contrató lo confirme. Criterio para los demás modelos: modelo, ejemplo lleno y, si el producto se lee de corrido, cómo queda redactado | Planteo del PO (27/12): «después del modelo y del ejercicio hipotético, dejaría además cómo quedaría ya redactado ese modelo de objetivos y alcances». Aplicada en v0.20 (fase 2379) |
| D-42 | **Las preguntas van entre signos de interrogación** (¿…?), también en las hojas de entrevista: lo que no se dijo ya no se marca con un «?» suelto, sino que se escribe como pregunta («¿Cómo se darían cuenta de que salió bien?»). Corregido en §1.1, en el formulario F4 y en los ejemplos del anexo. El código C# no se tocó | Corrección del PO (27/12): «las preguntas en español van entre signos de preguntas». Aplicada en v0.20 (fase 2379) |
| D-43 | **Las versiones del objetivo y el alcance, una detrás de otra:** un solo documento con versiones (1 preliminar; 2 propuesta, a discutir; 2 aprobada; *baseline* en la validación), cada una en su hoja, con su estado y quién la confirma. Decide quien pacta el producto; si hay varios gerentes, se pregunta en la primera reunión y queda en la carátula («Decide el alcance»). La traza va de la versión a C1, al registro y a la hoja de la entrevista, y al revés. En el ejemplo, C1 se aprueba el 11/3, en la reunión de revisión | Preguntas del PO (27/12): «¿se discute con el gerente que inició o con el que está a cargo de pactar el producto? ¿Cómo se versiona? Si se aprueban, ¿se genera otro documento con el objetivo y el alcance final? ¿Cómo sé de qué entrevistas sale esa última revisión?». Aplicada en v0.20 (fase 2379) |
| D-44 | **El mapa del análisis también en §1.2**, después de «De qué se trata»: el Diagrama 3, vertical como el 2, con el paso 2 abierto en lo que se hace con cada pedido (la necesidad, la solución anotada aparte, la traducción de palabras, el requisito con «¿y si no?» y la ficha), los demás pasos en fila y dos flechas punteadas: repreguntar (al paso 1) y las condiciones con números (al paso 6). Los diagramas siguientes se renumeraron (4 a 33), con el Anexo C y los slices. Criterio: cada paso abre con su mapa | Pedido del PO (27/12): «en el 1.2 podés hacer lo mismo que en el 1.1 […] un gráfico Mermaid de igual forma, pero enfocado en el punto 1.2; salió muy bien el 1.1». Aplicada en v0.20 (fase 2379) |
| D-45 | **Cada paso del análisis abre con su mapa:** los Diagramas 4 y 8 a 11, verticales, para §1.3 a §1.7, después de «De qué se trata» y antes de «Preparar el escenario». Cada uno tiene el paso abierto en su flujo interno, los demás en fila y flechas punteadas para las vueltas y lo que sale hacia otros pasos. En §1.6, las flechas muestran que el paso busca en lo que dejaron los pasos 2 y 4. Los diagramas se renumeraron (38 en total), con el Anexo C, los slices y las notas | Pedido del PO (27/12): «sí, avanzá con los mapas de 1.3 a 1.7». Sobre el de §1.2: «quedó como cuando hacés foco en el cuadrito y te lo amplía». Aplicada en v0.20 (fase 2380) |
| D-46 | **El Anexo D, en su propio archivo:** `Anexo-D-Formularios-Y-Repositorio.md`, al lado del documento, con su encabezado, su versión y el enlace al documento. En el documento quedan una entrada en el índice y una sección corta que remite al archivo. Los enlaces se ajustaron en las dos direcciones, y los diagramas 37 y 38 siguen numerados en el Anexo C. Los formularios nuevos de los capítulos 2 a 5 (F21 a F28) van en ese archivo | Respuesta del PO (27/12): «si es más óptimo, podés mover el anexo a un segundo archivo». Aplicada en la fase 2383 |
| D-47 | **Usuario no es cliente, y la regla por capa.** Un cliente es una entidad del negocio, exista o no un sistema; un usuario es la cuenta con la que alguien entra al sistema. En el análisis y el proceso (capítulos 1 y 2) se habla en el idioma del negocio: «Como persona de administración, quiero cargar un cliente nuevo…», «no puede haber dos clientes con el mismo DNI». «Usuario» aparece sólo con su sentido exacto. En el código (capítulos 3 a 5), la entidad es `Cliente` y la cuenta de acceso es otra cosa (opción B, bien entendida). Nombres del código: `Cliente`, `CargarCliente`, `ListarClientes`, `IClienteRepositorio`, `/api/v1/clientes`. Aplicado en la introducción, el capítulo 1 (historias H1 a H8, criterios, CU-01, reglas R1 a R6 y RF6, tabla de traducción, ejemplos) y las copias del Anexo D | Planteo del PO (27/12): «la entrevista nace con la gerente: ella no conoce de sistemas, no le interesa […] los términos informáticos nacen después; usuario venía del sistema informático, y cliente viene de un usuario particular, si es que es usuario del sistema». Decisión: «sí, perfecto, armá el plan y empezá». Fase 2384 |
| D-48 | **El capítulo 2 con la técnica de §17:** una apertura con la tabla de pasos y el protagonista del tramo (la gerente como *Product Owner*); los pasos 2.1 a 2.3 con sus ocho partes y sus mapas (Diagramas 15 a 17); la forma corta en 2.4 y 2.5; las hojas 36, 37 y 40 (la lista de trabajo del 30/3, el plan del ciclo 1, del 31/3 al 13/4, y el acta de la revisión del 13/4); los formularios F21 a F23 con su ejemplo lleno; y todo en el idioma del negocio. Los diagramas se renumeraron (41) | Plan de §18, fase 2384 |
| D-49 | **El capítulo 3 con la técnica y con la opción B.** El código habla como el negocio: `Cliente`, `CargarCliente`, `DarDeBajaCliente`, `ListarClientes`, `IClienteRepositorio`, `ClienteDto`, `/api/v1/clientes`; la solución se llama `Distribuidora` (también en los capítulos 4 y 5 y en el Anexo D). Hay una apertura con su tabla de pasos y el protagonista, que diseña y construye con las carpetas en la mano (el antídoto del clavo ardiente). §3.3 a §3.7 llevan sus ocho partes y sus mapas (Diagramas 21, 22, 24, 26 y 27), y §3.1, §3.2 y §3.8, la forma corta. Las hojas nuevas son la 38 (ADR-0001, 1/4), la 39 (plan de pruebas de H1) y la 42 (ficha de traslado de H8, 28/4), con los formularios F24 a F26. En total quedan 46 diagramas | Plan de §18, fase 2385 |
| D-50 | **El capítulo 4 con la técnica, sin tocar el fondo del análisis original.** Es un solo paso, el DI4. Al empezar va «La decisión de despliegue», con «De qué se trata», el mapa (Diagrama 31), «Preparar el escenario» y «Lo esencial»; §4.1 a §4.8 quedan como «Más a fondo», sin cambios de fondo; y al final va «Cerrar la decisión de despliegue», con los casos difíciles, la reunión con quien mantiene el servidor (P9 respondida en el ciclo 2: un técnico externo, hipotético) y el repaso. La hoja 41 (lista de control del despliegue, 20/4) lleva su formulario, F27. El código de §4.5.2 usa `ClienteV1` y `ClienteV2`. Las dos secciones nuevas entran al índice. En total, 47 diagramas | Plan de §18, fase 2386 |
| D-51 | **El capítulo 5 con la técnica y con el modelo de la opción B.** `Cliente` tiene su tipo (`TipoCliente`: minorista o mayorista), su domicilio (uno a uno), sus recibos (uno a muchos) y, si entra al sistema, una cuenta. La cuenta es la entidad `Usuario`, con sus roles (muchos a muchos, tabla `UsuarioRoles`). Así, el ejemplo de muchos a muchos pasa a la cuenta de acceso, donde corresponde, y RF6 usa `Cliente.EsMayorista`. El diagrama de clases, el de tablas y el `DbContext` se ajustaron. La estructura es la misma que en el capítulo 4: «La persistencia», con el mapa (Diagrama 41); §5.1 a §5.9 como «Más a fondo»; y «Cerrar la persistencia», con la migración en producción (hoja 43, 10/5, F28) y el repaso. En total, 48 diagramas | Plan de §18, fase 2387 |
| D-52 | **El póster del conjunto, diseñado (AR-P00).** `Slices/Poster-Del-Conjunto.md` (desde el 30/12, `Slices/Poster/Poster-Del-Conjunto.md`) tiene: el análisis estructural en cinco hilos (el viaje, los pasos, la cadena de conceptos, la carpeta y las ideas que sostienen todo), las relaciones que no se pueden perder (hacia adelante, las cuatro vueltas atrás, el idioma y la densidad), un mapa conceptual en Mermaid para revisar, el diseño de la pieza en A3 (siete zonas y 23 partes numeradas) y la prueba de lo que tiene que poder hacer quien lo mira. La imagen se genera con el ok del PO | Pedido del PO (27/12). Fase 2389 |
| D-53 | **«La carga» en lugar de «el alta», en todo el documento.** El PO, 27/12: «sí, cambiá «el alta» por «la carga» en el análisis»; y «vos dale no más». Se aplicó en los cinco capítulos, el Anexo D y el slice AR-S12, porque la historia es «H1. Cargar un cliente nuevo» y el código, `CargarCliente`: el texto y el código dicen lo mismo. En el código: el servicio clásico pasa a `ClienteService.Cargar`, la variable de la prueba a `carga`, la del componente Blazor a `Carga` y el botón dice «Cargar cliente». Se conservan cuatro usos: **ABM** (altas, bajas y modificaciones, la sigla que pone el analista en la tabla de traducción), la columna «fecha de alta» de la planilla (es la palabra del negocio, en su documento), «en voz alta» y «alta en *inception*» (la curva del UP). En la misma pasada se corrigieron restos que la opción B (D-47) no había alcanzado, en la tabla de términos del UP de §1.3: «CU-01 Alta de usuario» pasa a «CU-01 Cargar un cliente nuevo», con su resultado de valor («puede pedir por internet»), y `AltaUsuario`, `Usuario`, `IUsuarioRepositorio`, `UsuarioRepositorio`, `UsuarioTests` y `AltaUsuarioTests` pasan a sus nombres de la opción B; también el valor de H1 en la tabla del traslado de §3.5 («…para que pueda pedir por internet») y `Domicilios.ClienteId` en las notas de verificación. **Falla de control:** 15 referencias «diagrama N» en minúscula conservaban la numeración vieja, porque la renumeración y el control sólo tomaban «Diagrama» con mayúscula; se corrigieron por contenido (12→25, 11→23, 13→28, 18→34, 19→35, 20→36, 21→37, 22→38, 23→39, 26→43) y el control de la lista de §17.6 suma la búsqueda sin distinguir mayúsculas. También se alinearon con sus títulos las filas 25 y 28 del Anexo C. |
| D-54 | **La imagen del póster del conjunto (AR-P00), v1.** El PO, 28/12: «dale con la imagen del póster». Se siguió el backstage del LEEME de los slices (§5): una definición `AR-P00-poster-del-conjunto.def.json`, donde va todo el texto con la sección de la que sale; un compositor `Generadores/arp00.py`, que parte del de LD-01 y fija sólo la geometría y el estilo; y un verificador `Generadores/verificar_arp00.py`, que falla si una sección no existe, si una cita «…» no está textual, si una hoja de la carpeta no está con su número y su fecha, si una caja pasa las 25 palabras, si los textos se pisan o si el rótulo no trae el hash actual del documento. La exportación usa Inkscape, que ya estaba instalado, en lugar de cairosvg: no se instaló nada. La pieza respeta el diseño v1 (siete zonas, 23 partes, cuatro vueltas, el idioma en el borde y la carpeta en columna). La única corrección que pidió el verificador fue acortar la nota de la parte 17, que tenía 26 palabras. Queda en `Slices/` y ahí se queda: no se inserta en el documento, y `Images/` guarda sólo las imágenes internas del documento. En el cierre se le dijo al PO que, aprobada, pasaría a `Images/`; el PO lo corrigió («Images/ era para las imagenes del documento, imagenes internas del documento»). La regla ya estaba en el LEEME (§1) y en §8 de estas notas; el error vino de leer sólo el paso 6 del LEEME, que no distinguía. Se aclaró el paso 6. |
| D-55 | **Las imágenes de los slices del capítulo 1 (AR-S00 a AR-S15), v1.** El PO, 28/12: «si queres crear las imagenes independiente de cada slice podes», y que fuera en forma interactiva, avisándole a INFRA sin planificar. Un compositor para todos los slices (`Slices/Generadores/slices.py`) y un verificador (`verificar_slices.py`). Las definiciones, los SVG y los PNG de 1920 × 1080 están en `Slices/Capitulo-1/` (desde el 30/12, en `Slices/Capitulo-1/Laminas/`). Cada elemento lleva un fragmento textual del documento que lo respalda, y el verificador comprueba que esté dentro de la sección de la pieza. También comprueba las citas, las 40 palabras por slice y las 25 por caja, y que los textos no se pisen. Las piezas se armaron contra el documento v0.21. Donde el diseño v2.1 (v0.15) quedó viejo, manda el documento: por ejemplo, R2 es «el nombre es obligatorio», y el pie de AR-S09 sale del repaso de §1.3. Los apartamientos están en `Slices/Capitulo-1-Analisis.md`, «Imágenes v1». El tope de 40 palabras obligó a resumir seis piezas (AR-S00, AR-S03, AR-S07, AR-S10, AR-S11 y AR-S14). Las dieciséis dan 0 fallas y 0 avisos. Esperan la revisión del PO. |
| D-56 | **AR-S00, con una descripción corta de cada paso.** El PO, 28/12: «me gustaria que en `AR-S00-el-recorrido-completo.png` […] agregues una breve descripción, muy cortita, pero representativa de cada cosa». Cada paso lleva, debajo de su código, el texto de su caja en el Diagrama 1, por ejemplo «AN1 Escuchar: ¿quién más tiene algo que decir?». En dos casos el texto se acorta para que entre: DI1 dice «Decidir la arquitectura (ADR)», y AN4 lleva la rama principal, «Historias con criterios». El slice pasa de 39 a 123 palabras. El tope de 40 (LEEME, §2, regla 5) se deja de lado en esta pieza por decisión del PO: la definición lleva `tope_palabras` 130 y `tope_motivo` con su pedido, y el verificador exige ese motivo para cualquier tope distinto de 40. 0 fallas y 0 avisos. |
| D-57 | **AR-S03, con un ejemplo en cada bloque.** El PO, 28/12: «agregale un ejemplo corto en cada item o bloque en `/AR-S03-meta-objetivo-y-alcance.png`». Debajo de la definición de cada bloque va, en gris y con «Ej.:», el ejemplo del ejercicio de §1.1 («En el ejercicio», hipotético): la meta, el objetivo, lo que incluye y lo que no incluye el alcance. Dos recortes, para que cada caja quede en 25 palabras: «desde el cierre de marzo» pasa a «desde marzo», y cae «(con su tipo y su dirección)». Las letras SMART quedan sin ejemplo, porque el documento no da uno por letra. El compositor suma el campo `ejemplo` (en gris, debajo del texto) y un ancho máximo de texto por caja. Los otros quince slices no cambian ni un byte. AR-S03 tiene 96 palabras, con un tope propio de 100 que decidió el PO (`tope_motivo`). 0 fallas y 0 avisos. |
| D-58 | **AR-S04, pregunta, respuesta y ejemplo.** El PO, 28/12: «aqui tambien, juga con la pregunta, la respuesta, y el ejemplo, sintentico que conceptualice toda la idea». El slice pasa a tres filas. En cada una, la pregunta del documento lleva a su respuesta y la respuesta a su ejemplo del caso del Excel: «¿De qué se trata?» lleva a «el pedido trae la solución que el cliente imagina», con el ejemplo de la planilla en Excel; «¿Para qué?» lleva a «la necesidad: el problema que hay que resolver», con el ejemplo de facturar cada mes sin errores; «¿Qué campos?, ¿con qué formato?, ¿cuántos registros?» lleva a «el requisito: qué tiene que cumplir, y en qué condiciones», con el ejemplo de la planilla de campos y filas. Las respuestas se encadenan hacia abajo, y al pie va «En una línea» de §1.2. El compositor ya no parte una cifra con separador de miles («50 000») entre dos líneas; los demás slices no cambian. 71 palabras, con un tope propio de 80 que decidió el PO. 0 fallas y 0 avisos. |
| D-59 | **AR-S09, cómo evoluciona el requisito en cada camino.** El PO, 28/12: «dame globalmente como iria evolucionado el requisito en cada uno de esos caminos de forma sintentica, de tal manera que me quede una imagen evolutiva». El slice pasa de las franjas de esfuerzo a tres carriles sobre un mismo eje de tiempo: cascada (la especificación), Proceso Unificado (el caso de uso) y ágil (la historia). En cada carril, el mismo requisito, la carga del cliente, recorre las etapas del Diagrama 7. Cada etapa dice qué le pasa (de la tabla por camino de §1.3) y lleva su ejemplo («Ejemplo en el ABM»): los cuatro casos de uso escritos enteros antes de diseñar; CU-01 que aparece en *inception* y gana sus extensiones en *elaboration*; H1 que está en el *backlog*, gana E1 a E4 en el refinamiento y puede descubrir una regla nueva en el *sprint*. La vuelta punteada de cada carril dice qué pasa si el requisito cambia: se vuelve al origen, se refina en la iteración siguiente o vuelve al *backlog*. 152 palabras, con un tope propio de 155 que decidió el PO. 0 fallas y 0 avisos. |
| D-60 | **El proyecto después de la primera reunión, en §1.1.** El PO, 28/12, sobre «Ejemplo: el pedido de la primera reunión»: «despues de ejemplo, mostrabme un arbo como se veria el proyecto inicial, con los primeros documentos de la reunión y como, que formularios, pone referencia de cada uno al anexo». Debajo del correo del pedido va un nuevo ejemplo: el árbol del repositorio el 4/3, con sólo lo que ya existe, y una tabla con el archivo, la hoja y su fecha, el formulario (con enlace a su sección del Anexo D) y qué queda escrito. Las hojas y fechas son las del índice de la carpeta de «En el campo»: carátula e índice del 2/3; entrevista 1, mapa de interesados v1, inventario y preguntas abiertas del 4/3. Se suman la portada (F0) y la preparación (F1 y F3), que el Anexo D ubica antes de salir. Las rutas son las del árbol completo del Anexo D. El documento cambió, así que el póster AR-P00 y los 16 slices se regeneraron con el hash nuevo; 0 fallas y 0 avisos. La versión sigue siendo v0.21. |
| D-61 | **El mapa del proyecto en su evolución, al principio del Anexo D.** El PO, 28/12: «incluime en […] Anexo-D-Formularios-Y-Repositorio.md en el inicio un wokflow de todo el proyecto, la idea es tener una concepto o mapa del proyecto en su evlución, hacelo en mermaid». El anexo abre con «El proyecto en su evolución: el mapa», el Diagrama 47 en Mermaid. Sigue el recorrido del Diagrama 1. En cada paso muestra la fecha del ejercicio, el archivo o la carpeta del repositorio, el formulario (F0 a F29) y la hoja de la carpeta: del pedido del 2/3 a la ficha de migración del 10/5. Están también las vueltas atrás. Las hojas y las fechas son las de la carpeta del ejercicio; las rutas, las del árbol del anexo. Los diagramas del anexo se corren: el plan del análisis pasa a ser el 48 y el cierre de fin de mes, el 49, con sus referencias y el Anexo C. El documento cambió, así que el póster y los slices se regeneraron con el hash nuevo; 0 fallas y 0 avisos. |
| D-62 | **Cada archivo del proyecto, el 4/3, en §1.1.** El PO, 28/12: «despues del arbol de proyecto no me construis los ejemplos de cada uno de los documento brevemente para entener la dimensión de cada documento». Debajo del árbol y su tabla va «Cómo se ve cada archivo el 4/3»: la portada (F0), la lista para antes de salir y el pedido de la reunión (F1 y F3), la carátula y el índice (F2), la entrevista 1 recortada (F4), el mapa de interesados versión 1 (F5), el inventario (F6) y las preguntas abiertas P1 a P6 (F7). Cada uno es un recorte del ejemplo lleno de su formulario en el Anexo D, o de la hoja 3 de «En el campo», en el estado de ese día. En el inventario, el 4/3 no llegó ningún papel; las filas son los pedidos de P6, según la regla de §1.1: un papel pedido que no llegó también es una fila, y los números D1, D2 y D3 coinciden con los del inventario posterior. En el mapa, la fila del operator queda «pendiente: ¿quién es?», sin número de pregunta, porque el 4/3 las preguntas son P1 a P6. Póster y slices regenerados por el hash; 0 fallas y 0 avisos. |
| D-63 | **La carpeta del análisis en el tiempo (mesa 2548, v0.22).** El PO, 29/12, mirando la presentación del capítulo 1: «no veo como se documentan y se inventarean [las entrevistas] - y tampoc como se versiona las modificaciones de alance s objetivos, requisitos, no veo reflejada la dinamica de credcimiento del proyecto, podes pedirle a una mesa especial que trate esos temas»; «decile a la mesa especial que se tiene que imaginar , que un par de desarrolladores en experiencia tienen que afrontar todo el ciclo de analisis y no saben como estructurar durante ese ciclo la evolución documental y gestion del analisis»; «en los 7 pasos que estuve viendo, no veo como acomodo las encuestas y como se van introduciendo los ciclos de actualizaciones de los puntos»; y «cuando resuelva esos temas introduzca los cambios». La mesa (cinco comisiones con fuentes, refutador y jurado; expediente en la gestión de la casa) resolvió: **Las entrevistas:** se confirman con el entrevistado e inventarían en el índice F2, que suma «Código» y «Estado»; **La encuesta:** es la quinta técnica, Q01 en F29, y va después de las entrevistas; **Las versiones:** una versión es un cambio acordado con número entero, en el mismo archivo y con su historial. El registro de cambios del análisis (F18) cubre también los requisitos, con su impacto; **El *baseline*:** es una lista de pieza, hoja y versión, con su etiqueta en el repositorio; **La rutina de la carpeta:** «En la carpeta» (*Creás*, *Actualizás*, *Revisás*) en cada paso; **Los productos vivos:** se actualizan por evento y se miran por calendario. Las hojas se renumeraron desde la 10 (Q01). Lo que no se leyó en el original no se cita (§17.3) | Pedido del PO, aplicado por su orden |
| D-64 | **La v0.23: la segunda renumeración, la encuesta en el plan y la revisión de calidad.** Sigue a D-63 y a su pedido «cuando resuelva esos temas introduzca los cambios». **Las hojas:** el jurado de la mesa mandó que cada versión de un documento vivo sea una hoja del índice y que «las hojas sin número se numeran al aplicar»; entran la 7 (objetivo y alcance v1), la 14 (el proceso, F20), la 17 (objetivo y alcance v2 propuesta) y la 19 (el mapa v3), y las demás se corren: al 27/3 la carpeta tiene treinta y cinco hojas, y las del proceso y el diseño van de la 36 a la 43. **El plan del análisis** suma la encuesta Q01 (6/3 a 9/3), con el camino crítico recalculado, y no lleva número de hoja, como la portada. **La revisión de calidad:** el PO pidió calidad («y quiero calidad en su trabajo», en la consola de la gestión de la casa); revisores y refutadores independientes recorrieron el documento, los anexos y las presentaciones, y se aplicó lo confirmado. Las decisiones con más de una lectura se avisaron al PO con plazo para objetar (regla 9, vence el 31/12): entre otras, el ciclo 1 incluye Web, la ficha de migración del 10/5 es sólo AgregarTelefonoTexto, los ADR que fijan la estructura van al empezar el primer ciclo, P10 y P11 se intercambian y P5, P9, P10 y P12 quedan abiertas, y el capítulo 5 ya no dice que el núcleo vive en memoria. **Precisa D-15:** el número de un ADR se reserva al anotarlo en la lista de §3.3; el 0004 se escribe antes que el 0003. Quedan para el PO el plazo del objetivo («desde el cierre de marzo», que el calendario del ejercicio no permite) y el ejemplo 2 de la migración del teléfono. |
| D-65 | **La v0.24: el capítulo 3 con el recorrido del código, §3.1 reescrita y §3.9 (fases 2555, 2560 y 2561), y su revisión de calidad (fase 2557).** El PO, 29/12: «donde quedo lo relativo a la arquitectura clean, termino de hacer el analisis de requisitos y voy a crear el proyecto de codigo ? - como organizo y como empiezo a trasladar todos esos requisitos en codigo segun los backlog creados ?»; «en ese tenes mucho trabajo, porque tenes que dar la idea clara de como trasladar toda esa etapa de definición de requisitos en la arquitectura de codigo»; «y dependiendo que camino metodlogico seguiste, si historias o casos de usos»; «me gustaria que en el captitulo 3 hagas seccion introductoria de estas tres arquitecturas, quiero muestre tres arboles de proyecto de como quedaria bajo cada una - y luego la traslades alas slice […] creo que del heagonal es el del puerto, quiero que le dediques a entender la necesidad de ese concepto y como se aplica»; y «la arquitectura de rebanadas verticlaes, hacele un sección especial dentro dle captitulo 3 a esa , porque los estudiantes mios van a atrabajar con clean y rebandasa verticales». Entran el apartado «El recorrido del código», antes de §3.1; §3.1, ahora «Hexagonal, Onion y Clean, y qué es un puerto»; §3.9, «Clean con rebanadas verticales», con la forma corta de §18.1; y las láminas AR-S70 a AR-S85. Una verificación independiente confirmó veintidós hallazgos de coherencia y juzgó la comprensión de las dieciséis láminas nuevas; se aplicó lo confirmado. **Las decisiones de contenido:** una sola definición de puerto (el borde del núcleo, escrito en su idioma: el de entrada es lo que la aplicación ofrece, el de salida lo que necesita; los adaptadores de entrada lo llaman y los de salida lo cumplen); Application sin rebanadas, con los archivos sueltos, como §3.6; una regla que comparten varias rebanadas no se copia, va adonde están sus datos (R2 a la entidad, R3 al caso de uso por el puerto, R6 al *host*); la prueba rápida de §3.1 distingue Domain con EF Core (el esquema en capas) de Application con EF Core y sin puerto de repositorio (una variante de Clean, con su precio); y ordenar por rebanadas se decide en el ADR-0001 al empezar el ciclo 1: el documento muestra el ejercicio por tipo de archivo y §3.9 lo reorganiza. Las citas nuevas de §3.1 (Cockburn, Palermo y Martin) se contrastaron con el original el 29/12 (Anexo B). | Decisiones de contenido avisadas al PO con plazo hasta el 31/12 (regla 9); queda para el PO con qué plantilla de Clean y rebanadas trabajan sus estudiantes; lo demás, evidente |
| D-66 | **La v0.25: cuando el relevamiento cambia, qué se agrega, qué se versiona y cómo queda la traza (§1.7, fase 2634).** El PO, 30/12, mirando la encuesta Q01 en la presentación del capítulo 1: «la encuestas , las hojas de encuesta se versionan - o simplementen se van agregando hojas, [...] y si cambia lo que se versiona son las historias, casos de usuo, se inventarea la trazabilidad de estos cambios?», «es decir si rehice una encuesta , yeso cambio un caso de uso y/o historia queda una trazabilidad» y «podes resolver estos interrogantes en el documento principal y trasladarlo a las slice luego». §1.7 suma tres reglas (lo que registra lo que pasó se agrega; lo que se deduce se versiona; el cambio entra por el registro, F18), la traza en las dos direcciones con la cita de SWEBOK [101], el caso del ejercicio con la encuesta en el medio (E02 → Q01 → C1 → versión 2 → H7), qué pasa si se rehace la encuesta después del *baseline* (Opinión) y la práctica de la industria (Opinión). Remite a §1.1 para las versiones y la cadena de números, sin repetirlas. El Anexo D suma «Datos: hoja ____» al registro de cambios (F18) y la línea de versión a la hoja de historia (F11): sin ellas, desde H7 no se llegaba a la encuesta. La lámina AR-R31 lo lleva a la presentación del capítulo 1. | Pedido del PO, 30/12 |
| D-67 | **La v0.26: el mismo proyecto por los tres caminos y el puente del caso de uso a la historia (§1.3 y §1.4, fase 2659).** El PO, 30/12, sobre la lámina de AN3: «no me deja en la cabeza de como avanzaria el proyecto, como estructura, como marco documental - si desarlollo el scrum+xp con las historias, esta muybien, porque yo que conoci algo de procesado unificado me cuesta mucho entender ese concepto de historias, pero teniendo alguna idea de casos de usos, y siquiero partir de ahi para entender la linea del scrum+xp con sus historia no esta eso». §1.3 suma una tabla con la distribuidora por cascada, Proceso Unificado y Scrum + XP (cómo avanza, marzo, abril y mayo, si algo cambia, la carpeta) y lo que no cambia con el camino; §1.4, la correspondencia renglón por renglón entre CU-01 y H1. Las dos, Opinión. Las láminas AR-S16 a AR-S18 las llevan al capítulo 1. Después, por las preguntas del PO sobre Spec Kit («el spec del kit github establece alguna metologia, es una variante de todos estos? [...] hay definición con el requisito con respecto al concepto del spec?» y «a mi me cuesta un monton que aprtes del analisis absorve, cuales son sus insumos y su estructura, como llego al spec»), §1.3 suma «¿Y el spec?» y §2.4, «Requisito y spec» y «Cómo llegás al spec de una funcionalidad»; las láminas, la franja de AR-S16 y AR-S19 y AR-S19b. | Pedido del PO, 30/12 |
| D-68 | **El *spec* se suma a un camino; no es un camino más (fase 2665, sin cambio de versión).** La verificación de la 2660 dejó la pregunta abierta: el documento ofrecía el *spec* como una opción del Diagrama 4 y de la hoja de decisión, y a la vez decía que se combina con un camino iterativo. El PO, 30/12: «si, alinealo como algo que se suma, perfecto». Los caminos son tres (Scrum + XP, el Proceso Unificado y la cascada). El *spec* con GitHub Spec Kit se suma a uno iterativo, una vez por funcionalidad. Lo dicen así el mapa maestro (Diagrama 1, sin la rama del *spec*), el Diagrama 4, la tabla de cuándo elegir, la hoja 25 y el F10 («Con el spec», después del camino elegido), la apertura del capítulo 2, §2.4 («El *spec*, sumado al camino»), §2.5 («el otro camino iterativo»), la tabla del Anexo D «Según el camino» y las láminas AR-F03, AR-R03, AR-S16, AR-S20, AR-S25, AR-S26, AR-R27, AR-S28 y AR-S29. Lo verificaron un verificador y un refutador en Opus: confirmaron 14 hallazgos, todos aplicados, y 3 no se sostuvieron. | Pedido del PO, 30/12 |
| D-69 | **Revisión general de coherencia (fase 2666, sin cambio de versión).** El PO, 30/12: «suma una revisión general para darle coherencia, si surgen correcciones, evalualas y aplicalas». Seis revisores en Opus, uno por mirada (la línea de tiempo, la numeración, los términos, las referencias y anclas, las láminas contra el documento, y lo agregado el 29 y el 30/12), con un refutador cada uno. Confirmaron 39 hallazgos (6 «bloquea», 19 «corrige» y 14 «menor») y descartaron 7. Un integrador en Fable aplicó 36. Un verificador final encontró 6 arreglos incompletos o al revés y los 3 que faltaban, y se aplicaron todos. Lo más visible: «caso de uso» se aclara cuando nombra la clase de Application y no el relato de Jacobson; «entrada» (por historias o por casos de uso) deja de llamarse «camino»; el mazo del capítulo 1 pone AR-S18 en AN4 y AR-S19 y AR-S19b al final de AN7, como anticipo de §2.4; la escena de la primera reunión coincide con el mapa de interesados versión 1; y la tabla de Spec Kit de §2.4 lleva sólo las reglas de H1. Quedan afuera, para la 2596: los pendientes 90 y 91, el póster AR-P00, s80 y s82, y s61. | Pedido del PO, 30/12 |
| D-70 | **La v0.27: el plazo del objetivo no se puede cumplir en marzo, y lo detecta el análisis (pendiente 90, opción b; fase 2596).** La revisión de calidad (COH-1) encontró que el objetivo decía «desde el cierre de marzo», pero el análisis se aprueba el 27/3 y la planilla (H5) llega en el ciclo 2; la guía de la entrevista con contabilidad preguntaba «¿es posible para marzo?» y ninguna hoja lo respondía. El PO aprobó la opción b el 30/12. La versión 1 del objetivo (4/3) queda con marzo. La hoja 13 (entrevista 3, 9/3) anota que no es posible y por qué; el plazo corrido entra como C3 en el registro (hoja 16), aprobado el 11/3 con la versión 2, que dice «Desde el cierre de mayo»; la razón de H5 en la lista del 30/3 lo nombra. Mayo es el primer cierre de mes después de que H5 llega a producción: el ciclo 2 termina el 27/4, y el servidor se actualiza los domingos (hoja 41), el 3/5; el cierre de abril (30/4) queda antes. El pedido nuevo del acta pasa de C3 a C4. AR-S03 y s03 siguen con el ejemplo de la versión 1. | Aprobada por el PO (30/12) |
| D-71 | **La v0.28: el ejemplo 2 de la migración, sobre un cambio que el ejercicio tiene (pendiente 91, opción a; fase 2671).** La revisión de calidad (COH-3) encontró que el ejemplo 2 de §5.9 y la hoja 43 (10/5) pasaban el teléfono de número a texto, pero la entidad `Cliente` del ciclo 1 (§3.6) ya nace con `string? Telefono`: el cambio no podía ocurrir. El pendiente venció el 31/12 a las 14:00 sin objeción y rige la recomendación técnica. El ejemplo 2 pasa a ser el tipo de cliente de H6, que se vuelve obligatorio: la tabla `Clientes` ya tiene datos desde el ciclo 1, RF6 necesita el tipo para los recibos de H8 (ciclo 3), y agregarlo obligatorio de una vez rompe las altas del Admin v1 o rellena un dato falso (minorista). Va en los tres pasos de [9]: expandir (`AgregarTipoCliente`, la columna admite nulos), migrar (los hosts de a uno, y administración indica el tipo de los clientes que ya estaban; sin migración) y contraer (`TipoClienteObligatorio`). Se descartó el domicilio de H7, porque nace como tabla nueva y eso no rompe a nadie. La fecha sigue en el 10/5, ciclo 3, y no hace falta un cambio C5. Todo el documento dice ahora «tres pasos» (antes, en varias copias, «dos tiempos»), y §4.5.1 define contraer también como dejar que la base acepte sólo lo nuevo. El punto de partida y el ejemplo 1 de §5.9 muestran el teléfono como texto, igual que la entidad. La ficha supone el Portal y el Admin como dos aplicaciones sobre la base (esquema A), con el ADR-0004 todavía proposed (**Opinión**). Quedan abiertos, fuera de esta decisión: el ejemplo 1 (el email), que la entidad del ciclo 1 ya trae, y el ejemplo de la API de §4.5 (s43), que también parte de un teléfono numérico. | Regla 9, vencida sin objeción (31/12) |
| D-8 | Migraciones: la mecánica de EF al capítulo 5; el argumento de despliegue queda en el 4 | Propuesta; el PO aprobó la v2 sin objetarla |
| D-9 | Los diagramas se renumeran en orden de aparición; las referencias [n] no cambian | Propuesta; el PO aprobó la v2 sin objetarla |

## 10. Plan de trabajo

| Paso | Qué | Depende de |
|---|---|---|
| 0 | Diseñar el *workflow* maestro (actividades, caminos, bifurcaciones, productos y capítulos) y validarlo con el PO | D-12 |
| 1 | Pasar el documento a capítulos sin cambiar el contenido: el esqueleto, ordenado según los nodos del *workflow* | Paso 0 |
| 2 | Investigar lo nuevo: el traslado a clases (Larman, GRASP), Spec Kit, alcance y objetivos, y el respaldo didáctico (Bloom, Biggs), si el PO lo quiere | — |
| 3 | Reescribir el capítulo 1 con el formato de §3, como modelo | D-3 a D-7 |
| 4 | Revisión del PO sobre el capítulo 1 | Paso 3 |
| 5 | Escribir el capítulo 2 con el mismo formato, consumiendo los productos del 1 | Paso 4 |
| 6 | Capítulos 3 a 5, igual | Paso 5 |
| 7 | Rediseñar los slices sobre cada capítulo terminado | Cada capítulo |
| 8 | Generar las imágenes, con el visto bueno del PO | Documento terminado |

## 11. Evidencia ya verificada para lo que falta escribir

Scrum Guide 2020, https://scrumguides.org/scrum-guide.html, contrastada el 26/12/2026 (ya es la referencia [61] del documento):

- *"Topic One: Why is this Sprint valuable?"* — *"The Product Owner proposes how the product could increase its value and utility in the current Sprint."*
- *"Topic Two: What can be Done this Sprint?"* — *"Through discussion with the Product Owner, the Developers select items from the Product Backlog"* (sigue: para incluirlos en el *sprint*).
- *"Topic Three: How will the chosen work get done?"* — *"For each selected Product Backlog item, the Developers plan the work necessary to create an Increment"* (sigue: que cumpla la *Definition of Done*); *"This is often done by decomposing Product Backlog items into smaller work items of one day or less."*
- *"The Sprint Goal is the single objective for the Sprint."*; *"The Sprint Goal also creates coherence and focus, encouraging the Scrum Team to work together"* (sigue: en lugar de iniciativas separadas).
- *"An Increment is a concrete stepping stone toward the Product Goal."*; *"Each Increment is additive to all prior Increments and thoroughly verified, ensuring that all Increments work together."*; *"In order to provide value, the Increment must be usable."*
- *"The Product Owner is also accountable for effective Product Backlog management, which includes:"* … *"Ordering Product Backlog items; and,"*
- *"The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against."*
- *"Consequently, the Sprint Backlog is updated throughout the Sprint as more is learned."*

Del documento, ya verificadas: Nygard [64], adr.github.io [65], arc42 [105], Jeffries [104] y la Scrum Guide [61] (*backlog* único y *Sprint Backlog* con *why*, *what* y *how*).

No se pudieron verificar: los *spikes* de XP (extremeprogramming.org dio error de certificado) y la norma ISO/IEC/IEEE 42010 (el sitio no respondió).

## 12. El mapa de ruta: dónde estoy

**El planteo del PO** (26/12):
- Entender el mapa conceptual da un orden y una ruta: sabés todo el tiempo dónde estás y de dónde venís.
- Decir que Scrum organiza el trabajo y que XP es una disciplina para construir no alcanza para ubicarse. Por eso el PO pidió el flujo: mirándolo, tiene que poder identificar la metodología y saber en qué fase está (¿análisis?, ¿diseño?, ¿implementación?).

**La clave, con evidencia ya verificada en el documento:** «fase» no significa lo mismo en cada corriente.
- **En la cascada, fase es tiempo.** Los pasos se siguen uno tras otro: requisitos, análisis, diseño, codificación, prueba, operación [96].
- **En el Proceso Unificado hay dos ejes.** Las fases son tiempo (*inception*, *elaboration*, *construction*, *transition*), y las actividades son *workflows* que corren a lo largo de todas: *"The five workflows—requirements, analysis, design, implementation, and test—take place over the four phases"* [66].
- **En Scrum + XP, todo pasa dentro de cada *sprint*.** Se analiza, se diseña, se implementa y se prueba en cada uno. A verificar antes de escribirlo: la Scrum Guide dice que todo el trabajo ocurre dentro de los *sprints*.

**Opinión: por eso el lector se ubica por la actividad que está haciendo y el producto que tiene en la mano, no por el calendario.** El mapa cruza las dos cosas:

| Actividad | Pregunta | Cascada [96] | Proceso Unificado [66] | Scrum + XP [61] [104] | Producto | Capítulo |
|---|---|---|---|---|---|---|
| Análisis | ¿Qué se necesita? | Requisitos del sistema y del software, al principio | *Workflows* de *requirements* y *analysis*; fuertes en *inception* y *elaboration* | Historias y criterios; refinamiento continuo del *backlog* | Necesidad, historias, reglas, ASR | 1 |
| Planificación | ¿Qué se hace primero? | Un plan al inicio | Un plan por fase y por iteración | *Sprint Planning*: por qué, qué, cómo | *Product Backlog* ordenado, *Sprint Backlog* | 2 |
| Diseño | ¿Cómo se organiza? | Diseño del programa, antes de codificar | *Workflow* de *design*; la arquitectura, en *elaboration* | ADR cuando aparece la decisión; *Simple Design*, *refactoring* | ADR, esqueleto del proyecto | 3 y 4 |
| Implementación | ¿Cómo se construye? | Codificación | *Workflow* de *implementation*; fuerte en *construction* | TDD, *pair programming*, integración continua | Clases, métodos, mapeo, migraciones | 3 y 5 |
| Prueba | ¿Funciona? | Prueba, al final | *Workflow* de *test*, en cada iteración | *Customer Tests*, BDD, *Definition of Done* | Pruebas | 3 |
| Entrega y revisión | ¿Es lo que se necesitaba? | Operación | *Transition* | *Increment* usable y *Sprint Review* | Incremento | 2 |

**El flujo del camino principal, con las actividades y los capítulos** (borrador del mapa de ruta; es el flujo de §7, extendido):

```mermaid
flowchart LR
    subgraph AN["Análisis · cap. 1"]
        N["Necesidad"] --> H["Historias<br/>y criterios"] --> ASR["ASR"]
    end
    subgraph PL["Planificación · cap. 2"]
        PB["Product Backlog<br/>ordenado"] --> SP["Sprint Planning<br/>por qué · qué · cómo"]
    end
    subgraph DI["Diseño · cap. 3 y 4"]
        ADR["ADR"] --> ESQ["Esqueleto<br/>Clean"]
    end
    subgraph IM["Implementación y prueba · cap. 3 y 5"]
        TDD["Pruebas desde<br/>los criterios"] --> COD["Clases y<br/>métodos"] --> EF["EF Core y<br/>migraciones"]
    end
    subgraph EN["Entrega · cap. 2"]
        INC["Increment<br/>usable"] --> REV["Sprint<br/>Review"]
    end
    H --> PB
    ASR --> ADR
    ADR -->|"ítems técnicos"| PB
    SP --> TDD
    ESQ --> COD
    EF --> INC
    REV -->|"el backlog<br/>se ajusta"| PB
```

**Cómo se usa en el documento** (propuesta):
- El mapa de ruta abre el documento: es el slice de mapa general.
- Cada capítulo abre con el mismo mapa y resalta su zona, con tres marcas: **estás acá**, **venís de** (lo que consume) y **vas a** (lo que entrega).
- En la sección 1.5, la tabla de actividades por corriente es la bifurcación: el lector ve qué cambia según el camino que elija, y que la actividad que está haciendo es la misma.

**El *workflow* como hilo conductor** (PO, 26/12): «Los *workflows* son fantásticos. Una vez encontré uno sobre control numérico, un tema que no tenía nada que ver. Ese *workflow* me decía cómo diseñar y mecanizar una pieza, con sus fases y sus caminos, y me dio el hilo conductor de todo el trabajo académico que tenía que construir».

**Qué implica para el documento** (D-12): el *workflow* no es una figura más, es la columna vertebral.
- Primero se diseña el *workflow* maestro y se valida con el PO (paso 0 del plan). Borrador v0.1: [Workflow-Maestro.md](Workflow-Maestro.md).
- El índice del documento sale de sus nodos: cada capítulo es una zona del *workflow*, y cada sección, un nodo o un camino.
- Cada slice muestra un nodo y su lugar en el *workflow*.
- Cada bifurcación del *workflow* (Scrum + XP, Proceso Unificado, *spec*) es un punto donde el documento dice qué cambia según el camino.

## 13. Registro de la reestructuración (26/12/2026, v0.14)

**Pedido del PO:** «hacelo completo todo: referencias, vocabulario; tenés aprobado el plan» y «propone y aplica». El lector: sabe programar y habla con el cliente, pero no sabe qué hacer con lo que el cliente le dice; los cursos son desconectados y vagos, y falta un documento con hilo conductor sobre un problema concreto.

**Hecho:**

| Paso del plan | Estado |
|---|---|
| 0. *Workflow* maestro | Integrado como Diagrama 1 y mapa de §I.3 |
| 1. Documento en capítulos | Hecho: Introducción, capítulos 1 a 5 y anexos A a C. Índice y anexo de diagramas generados desde los encabezados |
| 2. Investigar lo nuevo | Hecho: Spec Kit, Larman y Wirfs-Brock, TDD, Given/When/Then, alcance y objetivos (BABOK, PMI, Doran), Scrum (*sprint*, refinamiento, revisión). Referencias [106] a [115] |
| 3. Capítulo 1 con la lógica del relato | Hecho: cada sección con contexto, concepto, análisis (ejemplo, caso dudoso, preguntas de juicio, cómo reconocerlo) y formalización; evidencia en bloques desplegables |
| 4. Revisión del PO del capítulo 1 | Pendiente |
| 5. Capítulo 2 | Hecho: *backlog*, *sprint*, revisión, Spec Kit, Proceso Unificado |
| 6. Capítulos 3 a 5 | Hecho: aperturas y cierres nuevos, §3.3 (ADR), §3.5 (el traslado) y §3.6 (TDD) nuevos; el resto, reubicado con su texto |
| 7. Slices en sintonía | Diseño v2 del capítulo 1 y preliminar de los capítulos 2 a 5 |
| 8. Imágenes | Pendiente, con el visto bueno del PO |

**Lo que falta o queda a medias:**

- En los bloques que se reubicaron sin reescribir (partes de §1.3, §1.4, §1.5 y los capítulos 3 a 5), algunas citas siguen en el texto principal y no en bloques desplegables. Se pueden pasar en la vuelta de revisión.
- El código C# sigue sin compilar. La carpeta `Ejemplos/` está lista para armar la solución del ABM, pero compilar pide un entorno con el SDK de .NET, que hay que acordar antes.
- H2, H3, H4, H6 y H7 quedan con una línea, a propósito: el detalle llega en el refinamiento.
- El respaldo de la v0.13 está en el scratchpad de la sesión (`analisis-v0.13-final-respaldo.md`); el ensamblador y las partes, en `re/` del mismo scratchpad.

## 14. Ningún término sin presentar (27/12/2026, v0.15)

**Observación del PO, leyendo el capítulo 1 como lector:** «Inicio y dice, en el capítulo 1, “Estás acá: la zona de análisis del mapa, pasos AN1 a AN7”. La pregunta natural que me hago es: ¿qué es un AN? Y después, “1.1 Escuchar el contexto y a los stakeholders (AN1)”: ¿qué es un *stakeholder*? Ya en el inicio empieza con AN1, AN2, y me deja con algo que debo aceptar».

**Diagnóstico.** El documento rompía su propia lógica del relato (D-10): nombraba antes de presentar. Pasaba con los códigos del mapa (AN, PL, DI, IM, EN), los del ejercicio (H, E, EF, R, RF, CU, T), las siglas de las fuentes (BABOK, PMI, SWEBOK, INVEST, UML, BDD, TDD, ASR, ADR) y con términos de los capítulos 3 y 4 metidos en el 1 (entidad, puerto, *host*, índice único, ASP.NET Core).

**Qué se cambió en la v0.15:**

| Dónde | Cambio |
|---|---|
| §I.1 | Regla a la vista del lector: «ninguna palabra se da por sabida». La tabla de logros, en palabras simples, con el nombre técnico entre paréntesis |
| §I.2 | ABM presentado; los productos de cada capítulo, sin códigos |
| §I.3 | «Cómo leer el mapa», con la tabla de las letras (AN, PL, DI, IM, EN) y el aviso «no hace falta entender ahora cada caja». La tabla de ubicación se redujo a actividad, pregunta, producto y capítulo; la comparación por camino (cascada, Proceso Unificado, Scrum + XP) pasó a §1.3, después de presentar los caminos |
| §I.4 | Tabla de los códigos del ejercicio, para buscarlos |
| Apertura del capítulo 1 | «Estás acá» sin códigos sueltos; tabla de los siete pasos AN1 a AN7 con lo que se logra en cada uno (reemplaza la lista «qué vas a lograr») |
| §1.1 | Título en castellano; *stakeholder* explicado en palabras simples antes del término; *supplier* y *concept of operations* presentados; BABOK, IIBA y PMI presentados; *backlog* con su remisión |
| §1.2 | Las tres fuentes presentadas; requisito funcional y no funcional definidos (glosario del BABOK, verificado); el «tu planteo» pasa a «el planteo de quien escribe» |
| §1.3 | Jacobson, UP, UML, XP, Manifiesto y el camino del *spec* presentados (cita de Delimarsky, ya verificada); guía de lectura del Diagrama 2; roles, artefactos y eventos de Scrum y prácticas de XP con su traducción |
| §1.4 | BDD, INVEST y las extensiones presentadas; los códigos E, EF, R y RF explicados donde nacen; la regla del impuesto la dice la gerente antes de usar RF1 |
| §1.5 | La tabla de reglas queda en el nivel del analista (enunciado, para quién vale, en qué historias aparece). Dónde vive cada regla y cómo se prueba ya estaba en §3.5; la opinión sobre R6 pasó ahí |
| §1.6 | Título sin la sigla; ASR, arc42 y *quality scenario* presentados; *hosts* y *backend* con remisión al capítulo 4; ADR con remisión a §3.3 |
| Remisiones | Las que decían §1.4 por las reglas ahora dicen §1.5 (eran restos de la v0.13) |

**Segunda observación del PO (27/12):** en lugar de «Estás acá: la zona de análisis del mapa, pasos AN1 a AN7», hubiera escrito «pasos de Análisis (AN1 a AN7)», y si se quiere, con la referencia al diagrama: «si no, le obligás al usuario a haber buscado de entrada todas las referencias». **Aplicado:** las aperturas de los cinco capítulos dicen la zona, la actividad y el diagrama («pasos de análisis (AN1 a AN7)», «paso de persistencia (IM3)»); los títulos con código nombran la actividad («(paso de análisis AN4)»); en el capítulo 1, cada código de historia, criterio o regla va con su nombre: «el alta (H1)», «la regla del nombre obligatorio (R2)». Las cajas del mapa de proceso y entrega van primero en castellano. Al PO le gustó la tabla de los siete pasos de la apertura del capítulo 1.

**Tercera observación del PO (27/12), sobre el paso 1:** «Ahora sí: empezás con AN1 y después explicás qué es un *stakeholder* y su clasificación. El lector entiende primero el paso y después sus componentes. Pero suponete que leí el paso 1 y voy a la organización con un anotador: ¿qué anoto? ¿Sólo el objetivo, el alcance, los *stakeholders*? Las palabras tienen sentido, pero no me permiten materializar. ¿O tengo que leer el paso 2?»

**Principio que sale de ahí (D-18):** cada paso tiene que poder ejecutarse con lo que dice: qué hacés, con qué volvés y una plantilla llena con el ejercicio. Si para hacerlo hay que leer el paso siguiente, el paso está incompleto.

**Aplicado en §1.1:** al principio, «en este paso» dice qué se hace y con qué se vuelve; las técnicas de elicitación del glosario del BABOK (entrevista, observación, documentos, taller); las seis fuentes de requisitos del SWEBOK (§3.1), cada una con su pregunta; el anotador, una hoja por entrevista, con la hoja de la gerente llena sólo con lo que dijo y los huecos convertidos en preguntas abiertas (P1 a P6); y la tabla «a dónde va cada parte del anotador», que lo conecta con los pasos AN2 a AN7. Las citas nuevas se verificaron con el texto original (Anexo B).

**Cuarta observación del PO (27/12): el quinto momento.** «En la universidad se da la teoría segmentada, desconectada; raramente se tiene el libro. Pero aun con el libro, pasa que después tomo mi anotador y voy al campo, y me pregunto qué escenario me voy a encontrar, qué debería haber, qué debería pedir, qué pregunto, cómo organizo la información y qué información, y qué aplica de esa teoría. Creo que esta sección iría después de la formalización, dándole la dimensión práctica que necesita.»

**Aplicado en §1.1 (D-19):** la parte «En el campo: con el anotador en la organización» va al final del paso, después del objetivo y el alcance. Sigue las preguntas del PO en su orden: qué escenario vas a encontrar (lo que anticipa el SWEBOK, en el ejercicio), qué debería haber y qué pedir (documentos y observación), qué preguntás, cómo ordenás lo que juntás (con la hoja de la gerente como ejemplo), qué de la teoría estás aplicando y, al volver, a dónde va cada parte del anotador. La formalización quedó con los productos y la plantilla. §I.4 pasó de cuatro a cinco momentos.

**Pendiente:** sumar «En el campo» a §1.2 a §1.7 cuando el PO apruebe la forma de §1.1; sumar a los slices una pieza del anotador y otra de «En el campo» en §1.1 (se renumeran al aprobarse); aplicar el mismo criterio a los capítulos 2 a 5 cuando se lleven al formato del modelo. Sus aperturas ya cuentan con la leyenda de códigos de §I.3 y §I.4.


## 15. El viaje del analista, las capas y la carpeta (27/12/2026, v0.16)

**Procedencia.** De 11:52 a 13:29 el PO siguió el diálogo en la consola de otra sesión (BOT2), creyendo que era esta. BOT2 escribió un §15 en estas notas y lo sacó a las 13:31. INFRA guardó la copia y avisó. Desde las 13:3x el PO repitió acá sus planteos. Esta sección los junta todos, redactados, con lo que se aplicó.

### 15.1 Los planteos del PO

1. **Las hojas del primer paso.** Le gustó la hoja por entrevista y preguntó por las que siguen: el mapa de interesados, con un ejemplo hipotético; el inventario de los documentos recibidos; y de dónde nacen las preguntas abiertas, cómo se transcriben y si llevan notas de contexto.
2. **El lector se ubica en su escenario.** «Toma su cuaderno y dice: ¿voy a la organización? ¡No! Antes tuvo que pedir la entrevista y que le organicen una reunión con alguien, para entender qué gente va a reunir.»
3. **La carpeta.** «El analista tiene que armar su carpeta con entrevistas y demás. ¿Cómo archivo estas carpetas, cómo voy organizando la información?»
4. **El documento del viaje.** Así como en otros trabajos el usuario se imaginaba la historia de lo que pasa, un flujo de usuario, acá el usuario es el analista, que arma el relato de su recorrido ante un producto de software que requiere una organización. «Hasta ahora tenemos un documento que nos cuenta cómo es nuestro viaje durante este proceso de creación de un producto o pieza de software, o de sistemas de piezas de software.»
5. **Preparar el escenario.** «Un recurso que indique cómo preparar el escenario: cómo prepararse, o preparar todo. Ese preparar todo sería como una preintroducción a cada punto formal o paso del análisis.»
6. **Capas de densidad.** «Para no marear al lector, atacar en una línea de menor profundidad con un caso evidente y después profundizar en una o dos capas de mayor densidad, salvando excepciones y agregando elementos narrativos. El lector que viene sin contexto, sin paciencia y con preconceptos aprendidos entra y empieza a penetrar la idea; la definición se le hace carne con el primer ejemplo. Después entra en una segunda capa y, con la base que adquirió, refuerza lo que tiene y adquiere la dimensión completa. Sería como venir del espacio y chocar con una masa de agua: si introducimos capas de densidad, el choque no es tan violento; tiene sus fricciones, pero el juego narrativo permite manejarlas.»
7. **Necesidad, requisito, reglas y condiciones** (sobre §1.2). «El requisito expresa la necesidad. Necesito un reporte (la necesidad); debo filtrar, incluir tal o cual campo, con un estilo o una plantilla particular (serían las reglas); siempre que no se superen los 50 000 registros (las condiciones en que esas reglas se cumplen).»
8. **Formularios para imprimir.** «Está quedando bueno: es un relato que se lee, con un formato que da la sensación de que alguien te lo va contando. Al final le agregaría diseño de formularios, con ejemplos guía adentro. Como analista o desarrollador novel, súper novel, voy al final del documento, me imprimo tus formularios y armo mi carpeta para ir a la organización.»
9. **El documento es vivo.** «Mientras leo, me salen preguntas y comentarios, y se va ajustando.»
10. **Respaldo.** Pidió buscar evidencia en la academia y en la industria editorial sobre recursos narrativos que ayuden a planificar la redacción, y armar la propuesta sobre sus planteos.

En la consola de BOT2, el PO aprobó en principio las propuestas sobre los puntos 1 a 5 («estoy de acuerdo con tus propuestas»). Sobre el punto 6 preguntó «¿qué opinás?».

### 15.2 Qué se aplicó (v0.16)

| Dónde | Qué |
|---|---|
| §I.4 | El viaje con el lector como protagonista; cada paso en cinco partes: preparar el escenario, lo esencial, más a fondo (los cuatro momentos de D-10), los casos difíciles y en el campo. Los códigos P, D y F en la tabla |
| §1.1, inicio | **Preparar el escenario**: tabla de seis partes y el pedido de la primera reunión (hipotético) |
| §1.1, capas | **Lo esencial** (el caso evidente: el administrador y contabilidad; «interesado» en una línea), **Más a fondo** (el concepto y su evidencia, con el preconcepto «alcanza con la que paga»; el objetivo y el alcance) y **Los casos difíciles** (cuatro, cada uno con quién decide) |
| §1.1, En el campo | **La carpeta del análisis**: sus hojas, tres reglas (número y fecha, nada se borra, el índice manda), el índice de ejemplo y dónde queda. **El mapa de interesados**: la lista y la grilla de poder e interés, con evidencia de Bryson. **El inventario de documentos** (D1 a D4). **Las preguntas abiertas**: dónde nacen (cinco lugares y la señal de suponer), cómo se transcriben, por qué llevan contexto (*issue log* y *assumption log* del PMI), dos fichas de ejemplo. **La hoja de cierre** |
| §1.2 | El planteo con la versión del 27/12 y el contraste reescrito: coincide con 29148; «un reporte» todavía es una solución; las «reglas» del planteo, la norma las reparte entre lo que se le pide al sistema y las *constraints*; y fuera de las condiciones el sistema igual hace algo |
| Anexo D | Formularios F1 a F8, con ejemplos guía adentro |
| Anexo A y B | Referencia [116] (Bryson) y su verificación, con la advertencia sobre Mendelow |
| §1.2 a §1.7 (v0.17) | El PO aprobó las reglas y pidió terminar el capítulo 1 («vos terminá el capítulo 1; cuando termine de revisarlo te doy el ok para que montes los demás»). Cada paso tiene ahora las cinco partes. Su «En el campo» se adapta a dónde se hace el paso: la mesa con la carpeta (§1.2), la mesa de trabajo con el equipo (§1.3), la sesión de ejemplos con el cliente (§1.4), la lista de reglas con quien las fija (§1.5), la charla con quien mantiene el servidor (§1.6) y la reunión de validación con su acta (§1.7). Cada uno trae una hoja de ejemplo para la carpeta, numerada y fechada, que sigue la numeración de las hojas de §1.1 |
| Anexo D (v0.17) | Formularios F9 a F14: la ficha de requisito, la decisión del camino, la hoja de historia, la lista de reglas, los requisitos que pesan en la arquitectura y el acta de validación |
| Cierre del capítulo 1 | «Qué entregás al capítulo 2» dice que todo está en la carpeta, y suma las preguntas que siguen abiertas |

### 15.3 Las capas: la opinión y sus reglas

**Opinión.** El planteo de las capas tiene respaldo directo en la teoría de la elaboración de Reigeluth. La primera lección es un **epítome**: no resume todo el contenido, sino que presenta unas pocas ideas que transmiten su esencia. Después, el detalle se agrega **en capas**, como un zoom que empieza con una vista amplia y sin detalle. La imagen del PO, el choque con el agua amortiguado por capas, dice lo mismo desde el lado del lector.

**Reglas** (aprobadas por el PO el 27/12: «por ahora sí, porque estoy leyendo: aplicalas, y yo miro el material que generaste y te voy preguntando y mejorando». También quedó, por ahora, «Preparar el escenario» separado de «En el campo»):

1. **La primera capa puede ser incompleta, pero nunca falsa.** Si simplifica de más, la segunda obliga a desaprender y el choque vuelve. Donde la simplificación esconde una excepción, deja un gancho («hay interesados que nadie nombra: lo vemos más a fondo»).
2. **Cada capa sirve sola.** El lector sin paciencia se queda con la primera y ya la puede usar. Las capas llevan nombre a la vista.
3. **Los mismos personajes en todas las capas.** La trama se complica, pero el lector no aprende personajes nuevos mientras aprende conceptos nuevos.
4. **La segunda capa nombra el preconcepto y lo rompe con un caso.** En §1.1: «alcanza con la que paga».
5. **Las excepciones tienen dueño.** Cada caso difícil dice quién decide; la regla general es no completar con suposiciones y no decidir por otro (sale de «tejer la idea», conocimiento de la casa).

### 15.4 El respaldo

**Verificado en el texto original el 27/12** (las copias quedaron en el scratchpad de la sesión):

| Fuente | Qué respalda | Citas |
|---|---|---|
| Reigeluth, C. M. (1979). «In Search of a Better Way to Organize Instruction: The Elaboration Theory». Ponencia en la AECT (ERIC ED172788); versión de revista en *Journal of Instructional Development*, 2(3), 8–14 | Las capas (epítome y zoom) y, en parte, la preintroducción | *"our overview must epitomize the subject matter that is to be taught, rather than summarizing it. Hence, we have named it the epitome"*; *"It does not preview all of the course content; rather it presents a few fundamental topics that convey the essence of the entire content."*; la analogía del zoom: *"A person starts with a wide-angle view … but without any detail."* |
| Wilson, B. y Cole, P. (1992). «A Critical Review of Elaboration Theory». Actas de la AECT (ERIC ED348040); versión de revista en *ETR&D*, 40(3), 63–79 | Las capas sucesivas; la teoría toma de Bruner y de Ausubel | *"This first lesson is termed the 'epitome'; successive lessons add successive layers of complexity"* |
| Bryson, J. M. (2004). «What to do when stakeholders matter». *Public Management Review*, 6(1), 21–53 | La grilla de poder e interés del mapa de interesados ([116] en el documento) | Ver el bloque de evidencia de §1.1 |
| Mendelow, A. L. (1981). ICIS 1981 Proceedings, 20 | Corrige una atribución común: su grilla es de poder y dinamismo, no de poder e interés | *"a grid may be constructed using Power and Dynamism as the two axes"* |

**Sin verificar todavía** (vistos sólo en resúmenes o catálogos, en la búsqueda de BOT2 o en la de esta sesión; no se citan en el documento hasta contrastarlos):

- Bruner, J. S. (1960), *The Process of Education*, Harvard University Press: el currículo en espiral y la frase *"any subject can be taught effectively in some intellectually honest form to any child at any stage of development"*. Los datos del libro están confirmados; la frase y su página, no. Respaldaría la regla 1 («incompleta, pero nunca falsa»).
- Ausubel, D. P. (1960), el organizador previo: respaldaría «Preparar el escenario».
- Merrill, M. D. (2002), *First principles of instruction*: activación, demostración, aplicación e integración, centradas en tareas reales.
- Fyfe y otros (2014), *concreteness fading*: de lo concreto a lo abstracto, con un límite señalado por trabajos posteriores.
- Carroll, J. M. (1990), *The Nurnberg Funnel*: tareas reales cuanto antes y recuperarse del error.
- La industria editorial: Valacich, George y Hoffer (un caso conductor, *Pine Valley Furniture*, en todo el libro); las novelas de negocio de Goldratt (*The Goal*, 1984) y de Kim, Behr y Spafford (*The Phoenix Project*, 2013); y la práctica editorial de probar un capítulo prototipo antes de escribir el resto, que es lo que se está haciendo con §1.1.
- IEEE Std 830-1998, §4.3.3: lo que debe acompañar a un «TBD» (por qué no se sabe, qué hay que hacer, quién y para cuándo). Respaldaría el contexto de las preguntas abiertas.
- Las notas de campo que separan lo dicho, lo observado y lo interpretado (Spradley; Bogdan y Biklen): respaldaría las marcas de D-23.

**Opinión: lo que dice el respaldo en conjunto.** Las capas tienen nombre y respaldo verificado (Reigeluth). La preintroducción tiene un respaldo parcial y verificado (el epítome) y otro por verificar (Ausubel). El relato con un protagonista y un caso que atraviesa el libro es práctica de la industria editorial, pero todavía sin verificar en su fuente. Lo que no tiene respaldo encontrado: la carpeta del analista hoja por hoja. Sale de la práctica administrativa del expediente, y en el documento va como **Opinión**.

### 15.5 Pendiente

- Que el PO lea §1.1 y §1.2 con la forma nueva y los ajuste.
- Llevar la forma a los capítulos 2 a 5, con su tramo del viaje, cuando el PO termine de revisar el capítulo 1 y dé el ok. Va en otra fase de INFRA, con su estimado.
- Verificar las fuentes de §15.4 que faltan antes de citarlas en el documento.
- Los formularios de los otros pasos, en el Anexo D, a medida que cada paso tome la forma.
- Slices: una pieza para «Preparar el escenario», otra para la carpeta y otra para la grilla de interesados; se renumeran cuando se aprueben.

## 16. El lenguaje del negocio y el del sistema (27/12/2026)

### 16.1 El planteo del PO

«Es raro que la gerente hable de paneles, a no ser que sea informática; y cuando lo es, es una pesadilla, porque se inclina demasiado a lo informático. Pasa lo mismo con ingenieros y perfiles parecidos. El usuario te cuenta más lo que hace a diario. Es cierto que puede mostrarte un formulario impreso o, hoy que todo es más digital, una pantalla. Si estamos dando de alta usuarios, posiblemente se hable del personal de la empresa o de un departamento, porque el gerente no lo ve desde el sistema informático: lo ve desde el concepto o el rol propio del departamento, como empleados. El usuario es un concepto que se asocia a una entidad: puede ser un empleado de la empresa o un auditor externo. No hay sistema informático y estamos hablando de sus usuarios: el sistema existe, pero no requiere usuarios, porque es manual o tiene sistemas simples interconectados. Tiene que haber autores que hablen del tema.»

**La planilla en el centro** (PO, 27/12, a continuación): «Básicamente, la preocupación de la gerente es agilizar la carga de las planillas mensuales. Me habla en términos de su quehacer, no de paneles. Si habla de una planilla, me dirá qué tipo de planilla, y eso me obliga a preguntarle de qué se trata, a adjuntar una copia en el anexo, a armar un glosario de esa planilla y a describir cómo se genera. Porque los que leen el informe después van a decir: "nos piden diseñar un software que gestione estas planillas; bien, ¿de qué se tratan?". Es muy común que las conversaciones giren alrededor de conceptos que, al no definirse, quedan vagos y después no se especifican; cuando llegan a la mesa de diseño, son un dolor de cabeza.»

**El método del clavo ardiente** (PO, 27/12): «El mal de todos es que el diseñador rara vez tiene contacto con la persona que conoce la planilla. Va al analista y le deja un gran signo de pregunta, nada más: no sabe qué preguntar. El analista, sin entender qué preguntar, porque no entiende que esa planilla tiene que implementarse, pregunta y trae una especificación incompleta a la mesa de diseño. La mesa de diseño inventa lo que no tiene, como estrategia para dejar un artefacto que el cliente pueda ver. El cliente mira y dice: falta esto, falta aquello; en el mejor de los casos, si tiene buena voluntad, hace una revisión completa. Finalmente se arma un ciclo de refactorización. A esto los genios locales le llaman método ágil; yo le llamo el método del clavo ardiente. Es un ciclo de desgaste continuo que encarece el producto por un mal análisis. Todas las partes se van desgastando, surgen diferencias que se vuelven insalvables en cada ciclo de conflicto, nacen egos y el equipo termina rompiéndose. Mucha frustración, y la calidad del resultado es insatisfactoria para todas las partes.»

### 16.2 El respaldo (verificado el 27/12 en el texto original)

| Fuente | Qué dice | Cita |
|---|---|---|
| Pamela Zave y Michael Jackson, «Four Dark Corners of Requirements Engineering», AT&T Research, versión del 16/07/1996 (https://www.pamelazave.com/4dc.pdf). La versión de revista (ACM TOSEM, 1997) falta verificar | Los requisitos se escriben con las palabras del mundo del cliente, no con las de la máquina | *"All the terminology used in requirements engineering should be grounded in the reality of the environment for which a machine is to be built."*; *"It is not necessary or desirable to describe (however abstractly) the machine to be built. Rather, the environment is described in two ways: as it would be without or in spite of the machine, and as we hope it will become because of the machine."* |
| Eric Evans, *Domain-Driven Design Reference*, Domain Language, 2015 (https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) | Cada lado habla su jerga, y traducir entre las dos empobrece el conocimiento; la salida es un lenguaje común, tomado del dominio | *"Domain experts use their jargon while technical team members have their own language tuned for discussing the domain in terms of design."*; *"Translation blunts communication and makes knowledge crunching anemic."*; *ubiquitous language*: *"A language structured around the domain model and used by all team members within a bounded context to connect all the activities of the team with the software."* |

Ya estaban en el documento y apuntan a lo mismo: el SWEBOK, con el conocimiento del dominio como fondo para entender todo lo elicitado [101], y el IIBA, que separa la necesidad de la solución [98].

### 16.3 Qué cambia en el ejercicio (propuesta; espera la decisión del PO)

**Opinión.** El planteo del PO toca el encargo mismo (§I.2): la gerente habla como informática («dar de alta, modificar, dar de baja y listar a los usuarios», «un panel propio»). Para que el ejercicio enseñe lo que dicen Zave y Jackson, el encargo tiene que estar en las palabras del negocio, y la palabra «usuario» tiene que aparecer en el análisis, como traducción del analista:

- **En la distribuidora no hay usuarios:** hay clientes (comercios minoristas y mayoristas), empleados que los atienden y contabilidad. Puede haber, además, un auditor externo.
- **Lo que existe hoy es un sistema manual o de piezas simples:** planillas, correo, mensajes, un formulario impreso.
- **El encargo se reescribe con lo que la gerente hace a diario.** Por ejemplo: los clientes piden por teléfono o por mensaje; alguien de comercial los anota en una planilla; a fin de mes contabilidad arma la lista de los que siguen comprando para facturar; cada venta lleva un comprobante con el impuesto, que no es el mismo para minoristas y mayoristas.
- **«Usuario» nace en el paso 2 (§1.2):** es el concepto del sistema que representa a un cliente o a un empleado que entra al portal. La parte 4 del anotador («palabras del negocio») y una tabla de traducción lo muestran.

**Dos alcances posibles:**

- **A.** Reescribir el encargo y el capítulo 1 en el lenguaje del negocio, con la traducción a «usuario» como lección. El código de los capítulos 3 a 5 sigue diciendo `Usuario`.
- **B.** Además de A, aplicar el lenguaje común de Evans hasta el código: las clases se llamarían como en el negocio (`Cliente`, `Empleado`). Es más coherente con DDD, pero cambia los capítulos 3 a 5.

Recomendación (**Opinión**): A ahora, porque es el capítulo que el PO está revisando; B se discute al llegar al capítulo 3, donde la Clean Architecture y el dominio ya están en juego.

**Aplicada la A** (v0.18, fase 2377). El PO sumó, antes de aplicarla: «la gerente nombró dos personas; yo diría que, según la gerente, hoy hay dos personas con el rol de administrar esa planilla o algo así; ahí puedo decir que hoy existe un panel para esas altas y que le faltan optimizaciones; serán evidencias a documentar también». Y después: «en la formalización hiciste cuatro puntos: agregales la referencia de la plantilla del anexo […] ¿no habría una hoja inicial que describa el inicio? Me imagino a alguien que retoma el proyecto, un nuevo empleado, un nuevo programador, o alguien que quiere saber de qué va y empezar desde cero. Esto seguramente está estandarizado: las empresas organizadas llevan sus documentaciones en biblioratos». Ver D-28 a D-30.

### 16.4 El clavo ardiente frente a lo ágil

**Opinión, contrastada con fuentes que ya están en el documento.** Lo que el PO describe no es lo que piden las fuentes ágiles: es su ausencia.

- El Manifiesto Ágil pide lo contrario del diseñador sin contacto: *"Business people and developers must work together daily throughout the project."* [97].
- XP pone al cliente adentro del equipo (*Whole Team*) y le hace definir las pruebas (*Customer Tests*) [104].
- La sesión de ejemplos (Example Mapping) junta al negocio con quien construye antes de escribir el código (§1.4).

El ciclo del clavo ardiente aparece cuando se toma la iteración del método ágil y se deja afuera la conversación: se itera sobre lo que se inventó, en lugar de sobre lo que se entendió.

**Cómo entra al documento** (propuesta):

- Como planteo de quien escribe, contrastado con las fuentes.
- En §1.1, junto a la ficha de la planilla, porque ahí empieza la cadena.
- Con un recordatorio en §1.3, donde se elige el camino.

### 16.5 Qué se suma al paso 1: la ficha de cada documento del negocio

**Opinión.** Para cada documento que el negocio nombra (en el ejercicio, las planillas mensuales), una ficha en la carpeta, además de la fila del inventario:

1. **De qué se trata:** para qué existe y quién la usa.
2. **Una copia**, adjunta a la carpeta, con los datos de personas tapados.
3. **Su glosario:** cada columna y cada término, con lo que significa para quien la usa.
4. **Cómo se genera:** quién la arma, cuándo, con qué datos y de dónde salen, y a quién va.
5. **Qué le duele hoy:** en el ejercicio, cargarla a mano cada mes.

Es lo que permite que el diseñador, que no va a hablar con quien conoce la planilla, la entienda igual. Respaldo: el análisis de documentos (BABOK [99]) y el conocimiento del dominio como fondo para entender lo elicitado (SWEBOK [101]).

### 16.6 El sistema es el del negocio (27/12)

El PO lo planteó «entre nosotros» y pidió llevarlo a la Introducción con autores (D-35). Respaldo verificado: Steven Alter, «Work System Theory: Overview of Core Concepts, Extensions, and Challenges for the Future», *JAIS* 14(2), 2013 (copia de la USF, leída en su copia archivada): un sistema de trabajo incluye a las personas y a los clientes, no sólo a la tecnología; la mayoría de los sistemas de una organización *"are not IT systems, however, because they are not about IT"*. Sin verificar, para una vuelta futura: la distinción de Checkland y Holwell entre el sistema que sirve (el informático) y el sistema servido (la acción humana con propósito), de *Information, Systems and Information Systems* (1998). Sólo se vio en resúmenes.

## 17. La técnica de redacción del capítulo modelo (síntesis al 27/12/2026, v0.20)

Esta sección junta en un solo lugar cómo se escribió el capítulo 1, para llevar la misma técnica a los capítulos 2 a 5 sin releer las decisiones una por una. Nació en el diálogo con el PO, que leyó el capítulo en vivo y lo fue ajustando («estamos desarrollando una técnica narrativa impecable», 27/12). Cada regla remite a la decisión que la originó (D-n, en §9).

### 17.1 La idea central: el lector es el protagonista de un viaje

- **El documento cuenta un viaje** (D-22). El protagonista es el lector: alguien que llega a una organización con un pedido y sale con una pieza de software andando. Cada capítulo es un tramo, y cada paso deja hojas escritas que el paso siguiente usa.
- **Un solo ejercicio, con los mismos personajes de punta a punta** (D-2, D-4): la distribuidora, la gerente, las dos personas de administración, contabilidad y quien mantiene el sistema. La trama se complica, pero el lector no aprende personajes nuevos mientras aprende conceptos nuevos.
- **El sistema es el del negocio** (D-35). Lo informático es un medio y se puede sustituir: en un sistema manual, el formulario y los procedimientos escritos son el sistema. Por eso el análisis describe primero el trabajo de la organización y después el software, como la parte que cambia.
- **El cliente habla de su trabajo, no del sistema** (D-28). La gerente dice «perdemos días con las planillas», no «un ABM de usuarios». Las palabras del sistema las pone el analista, con una tabla de traducción que dice de dónde sale cada una.

### 17.2 La forma de cada paso

Cada paso del análisis tiene estas partes, en este orden. La primera capa ya sirve sola; las siguientes la profundizan.

| Parte | Qué tiene | Origen |
|---|---|---|
| **De qué se trata** | Un párrafo, en prosa y en general, como pasaría en cualquier proyecto: de dónde venís, con qué insumos trabajás, qué dejás y qué otros pasos intervienen o te devuelven atrás. No es el contexto: el contexto es el escenario concreto del ejercicio | D-26 |
| **El mapa del paso** | Un Mermaid vertical (`flowchart TB`): el análisis entero, con el paso abierto en su flujo interno («· estás acá»), los demás en fila y flechas punteadas para las vueltas atrás y lo que sale hacia otros pasos. Lleva un párrafo «Cómo leer el Diagrama N». Es el mismo mapa con foco en el cuadrito del paso | D-33, D-44, D-45 |
| **Preparar el escenario** | Una tabla corta: de dónde venís, qué tener listo, a quién pedir, qué leer antes, qué puede salir mal y cuándo estás listo. Lo que pasa antes de salir | D-20 |
| **Lo esencial** | El caso evidente del ejercicio y la definición en una línea. Termina con un gancho a lo que sigue («hay interesados que nadie nombra: lo vemos más a fondo») | D-21 |
| **Más a fondo** | Los cuatro momentos: contexto, concepto (con su evidencia en bloques desplegables), análisis (un ejemplo que cumple la definición, el preconcepto nombrado y roto con un caso, un caso dudoso y preguntas de juicio) y formalización (cada producto, en el orden en que nace, con su «qué es», su modelo, el ejemplo lleno y, si se lee de corrido, cómo queda redactado) | D-10, D-31, D-41 |
| **Los casos difíciles** | Una tabla con lo que pasa, qué hacés y quién decide. La regla de todos: no completás con lo que suponés y no decidís por otro. Cada excepción tiene un dueño humano | D-21 |
| **En el campo** | La dimensión práctica, en el lugar donde ocurre el paso (la organización, la mesa con la carpeta, la mesa con el equipo, la sesión con el cliente): qué escenario vas a encontrar, qué pedir, qué preguntar, cómo ordenar lo que juntás, con una hoja de ejemplo, y qué de la teoría estás aplicando | D-19 |
| **Repaso del paso** | Entre 5 y 8 puntos con lo que hay que poder recordar, en el orden en que pasó, cada uno con un enlace a la parte a la que volver. El lector se controla: «me acuerdo, no me acuerdo, me lo salteé» | D-37 |

**Tres variantes de la forma** (v0.21):

- **La apertura de cada capítulo:** «estás acá», «venís de» y «vas a», el sombrero que se pone el lector en ese tramo y la tabla de pasos con lo que se logra en cada uno (D-48).
- **Las secciones que no son pasos** (conceptos, puentes, caminos alternativos) llevan una forma corta: «De qué se trata», «Lo esencial», «Más a fondo» y el repaso (§18.1).
- **Un capítulo que es un solo paso** (el 4 y el 5) abre con una sección del paso («De qué se trata», el mapa, «Preparar el escenario» y «Lo esencial»), deja sus secciones numeradas como «Más a fondo» y cierra con otra sección («Los casos difíciles», «En el campo» y el repaso) (D-50, D-51).

### 17.3 Las reglas de la escritura

**Las palabras:**

- **Ningún término sin presentar** (D-17): primero en palabras simples, después el nombre técnico y la fuente. Si hay que nombrarlo antes, se dice dónde se explica.
- **Un código nunca va solo** (D-17): «pasos de análisis (AN1 a AN7)», «la planilla (H5)». Las tablas de códigos sirven para buscar, no reemplazan el nombre en el lugar.
- **Las frases del PO entran corregidas**, sin cambiarles el sentido. Cuando razona en voz alta, entra como «planteo de quien escribe el documento» y se contrasta con las fuentes.
- **Las preguntas van entre signos** (¿…?), también en las hojas de ejemplo (D-42).
- **Usuario no es cliente** (D-47): en el análisis y el proceso se habla en el idioma del negocio; «usuario» es la cuenta para entrar al sistema; en el código, la entidad es `Cliente`.

**Las capas** (D-21):

1. La primera capa puede ser incompleta, pero nunca falsa. Donde simplifica, deja un gancho.
2. Cada capa sirve sola, y lleva su nombre a la vista.
3. Los mismos personajes en todas las capas.
4. La segunda capa nombra el preconcepto y lo rompe con un caso.
5. Cada excepción dice quién decide.

**La evidencia:**

- No inventar. Lo propio va rotulado **Opinión**; lo del ejercicio, como hipotético.
- Las citas van en bloques desplegables, textuales en inglés y con su traducción. Cada fuente se lee en el original antes de citarla; lo que sólo se vio en resúmenes queda en las notas como pendiente y no entra al documento.
- Una atribución dudosa se corrige con la fuente original y se dice: la grilla de poder e interés es de Eden y Ackermann, según Bryson, no de Mendelow.

**El formato:**

- La prosa va en una línea por párrafo. En los bloques de texto, cada frase va en una línea, sin cortes a mano: el visor de Markdown las ajusta al ancho (D-40).
- Los diagramas se numeran en orden de aparición; si se inserta uno, se renumeran los siguientes junto con el Anexo C, los slices y las notas.
- Los ejemplos fechados del ejercicio forman una sola línea de tiempo: la carpeta arranca el 2/3, la validación es el 27/3, y las hojas, el plan y el registro coinciden.

### 17.4 La carpeta del analista: el sistema de hojas

Cada paso deja hojas en una carpeta, que en papel es un bibliorato y en el repositorio, `docs/analisis/` (D-22, D-27).

- **Sus reglas:** toda hoja lleva número y fecha; nada se borra (una corrección es una hoja o una versión nueva que dice a cuál reemplaza); el índice manda.
- **Su primera hoja es la portada** (F0, D-30), para quien llega después. Le siguen la carátula, el índice y el plan del análisis, con su diagrama de Gantt (F19, D-34).
- **Las hojas que nacen en el paso 1:**
  - la hoja de entrevista (el anotador) y la descripción de un proceso, que son dos formatos distintos: lo que se dijo y lo que se hace (D-38);
  - el mapa de interesados, que nace de la primera entrevista;
  - el inventario de documentos, con la ficha de cada documento del negocio (D-29);
  - las preguntas abiertas, con sus marcas [DICHO], [OBSERVADO] e [INFIERO] (D-23);
  - la guía de cada entrevista siguiente;
  - el objetivo y el alcance, con versiones, y el registro de cambios (D-32, D-43);
  - el cierre del paso.
- **La traza:** cada hoja dice de qué hoja sale. Cada cambio lleva un número (C1, C2…) y cada versión, la lista de cambios que incorpora, así que se puede ir de la última versión del alcance a la entrevista donde nació cada cambio, y al revés.
- **El Anexo D**, en su propio archivo (D-46), trae el árbol del repositorio, el andamiaje, el plan, los formularios F0 a F29 y, debajo de cada uno, su ejemplo lleno (D-39). Un ejemplo copiado del capítulo se vuelve a copiar si cambia allá.

### 17.5 El método del diálogo con el PO

- **El documento es vivo.** El PO lee en vivo y comenta mientras lee; cada comentario se aplica en la misma vuelta y queda anotado acá con su literal y su decisión.
- **Proponer y aplicar.** Si el pedido es claro, se aplica y se informa. Si cambia el ejercicio o toca varios capítulos, primero se muestra la propuesta, como un borrador del encargo o dos alcances posibles.
- **Las preguntas de lector son la mejor señal.** «¿Qué es un AN?», «¿voy a la organización con el cuaderno?», «¿de qué entrevista sale esta versión del alcance?»: cada una destapó algo que faltaba y que el lector principiante también iba a preguntar.
- **El planteo del PO se respalda.** Lo que el PO trae de su experiencia (el método del clavo ardiente, el sistema como trabajo del negocio) entra como planteo de quien escribe y se busca su respaldo en la academia o la industria.

### 17.6 Lista de control para llevar la técnica a los capítulos 2 a 5

Antes de dar por terminado un paso, comprobar:

1. ¿Abre con «De qué se trata», en general y sin el ejercicio?
2. ¿Tiene su mapa vertical, con el paso abierto y su «Cómo leer»?
3. ¿«Preparar el escenario» dice de dónde venís, qué tener listo, a quién pedir, qué leer, qué puede salir mal y cuándo estás listo?
4. ¿«Lo esencial» tiene un caso evidente, una definición en una línea y un gancho?
5. ¿«Más a fondo» nombra un preconcepto y lo rompe con un caso? ¿La formalización desarrolla cada producto en el orden en que nace, con su modelo y su ejemplo?
6. ¿Cada caso difícil dice quién decide?
7. ¿«En el campo» está en el lugar donde ocurre el paso y trae una hoja de ejemplo para la carpeta, con su formulario en el Anexo D?
8. ¿El repaso tiene enlaces que resuelven?
9. ¿Cada término y cada código se presentan donde aparecen por primera vez?
10. ¿Cada cita se leyó en el original? ¿Lo propio dice **Opinión**?
11. ¿Las fechas, los números de hoja y los códigos coinciden con los de los otros pasos?
12. ¿Pasaron los controles: anclas, bloques de código, bloques de evidencia, referencias y diagramas en orden? ¿Las referencias a diagramas se buscaron sin distinguir mayúsculas («diagrama N» y «Diagrama N») y cada una apunta al título correcto (D-53)?

## 18. Plan: los capítulos 2 a 5 con la técnica de §17 (27/12/2026)

El PO pidió (27/12): «ya podés planificar con todos los demás capítulos con la misma técnica». Este es el plan. Cada capítulo va en su propia fase.

### 18.1 Lo que cambia en todos los capítulos

- **La apertura del capítulo**, como la del capítulo 1: «estás acá», «venís de» y «vas a», más la tabla de los pasos con lo que se logra en cada uno, y quién es el protagonista de ese tramo del viaje.
- **Cada paso con las ocho partes** de §17.2, empezando por «De qué se trata» y su mapa vertical, con el foco en el paso, y terminando con el repaso.
- **Las secciones que no son pasos** (conceptos, puentes desde otros esquemas, bifurcaciones de camino) llevan una forma corta: «De qué se trata», «Lo esencial», «Más a fondo» y el repaso. No tienen «Preparar el escenario» ni «En el campo», porque no se hacen en un lugar.
- **La carpeta sigue creciendo.** Cada capítulo suma sus hojas en su carpeta del repositorio y sus formularios al Anexo D, cada uno con su ejemplo lleno.
- **La línea de tiempo sigue.** El análisis cerró el 27/3 con el *baseline*; el capítulo 2 arranca después, con fechas de abril.
- **El código ilustrativo no se reescribe.** La técnica se aplica alrededor del código; el código sólo cambia si se decide la opción B (§16.3).

### 18.2 Capítulo por capítulo

| Capítulo | Protagonista del tramo | Pasos con la forma completa | Secciones con la forma corta | Dónde ocurre «En el campo» | Hojas y formularios nuevos | Mapas | Estimado |
|---|---|---|---|---|---|---|---|
| 2. Proceso | El equipo, con quien ordena la lista de trabajo (*Product Owner*) | 2.1 La lista de trabajo (PL1), 2.2 El *sprint* (PL2), 2.3 Entrega y revisión (EN1 y EN2) | 2.4 El *spec*, que se suma al camino, 2.5 El camino del Proceso Unificado | La mesa del equipo, en el refinamiento y la planificación; la reunión de revisión con el cliente | La lista de trabajo, el plan del *sprint* con la definición de terminado y el acta de la revisión (F21 a F23) | 3 | 40 |
| 3. Del requisito al código | Quien diseña y construye, con la carpeta del análisis en la mano | 3.3 Decidir y registrar la arquitectura (DI1), 3.4 El esqueleto (DI2), 3.5 El traslado (DI3), 3.6 Pruebas, dominio y casos de uso (IM1 e IM2), 3.7 Los *hosts* (IM4) | 3.1 Hexagonal, Onion y Clean, y qué es un puerto, 3.2 La regla de dependencias, 3.8 Si venís del esquema entidad–DAO, 3.9 Clean con rebanadas verticales. Antes de 3.1, el recorrido del código, la puerta del capítulo, con forma propia | La mesa de diseño, con las fichas, el glosario y las reglas de la carpeta: el antídoto del clavo ardiente. Y el repositorio | El ADR, la ficha de traslado (del requisito a la clase y el método) y el plan de pruebas desde los criterios (F24 a F26) | 5 | 75 |
| 4. Despliegue | Quien diseña, con quien mantiene el servidor | El capítulo entero es un paso, DI4. Se reordena, sin reescribir su fondo: 4.1 va a «Lo esencial»; 4.2 a 4.7, a «Más a fondo»; las preguntas abiertas de 4.8, a «Los casos difíciles», cada una con quién decide; el ADR-0004, a la formalización | — | La reunión de despliegue con quien mantiene el servidor: qué aguanta, cuándo se puede actualizar, cómo se versiona la API | La lista de control del despliegue (F27); el ADR usa el F24 | 1 | 45 |
| 5. Persistencia | Quien construye, con quien administra la base | El capítulo es un paso, IM3: 5.1 a 5.8 van a «Más a fondo», en subsecciones; las migraciones (5.9) se reparten entre la formalización y «En el campo» | — | La puesta en producción de una migración, con quien mantiene el servidor: respaldo, script, ventana y qué hacer si falla. El cambio que rompe (el teléfono) es el caso difícil central | La ficha de migración (F28) | 1 | 60 |

**Total estimado: unos 220 ktok**, más un 10 % si hay que verificar fuentes nuevas. **Ojo con el vivo:** el 27/12, con el PO comentando mientras leía, las fases cerraron cerca del doble de su estimado (2371: 225 contra 120; 2377: 102 contra 50). Si un capítulo se hace en vivo, hay que contar con hasta el doble y pedirle a INFRA el pase con ese margen. El capítulo 4 lleva una advertencia: es el análisis original de la pregunta que dio origen al documento, así que se reordena con cuidado de no perder ninguno de sus argumentos.

### 18.3 Orden y fases

1. **Capítulo 2.** Consume el acta de validación del capítulo 1: las historias aprobadas forman la lista de trabajo.
2. **Capítulo 3.** Antes de empezarlo, el PO decide la opción B (`Usuario` o `Cliente` en el código).
3. **Capítulo 4.**
4. **Capítulo 5.**
5. **Ajustes transversales:** el índice, el Anexo C, las piezas nuevas de los slices y §17, si la técnica cambió en el camino.

Cada capítulo va en su propia fase de INFRA, con su pase. Si el PO lo prefiere, lo lee antes de pasar al siguiente, como hizo con el capítulo 1.

### 18.4 Lo que tiene que decidir el PO antes o durante

1. **La opción B**: ¿las clases del código pasan a llamarse como en el negocio (`Cliente`, `Empleado`)? Cambia los capítulos 3 a 5. Conviene decidirlo antes del capítulo 3.
2. **El protagonista**: en el ejercicio, ¿la misma persona analiza, diseña y construye (un equipo chico), o son roles distintos que se pasan la carpeta?
3. **El tamaño del documento**: hoy tiene unas 6 500 líneas, y con los capítulos 2 a 5 puede pasar de 9 000. ¿Sigue en un solo archivo o se separa uno por capítulo?
4. **El ritmo**: ¿se revisa capítulo por capítulo o se hacen seguidos?

### 18.5 Después del documento: el repaso de coherencia y el guión para alumnos

El PO lo pidió el 27/12, para cuando el documento esté terminado: «repasalo para ajustar su coherencia narrativa, y evaluá con especialistas académicos y editores cómo armar un guión para contar este material a un grupo de alumnos noveles, para que puedan formarse un esquema conceptual de todos los temas. El tiempo de exposición, que lo revisen ellos, porque va a depender de la complejidad del tema. Con los slices, las láminas o los pósteres voy a poder armar un meet, trabajar el material de forma virtual y conversar de la temática, pero también va a ser una guía para recorrerla».

**Qué incluye** (propuesta; se planifica con INFRA cuando llegue el momento):

1. **El repaso de coherencia del documento completo.** Que el viaje se lea de punta a punta: los mismos personajes, la línea de tiempo, los códigos, las remisiones entre capítulos y la técnica de §17 aplicada pareja.
2. **Una mesa de especialistas**, con perfiles académicos (diseño instruccional y didáctica; ingeniería de requisitos y arquitectura de software) y editoriales (un editor de desarrollo de libros técnicos). La mesa arma el guión.
3. **Los productos del guión:**
   - un **esquema conceptual** de todos los temas, para que el alumno lo tenga a la vista durante todo el recorrido;
   - el **guión por encuentros**, con el tiempo de cada tema estimado por la mesa según su complejidad;
   - la **correspondencia con las piezas gráficas**: qué slice, lámina o póster acompaña cada tramo;
   - las **actividades para el encuentro virtual**, como trabajar sobre el ejercicio, llenar un formulario o discutir un caso difícil;
   - el uso del mismo guión como **guía de recorrido** para quien estudie solo.
4. **El respaldo:** las fuentes de §15.4, la teoría de la elaboración de Reigeluth (verificada) y las que faltan verificar, como el organizador previo de Ausubel y los primeros principios de Merrill.

5. **El póster del conjunto** (PO, 27/12: «cuando termines todo, construí, en base al análisis estructural de todo el documento, un póster de todo el conjunto: quien lo vea debería lograr una comprensión visual de todo el conjunto y de cómo se relaciona de forma conceptual»). Es una pieza nueva de los slices, AR-P00, que va antes de los pósteres de cada capítulo. Sale de un análisis estructural del documento terminado: el viaje de punta a punta, las zonas y los pasos, los productos que pasan de un paso a otro, la carpeta y las relaciones entre conceptos (necesidad, requisito, regla, decisión, clase, tabla). Su borrador lo revisa la misma mesa del guión, porque es el esquema conceptual que el guión necesita.

**Depende de:** los capítulos 2 a 5 terminados con la técnica de §17 y el diseño de los slices aprobado.

### 18.6 Las respuestas del PO (27/12) y el plan ajustado

- **El protagonista** (PO: «puede ser uno, dos o varios lectores, no importa, pero tienen que conocer todo; van a hacer todo o tal vez una parte. Este material es una guía para crear el software desde el análisis hasta su implementación: el lector sigue todo el ciclo, de principio a fin»). El protagonista es el lector, solo o en un equipo chico. El relato no reparte roles: en cada capítulo cambia el sombrero (analista, diseñador, desarrollador), pero es el mismo lector, que conoce el ciclo entero.
- **El archivo** (PO: «te recomiendo un solo archivo; si es más óptimo, podés mover el anexo a un segundo archivo […]; si es demasiado, podés dividir el documento en parte 1, parte 2 y anexo; podés decir parte o volumen, ya que está tomando el formato de un libro»). El Anexo D (formularios, ejemplos llenos, árbol del repositorio y plan del análisis) pasa a un archivo propio al empezar la cadena, porque es lo que se imprime aparte. Si, con los capítulos 2 a 5 terminados, el documento sigue siendo demasiado largo, se divide en partes (o volúmenes): la primera, con la introducción y el análisis; la segunda, del proceso a la persistencia; y los anexos.
- **El ritmo** (PO: «planificá hacer capítulo por capítulo, verificarlo y seguir al siguiente, para adaptarlo en base a la temática, con los ejemplos que venís, y darle continuidad al relato y al estilo; cuando termines, revisá el conjunto»). Cada capítulo se adapta, se verifica con la lista de control de §17.6 y recién después se pasa al siguiente, que retoma los ejemplos y la línea de tiempo donde quedaron. Al final, el repaso de coherencia del conjunto (§18.5, punto 1).
- **La opción A o B**: decidida la B, bien entendida (D-47).

**La cadena, con los estimados** (sólo hilo; si se hace en vivo, contar con hasta el doble):

| Orden | Trabajo | Con A | Con B |
|---|---|---|---|
| 0 | El Anexo D, a su propio archivo, con los enlaces ajustados | 8 | 8 |
| 1 | Capítulo 2 | 40 | 40 |
| 2 | Capítulo 3 | 75 | 100 |
| 3 | Capítulo 4 | 45 | 50 |
| 4 | Capítulo 5 | 60 | 80 |
| 5 | El repaso de coherencia del conjunto | 25 | 25 |
| | **Total** | **253** | **303** |

### 18.7 Estado al cerrar la cadena (27/12/2026, v0.21)

Los cinco capítulos tienen la técnica de §17 (D-47 a D-51) y el Anexo D está en su propio archivo (D-46). El repaso del conjunto (fase 2388) ordenó las hojas del ejercicio por fecha (de la 1, el 2/3, a la 38, el 10/5), cambió los últimos «panel» y «administrador» por los nombres del negocio y actualizó §17 con las tres variantes de la forma. Pendiente: la imagen del póster del conjunto, con el ok del PO (su diseño está en D-52); el guión para alumnos con la mesa de especialistas (§18.5); y las piezas nuevas de los slices.
