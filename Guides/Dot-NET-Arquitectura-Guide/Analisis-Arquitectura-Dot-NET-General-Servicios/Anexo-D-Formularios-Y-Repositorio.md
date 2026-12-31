# Anexo D. Formularios y repositorio de la carpeta del análisis

> Parte de [De la conversación con el cliente al código: análisis, proceso y arquitectura en .NET](Analisis-Arquitectura-Dot-NET-General.md). Borrador v0.28 · 31/12/2026.

Estos son los formularios de la carpeta del análisis, listos para imprimir: los del paso de escuchar (§1.1), para armar la carpeta antes de ir a la organización, y las hojas de los pasos 2 a 7 (§1.2 a §1.7). Cada uno lleva un código (F0 a F29; F, de formulario) y trae ejemplos guía del ejercicio: van entre paréntesis, después de «ej.:». Debajo de cada formulario va, además, un ejemplo lleno: el mismo del capítulo, cuando el capítulo lo tiene, para verlos juntos al imprimir. Al imprimir, se leen como ayuda y se escribe al lado. Dónde se explica cada formulario está en su título (**Opinión**: los formularios son una propuesta, armada con lo que se explica en cada sección).

Cómo usarlos:

- Imprimí uno de F0, F1, F2, F5, F6, F8, F16, F18 y F19; una F17 antes de cada entrevista; una F20 por cada proceso que te cuenten; y, en el proceso, una F21, una F22 por ciclo y una F23 por revisión; en el diseño, una F24 por decisión y una F25 y una F26 por historia; una F27 para el despliegue; y una F28 por migración en producción; una F29 por encuesta; varios de F3 y F4, uno por reunión; una tira de fichas F7; una F9 por pedido; y una de F10 a F14 por cada paso siguiente.
- Numerá cada hoja y anotala en el índice (F2) apenas la empezás.
- Nada se borra: si algo cambia, va una hoja nueva que dice a cuál reemplaza (en el repositorio, en el historial: ver [las reglas de la carpeta](#el-repositorio-del-proyecto-dónde-va-cada-hoja)).

## El proyecto en su evolución: el mapa

Antes de los formularios, el proyecto entero en un solo mapa: qué se agrega a la carpeta y al repositorio en cada paso, con qué formulario y en qué fecha del ejercicio. Sigue el recorrido del Diagrama 1 ([§I.3](Analisis-Arquitectura-Dot-NET-General.md#i3-el-mapa-de-la-conversación-a-la-pieza-de-software)). Las hojas y las fechas son las de la carpeta del ejercicio, que es hipotético; las rutas, las del árbol de [«El repositorio del proyecto»](#el-repositorio-del-proyecto-dónde-va-cada-hoja). Las flechas llenas son el recorrido; las punteadas, las vueltas atrás. (**Opinión**: el mapa es una síntesis de lo que el documento y este anexo ya dicen.)

**Diagrama 47. El proyecto en su evolución: cada paso, su formulario y lo que deja en el repositorio** (hipotético):

```mermaid
flowchart TB
    PED(["2/3 · El pedido de la gerente<br/>README.md, la portada (F0) · 00-caratula.md y 00-indice.md (F2)<br/>preparar.md, la lista y el pedido de reunión (F1, F3) · 00-plan.md (F19)"])

    subgraph AN["ANÁLISIS · capítulo 1 · docs/analisis/"]
        direction TB
        AN1A["AN1 Escuchar · 4/3, la primera reunión<br/>E01-gerente.md (F4) · interesados.md (F5)<br/>documentos.md (F6) · preguntas-abiertas.md (F7)<br/>objetivo-y-alcance.md, versión 1 (F16)<br/>cambia: el índice; la portada"]
        AN1B["AN1 Escuchar · 6/3 a 9/3, las otras entrevistas<br/>E02, O01 y E03 (F4) · documentos/ (F15) · la guía de E03 (F17)<br/>el proceso del cierre de mes (F20) · la encuesta Q01 (F29)<br/>el registro de cambios (F18)<br/>cambia: el mapa (versión 2); el inventario; las preguntas;<br/>objetivo y alcance (versión 2, propuesta)"]
        AN1C["AN1 Cierre del paso · 13/3<br/>01-escuchar/cierre.md (F8) · hoja 20<br/>cambia: objetivo y alcance (versión 2, 11/3); el mapa (versión 3); la portada"]
        AN2["AN2 Separar · 16/3<br/>02-requisitos/ (F9) · hoja 21<br/>cambia: las preguntas; el índice"]
        AN3["AN3 Elegir el camino · 18/3<br/>03-camino.md (F10) · hoja 25<br/>cambia: el índice; la portada"]
        AN4["AN4 Escribir · 20/3<br/>04-historias/ (F11) · hoja 27<br/>cambia: el índice (el estado de las fichas); las preguntas"]
        AN5["AN5 Reglas · 23/3<br/>05-reglas.md (F12) · hoja 30<br/>cambia: las preguntas; el índice"]
        AN6["AN6 Arquitectura · 25/3<br/>06-arquitectura.md (F13) · hoja 32<br/>cambia: el índice; las preguntas de números (P5, P9)"]
        AN7["AN7 Validar · 27/3, lo aprobado y fechado<br/>07-validacion/ (F14) · hoja 35<br/>cambia: el índice (el estado de cada pieza);<br/>las preguntas (P5 y P9, con quién las trae; P10 y P12, abiertas);<br/>el registro (C4); la portada; la etiqueta del baseline"]
        AN1A --> AN1B --> AN1C --> AN2 --> AN3 --> AN4 --> AN5 --> AN6 --> AN7
    end

    subgraph PL["PROCESO · capítulo 2 · docs/proceso/"]
        direction TB
        PL1["PL1 La lista de trabajo · 30/3<br/>backlog.md (F21) · hoja 36<br/>cambia: la portada"]
        PL2["PL2 El plan del ciclo 1 · 31/3<br/>sprints/ (F22) · hoja 37"]
        EN["EN1 y EN2 La revisión del ciclo 1 · 13/4<br/>revisiones/ (F23) · hoja 40<br/>cambia: la lista de trabajo (versión 2); «Análisis tocado»"]
    end

    subgraph DI["DISEÑO Y CÓDIGO · capítulos 3 a 5"]
        direction TB
        DI1["DI1 La decisión de arquitectura · 1/4<br/>decisiones/, el ADR-0001 (F24) · hoja 38"]
        DI2["DI2 El esqueleto<br/>Distribuidora.sln y src/"]
        IM1["IM1 e IM2 Primero la prueba · 1/4<br/>diseno/pruebas/ (F26) y tests/ · hoja 39"]
        DI4["DI4 El despliegue · 20/4, ciclo 2<br/>despliegue.md (F27) · hoja 41"]
        DI3["DI3 El traslado de H8 · 28/4, ciclo 3<br/>diseno/traslado/ (F25) · hoja 42"]
        IM3["IM3 La migración · 10/5, ciclo 3<br/>diseno/migraciones/ (F28) · hoja 43"]
    end

    PED --> AN1A
    AN7 --> PL1 --> PL2
    PL2 --> DI1 --> DI2 --> IM1 --> EN
    EN -->|"los ciclos siguientes, cada uno con su plan (F22) y su revisión (F23)"| DI4
    DI4 --> DI3 --> IM3
    AN7 -.->|"falta algo"| AN1A
    EN -.->|"la lista se ajusta"| PL1
    EN -.->|"una necesidad nueva, y los productos vivos se revisan"| AN1A
```

**Cómo leerlo.** Cada caja dice qué paso es, cuándo pasó en el ejercicio, qué archivo o carpeta se agrega al repositorio y con qué formulario se arma. La línea «cambia:» dice qué hojas que ya existían se actualizan en ese paso; en las cajas del diseño y del código no va, porque esos capítulos no tocan la carpeta del análisis. El número de hoja es el de la carpeta. Al terminar el análisis, el 27/3, la carpeta tiene treinta y cinco hojas; el diseño y el código empiezan con el primer ciclo, el 31/3. Las hojas del proceso y del diseño (36 a 43) van seguidas en el ejemplo, pero entre ellas nacen otras que el ejemplo no numera: la lista de trabajo versión 2, el plan y la revisión de cada ciclo siguiente, las fichas de traslado de H1 a H7 y los planes de pruebas de las historias que no son H1, y los ADR-0002 a 0004. En una carpeta real, cada una toma el número siguiente.

## El repositorio del proyecto: dónde va cada hoja

En papel, la carpeta del análisis es una carpeta con hojas. En un proyecto de software, la misma carpeta vive en el repositorio, junto al código: cada hoja es un archivo Markdown, salvo la versión nueva de un documento vivo (el mapa, el objetivo y el alcance, la lista de trabajo, las preguntas, el inventario, el índice y el registro de cambios), que es una hoja nueva en el índice y un cambio guardado nuevo (en git, un *commit*) del mismo archivo, con «Hoja N:» al principio del mensaje; el plan del análisis se versiona igual, pero sin número de hoja. Cada paso es una carpeta. El recorrido de quien empieza es este:

1. Creás el repositorio, lo subís a un remoto que vean los dos (por ejemplo, en GitHub) y armás el árbol de abajo, con el script de andamiaje.
2. Copiás los formularios F0 a F29 a `docs/plantillas/`, en Markdown.
3. A medida que avanzás en el análisis, creás cada documento desde su plantilla, en la carpeta de su paso, y lo anotás en el índice.

(**Opinión**: el árbol es una propuesta. Lo único que no es propio son las carpetas de Spec Kit, que se ven más abajo, en «Según el camino».)

**Diagrama de árbol: el repositorio, con el camino principal (Scrum + XP)**

```text
portal-distribuidora/                       el repositorio del proyecto
├── README.md                               F0 · la portada: qué es el proyecto y por dónde empezar
├── Distribuidora.sln                            la solución del capítulo 3 (§3.4)
├── docs/
│   ├── glosario.md                         las palabras del negocio y su traducción al sistema (§1.2)
│   ├── analisis/                           capítulo 1: la carpeta del análisis
│   │   ├── 00-indice.md                    F2 · el índice manda
│   │   ├── 00-plan.md                      F19 · las tareas y el diagrama de Gantt
│   │   ├── 00-caratula.md                  F2 · el pedido, con sus palabras
│   │   ├── interesados.md                  F5 · el mapa; cambia con cada reunión
│   │   ├── documentos.md                   F6 · el inventario
│   │   ├── documentos/                     F15 · una ficha por documento del negocio
│   │   ├── preguntas-abiertas.md           F7 · P1, P2…: viven durante todo el análisis
│   │   ├── cambios-del-analisis.md         F18 · el registro de cambios del análisis (C1, C2…)
│   │   ├── 01-escuchar/                    paso de análisis AN1 (§1.1)
│   │   │   ├── preparar.md                 F1, y los pedidos de reunión (F3)
│   │   │   ├── E01-gerente.md              F4 · una hoja por entrevista
│   │   │   ├── E02-administrador.md
│   │   │   ├── E03-contabilidad.md
│   │   │   ├── O01-carga-de-clientes.md    F4 · una hoja por observación
│   │   │   ├── Q01-clientes.md             F29 · una hoja por encuesta; las respuestas por persona, fuera del repositorio
│   │   │   ├── proceso-cierre-de-mes.md    F20 · una descripción por proceso
│   │   │   ├── guia-E03-contabilidad.md     F17 · una guía antes de cada entrevista
│   │   │   ├── objetivo-y-alcance.md        F16, con cómo trabaja la organización
│   │   │   └── cierre.md                   F8
│   │   ├── 02-requisitos/                  paso de análisis AN2 (§1.2)
│   │   │   └── ficha-01-planilla.md        F9 · una ficha por pedido
│   │   ├── 03-camino.md                    F10 · paso de análisis AN3 (§1.3)
│   │   ├── 04-historias/                   paso de análisis AN4 (§1.4)
│   │   │   ├── H1-cargar-cliente.md        F11 · una hoja por historia
│   │   │   └── H5-planilla.md
│   │   ├── 05-reglas.md                    F12 · paso de análisis AN5 (§1.5)
│   │   ├── 06-arquitectura.md              F13 · paso de análisis AN6 (§1.6)
│   │   └── 07-validacion/                  paso de análisis AN7 (§1.7)
│   │       └── acta-01.md                  F14 · un acta por reunión
│   ├── proceso/                            capítulo 2
│   │   ├── backlog.md                      F21 · la lista de trabajo ordenada (§2.1)
│   │   ├── sprints/
│   │   │   └── sprint-01.md                F22 · el plan de cada ciclo (§2.2)
│   │   └── revisiones/
│   │       └── revision-01.md              F23 · el acta de cada revisión (§2.3)
│   ├── decisiones/                         F24 · los ADR (§3.3)
│   │   ├── 0001-clean-architecture.md
│   │   └── 0002-cola-de-trabajos.md
│   ├── diseno/                             capítulo 3
│   │   ├── traslado/                       F25 · una ficha de traslado por historia
│   │   ├── pruebas/                        F26 · un plan de pruebas por historia
│   │   └── migraciones/                    F28 · una ficha por migración en producción
│   ├── despliegue.md                       F27 · la lista de control del despliegue (capítulo 4)
│   └── plantillas/                         F0 a F29, en Markdown, para copiar
├── src/                                    capítulos 3 a 5: los proyectos de Distribuidora.sln
│   ├── Distribuidora.Domain/
│   ├── Distribuidora.Application/
│   ├── Distribuidora.Infrastructure/
│   ├── Distribuidora.Api/
│   └── Distribuidora.Web/
└── tests/                                  las pruebas (capítulo 3)
```

**Las reglas de la carpeta, en el repositorio** (**Opinión**; la ley que se nombra es sólo un ejemplo):

- **Los papeles con datos de personas no entran al repositorio**, ni siquiera por un rato: el historial los guardaría para siempre, y sacarlos después obliga a reescribirlo. Vale para los papeles, las grabaciones, las fotos, la lista de contactos y las respuestas de cada persona a una encuesta. Van a una carpeta aparte, fuera de la carpeta del repositorio y con acceso restringido. En `documentos.md` queda la fila del inventario, y a lo sumo una copia con los datos tapados; de una encuesta, al repositorio van sólo los totales. Una reunión se graba sólo con permiso de quien habla, y el permiso se anota en su hoja (F4). Además, puede regir una ley de datos personales: por ejemplo, en la Argentina, la Ley 25.326 [121] y su decreto reglamentario 1558/2001 [122]. Qué exige en cada caso lo dice la ley, no este método.
- **«Nada se borra» lo cumple el historial.** Cada documento vivo se edita en el mismo archivo y la versión anterior queda en el historial. Las hojas que nacen y no cambian, como una entrevista o un acta, son un archivo cada una. La versión sube con un cambio de contenido acordado y se escribe en la cabecera de la hoja. Cada cambio lleva un mensaje que dice qué cambió y por qué, y el índice anota la fecha.
- **Los nombres ordenan solos:** el número del paso adelante de cada carpeta (`01-escuchar`, `02-requisitos`…) y el código adelante de cada hoja (`E01`, `Q01`, `H1`). Una entrevista que se pide desde un paso posterior va igual a `01-escuchar/`, con el código siguiente (si la última fue `E03`, la nueva es `E04`) y «Pedida desde» en su cabecera.
- **El número de hoja se toma al guardar**, después de traer lo del otro (`git pull`): es el siguiente libre del índice; si el otro ya lo tomó, se usa el que sigue. Así, dos personas que trabajan a la vez no repiten un número.
- **El índice manda**, igual que en papel: un archivo que no está en `00-indice.md` no existe para el equipo.

<details>
<summary>Evidencia: un dato que entró al historial (GitHub Docs [123])</summary>

- *"If you only rewrite your history and force push it, the commits with sensitive data may still be accessible elsewhere:"* («si sólo reescribís el historial y lo subís a la fuerza, los *commits* con datos sensibles pueden seguir accesibles en otros lugares:»). La página sigue con la lista de esos lugares.
- *"Preventing contributors from making accidental commits can help you prevent sensitive information from being exposed."* («evitar que quienes colaboran hagan *commits* por accidente ayuda a que la información sensible no quede expuesta.»)

</details>

**El script de andamiaje** (bash; se probó en un directorio vacío y crea el árbol de arriba, sin los archivos de cada entrevista, historia o acta, que nacen después; `00-plan.md` y el primer cambio guardado, la última línea, se agregaron el 29/12/2026 y no se volvieron a ejecutar). El registro de cambios no se crea acá: nace con la primera propuesta de cambio:

```bash
mkdir -p portal-distribuidora && cd portal-distribuidora
git init
mkdir -p docs/analisis/{01-escuchar,02-requisitos,04-historias,07-validacion} \
         docs/proceso/sprints docs/decisiones docs/plantillas src tests
touch README.md \
      docs/analisis/{00-indice,00-plan,00-caratula,interesados,documentos,preguntas-abiertas}.md \
      docs/analisis/01-escuchar/{preparar,objetivo-y-alcance,cierre}.md \
      docs/analisis/{03-camino,05-reglas,06-arquitectura}.md \
      docs/proceso/backlog.md
git add -A && git commit -m "Andamiaje: el árbol de la carpeta del análisis"
```

En Windows, lo mismo con PowerShell (ilustrativo, no se ejecutó):

```powershell
New-Item -ItemType Directory -Force -Path portal-distribuidora | Set-Location
git init
New-Item -ItemType Directory -Force -Path docs/analisis/01-escuchar, docs/analisis/02-requisitos,
    docs/analisis/04-historias, docs/analisis/07-validacion, docs/proceso/sprints,
    docs/decisiones, docs/plantillas, src, tests
New-Item -ItemType File -Path README.md, docs/analisis/00-indice.md, docs/analisis/00-plan.md, docs/analisis/00-caratula.md,
    docs/analisis/interesados.md, docs/analisis/documentos.md, docs/analisis/preguntas-abiertas.md,
    docs/analisis/01-escuchar/preparar.md, docs/analisis/01-escuchar/objetivo-y-alcance.md,
    docs/analisis/01-escuchar/cierre.md, docs/analisis/03-camino.md, docs/analisis/05-reglas.md,
    docs/analisis/06-arquitectura.md, docs/proceso/backlog.md
git add -A; git commit -m "Andamiaje: el árbol de la carpeta del análisis"
```

git no guarda carpetas vacías: cada carpeta aparece en el repositorio cuando tiene su primer archivo. La solución y sus proyectos (`Distribuidora.sln` y `src/`) se crean en el capítulo 3 (§3.4).

**Según el camino.** El camino que elegiste en el paso 3 (§1.3), y si le sumaste el *spec*, cambian una parte del árbol, no todo:

| Camino, o lo que se le suma | Qué cambia en el árbol |
|---|---|
| Scrum + XP | Nada: es el árbol de arriba |
| Proceso Unificado | `04-historias/` pasa a ser `04-casos-de-uso/`, con un archivo por caso de uso (`CU-01-cargar-cliente.md`: el escenario principal y sus extensiones). En `proceso/`, el backlog y los *sprints* se reemplazan por `plan-de-fases.md` y una carpeta `iteraciones/`, con un plan por iteración (§2.5). Se suma `docs/modelo/`, para los diagramas UML del modelo de análisis |
| Con el *spec* (GitHub Spec Kit), sumado a un camino iterativo | Spec Kit agrega sus propias carpetas, que crean sus comandos: `.specify/memory/constitution.md`, con los principios del proyecto, y una carpeta por funcionalidad, `specs/001-cargar-cliente/`, con `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md` y `tasks.md` [108]. Cada `spec.md` se escribe con las historias y las fichas de la carpeta del análisis (§2.4) |
| Cascada | En lugar de `04-historias/`, una carpeta `docs/requisitos/` con los documentos de la norma (§1.8: requisitos del negocio, de los interesados, del sistema y del software), que se aprueban juntos antes de pasar al diseño. Después, `docs/diseno/`. En `proceso/`, un plan por fases en lugar del backlog |

**Lo que queda igual en todos los caminos:** la carpeta del análisis de los pasos 1, 2, 3, 5, 6 y 7, las decisiones (ADR), el código y las pruebas. Es lo que dice el paso 3: el camino cambia la forma de lo que se escribe y cuándo se detalla, no la necesidad, ni las reglas, ni la validación.

## El historial: un cambio guardado por hoja

En papel, la hoja vieja queda en el bibliorato. En el repositorio, queda en el historial: cada vez que guardás (en git, un *commit*), git anota qué cambió, quién lo cambió y cuándo, con un mensaje. Para que ese historial se lea como la carpeta, una rutina corta (**Opinión**: la rutina es una propuesta, armada con Pro Git [120]):

- **Un cambio guardado por hoja**, con su fila del índice en el mismo cambio. Si guardás una hoja sin su fila, el índice miente hasta el cambio siguiente.
- **El mensaje** empieza con el número de hoja y dice qué es; debajo, después de una línea en blanco, va el porqué. Por ejemplo, «Hoja 10: mapa de interesados, versión 2» y, debajo, «Suma lo que dijo administración en E02».
- **Se trabaja en la rama principal, `main`**, y se trae lo del otro (`git pull`) antes de empezar y antes de tomar un número de hoja. No hacen falta otras ramas ni una revisión formal de cada cambio (un *pull request*): el control de lo que cambia lo aprobado lo hace el registro de cambios del análisis.
- **Una sola etiqueta:** la del *baseline*, el 27/3, puesta en el mismo cambio guardado que el acta de validación. Los otros hitos no se etiquetan.

Cuatro comandos alcanzan para leer el historial:

| Comando | Para qué |
|---|---|
| `git log --oneline -- docs/analisis/interesados.md` | Ver las versiones de una hoja viva, una por línea, con su mensaje |
| `git show <commit>:docs/analisis/interesados.md` | Leer una versión anterior tal como estaba ese día |
| `git tag -a analisis-baseline -m "Baseline del análisis, 27/3"` y, después, `git push origin analisis-baseline` | Poner la etiqueta del *baseline* y subirla al remoto: `git push` no sube las etiquetas si no se le pide |
| `git diff analisis-baseline -- docs/analisis/` | Ver qué cambió desde lo aprobado |

Lo que no se usa en la carpeta del análisis: un archivo de novedades (`CHANGELOG.md`), números de versión con puntos (como 1.2.0, el esquema que se llama SemVer) o copias de un archivo con otro nombre (`mapa-v2.md`). La versión es un número entero en la cabecera de la hoja, y la anterior está en el historial.

Al cerrar cada paso, el estado de la carpeta se lee en tres lugares: el índice (qué hojas hay y en qué estado), la portada (en qué paso está el proyecto) y `git log` (qué cambió y cuándo).

<details>
<summary>Evidencia: etiquetas, mensajes e historial (Pro Git [120]; SWEBOK, capítulo 6 [124])</summary>

- Pro Git, *Tagging*: *"Like most VCSs, Git has the ability to tag specific points in a repository’s history as being important."* («como la mayoría de los sistemas de control de versiones, git puede etiquetar puntos concretos del historial de un repositorio como importantes.»); *"Annotated tags, however, are stored as full objects in the Git database."* («las etiquetas anotadas, en cambio, se guardan como objetos completos en la base de datos de git.»); *"By default, the `git push` command doesn’t transfer tags to remote servers. You will have to explicitly push tags to a shared server after you have created them."* («por defecto, el comando `git push` no transfiere las etiquetas a los servidores remotos. Después de crearlas, hay que subirlas explícitamente a un servidor compartido.»)
- Pro Git, *Contributing to a Project*: *"Next, try to make each commit a logically separate changeset."* («después, tratá de que cada *commit* sea un conjunto de cambios separado por su lógica.»); *"As a general rule, your messages should start with a single line that’s no more than about 50 characters and that describes the changeset concisely, followed by a blank line, followed by a more detailed explanation."* («como regla general, los mensajes deberían empezar con una sola línea de no más de unos 50 caracteres, que describa el conjunto de cambios de forma concisa, seguida de una línea en blanco y de una explicación más detallada.»)
- Pro Git, *Viewing the Commit History*: *"If you specify a directory or file name, you can limit the log output to commits that introduced a change to those files."* («si indicás un directorio o un nombre de archivo, podés limitar la salida del *log* a los *commits* que cambiaron esos archivos.»)
- SWEBOK, capítulo 6, §4: *"Software configuration status accounting (SCSA) is an element of configuration management consisting of the recording and reporting of information needed to manage a configuration effectively."* («la contabilidad del estado de la configuración (SCSA) es un elemento de la gestión de la configuración que consiste en registrar e informar lo necesario para gestionar una configuración con eficacia.») Es lo que hacen el índice y su columna «Estado».
- SWEBOK, capítulo 6, §2.1: *"A software baseline is a formally approved version of a configuration item (regardless of media) that is formally designated and fixed at a specific time during the configuration item’s life cycle."* («un *baseline* de software es una versión aprobada formalmente de un elemento de configuración (en cualquier soporte), designada formalmente y fijada en un momento determinado de su ciclo de vida.»)

</details>

## Planificar el análisis: la tabla de tareas y el diagrama de Gantt

El análisis no es una conversación suelta: son actividades, cada una deja hojas en la carpeta, varias dependen de la agenda de otras personas, y alguien va a preguntar cuánto tarda. Por eso la carpeta tiene, al principio, el **plan del análisis** (`00-plan.md`, del 2/3): una tabla de tareas y su diagrama de Gantt. El plan no lleva número de hoja, como la portada y `preparar.md`. Igual se versiona: cuando una reunión se corre, se hace una versión nueva y la anterior queda en el historial.

**Cómo se arma** (**Opinión**: el método es una propuesta, con las palabras del PMI):

1. **Una tarea por actividad, y cada tarea deja una hoja.** Si una tarea no deja nada escrito, o no es una tarea o falta su hoja.
2. **Las dependencias:** qué tarea necesita que otra haya terminado. La entrevista con contabilidad necesita la primera reunión con la gerente, que dijo con quién hablar.
3. **La duración, en días hábiles, con la espera adentro.** Una entrevista dura una hora, pero conseguirla puede llevar días: lo que se planifica es el tiempo hasta tener la hoja.
4. **Los hitos:** los puntos que todos tienen que ver. En el análisis hay dos: el cierre del paso de escuchar y el *baseline* de la validación.
5. **Lo cercano, en detalle; lo lejano, a grandes rasgos.** Al empezar sabés qué entrevistas vas a tener esta semana, no cuántas sesiones de ejemplos va a pedir cada historia. El PMI llama a eso *rolling wave planning*.

El camino más largo de tareas encadenadas es el **camino crítico**: si una de sus tareas se atrasa, se atrasa todo el análisis. En el ejemplo, están en él la entrevista con contabilidad y también la de administración, porque de ella sale la encuesta, que cierra el mismo día, el 9/3: la decisión de los cambios espera a las dos. Desde ahí sigue, sin margen, hasta la validación: las reglas y los requisitos que pesan en la arquitectura los junta el mismo analista, uno después del otro (AN5 y AN6), y la validación espera a los dos. La primera reunión con la gerente, no: tiene un día de margen antes de la entrevista con administración.

<details>
<summary>Evidencia: actividad, dependencia, duración, hito, camino crítico y diagrama de Gantt (PMI [107])</summary>

- *activity*: *"A distinct, scheduled portion of work performed during the course of a project."* («una porción de trabajo definida y programada, que se hace durante el proyecto.»)
- *dependency*: *"A logical relationship between two or more activities where the timing, sequencing, or completion of one activity is dependent upon another activity."* («una relación lógica entre dos o más actividades, en la que el momento, el orden o la terminación de una dependen de otra.»)
- *duration*: *"The total number of work periods required to complete an activity or work breakdown structure component, expressed in hours, days, or weeks."* («la cantidad total de períodos de trabajo necesarios para completar una actividad o un componente de la estructura de desglose del trabajo, expresada en horas, días o semanas.»)
- *milestone*: *"A significant point or event in a portfolio, program, or project."* («un punto o un evento significativo de un portafolio, un programa o un proyecto.»)
- *critical path*: *"The sequence of activities that represents the longest path through a project, which determines the shortest possible duration."* («la secuencia de actividades que forma el camino más largo de un proyecto y que determina su duración más corta posible.»)
- *rolling wave planning*: *"An iterative planning technique in which the work to be accomplished in the near term is planned in detail, while the work in the future is planned at a higher level."* («una técnica de planificación iterativa, en la que el trabajo cercano se planifica en detalle y el trabajo futuro, a un nivel más general.»)
- *Gantt chart*: *"A bar chart of schedule information where activities are listed on the vertical axis, dates are shown on the horizontal axis, and activity durations are shown as horizontal bars placed according to start and finish dates."* («un gráfico de barras del cronograma, con las actividades en el eje vertical, las fechas en el horizontal y la duración de cada actividad como una barra horizontal ubicada según sus fechas de inicio y fin.»)

</details>

**Ejemplo: la tabla de tareas del análisis del ejercicio** (hipotético; las fechas son las de las hojas de la carpeta de §1.1 a §1.7). Para imprimir: [F19](#f19-plan-del-análisis-anexo-d):

| N.º | Tarea | Paso | Quién | Depende de | Duración | Inicio | Fin | Deja en la carpeta |
|---|---|---|---|---|---|---|---|---|
| 1 | Preparar el escenario y pedir la primera reunión | AN1 | Analista | — | 1 día | 2/3 | 2/3 | Portada (F0), carátula e índice (F2), plan del análisis (F19), lista (F1), pedido de reunión (F3) |
| 2 | Entrevista 1: la gerente | AN1 | Analista y gerente | 1 | 1 día | 4/3 | 4/3 | Hoja de entrevista (F4), mapa versión 1 (F5), inventario (F6), preguntas (F7), objetivo y alcance versión 1 (F16) |
| 3 | Entrevista 2 y observación: administración | AN1 | Analista y administración | 2 | 1 día | 6/3 | 6/3 | Hojas de entrevista y de observación (F4), mapa versión 2 |
| 4 | Encuesta a los clientes: probarla, abrirla y cerrarla | AN1 | Analista y una muestra de clientes | 3 | 2 días | 6/3 | 9/3 | Encuesta Q01 (F29): el cuestionario y el resultado |
| 5 | Guía y entrevista 3: contabilidad | AN1 | Analista y contabilidad | 2 | 1 día | 9/3 | 9/3 | Guía (F17), hoja de entrevista (F4), descripción del proceso (F20), ficha de la planilla (F15), registro de cambios del análisis (F18), objetivo y alcance versión 2, propuesta |
| 6 | Decidir los cambios con la gerente | AN1 | Gerente | 3, 4 y 5 | 2 días | 10/3 | 11/3 | Objetivo y alcance versión 2, aprobada |
| 7 | Cerrar el paso de escuchar | AN1 | Analista | 6 | 2 días | 12/3 | 13/3 | Mapa versión 3, cierre (F8) |
| 8 | Separar necesidad, solución y requisito | AN2 | Analista | 7 | 2 días | 16/3 | 17/3 | Fichas de requisito (F9) |
| 9 | Elegir el camino | AN3 | Equipo | 8 | 1 día | 18/3 | 18/3 | Decisión del camino (F10) |
| 10 | Sesiones de ejemplos | AN4 | Analista y quien sabe de cada tema | 9 | 2 días | 19/3 | 20/3 | Hojas de historia (F11) |
| 11 | Juntar y confirmar las reglas | AN5 | Analista | 10 | 1 día | 23/3 | 23/3 | Lista de reglas (F12) |
| 12 | Juntar los requisitos que pesan en la arquitectura (P9 abierta: la charla queda pendiente) | AN6 | Analista | 11 | 2 días | 24/3 | 25/3 | Requisitos que pesan en la arquitectura (F13) |
| 13 | Preparar la validación | AN7 | Analista | 12 | 1 día | 26/3 | 26/3 | Un resumen por interesado |
| 14 | Reunión de validación | AN7 | Todos | 13 | 1 día | 27/3 | 27/3 | Acta (F14): el *baseline* |

La tabla muestra el plan como quedó el 27/3: con la encuesta, que se sumó después de la entrevista con administración (E02), y con la charla de P9 pendiente. La versión 1 es la del 2/3, y queda en el historial de `00-plan.md`.

La columna «Deja en la carpeta» nombra sólo lo que nace, cada hoja en la tarea de su fecha; lo que una tarea actualiza, como el índice, las preguntas abiertas o el registro de cambios, no se repite.

**Diagrama 48. El plan del análisis del ejercicio, como diagrama de Gantt** (hipotético; el año es sólo para el gráfico, uno en que esas fechas caen en días hábiles):

```mermaid
gantt
    title Plan del análisis (hipotético)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section AN1 Escuchar
    Preparar y pedir la primera reunión          :t1, 2026-03-02, 1d
    Entrevista 1 con la gerente                  :t2, 2026-03-04, 1d
    Entrevista 2 y observación con administración :crit, t3, 2026-03-06, 1d
    Encuesta Q01 a los clientes                  :crit, t4, 2026-03-06, 4d
    Guía y entrevista 3 con contabilidad         :crit, t5, 2026-03-09, 1d
    Decidir los cambios con la gerente           :crit, t6, 2026-03-10, 2d
    Cerrar el paso de escuchar                   :crit, t7, 2026-03-12, 2d
    Escuchar cerrado                             :milestone, m1, 2026-03-13, 0d
    section AN2 a AN6
    Separar necesidad, solución y requisito      :crit, t8, 2026-03-16, 2d
    Elegir el camino                             :crit, t9, 2026-03-18, 1d
    Sesiones de ejemplos                         :crit, t10, 2026-03-19, 2d
    Juntar y confirmar las reglas                :crit, t11, 2026-03-23, 1d
    Requisitos que pesan (P9 abierta, sin la charla) :crit, t12, 2026-03-24, 2d
    section AN7 Validar
    Preparar la validación                       :crit, t13, 2026-03-26, 1d
    Reunión de validación                        :crit, t14, 2026-03-27, 1d
    Baseline del análisis                        :milestone, m2, 2026-03-27, 0d
```

Las barras marcadas son el camino crítico: todas, salvo la preparación y la primera reunión con la gerente. La encuesta empieza el mismo 6/3: el cuestionario se arma y se prueba ese día, después de la entrevista con administración (hoja 11: «Probada: el 6/3»); por eso las dos barras arrancan el mismo día. Queda abierta el fin de semana (7/3 y 8/3): en la tabla cuenta dos días hábiles, y en el diagrama ocupa cuatro días de calendario. El plan cubre sólo el análisis: cómo se planifica la construcción, en ciclos cortos, lo cuenta el capítulo 2.

## Ejemplo: una entrevista que describe un proceso

En la entrevista 3, contabilidad no sólo respondió preguntas: cuando le pediste «¿me mostrás cómo armás la planilla, paso a paso?», te mostró el cierre de fin de mes. La hoja de entrevista (el anotador) registra sus respuestas; esta hoja, adjunta a la de la entrevista, describe el proceso (hipotético). Para imprimir: [F20](#f20-descripción-de-un-proceso-11).

```text
Hoja 14 · 9/3                 Descripción de un proceso: el cierre de fin de mes
Adjunta a la hoja 13 (entrevista 3, contabilidad, con observación)

Qué lo dispara:  el último día hábil del mes
Quiénes:         contabilidad, que hace casi todo; administración, que da un dato
Entradas:        los clientes del sistema actual (D5); la planilla de pedidos del mes
Salidas:         la planilla de fin de mes (D1) y las facturas

Pasos:
 1. Copia los clientes del sistema actual, pantalla por pantalla
    Quién: contabilidad · Con qué: el sistema actual · Tarda: medio día
    [OBSERVADO] el sistema no saca listas: se copia a mano
 2. Pregunta qué clientes cerraron su cuenta en el mes
    Quién: responde administración · Con qué: un correo · Tarda: hasta un día
 3. Marca en la planilla de pedidos qué clientes compraron
    Quién: contabilidad · Con qué: la planilla de pedidos · Tarda: medio día
 4. Cruza las dos listas y arma la planilla de fin de mes
    Quién: contabilidad · Con qué: Excel · Sale: D1 · Tarda: medio día
    [DICHO] «ahí es donde siempre hay errores»
 5. Revisa el impuesto de cada comprobante y factura
    Quién: contabilidad · Con qué: los comprobantes del mes · Tarda: un día

Lo que falla:    [OBSERVADO] al copiar se saltean filas; [DICHO] los clientes que cerraron la cuenta a veces siguen en la lista
En total:        unos tres días por mes
Reglas que aparecen: el impuesto distinto para comercios chicos y mayoristas (P4)
Preguntas:       P3 (qué es «activo»), P5 (cuántos clientes)
```

**Diagrama 49. El cierre de fin de mes, hoy, con un carril por rol** (hipotético):

```mermaid
flowchart TB
    INI(["Último día hábil del mes"]) --> C1
    subgraph CON["Contabilidad"]
        C1["1. Copia los clientes del sistema actual,<br/>pantalla por pantalla"]
        C3["3. Marca en la planilla de pedidos<br/>qué clientes compraron"]
        C4["4. Cruza las dos listas y arma<br/>la planilla de fin de mes (D1)"]
        C5["5. Revisa el impuesto de cada<br/>comprobante y factura"]
    end
    subgraph ADM["Administración"]
        A2["2. Dice qué clientes cerraron<br/>su cuenta en el mes"]
    end
    C1 --> A2 --> C3 --> C4 --> C5
    C5 --> FIN(["Facturas emitidas"])
```

**Qué sale de esta hoja** (**Opinión**). Los pasos 1 y 4 son los que el sistema nuevo tiene que eliminar: ahí están los días y los errores. La descripción le da al paso 2 la necesidad con sus números («unos tres días por mes»), al paso 4 los ejemplos de la historia de la planilla (H5) y del recibo (H8), y al paso 6 los tiempos de hoy, contra los que se va a medir el sistema nuevo.

## F0 Portada del proyecto («En el campo», la carpeta del análisis, §1.1)

```text
PORTADA DEL PROYECTO                                    Actualizada: ____________

Qué es:          ___________________________________________________________________
                 (ej.: un sistema para que los clientes de una distribuidora pidan por internet y las planillas de fin de mes salgan solas)
Para quién:      ____________________________   (ej.: la gerente, que lo contrató)
Por qué:         ___________________________________________________________________
                 (ej.: «Todos los meses perdemos días con las planillas»)
Estado:          paso o fase ______________   desde ____________
                 (ej.: análisis, paso 4: escribiendo las historias)
Quién es quién:  por puesto, no por nombre    (ej.: la gerente; administración (2); contabilidad; quien mantiene el sistema)
Acta de constitución: [ ] no hay  [ ] está en: ______________________________
Dónde está cada cosa:
  la carpeta del análisis ........ ______________   (ej.: docs/analisis/)
  el glosario ..................... ______________   (ej.: docs/glosario.md)
  las decisiones (ADR) ............ ______________   (ej.: docs/decisiones/)
  el código y las pruebas ......... ______________   (ej.: src/ y tests/)
  los papeles con datos de personas: aparte, pedir acceso a: _________________
Por dónde empezar a leer:
  1. esta portada  2. la carátula  3. el objetivo y el alcance  4. el mapa de
  interesados  5. la última acta de validación  6. las preguntas que siguen abiertas
```

**Ejemplo lleno** (hipotético; es nuevo; la portada, al terminar el análisis):

```text
PORTADA DEL PROYECTO                                    Actualizada: 27/3

Qué es:          un sistema para que los clientes de la distribuidora pidan por internet y las planillas de fin de mes salgan solas
Para quién:      la gerente, que lo contrató
Por qué:         «Todos los meses perdemos días con las planillas»
Estado:          análisis terminado; el baseline es del 27/3. Sigue el capítulo 2:
                 la lista de trabajo
Quién es quién:  la gerente; administración (2 personas); contabilidad; quien mantiene el sistema actual (a confirmar: P9)
Acta de constitución: [x] no hay
Dónde está cada cosa:
  la carpeta del análisis ........ docs/analisis/
  el glosario ..................... docs/glosario.md
  las decisiones (ADR) ............ docs/decisiones/ (todavía vacía)
  el código y las pruebas ......... src/ y tests/ (todavía vacíos)
  los papeles con datos de personas: aparte, pedir acceso a la gerente
Por dónde empezar a leer:
  1. esta portada  2. la carátula  3. el objetivo y el alcance, versión 2
  4. el mapa de interesados, versión 3  5. el acta de validación (hoja 35)
  6. las preguntas que siguen abiertas: P5, P9, P10 y P12
```

**La línea «Estado», a mitad de camino** (hipotético): la portada se actualiza al cerrar cada paso. El 13/3, al cerrar el paso 1, decía «Actualizada: 13/3» y «Estado: análisis, paso 1 (escuchar) cerrado el 13/3, con la hoja 20; sigue el paso 2 (separar), desde el 16/3».

## F1 Lista para antes de salir («Preparar el escenario», §1.1)

```text
LISTA PARA ANTES DE SALIR                                     Fecha: ____________

[ ] De dónde vengo:  ___________________________________________________________
                     (ej.: un llamado de la gerente: «quiero mejorar la administración de las planillas»)
[ ] La carpeta está abierta, con la carátula (F2) y el índice (F2)
[ ] Llevo hojas de entrevista (F4), una por reunión, y la lista de preguntas
[ ] Pedí la primera reunión a: ________________ para el día ________ a las ______
                     (ej.: a la gerente; el martes a las 10)
[ ] Le pedí ayuda para coordinar las siguientes con: ____________________________
                     (ej.: administración y alguien de contabilidad)
[ ] Leí lo público:  ___________________________________________________________
                     (ej.: su sitio, qué vende y a quién; la norma del impuesto, si se nombra)
[ ] Qué puede salir mal y qué hago: _____________________________________________
                     (ej.: si alguien no tiene tiempo, le mando tres preguntas por escrito)
[ ] Estoy listo: tengo día, hora, con quién, la carpeta abierta y las preguntas escritas
```

**Ejemplo lleno** (hipotético; es nuevo):

```text
LISTA PARA ANTES DE SALIR                                     Fecha: 2/3

[x] De dónde vengo:  un llamado de la gerente: «quiero mejorar la administración de las planillas»
[x] La carpeta está abierta, con la carátula y el índice (hojas 1 y 2)
[x] Llevo hojas de entrevista (F4), una por reunión, y la lista de preguntas
[x] Pedí la primera reunión a: la gerente, para el día 4/3 a las 10
[x] Le pedí ayuda para coordinar las siguientes con: quienes ella nombre
[x] Leí lo público:  el sitio de la distribuidora, qué vende y a quién
[x] Qué puede salir mal y qué hago: si contabilidad está en el cierre del mes, le mando tres preguntas por escrito
[x] Estoy listo: tengo día, hora, con quién, la carpeta abierta y las preguntas
```

## F2 Carátula e índice («En el campo», la carpeta del análisis, §1.1)

```text
CARÁTULA                                                            Hoja 1

Proyecto:        ____________________________  (ej.: la distribuidora)
Paso:            escuchar (AN1)
Pedido por:      ____________________________  (ej.: la gerente, que contrató el desarrollo)
Decide el alcance: __________________________  (ej.: la gerente; se pregunta en la primera reunión)
Fecha y medio:   ____________________________  (ej.: 2/3, por teléfono)
El pedido, con sus palabras, entre comillas:
«_______________________________________________________________________________»
«_______________________________________________________________________________»
 (ej.: «quiero mejorar la administración de las planillas», por teléfono)
Dónde están los papeles con datos de personas: ______________________________
                 (ej.: carpeta aparte, con acceso sólo para el analista y contabilidad)
```

**Ejemplo lleno** (hipotético; la carátula es nueva; el índice sigue al de §1.1, «En el campo», hasta el *baseline* del 27/3, y es la única línea de tiempo del análisis: cada fila dice qué nació ese día, y la columna «Reemplaza a», qué versión dejó atrás):

```text
CARÁTULA                                                            Hoja 1

Proyecto:        la distribuidora
Paso:            escuchar (AN1)
Pedido por:      la gerente, que contrató el desarrollo
Decide el alcance: la gerente (lo confirmó en la primera reunión, el 4/3)
Fecha y medio:   2/3, por teléfono
El pedido, con sus palabras, entre comillas:
«Quiero mejorar la administración de las planillas»
Dónde están los papeles con datos de personas: carpeta aparte, con acceso sólo para el analista y contabilidad
```

```text
Carpeta del análisis · Portal de la distribuidora · al 27/3, el baseline

Hoja  Fecha  Código  Qué es                                            Estado al 27/3                                       Reemplaza a
  1   2/3    —       Carátula: el pedido de la gerente                 —                                                        —
  2   2/3    —       Índice (esta hoja)                                crece con cada hoja                                      —
  3   4/3    E01     Entrevista 1: la gerente                          confirmada                                               —
  4   4/3    —       Mapa de interesados, versión 1                    reemplazada por la hoja 10                               —
  5   4/3    —       Inventario de documentos                          vigente                                                  —
  6   4/3    —       Preguntas abiertas                                vigente: siguen abiertas P5, P9, P10 y P12               —
  7   4/3    —       Objetivo y alcance, versión 1                     reemplazada por la hoja 17                               —
  8   6/3    E02     Entrevista 2: administración                      confirmada                                               —
  9   6/3    O01     Observación 1: administración cargando un cliente confirmada                                               —
 10   6/3    —       Mapa de interesados, versión 2                    reemplazada por la hoja 19                          hoja 4
 11   6/3    Q01     Encuesta a los clientes: cuestionario y resultado cerrada el 9/3, con resultado                            —
 12   9/3    —       Guía de la entrevista 3: contabilidad             usada el 9/3                                             —
 13   9/3    E03     Entrevista 3: contabilidad                        confirmada                                               —
 14   9/3    —       Descripción del proceso: el cierre de fin de mes  —                                                        —
 15   9/3    D1      Ficha de documento: la planilla de fin de mes     vigente                                                  —
 16   9/3    —       Registro de cambios del análisis                  vigente: C1 y C3 aprobados, C2 rechazado, C4 propuesto   —
 17   9/3    —       Objetivo y alcance, versión 2, propuesta          reemplazada por la hoja 18                          hoja 7
 18  11/3    —       Objetivo y alcance, versión 2                     fijada en el baseline del 27/3                     hoja 17
 19  …       —       Mapa de interesados, versión 3                    vigente                                            hoja 10
 20  13/3    —       Cierre del paso: escuchar (AN1)                   —                                                        —
 21  16/3    —       Ficha de requisito n.º 1: la planilla             aprobada en el acta, hoja 35                             —
 22  …       —       Ficha de requisito n.º 2                          aprobada en el acta, hoja 35                             —
 24  …       —       Con la gerente: «puedo mirarlo cada dos semanas»  —                                                        —
 25  18/3    —       Decisión del camino (AN3)                         —                                                        —
 27  20/3    H1      Historia H1: la carga de un cliente               aprobada en el acta, hoja 35                             —
 30  23/3    —       Reglas del negocio (AN5)                          aprobada en el acta, hoja 35                             —
 32  25/3    —       Requisitos que pesan en la arquitectura (AN6)     aprobada en el acta, hoja 35                             —
 35  27/3    —       Acta de validación: el baseline                   firmada                                                  —
```

Las hojas 23, 26, 28, 29, 31, 33 y 34 son las otras hojas de esos pasos (más fichas, historias y notas), que el ejemplo no muestra; las fechas que el ejercicio no fija van con «…».

```text
ÍNDICE                                                              Hoja 2

Hoja  Fecha  Código  Qué es                              Estado                      Reemplaza a
____  _____  ______  __________________________________  __________________________  ___________
  1   2/3    —       Carátula: el pedido de la gerente   —                               —
  2   2/3    —       Índice (esta hoja)                  crece con cada hoja             —
  3   4/3    E01     Entrevista 1: la gerente            en limpio                       —
 10   6/3    —       Mapa de interesados, versión 2      vigente                       hoja 4
____  _____  ______  __________________________________  __________________________  ___________
____  _____  ______  __________________________________  __________________________  ___________
                (las filas con datos son ejemplos guía)
Código:  E01, E02… una entrevista · O01… una observación · Q01… una encuesta · D1… un documento ·
         H1… una historia; las demás hojas, sin código
Estado:  entrevista u observación: hecha / en limpio / confirmada
         encuesta: abierta del ___ al ___ / cerrada, con resultado
         versión: propuesta / aprobada / fijada en el baseline del ___
         ficha o historia: escrita / aprobada en el acta, hoja ___
         documento vivo: vigente / reemplazado por la hoja ___
```

**Las columnas «Código» y «Estado»** (**Opinión**: los valores son una propuesta). El código es el mismo que va en el nombre del archivo y en la cabecera de la hoja, y no cambia aunque la hoja cambie. El estado se actualiza en el índice, no en la hoja: así se ve en un solo lugar qué está hecho, qué falta confirmar y qué ya se fijó. Los atributos de un requisito incluyen su origen y su historia de cambios, según el SWEBOK [101], §7.3.

## F3 Pedido de una reunión («Preparar el escenario», §1.1)

```text
PEDIDO DE REUNIÓN                                       Hoja ____   Fecha: ________

Para:            ____________________________  (ej.: la gerente)
Para qué:        ____________________________  (ej.: entender para qué quieren el sistema y quiénes más trabajan con él)
Cuánto tiempo:   ________                      (ej.: una hora la primera; media hora las otras)
Dónde:           ____________________________  (ej.: en la distribuidora)
Ayuda que pido:  ____________________________  (ej.: coordinar charlas cortas con el administración y con contabilidad)
Dos opciones de día y hora: ______________ / ______________  (ej.: martes o jueves a la mañana)
Respuesta:       ____________________________  (ej.: propuso el miércoles 4/3 a las 10)
```

**Ejemplo lleno** (hipotético; es nuevo; el correo que lo acompaña está en §1.1, «Preparar el escenario»):

```text
PEDIDO DE REUNIÓN                           va con la carátula (hoja 1)   Fecha: 2/3

Para:            la gerente
Para qué:        entender para qué quieren el sistema y quiénes más trabajan con él
Cuánto tiempo:   una hora la primera; media hora las siguientes
Dónde:           en la distribuidora
Ayuda que pido:  coordinar charlas cortas con las personas que ella nombre
Dos opciones de día y hora: martes 3/3 / jueves 5/3, a la mañana
Respuesta:       no podía ninguno de los dos días; propuso el miércoles 4/3 a las 10
```

## F4 Hoja de entrevista u observación (el anotador, §1.1)

```text
ENTREVISTA / OBSERVACIÓN n.º ____                       Hoja ____   Fecha: ________
Código:      E____ / O____   Pedida desde: ________ (el paso, si la pide un paso posterior)
Grabación:   [ ] no  [ ] sí, con permiso de: ______________ (fuera del repositorio)
Técnica:     [ ] entrevista  [ ] observación  [ ] documentos  [ ] taller
Con quién:   ____________________________  (ej.: la gerente, que contrató el desarrollo)
Qué es:      [ ] acquirer [ ] customer [ ] usuario final [ ] operator [ ] regulador [ ] otro

Marcas: [DICHO] textual y entre comillas · [OBSERVADO] lo que vi · [INFIERO] lo que deduzco
Lo que no se dijo se anota como pregunta, entre ¿ y ?, y pasa a una ficha de pregunta (F7).

 1. Qué hace hoy          ____________________________________________________________
                          (ej.: vende a comercios; los pedidos llegan por teléfono)
 2. Qué pide              «__________________________________________________________»
                          (ej.: «que los clientes puedan pedir por internet»)
 3. Para qué              ____________________________________________________________
                          (ej.: «perdemos días con las planillas»; «¿cómo sabrían que salió bien?» → P2)
 4. Palabras del negocio  ____________________________________________________________
                          (ej.: activo: «¿qué es un cliente activo?» → P3)
 5. Reglas                ____________________________________________________________
                          (ej.: «el impuesto no es el mismo para un comercio chico que para un mayorista»)
 6. Cantidades y tiempos  ____________________________________________________________
                          (ej.: «todos los meses» (la planilla); «¿cuántos clientes?» → P5)
 7. Ejemplos              ____________________________________________________________
                          (ej.: un caso normal, uno raro y uno extremo, con números)
 8. Lo que no entra       ____________________________________________________________
                          (ej.: «más adelante, una página pública con novedades»)
 9. Quién más             ____________________________________________________________
                          (ej.: administración y contabilidad; ¿quién mantiene el sistema actual?)
10. Preguntas abiertas    P___ P___ P___ P___  (cada una con su ficha F7)
```

**Ejemplo lleno** (hipotético; es la hoja de la gerente de §1.1, «En el campo»):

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

## F5 Mapa de interesados («En el campo», el mapa de interesados, §1.1)

```text
MAPA DE INTERESADOS · versión ____                      Hoja ____   Fecha: ________
Reemplaza a la hoja: ____

Quién (puesto)    Qué es        Qué le importa          Interés  Poder  Lo nombró   ¿Escuchado?
______________   ___________   _____________________   ______   _____  _________   ___________
(ej.: la gerente  acquirer      dejar de perder días     alto     alto   pidió el    sí, ent. 1)
                                                                         sistema
(ej.: quien man-  operator      que nada lo tire abajo   bajo     alto   nadie: mi   pendiente:
 tiene el servidor)                                                      pregunta    P9)
______________   ___________   _____________________   ______   _____  _________   ___________
______________   ___________   _____________________   ______   _____  _________   ___________

GRILLA                  Poco poder                         Mucho poder
              +----------------------------------+----------------------------------+
 Mucho interés| Subjects: escucharlos en su tarea| Players: escucharlos primero y   |
              | (ej.: administración)            | validar con ellos (ej.: gerente) |
              +----------------------------------+----------------------------------+
 Poco interés | Crowd: tenerlos en cuenta        | Context setters: conocer sus     |
              | (ej.: lectores de novedades)     | límites temprano (ej.: servidor) |
              +----------------------------------+----------------------------------+
¿Hay alguien que nadie nombró? ______________________________________________________
```

**Ejemplo lleno** (hipotético; es la versión 1 de §1.1, «En el campo»):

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

## F6 Inventario de documentos («En el campo», el inventario de documentos, §1.1)

```text
INVENTARIO DE DOCUMENTOS                                Hoja ____   Fecha: ________

N.º  Qué es             Quién y cuándo     Forma  Qué muestra         ¿Datos de    Dónde está   Pregunta
                                                                      personas?                 que abre
___  ________________   ________________   _____  _________________   _________   __________   ________
(ej.:
D1   planilla del mes   contabilidad,      Excel  DNI, nombre, email,  sí          aparte,      P3)
     pasado             por correo, 5/3           fecha de alta                    restringido
D4   norma del          pedida el 6/3;     —      —                    —           —            pendiente)
     impuesto           no llegó
___  ________________   ________________   _____  _________________   _________   __________   ________
___  ________________   ________________   _____  _________________   _________   __________   ________
```

**Ejemplo lleno** (hipotético; es el de §1.1, «En el campo»):

| N.º | Qué es | Quién lo dio y cuándo | Forma | Qué muestra | ¿Datos de personas? | Dónde está | Qué pregunta abre |
|---|---|---|---|---|---|---|---|
| D1 | La planilla que armó contabilidad el mes pasado | Contabilidad, por correo, 5/3 | Excel | Columnas: DNI, nombre, email y fecha de alta. No hay ninguna que diga quién está activo | Sí | Aparte, con acceso restringido; en la carpeta, esta fila y los nombres de las columnas | P3: ¿cómo eligen hoy las filas? |
| D2 | Un recibo minorista de una compra chica | Administración, en la entrevista 2, 6/3 | PDF | El total, sin línea de impuesto | Sí: el nombre del cliente | Aparte; en la carpeta, una copia con el nombre tapado | P7: ¿hay compras minoristas sin impuesto? |
| D3 | Un recibo mayorista | Administración, 6/3 | PDF | Una línea de impuesto y un código de importación | Sí: el nombre del cliente | Igual que D2 | P8: ¿qué es el código de importación y quién lo informa? |
| D4 | La norma del impuesto | Pedida a contabilidad el 6/3; no llegó | — | — | — | — | Sigue pendiente |
| D5 | Capturas de la pantalla de carga de clientes del sistema actual | Administración, en la observación 1, 6/3 | Imágenes | Los campos que se cargan: nombre, DNI, teléfono, email y tipo de cliente. No hay forma de sacar de ahí la lista de los clientes activos | Sí, en los ejemplos de la pantalla | Aparte; en la carpeta, una captura con los datos tapados | P10: ¿quién entra al sistema, el comercio o una persona del comercio? |

## F7 Ficha de pregunta abierta («En el campo», las preguntas abiertas, §1.1)

```text
P____  Pregunta: _______________________________________________________________
       (ej.: ¿«activo» es el cliente que compró en el mes o el que no cerró su cuenta?)
A quién:       ____________________________  (ej.: contabilidad, que usa la planilla)
Nació en:      hoja ____, parte ____ / documento D____
               [ ] parte vacía  [ ] sin número o palabra sin definir  [ ] dos voces
               [ ] papel que muestra algo nuevo  [ ] alguien sin escuchar  [ ] iba a suponer
Contexto:      [DICHO] «_______________________________________________________» (quién)
               [OBSERVADO] _____________________________________________________
               [INFIERO] _______________________________________________________
Depende:       ____________________________  (ej.: qué filas trae la planilla, §1.2)
Estado:        [ ] abierta  [ ] respondida  [ ] descartada        Fecha: ________
Respuesta:     «_______________________________________________________» (quién, cuándo, en E____)
Abre otra:     P____
```

**Ejemplo lleno** (hipotético; son las de §1.1, «En el campo»):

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

## F8 Cierre del paso («En el campo», la hoja de cierre, §1.1)

```text
CIERRE DEL PASO: ESCUCHAR (AN1)                         Hoja ____   Fecha: ________

Qué se sabe:   ___________________________________________________________________
               (ej.: quiénes son los interesados, mapa versión 3; cómo se trabaja hoy; el objetivo y el alcance, versión 2 (hoja 18))
Qué no:        ___________________________________________________________________
               (ej.: P5, cuántos clientes y pedidos por mes; P9, quién mantiene el sistema; P10, P11 y P12, que siguen abiertas)
Qué sigue:     ___________________________________________________________________
               (ej.: el paso 2 con las hojas de entrevista; P5 y P9 a la validación, §1.7; P11 al paso 4, §1.4; P10 y P12 siguen abiertas)
Revisó:        ____________________________  (ej.: la gerente, que confirmó el alcance)
```

**Ejemplo lleno** (hipotético; es la de §1.1, «En el campo»):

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

## F9 Ficha de requisito (paso de análisis AN2, §1.2)

```text
FICHA DE REQUISITO n.º ____                             Hoja ____   Fecha: ________

Sale de:         hoja ____, parte ____ / documento D____
                 (ej.: hoja 3, parte 2; D1, la planilla del mes pasado)
Pedido:          [DICHO] «_____________________________________________» (quién)
                 (ej.: contabilidad: «la planilla de los clientes activos en Excel»)
Necesidad:       ___________________________________________________________________
                 (ej.: contabilidad necesita los clientes activos del mes para facturar)
Solución pedida: ___________________________________________________________________
                 (ej.: una planilla de Excel)
Requisito:       ___________________________________________________________________
                 (ej.: una planilla con DNI, nombre, email y fecha de alta de los activos)
Conditions:      ___________________________________________________________________
                 (ej.: hasta 50 000 filas, en el momento)
¿Y si no?:       ___________________________________________________________________
                 (ej.: si son más, en segundo plano y con aviso)
Constraints:     ___________________________________________________________________
                 (ej.: .xlsx, con la plantilla de contabilidad; ¿quién lo exige?)
Medida:          ___________________________________________________________________
                 (ej.: hasta 50 000 filas en menos de 10 segundos)
Preguntas:       P____ P____ P____   (cada una con su estado)
```

**Ejemplo lleno** (hipotético; es la de §1.2, «En el campo»):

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

## F10 Decisión del camino (paso de análisis AN3, §1.3)

```text
DECISIÓN DEL CAMINO                                     Hoja ____   Fecha: ________

Sale de:         hoja ____ / hoja ____   (ej.: el cierre del paso 1; la respuesta de la gerente sobre las revisiones)
El cliente revisa cada: __________       (ej.: dos semanas)
El alcance está:  [ ] abierto  [ ] cerrado por acuerdo       Fecha fija: ____________
El equipo sabe:  ___________________________________________ (ej.: nada todavía: es nuevo)
Opciones:        [ ] Scrum + XP  [ ] Proceso Unificado  [ ] cascada
Camino elegido:  ___________________________________________________________________
Con el spec:     [ ] sí, por funcionalidad, con un camino iterativo (§2.4)  [ ] no
Por qué:         ___________________________________________________________________
Consecuencias:   ___________________________________________________________________
                 (ej.: historias con criterios; casos de uso sólo donde la interacción es compleja)
Qué la cambia:   ___________________________________________________________________
                 (ej.: si la gerente deja de revisar)
```

**Ejemplo lleno** (hipotético; es la de §1.3, «En el campo»):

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

## F11 Hoja de historia (paso de análisis AN4, §1.4)

```text
HISTORIA H____                                          Hoja ____   Fecha: ________
Versión: ____   Reemplaza a la hoja: ____   Incorpora los cambios: C____  (ej.: H7, versión 1: ninguna)

Como:        ____________________________  (ej.: persona de administración)
Quiero:      ____________________________  (ej.: cargar un cliente nuevo con su DNI, nombre, teléfono y email)
Para:        ____________________________  (ej.: que pueda pedir por internet)
Sale de:     ficha de requisito n.º ____ / hoja ____ / cambio C____  (ej.: H7 sale del cambio C1)
Criterios:   Dado ______________ Cuando ______________ Entonces ______________
             (ej.: dado un DNI que ya existe, cuando lo cargo, entonces el sistema lo rechaza)
             Dado ______________ Cuando ______________ Entonces ______________
Escritos con: _____________________ el ________   (ej.: administración, el 20/3)
Reglas:      R____ R____ RF____      Tarjetas rojas → P____ P____
```

**Ejemplo lleno** (hipotético; es la de §1.4, «En el campo»):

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

## F12 Lista de reglas del negocio (paso de análisis AN5, §1.5)

```text
REGLAS DEL NEGOCIO                                      Hoja ____   Fecha: ________

N.º    Enunciado (qué vale, no qué hacer)        Sale de      La fija       Vale para      Aparece en   Cambia
_____  _______________________________________   __________   ___________   ____________   __________   ______
(ej.:
RF2    Toda compra mayorista paga un impuesto    hoja 3, p. 5 la norma      toda la        H8           con la
       del 5 %                                   y D3         del impuesto  empresa                     norma)
_____  _______________________________________   __________   ___________   ____________   __________   ______
```

**Ejemplo lleno** (hipotético; es la de §1.5, «En el campo»):

```text
Hoja 30 · 23/3                Reglas del negocio

RF2   Toda compra mayorista paga un impuesto del 5 %
      Sale de:     hoja 3 (entrevista 1, la gerente), parte 5; recibo mayorista D3
      La fija:     la norma del impuesto (D4); la confirmó contabilidad el 23/3
      Vale para:   toda la empresa
      Aparece en:  el recibo (H8)
      Cambia:      cuando cambia la norma
```

## F13 Requisitos que pesan en la arquitectura (paso de análisis AN6, §1.6)

```text
REQUISITOS QUE PESAN EN LA ARQUITECTURA                 Hoja ____   Fecha: ________

____. ________________________________________   (ej.: la planilla del mes)
   Sale de:     ____________________________   (ej.: ficha de requisito n.º 1; H5)
   Escenario:   quién lo dispara: ______________   qué pasa: ______________________
                en qué momento: _______________   sobre qué: _____________________
                qué se espera: ________________   cómo se mide: __________________
                (ej.: un contador pide 1 000 000 de filas el último día hábil, con el portal en uso: se genera en segundo plano y el portal sigue respondiendo)
   Provoca:     ____________________________   (ej.: cómo se hacen las tareas largas)
   Pendiente:   P____                          ¿Habló el que mantiene el servidor? [ ]
```

**Ejemplo lleno** (hipotético; es la de §1.6, «En el campo»):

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

## F14 Acta de validación (paso de análisis AN7, §1.7)

```text
ACTA DE VALIDACIÓN                                      Hoja ____   Fecha: ________

Antes:        [ ] pasé la lista de control de la verificación (§1.7)
Vinieron:     ______________________________________   (ej.: la gerente, contabilidad y administración)
No vinieron:  ______________________________________   → se les manda aparte
Se revisó:    ______________________________________   (ej.: el objetivo y el alcance, versión 2; H1 a H8 con sus ejemplos)
Aprobado:     ______________________________________
Cambió:       ______________________________________   → vuelve al paso ____
Pedido nuevo: ______________________________________   → C____ en el registro de cambios; si se aprueba, va al paso 2 como ficha nueva
Respondidas:  P____ P____          Siguen abiertas: P____ P____
Baseline:     lo aprobado, al ____________; una línea por pieza:
                pieza ________________   hoja ____   versión ____   nivel: [ ] con criterios  [ ] enunciado
                pieza ________________   hoja ____   versión ____   nivel: [ ] con criterios  [ ] enunciado
                (ej.: objetivo y alcance · hoja 18 · versión 2)
Lo aprobó:    ______________________________________   (ej.: la gerente, con su firma en esta hoja)
Etiqueta:     ______________________________________   (ej.: analisis-baseline, en el mismo cambio guardado que el acta)
```

**Ejemplo lleno** (hipotético; es la de §1.7, «En el campo»):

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

## F15 Ficha de documento del negocio («En el campo», §1.1)

```text
FICHA DE DOCUMENTO: _____________________ (D____)      Hoja ____   Fecha: ________
                    (ej.: la planilla de fin de mes, D1)

De qué se trata:  ___________________________________________________________________
                  (ej.: la lista de los clientes activos del mes, para facturar)
Quién la usa:     ____________________________   (ej.: contabilidad)
Copia:            D____, con los datos de personas tapados    [ ] adjunta
Glosario:         Columna o término      Qué significa para quien la usa
                  ____________________   ________________________________________
                  (ej.: Fecha de alta     el día en que administración cargó al cliente)
                  ____________________   ________________________________________
Cómo se genera:   quién: ______________  cuándo: ______________  con qué datos: ______
                  (ej.: contabilidad, el último día hábil, cruzando a mano el sistema actual con la planilla de pedidos)
A quién va:       ____________________________
Qué le duele:     ___________________________________________________________________
                  (ej.: [DICHO] la gerente: «siempre hay errores»)
Preguntas:        P____ P____
```

**Ejemplo lleno** (hipotético; es la de §1.1, «En el campo»):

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

## F16 Cómo trabaja la organización, objetivo y alcance (§1.1)

```text
CÓMO TRABAJA LA ORGANIZACIÓN, OBJETIVO Y ALCANCE        Hoja ____   Fecha: ________
Versión: ____   Reemplaza a la hoja: ____   Incorpora los cambios: C____  (ej.: C1)
Estado:  [ ] a discutir  [ ] aprobada  [ ] fijada en el baseline del ________

Cómo trabaja hoy (concepto de operaciones), en una o dos oraciones:
  ________________________________________________________________________________
  (ej.: los pedidos llegan por teléfono y por mensaje; administración carga a los clientes en un sistema propio; contabilidad arma a mano la planilla de fin de mes)
Meta (cualitativa):   _____________________________________________________________
                      (ej.: dejar de perder días con las planillas)
Objetivo:             qué ____________________  medida ____________________ quién responde __________  para cuándo ______________
                      (ej.: contabilidad factura cada mes sin cargar datos a mano, desde el cierre de marzo; responde la gerente)
Alcance, incluye:     _____________________________________________________________
                      (ej.: la carga de clientes, los pedidos por internet, el comprobante con impuesto y la planilla mensual)
Alcance, no incluye:  _____________________________________________________________
                      (ej.: pagos en línea, envíos, integración con el sistema contable)
Lo confirmó:          ____________________________   el ____________
```

**Ejemplo lleno** (hipotético; es el de §1.1, formalización, puntos 3 y 4):

Cómo trabaja hoy: «La distribuidora recibe pedidos de comercios minoristas y mayoristas por teléfono y por mensaje; dos personas de administración cargan a los clientes en un sistema propio; cada venta lleva un comprobante con su impuesto; y, cada fin de mes, contabilidad arma a mano la planilla de los clientes activos para facturar»

```text
Meta:      dejar de perder días con las planillas, con la facturación al día
Objetivo:  contabilidad factura cada mes sin cargar datos a mano, desde el cierre de marzo; responsable: la gerente
Alcance:   incluye la carga de clientes (con su tipo y su dirección), los pedidos por internet, el comprobante con impuesto y la planilla mensual; no incluye pagos en línea, envíos ni integración con el sistema contable
Versión:   1, preliminar, después de la primera reunión (4/3)
```

## F17 Guía de la entrevista siguiente («En el campo», §1.1)

```text
GUÍA DE LA ENTREVISTA n.º ____: _______________         Hoja ____   Fecha: ________
                                (ej.: contabilidad)

Para qué:        ___________________________________________________________________
                 (ej.: confirmar lo que le toca del objetivo y el alcance)
Qué llevo:       ___________________________________________________________________
                 (ej.: la planilla D1 impresa; el objetivo y el alcance, versión 1)
Para confirmar:  ___________________________________________________________________
                 (ej.: «factura cada mes sin cargar datos a mano»: ¿es lo que necesitan?)
Sus preguntas:   P____ P____ P____
Por fuente:      hoy ______________  reglas ______________  cantidades ______________
                 ejemplos ______________  lo que no entra ______________
Quién más:       ¿alguien más usa o recibe esto? ___________________________________
Reparto del par: pregunta ______________   anota ______________
                 (ej.: uno pregunta y el otro anota; en la entrevista siguiente, al revés)
```

**Ejemplo lleno** (hipotético; es la de §1.1, «En el campo»):

```text
Hoja 12 · 9/3                 Guía de la entrevista 3: contabilidad

Para qué:        confirmar lo que le toca del objetivo y el alcance (versión 1) y entender la planilla de fin de mes
Qué llevo:       la planilla D1, impresa; el objetivo y el alcance, versión 1
Para confirmar:  «contabilidad factura cada mes sin cargar datos a mano, desde el cierre de marzo»: ¿es lo que necesitan?, ¿es posible para marzo?
Sus preguntas:   P3 (qué es «activo»), P5 (cuántos clientes), P6 (copia de cada planilla)
Por fuente:      hoy: ¿cómo arman la planilla?  reglas: ¿a qué cliente se le factura? cantidades: ¿cuántas filas?  ejemplos: la del mes pasado, fila por fila
Quién más:       ¿alguien más recibe la planilla o la usa?
```

Lo que respondió contabilidad quedó en la hoja 13 (§1.1, «En el campo»): marzo no es posible, y el plazo se corre con el cambio C3 (F18, abajo).

## F18 Registro de cambios del análisis (§1.1)

```text
REGISTRO DE CAMBIOS DEL ANÁLISIS                         Hoja ____   Abierto: ______

C____  Fecha ______   Qué cambia: [ ] objetivo  [ ] alcance
                      [ ] requisito: ficha / historia / regla / requisito que pesa en la arquitectura
                      ____________________________________________________________
                      (ej.: que los clientes carguen ellos mismos su dirección)
       Lo propone: ______________ en la hoja ____   Por qué: «____________________»
       Datos:      hoja ____, hoja ____
                   (ej.: la encuesta que lo pone a prueba; un documento del negocio)
       Impacto:    ____________________________________________________________
                   (ej.: qué hojas, historias, reglas o plazos toca)
       Decide: ______________   [ ] aprobado  [ ] rechazado  [ ] pendiente   el ______
       Si se aprueba → ________________, versión ____
       Al aprobarse se actualizan: hoja ____, hoja ____, hoja ____
                   (ej.: el objetivo y el alcance; la ficha o la historia; el índice)
C____  Fecha ______   Qué cambia: [ ] objetivo  [ ] alcance  [ ] requisito: ______________
       Lo propone: ______________ en la hoja ____   Por qué: «____________________»
       Datos:      hoja ____
       Impacto:    ____________________________________________________________
       Decide: ______________   [ ] aprobado  [ ] rechazado  [ ] pendiente   el ______
       Al aprobarse se actualizan: hoja ____, hoja ____
```

Una corrección que no cambia el sentido (una errata, una frase mejor escrita) no va al registro: se guarda con su mensaje. Todo lo demás que toca algo ya confirmado por un interesado, sí (§1.1, el criterio «¿cambio o corrección?»).

**Ejemplo lleno** (hipotético; es el de §1.1, formalización, punto 4):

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

## F19 Plan del análisis (Anexo D)

```text
PLAN DEL ANÁLISIS · versión ___   Reemplaza a: ___                   Fecha: ________

N.º  Tarea                         Paso  Quién           Depende  Duración  Inicio  Fin    Deja (hoja)
___  ___________________________   ___   _____________   ______   _______   _____   _____  ___________
(ej.:
5    Guía y entrevista 3:          AN1   analista y      2        1 día     9/3     9/3    F17, F4,
     contabilidad                        contabilidad                                      F20, F15,
                                                                                           F18, F16)
___  ___________________________   ___   _____________   ______   _______   _____   _____  ___________
___  ___________________________   ___   _____________   ______   _______   _____   _____  ___________

Hitos:          ________________ el ______   ________________ el ______
                (ej.: escuchar cerrado, el 13/3; baseline del análisis, el 27/3)
Camino crítico: tareas ________________________   (las que, si se atrasan, atrasan todo)
Qué lo cambia:  ___________________________________________________________________
                (ej.: una reunión que se corre; un cambio de alcance aprobado)
```

**Ejemplo lleno:** la tabla de tareas y el Diagrama 48, más arriba en este anexo ([Planificar el análisis: la tabla de tareas y el diagrama de Gantt](#planificar-el-análisis-la-tabla-de-tareas-y-el-diagrama-de-gantt)).

## F20 Descripción de un proceso (§1.1)

```text
DESCRIPCIÓN DE UN PROCESO: _____________________        Hoja ____   Fecha: ________
                           (ej.: el cierre de fin de mes)
Lo contó o lo mostró: ______________ en la entrevista n.º ____   [ ] con observación

Qué lo dispara:  ____________________________   (ej.: el último día hábil del mes)
Quiénes:         ____________________________   (ej.: contabilidad; administración)
Entradas:        ____________________________   (ej.: la planilla de pedidos; D5)
Salidas:         ____________________________   (ej.: la planilla D1 y las facturas)

Pasos:
 ___. _____________________________________________________________________________
      Quién: ____________  Con qué: ____________  Sale: ________  Tarda: ________
      [DICHO] / [OBSERVADO] __________________________________________________
 ___. _____________________________________________________________________________
      Quién: ____________  Con qué: ____________  Sale: ________  Tarda: ________

Lo que falla:    ___________________________________________________________________
En total:        ____________________________   (ej.: unos tres días por mes)
Reglas que aparecen: _______________________________________________________________
Preguntas:       P____ P____
```

**Ejemplo lleno:** la descripción del cierre de fin de mes y el Diagrama 49, más arriba en este anexo ([Ejemplo: una entrevista que describe un proceso](#ejemplo-una-entrevista-que-describe-un-proceso)).

## F21 Lista de trabajo (paso de planificación PL1, §2.1)

```text
LISTA DE TRABAJO · versión ___   Reemplaza a: ___        Hoja ____   Fecha: ________
Meta del producto: ___________________________________________________________________
                   (ej.: que la distribuidora deje de perder días con las planillas)
La ordena:   ______________   (ej.: la gerente)

Orden  Ítem                          Tipo        Sale de          Por qué en este lugar
_____  ___________________________   _________   ______________   ______________________________
(ej.:
  1    H1 Cargar un cliente nuevo    funcional   acta, hoja 35    sin clientes no hay nada que probar
  6    T1 Cola de trabajos           técnico     ASR, hoja 32     hace posible el requisito de H5
  —    Aviso por correo: planilla    funcional   C4 y su ficha    todavía no entra: el acta del 27/3 lo manda al paso 2; se ordena cuando la gerente lo apruebe)
_____  ___________________________   _________   ______________   ______________________________
Cambios de orden: ______________________________________ (quién, cuándo y por qué)
```

**Ejemplo lleno** (hipotético; es el de §2.1, la formalización):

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

## F22 Plan del ciclo (paso de planificación PL2, §2.2)

```text
PLAN DEL CICLO n.º ___   (del ______ al ______)           Hoja ____   Fecha: ________
Objetivo, en una frase: _____________________________________________________________
                        (ej.: administración puede cargar clientes y verlos en una lista)
Ítems y tareas:
  H____ ____________________________________
    [ ] una tarea de un día o menos: _____________________________________
    [ ] _______________________________________________________________
Definición de terminado:
  - ______________________________   (ej.: los criterios son pruebas automáticas y pasan)
  - ______________________________
Planificaron: ______________________________   (ej.: el equipo y la gerente)
```

**Ejemplo lleno** (hipotético; es el de §2.2, la formalización):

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

## F23 Acta de la revisión del ciclo (pasos de entrega EN1 y EN2, §2.3)

```text
ACTA DE LA REVISIÓN DEL CICLO n.º ___                     Hoja ____   Fecha: ________
Vinieron:    ______________________________   No vinieron: ______________ → se les manda
Se mostró:   ______________________________   (con qué ejemplos)
Terminado:   ______________________________   (según la definición de terminado)
Dijeron:     [DICHO] «______________________» (quién)
Cambia:      ______________________________   → lista de trabajo, versión ____
Nuevo:       ______________________________   → al análisis, paso 1
Análisis tocado: mapa de interesados v____ · objetivo y alcance v____ · P____ · R____ · hoja 32 · sin cambios en: __________
Sigue:       el ciclo ____, del ______ al ______
Cuatro preguntas antes de cerrar:
  ¿vino o se nombró un interesado nuevo?             → el mapa de interesados
  ¿lo mostrado cambia el objetivo o el alcance?      → un C en el registro de cambios
  ¿llegaron números (cantidades, tiempos)?           → la hoja 32 y la pregunta que los esperaba
  lo que se miró y no cambió                         → «sin cambios en»
```

La línea «Análisis tocado» deja el rastro de la revisión de los productos del análisis, también cuando no cambia nada (**Opinión**; la *Sprint Review* revisa el resultado del *sprint* y decide las adaptaciones [61]).

**Ejemplo lleno** (hipotético; es el de §2.3, la formalización):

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

## F24 Registro de decisión de arquitectura, ADR (paso de diseño DI1, §3.3)

```text
ADR-____ ____________________________________           Hoja ____   Fecha: ________
         (ej.: Clean Architecture para el portal)
Estado:        [ ] propuesto  [ ] aceptado  [ ] reemplazado por ADR-____
Lo pide:       ______________________________   (ej.: las dos aplicaciones que comparten
                                                 clientes y reglas, hoja 32)
Contexto:      _____________________________________________________________________
Opciones:      1. __________________  2. __________________  3. __________________
Decisión:      _____________________________________________________________________
Consecuencias: + ___________________________________________________________________
               - ___________________________________________________________________
```

**Ejemplo lleno** (hipotético; es el ADR-0001 de §3.3):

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

## F25 Ficha de traslado de una historia (paso de diseño DI3, §3.5)

```text
FICHA DE TRASLADO DE H____                               Hoja ____   Fecha: ________
Historia:          _____________________________   (sale de la hoja ____)
Caso de uso:       _____________________________   (ej.: CargarCliente, en Application)
Entidades:         _____________________________   (ej.: Cliente, en Domain)
Reglas → dónde:    R____ → ___________________   (ej.: R1 → el constructor de Cliente)
                   R____ → ___________________   (ej.: R3 → el caso de uso: mira a otros)
Criterios → pruebas: E____ → ________________
Puertos:           _____________________________   (ej.: IClienteRepositorio)
ADR:               ADR-____
Lo que la carpeta no responde: P____ → al análisis
```

**Ejemplo lleno** (hipotético; es la de §3.5):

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

## F26 Plan de pruebas de una historia (pasos de implementación IM1 e IM2, §3.6)

```text
PLAN DE PRUEBAS DE H____ (ciclo ____)                    Hoja ____   Fecha: ________
Criterio                          → Prueba                               Falló primero
E____ _________________________   → _______________________________     [ ]
      (ej.: E2, DNI repetido)       (ej.: Dni_repetido_se_rechaza)
E____ _________________________   → _______________________________     [ ]
Sin la base de datos:  [ ] sí (repositorio en memoria)
```

**Ejemplo lleno** (hipotético; es el de §3.6):

```text
Hoja 39 · 1/4                 Plan de pruebas de H1 (ciclo 1)

E1  carga válida, Ana queda activa       → una prueba de CargarCliente
E2  DNI repetido, se rechaza (R3)        → Dni_repetido_se_rechaza
E3  DNI con letras, se rechaza (R1)      → Dni_con_letras_se_rechaza
E4  nombre vacío, se rechaza (R2)        → una prueba de la entidad Cliente
Orden: primero fallan; después, el código mínimo que las hace pasar
```

## F27 Lista de control del despliegue (paso de diseño DI4, capítulo 4)

```text
LISTA DE CONTROL DEL DESPLIEGUE                          Hoja ____   Fecha: ________
Con quién:          ______________________________   (ej.: quien mantiene el servidor)
Qué aguanta:        ______________________________   (ej.: un servidor, dos aplicaciones)
Cuándo actualizar:  ______________________________   (ej.: domingos a la mañana, con aviso)
Respaldo:           ______________________________   (ej.: uno por noche)
Las preguntas de §4.8:  1. ____  2. ____  3. ____  4. ____  5. ____  6. ____
Lo que falta:       ______________________________
Estado del ADR-0004:  [ ] proposed  [ ] accepted      Opción que gana: [ ] A [ ] B [ ] C
```

**Ejemplo lleno** (hipotético; es el del capítulo 4, «Cerrar la decisión de despliegue»):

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

## F28 Ficha de migración (paso de implementación IM3, capítulo 5)

```text
FICHA DE MIGRACIÓN: ______________________               Hoja ____   Fecha: ________
Migración:      ______________________________   (ej.: AgregarTipoCliente)
Qué cambia:     _____________________________________________________________________
¿Rompe?:        [ ] no  [ ] sí: ________________   (ej.: el Admin v1 da de alta sin Tipo)
Cómo:           [ ] directo  [ ] en tres pasos (expand/contract): ____________________
Script:         [ ] generado  [ ] revisado por: ______________
Respaldo:       ______________________________   [ ] comprobado
Ventana:        ______________________________   (ej.: domingo a la mañana)
Volver atrás:   ______________________________   [ ] probado en una copia
La aplicó:      ______________   Verificada: [ ] sí, el ________
```

**Ejemplo lleno** (hipotético; es el del capítulo 5, «Cerrar la persistencia»). Supone el Portal y el Admin como dos aplicaciones sobre la base (el esquema A de §4.3 del documento), con el ADR-0004 todavía proposed en la hoja 41 (**Opinión**):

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

## F29 Encuesta: cuestionario y resultado («En el campo», §1.1)

Una sola hoja por encuesta, en dos partes. La primera se llena antes de mandarla; la segunda, al cerrarla. La lista de contactos y las respuestas de cada persona quedan fuera del repositorio, en la carpeta aparte; en la hoja van sólo los totales (**Opinión**: el formulario es una propuesta).

```text
ENCUESTA Q____: ________________________________          Hoja ____   Fecha: ________

1. CUESTIONARIO
Para qué:     ____________________________________________________________________
              (ej.: qué propuesta de cambio, qué pregunta abierta o qué hoja alimenta)
A quién:      población ______________________   muestra ______  (cómo se eligió: ________)
Cómo llega:   [ ] mensaje  [ ] correo  [ ] papel        Anónima: [ ] sí  [ ] no
Preguntas:    1. ____________________________  (opciones: ______________; salen de E____)
              2. ____________________________  (opciones: ______________; salen de E____)
              …  una sola abierta, al final
Probada:      el ________, con ____ personas · qué se cambió: ___________________________
Abierta:      del ________ al ________
La lista de contactos y las respuestas de cada persona: fuera del repositorio, en: __________

2. RESULTADO                                                  Cierre: ________
Se mandaron ____ · respondieron ____ (____ %)
Pregunta ___: ____________________________                [ENCUESTA n=____/____]
Cruce:        E____ dijo «____________________» · la encuesta: ________
              [ ] coincide → sigue   [ ] no coincide → P____ / C____
Sigue:        ____________________________________________________________________
              (ej.: una o dos entrevistas cortas para entender el porqué)
```

**Ejemplo lleno** (hipotético; es el de §1.1, «En el campo»):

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
