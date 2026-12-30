# Presentación del capítulo 1: de la necesidad al requisito

Las láminas del capítulo 1 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 45 y cuentan dos cosas a la vez:

- **El tema.** Cada paso del análisis, de AN1 a AN7, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (la escena de la primera reunión, AR-E01 a AR-E03, y los slices AR-S02 a AR-S19b).
- **Cómo evoluciona el proyecto.** Después de cada paso, una lámina muestra el repositorio, con lo nuevo en azul y lo que cambia en ocre, y cómo se ve el documento nuevo: un extracto del formulario lleno del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md). La primera muestra el proyecto al nacer; al cerrar el análisis, el índice como única línea de tiempo y la carpeta hoja por hoja (láminas 40 y 41), y la última, cómo un cambio en la encuesta se anota y deja su traza (lámina 42).

**Descargas:** [PDF](Presentacion-Capitulo-1.pdf) · [PowerPoint](Presentacion-Capitulo-1.pptx).

**Los demás capítulos:** [capítulo 2](../Capitulo-2/Presentacion-Capitulo-2.md) · [capítulo 3](../Capitulo-3/Presentacion-Capitulo-3.md) · [capítulo 4](../Capitulo-4/Presentacion-Capitulo-4.md) · [capítulo 5](../Capitulo-5/Presentacion-Capitulo-5.md) · y el [póster del conjunto](../Poster/AR-P00-poster-del-conjunto.jpg).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 5: la portada, el recorrido completo, el mapa del capítulo, el proyecto al nacer y el plan del análisis |
| AN1 Escuchar | 6 a 12 (la escena de la primera reunión, 7 a 9) |
| AN2 Separar necesidad, solución y requisito | 13 a 18 |
| AN3 Elegir el camino | 19 a 25 |
| AN4 Escribir | 26 a 30 |
| AN5 Reglas del negocio | 31 a 33 |
| AN6 Requisitos que pesan en la arquitectura | 34 a 36 |
| AN7 Validar con el cliente | 37 a 44: el flujo, la validación, el acta, la línea de tiempo del análisis, la carpeta al cierre, un cambio y, como anticipo de §2.4, del análisis al spec |
| Del negocio al software | 45 |

## El recorrido completo, el mapa del capítulo 1 y el proyecto al nacer

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 1](capturas/01-portada.png)

*Presentación de los slices del capítulo 1*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 1, el análisis, paso a paso, y muestra cómo crece el proyecto en cada paso.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](capturas/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo; las láminas que siguen abren la zona de análisis bloque por bloque.

### 3. Mapa del capítulo 1

![AR-S01 · capítulo 1](capturas/03-s01.png)

*AR-S01 · capítulo 1*

El capítulo 1 en siete pasos, de escuchar a validar. Se llega con el encargo de la gerente y se sale con historias, reglas y requisitos validados, listos para el capítulo 2. Cada paso tiene después su lámina de flujo, sus ideas y lo que deja en el proyecto.

### 4. El proyecto nace con el pedido, antes de la primera reunión

![AR-R00 · Anexo D](capturas/04-p0.png)

*AR-R00 · Anexo D*

El proyecto nace con el pedido, antes de la primera reunión: la portada (README.md, F0), la carátula y el índice (F2), el plan (F19) y la preparación de la reunión (preparar.md, F1 y F3). Las plantillas de F0 a F29, los 30 formularios del Anexo D, se copian a docs/plantillas/ al empezar, en Markdown. La carátula guarda el pedido con las palabras de la gerente. El script de andamiaje crea además los archivos vacíos de los pasos siguientes; la lámina muestra los que ya tienen contenido. El ejemplo es el portal de una distribuidora, hipotético, como todo el ejercicio.

### 5. El plan dice qué tarea va primero y qué hoja deja cada una

![AR-R29 · Anexo D](capturas/05-p0b.png)

*AR-R29 · Anexo D*

El plan del análisis (00-plan.md, formulario F19) nace el 2/3 junto con la carátula y el índice, y no lleva número de hoja. Ordena el trabajo del analista, no el sistema: cada tarea dice quién la hace, de qué depende, cuánto dura, cuándo empieza y termina, y qué hoja deja en la carpeta. La lámina lo muestra como quedó el 27/3: catorce tareas del 2/3 al 27/3, en tres tramos (escuchar, de AN2 a AN6, y validar). El plan cambia: la encuesta a los clientes no estaba al principio; se sumó después de la entrevista con administración, cuando apareció la propuesta de que los clientes carguen la dirección de su comercio. Todas las barras, salvo la preparación y la primera reunión con la gerente, son el camino crítico: si una se atrasa, se atrasa la validación. El plan no va al código. Hipotético, como todo el ejercicio.

## AN1 Escuchar: el flujo del paso, sus ideas y lo que deja en el proyecto

### 6. AN1 · Escuchar: ¿quién más tiene algo que decir?

![AR-F01 · §1.1 · Diagrama 2](capturas/06-f1.png)

*AR-F01 · §1.1 · Diagrama 2*

Primer paso: escuchar. Adentro nacen cuatro productos, en orden: las hojas de entrevista, empezando por quien pidió; el mapa de interesados, que dice a quién escuchar después; cómo trabaja hoy la organización; y el objetivo y alcance preliminar. La flecha punteada entre 1 y 2: el mapa dice a quién escuchar después, y cada entrevista nueva lo hace crecer. Si en un paso posterior falta un dato, se vuelve acá a repreguntar: en el Diagrama 2, la vuelta de AN2 a las entrevistas. Y si la validación (AN7) cambia algo, un cambio vuelve al paso que corresponde: al objetivo y alcance.

### 7. La gerente cuenta su trabajo; el analista anota

![AR-E01 · §I.2 y §1.1](capturas/07-e1.png)

*AR-E01 · §I.2 y §1.1*

Primera escena del paso AN1. El 4/3 a las 10, el analista se sienta con la gerente, que contrató el desarrollo. No le pregunta qué pantallas quiere: le pregunta para qué y cómo trabajan hoy. Ella contesta con un problema, «Todos los meses perdemos días con las planillas», y cuenta el día a día: los pedidos por teléfono y por mensaje, la planilla, las dos personas de administración que cargan los clientes en un sistema que anda a medias. El analista anota sus palabras textuales en la hoja de la entrevista, y lo que no sabe lo convierte en pregunta: cómo cargan hoy un cliente nuevo, y si se lo pueden mostrar. Fijate en lo que va entendiendo: ella habla de su trabajo, no del sistema. Las palabras del sistema las pone el analista después, al traducir. Escena hipotética: las palabras de la gerente son las del encargo del documento.

### 8. Pide una solución; el analista vuelve al para qué

![AR-E02 · §I.2 y §1.1](capturas/08-e2.png)

*AR-E02 · §I.2 y §1.1*

La misma reunión, un rato después. La gerente cuenta la planilla de fin de mes y dice lo que quiere: que los clientes pidan por internet y que las planillas salgan solas. Eso ya es una solución. El analista no la discute: la reformula en voz alta para confirmar que entendió, y vuelve al para qué. Cada vez que algo no queda claro, en lugar de suponer, pregunta: cómo se darían cuenta de que el sistema nuevo salió bien, qué es un cliente activo, cuántos clientes y pedidos hay, cuál es el impuesto de cada tipo de venta, si le pasan una planilla y un comprobante de cada tipo. Ella no siempre tiene la respuesta, y está bien: lo que no dijo no se inventa, queda anotado como pregunta abierta (P2 a P6). Al final de esta escena el analista ya separa tres cosas: la necesidad, el pedido y lo que falta saber. Escena hipotética: las palabras de la gerente y las preguntas son las del documento.

### 9. Al final: ¿quién más tiene algo en juego?

![AR-E03 · §I.2 y §1.1](capturas/09-e3.png)

*AR-E03 · §I.2 y §1.1*

El final de la reunión. Antes de irse, el analista pregunta quién más trabaja con esto. La gerente nombra a las dos personas de administración y a contabilidad; nadie nombra a quien mantiene el sistema que ya tienen, y el analista lo anota igual, con un signo de pregunta, porque un interesado que nadie nombró también es un hallazgo. Ella agrega un deseo para más adelante, publicar novedades para los clientes, y el analista lo deja fuera del primer alcance, a confirmar; y pregunta quién decide el alcance: ella. Con eso sale el primer mapa de interesados. La lámina siguiente pone nombre a lo que acabás de ver: cada puesto, grupo u organismo del mapa es un interesado, alguien que tiene algo en juego en el sistema. Escena hipotética: lo que dice la gerente y lo que anota el analista sale del encargo, de la hoja 3 y del mapa de la hoja 4.

### 10. Los jugadores en la cancha

![AR-S02 · §1.1](capturas/10-s02.png)

*AR-S02 · §1.1*

Antes de escribir requisitos hay que saber quién tiene algo en juego. En el ejercicio: la gerente que contrató, administración y contabilidad, los clientes que van a pedir, quien mantiene el servidor y el equipo. Los nombres de la norma: el acquirer (adquirente), que contrata y paga; el customer (cliente), que recibe el producto; el operator (operador), que opera el sistema; el developer (desarrollador), que lo construye. El operador es el caso dudoso: no estuvo en la reunión, pero tiene un interés en el sistema, que el servidor no se caiga.

### 11. Meta, objetivo y alcance: tres niveles que no se mezclan

![AR-S03 · §1.1](capturas/11-s03.png)

*AR-S03 · §1.1*

Tres niveles que no hay que mezclar. La meta es cualitativa. El objetivo dice qué, cómo se mide, quién y para cuándo; las cinco letras de Doran [106] son la guía para revisarlo: Specific (específico), Measurable (medible), Assignable (asignable: quién lo va a hacer), Realistic (realista) y Time-related (con plazo). Doran aclara que no todo objetivo tiene que cumplir las cinco: es una guía. El alcance separa lo que se va a hacer de lo que se nombró pero no es para ahora.

### 12. Escuchar deja una hoja por entrevista, con sus palabras

![AR-R01 · Anexo D](capturas/12-p1.png)

*AR-R01 · Anexo D*

Escuchar es el paso que más hojas deja. Una por entrevista u observación (F4: E01, E02, E03 y O01), el mapa de interesados (interesados.md, F5, versión 3), el inventario de documentos (documentos.md y documentos/, F6 y F15), las preguntas abiertas (F7), el registro de cambios del análisis (F18), la encuesta a los clientes (Q01, F29), la guía de la entrevista con contabilidad (F17), cómo trabaja la organización (proceso-cierre-de-mes.md, F20), el objetivo y el alcance (F16, versión 2) y la hoja de cierre (F8). La encuesta va después de las entrevistas. El mapa llega a su versión 3 y el objetivo y el alcance a la 2, en el mismo archivo y con su historial, y el registro de cambios del análisis queda en la raíz de la carpeta. La hoja de la gerente guarda sus palabras textuales, que son lo que importa, y las preguntas que quedaron abiertas. En la hoja completa, cada fila lleva el número de su parte del formulario (2. Qué pide, 3. Para qué, 10. Preguntas abiertas); también dice qué es la gerente para el proyecto, acquirer (la que contrata y paga), y las palabras del negocio: cliente, comercio chico, mayorista, pedido, planilla, comprobante, activo.

## AN2 Separar necesidad, solución y requisito

### 13. AN2 · Cada pedido se separa en necesidad y solución

![AR-F02 · §1.2 · Diagrama 3](capturas/13-f2.png)

*AR-F02 · §1.2 · Diagrama 3*

Segundo paso: separar. Cada pedido se abre en dos: la necesidad, el para qué, y la solución que imaginó el cliente, que se anota aparte. La necesidad se traduce a las palabras del sistema y termina en un requisito con sus condiciones. El producto es una ficha por pedido; si falta el para qué o un número, se vuelve a escuchar. En el Diagrama 3: cada pedido, con sus palabras textuales; las palabras del negocio, traducidas a las del sistema; y el requisito, con sus condiciones y sus limitaciones, y la pregunta «¿y si no?», que pide escribir qué pasa fuera de la condición. Las condiciones con números son un atajo hacia AN6, los requisitos que pesan en la arquitectura.

### 14. La necesidad no es el artefacto

![AR-S04 · §1.2](capturas/14-s04.png)

*AR-S04 · §1.2*

El caso del Excel en tres preguntas. «¿De qué se trata?» trae el pedido con la solución que imagina el cliente. «¿Para qué?» llega a la necesidad: facturar cada mes sin errores. «¿Qué campos, con qué formato, cuántos registros?» llega al requisito. Las tres preguntas no compiten: se suman.

### 15. Definir es acotar

![AR-S05 · §1.2](capturas/15-s05.png)

*AR-S05 · §1.2*

Una analogía con la matemática: una división vale si el divisor no es cero. Un requisito vale dentro de su condición: la planilla en segundo plano vale si son más de 50 000 filas. La norma define la condition como «una circunstancia o un evento en el que el requisito se aplica». Fuera de la condición el sistema igual hace algo, y si nadie lo escribió, queda librado al azar: es opinión del documento. Por eso cada condición trae la pregunta «¿y si no?».

### 16. Un deseo no es un requisito

![AR-S06 · §1.2](capturas/16-s06.png)

*AR-S06 · §1.2*

«Que no sea lento» es un deseo: le falta la cifra. El requisito dice hasta cuántas filas, en cuánto tiempo y qué pasa si son más. Lo que no se puede validar es sólo un deseo, como advierte el SWEBOK [101]. La lámina siguiente muestra la plantilla con la que se escribe cada requisito: necesidad (quién necesita qué, y para qué), requisito (qué tiene que cumplir el sistema), condiciones (en qué circunstancias se aplica), limitaciones (qué viene impuesto desde afuera) y medida (cómo se verifica que se cumple).

### 17. Un requisito se escribe en cinco partes

![AR-S06b · §1.2](capturas/17-s06b.png)

*AR-S06b · §1.2*

La plantilla con la que se escribe cada requisito: la necesidad, el requisito, sus condiciones, sus limitaciones y su medida. Es una propuesta del documento, armada con las partes de la definición de la norma: el requisito expresa la necesidad junto con sus constraints (limitaciones impuestas desde afuera) y sus conditions (cuándo se aplica). La medida es lo que lo separa de un deseo. La lámina siguiente la muestra llena, con el ejemplo del Excel, en la ficha de requisito del proyecto.

### 18. Separar deja una ficha por pedido

![AR-R02 · Anexo D](capturas/18-p2.png)

*AR-R02 · Anexo D*

Separar deja una carpeta nueva, 02-requisitos, con una ficha por pedido (formulario F9). La ficha del Excel muestra la separación: el pedido con sus palabras, la necesidad, la solución pedida aparte, y el requisito con sus condiciones, sus limitaciones y su medida. En la ficha completa, el pedido lleva la marca [DICHO]: lo que alguien dijo, textual y con quién lo dijo, frente a [OBSERVADO] y [INFIERO]. Condiciones y limitaciones son las conditions y las constraints de la norma ISO/IEC/IEEE 29148. En el repositorio, todo lo de AN1 sigue igual; cambian el índice y las preguntas abiertas.

## AN3 Elegir el camino

### 19. AN3 · Elegir el camino

![AR-F03 · §1.3 · Diagrama 4](capturas/19-f3.png)

*AR-F03 · §1.3 · Diagrama 4*

Tercer paso: elegir el camino. Se parte de tres datos: cada cuánto revisa el cliente, qué tan cerrado está el acuerdo y qué sabe hacer el equipo. Con ellos se elige entre los caminos posibles y se deja una hoja de decisión con su porqué y con lo que la haría cambiar. Si cambia lo que la sostenía, se vuelve a decidir: en el Diagrama 4, la flecha punteada va del camino elegido a los tres datos. Ágil es la corriente de Scrum y XP; el Proceso Unificado, la cascada y la especificación con un asistente de IA se explican en las láminas que siguen y en §1.3.

### 20. Sigas el camino que sigas, estás en el análisis

![AR-S07 · §1.3](capturas/20-s07.png)

*AR-S07 · §1.3*

Las actividades son las mismas en cualquier camino; lo que cambia es cuándo y cómo se hacen. En la cascada los requisitos van todos al principio; en el Proceso Unificado pesan en las dos primeras fases, inception y elaboration; en Scrum + XP son historias con criterios. La tabla se lee por filas: estás en el análisis, sigas el camino que sigas. Las demás actividades tienen sus capítulos: la planificación y la entrega, el 2; el diseño, el 3 y el 4; la implementación, el 3 y el 5; la prueba, el 3. Ahí se completa cada fila para los tres caminos.

### 21. Scrum organiza el trabajo; XP dice cómo construir

![AR-S08 · §1.3 · Diagrama 6](capturas/21-s08.png)

*AR-S08 · §1.3 · Diagrama 6*

El Manifiesto Ágil da los valores; debajo hay dos marcos distintos: Scrum, que organiza el trabajo, y XP, que dice cómo se construye. Las historias vienen de la planificación de XP; Scrum tiene artefactos pero no dice cómo escribir los ítems. TDD viene de probar: escribir la prueba antes que el código. En el Diagrama 6 hay dos cosas más, que no hacen a la idea: BDD, de 2006, que surgió de prácticas ágiles establecidas y escribe los criterios como Dado / Cuando / Entonces; y, en opinión del documento, el ADR no está en el árbol porque no es una práctica ágil, sino de arquitectura (§3.3).

### 22. El camino decide cuándo se detalla cada requisito

![AR-S09 · §1.3 · Diagrama 7](capturas/22-s09.png)

*AR-S09 · §1.3 · Diagrama 7*

Un mismo eje de tiempo, del inicio al fin del proyecto, y en cada carril sólo el momento en que se detallan los requisitos, en azul. En la cascada, todos al principio: Royce pone dos niveles de requisitos, del sistema y del software, antes del análisis, el diseño, el código y la prueba; se detallan antes del diseño, todos juntos, y la confirmación se fija en la prueba, al final. En el Proceso Unificado, sobre todo al principio y refinados en cada iteración: los casos de uso críticos en inception (inicio); la mayoría, en detalle, en elaboration (elaboración); el resto en construction (construcción), donde cada iteración detalla los casos de uso que le tocan y los verifica en el test model; en transition (transición) ya no se detallan. Los bloques bajos de construction siguen la figura 4 del artículo del Proceso Unificado, donde la curva de requirements es alta en inception y elaboration y baja en construction y transition; el artículo aclara que esas curvas son aproximadas. En lo ágil, todo el tiempo, y el detalle justo antes de construir: la historia está en el Product Backlog desde el principio, se detalla en el refinamiento y en la Sprint Planning, justo antes de construirla, y durante el sprint se aclara conversando; la confirmación se fija al empezar la iteración. La unidad también cambia: la especificación de requisitos en la cascada, el caso de uso en el Proceso Unificado, la historia en lo ágil. Si los requisitos cambian, cada camino vuelve atrás a su manera: la cascada vuelve al origen; el Proceso Unificado los refina en la iteración siguiente; lo ágil reordena o ajusta el backlog. El camino decide cómo escribís los requisitos y cuándo los detallás. Los eventos de Scrum, en el original: Product Backlog, refinamiento, Sprint Planning, Sprint y Sprint Review. Ejemplo en el ABM (ilustrativo): en la cascada, los cuatro casos de uso y las reglas R1 a R6 se escriben enteros antes de diseñar nada. En el Proceso Unificado, el caso de uso de la carga, CU-01, aparece en inception entre los críticos; en elaboration se escribe con sus extensiones 2a y 3a, y en la iteración que lo construye se especifica en detalle y se prueba. En lo ágil, la historia de la carga, H1, está en el backlog; en el refinamiento se le agregan sus criterios, E1 a E4; en la Sprint Planning se la elige, y durante el sprint la conversación puede descubrir una regla nueva, que vuelve al backlog o se aclara con el Product Owner.

### 23. El mismo proyecto avanza distinto por cada camino

![AR-S16 · §1.3](capturas/23-s16.png)

*AR-S16 · §1.3*

La comparación anterior decía cuándo se escriben los requisitos en cada camino. Esta muestra el proyecto entero avanzando en el tiempo. En cascada, primero se escribe todo el análisis, después se diseña, se programa y se prueba, y la gerente ve el sistema recién al final; si la planilla cambia, hay que reabrir el documento aprobado. En el Proceso Unificado, inception fija la visión y los casos de uso críticos; elaboration escribe CU-01 con sus extensiones y la arquitectura, y su iteración 1 deja la carga funcionando de punta a punta, la línea base de la arquitectura; después, cada iteración de construction suma casos de uso, con su plan. En Scrum + XP, el camino del ejercicio, el análisis llega hasta el baseline del 27/3 y desde el 31/3 cada ciclo de dos semanas construye unas historias: el ciclo 1, H1 y H4; la gerente lo revisa el 13/4 y la planilla, H5, sube al primer lugar y entra al ciclo 2, del 14/4 al 27/4. Lo que cambia entre los caminos es cuándo se escribe cada cosa y cada cuánto la ve el cliente. ¿Y Spec Kit? No es un cuarto camino: no ordena lo mismo, porque especifica y genera cada funcionalidad y no fija el ritmo del equipo. Por eso se suma a uno iterativo y se corre adentro de cada ciclo, una vez por funcionalidad: en el ciclo 1, una cadena para H1 y otra para H4, cada una con su spec, su plan, sus tareas y su código. En el Proceso Unificado, por caso de uso (Opinión). Con la cascada choca, porque la cascada escribe todo antes de diseñar. Ilustrativo: las fechas de la cascada y del Proceso Unificado son sólo para comparar.

### 24. Cada camino arma su carpeta; el análisis es el mismo

![AR-S17 · §1.3](capturas/24-s17.png)

*AR-S17 · §1.3*

El marco documental de cada camino. La cascada deja un documento de requisitos completo y aprobado antes de diseñar, el diseño y el plan de prueba. El Proceso Unificado deja la visión, el modelo de casos de uso con sus especificaciones, la arquitectura, el plan de cada iteración y los casos de prueba que verifican cada caso de uso. Scrum + XP deja el backlog con sus historias y criterios, el plan de cada sprint, el acta de cada revisión y la Definition of Done. Lo que no cambia con el camino es la carpeta del análisis de este capítulo: escuchar, separar y validar son actividades del análisis, no de un camino en particular. Tampoco cambia que las reglas se enuncian aparte, que las decisiones de arquitectura se registran (en este documento, en un ADR) y que el código llega a las mismas capas. Si el equipo combina Spec Kit con un camino iterativo, el repositorio suma las carpetas de Spec Kit: una constitution.md por proyecto y, por cada funcionalidad, su spec.md, su plan.md, su research.md y su tasks.md.

### 25. Una sola hoja decide cómo se escribe todo lo que sigue

![AR-R03 · Anexo D](capturas/25-p3.png)

*AR-R03 · Anexo D*

Elegir el camino deja una sola hoja, 03-camino.md (formulario F10), pero decide cómo se escribe todo lo que sigue: las consecuencias dicen qué forma toman los requisitos y cuándo se detallan. La decisión del ejercicio es Scrum + XP, con su porqué, sus consecuencias y lo que la haría cambiar. En el repositorio, todo lo de AN1 y AN2 sigue igual; cambia el índice.

## AN4 Escribir historias con criterios

### 26. AN4 · Una sesión de ejemplos, una hoja por historia

![AR-F04 · §1.4 · Diagrama 8](capturas/26-f4.png)

*AR-F04 · §1.4 · Diagrama 8*

Cuarto paso: escribir. Con las fichas y el camino elegido se arma una sesión de ejemplos con quien sabe del tema. De ahí salen las historias y sus criterios de aceptación, ejemplos con números, que se juntan en una hoja por historia. La sesión también alimenta otros pasos: las frases que valen siempre van a las reglas, los tiempos y volúmenes a la arquitectura, y las tarjetas rojas, las preguntas que nadie pudo responder, a las preguntas abiertas. Las tarjetas rojas se ven en la lámina de Example Mapping.

### 27. Una historia se confirma con ejemplos que se pueden probar

![AR-S10 · §1.4](capturas/27-s10.png)

*AR-S10 · §1.4*

Los tres aspectos de una historia, según Jeffries: la tarjeta, la conversación y la confirmación. La tarjeta H1 dice quién, qué y para qué; la conversación la aclara; la confirmación son los criterios E1 a E4, escritos como Dado, Cuando, Entonces. Acá se ve E2, uno de los cuatro. Si el camino fuera el Proceso Unificado, lo mismo se escribiría como el caso de uso CU-01, con su escenario principal y sus extensiones: es la bifurcación del Proceso Unificado.

### 28. Example Mapping: el caso del Excel

![AR-S11 · §1.4](capturas/28-s11.png)

*AR-S11 · §1.4*

Example Mapping, la técnica de Wynne, sobre la historia de la planilla. Cada color es un tipo de tarjeta: la historia en amarillo, la regla en azul, los ejemplos en verde y las preguntas en rojo. La mesa misma informa: muchas rojas dicen que falta aprender; muchas azules, que la historia es grande.

### 29. Del caso de uso a la historia, renglón por renglón

![AR-S18 · §1.4](capturas/29-s18.png)

*AR-S18 · §1.4*

Para quien viene del Proceso Unificado, el salto a las historias es menor de lo que parece. El actor del caso de uso es el «Como» de la historia. El objetivo se parte en dos: la acción, «quiero cargar un cliente nuevo», y el valor, «para que pueda pedir por internet». La precondición no va en la frase ni en los criterios: es la regla R6, que la historia cita, y los criterios la suponen. Los datos del paso 1 ya están en la frase; el resto del escenario principal sale de la conversación y queda como el ejemplo E1, la carga que sale bien. Y cada extensión se vuelve uno o más criterios con datos concretos, uno por regla: la 2a, un dato que no cumple una regla, son E3 (por R1) y E4 (por R2); la 3a, un DNI repetido, es E2 (por R3). Las reglas quedan aparte en los dos. La diferencia de fondo es de tamaño y de momento: el caso de uso cuenta la interacción entera en un solo texto; la historia es la porción que se planifica, y su detalle llega justo antes de construir.

### 30. Cada historia apunta a de dónde sale y a sus reglas

![AR-R04 · Anexo D](capturas/30-p4.png)

*AR-R04 · Anexo D*

Escribir deja la carpeta 04-historias, con una hoja por historia (formulario F11). La hoja de H1 tiene la forma quién, qué y para qué, dice de qué ficha y de qué entrevista sale, y apunta a sus criterios y a sus reglas por número: eso es la trazabilidad. En la hoja completa: «Sale de: ficha de requisito n.º 2 (hoja 22); hoja 8 (entrevista 2, administración)» y «Reglas: R1, R2, R3 y R6 (§1.5)»; las reglas se escriben en el paso siguiente, AN5. En el repositorio, todo lo de AN1 a AN3 sigue igual; cambian el índice, con el estado de las fichas, y las preguntas abiertas.

## AN5 Reglas del negocio

### 31. AN5 · Reglas de negocio

![AR-F05 · §1.5 · Diagrama 9](capturas/31-f5.png)

*AR-F05 · §1.5 · Diagrama 9*

Quinto paso: las reglas. Se juntan las frases que valen siempre, salidas de los criterios y de las entrevistas, y cada una se escribe como enunciado, no como instrucción: «el DNI tiene 7 u 8 dígitos», y no «si tiene menos de 7, mostrar un error»; la lámina de la regla con enunciado propio lo muestra. Para cada regla se anota de dónde sale, quién la fija, para quién vale y cada cuánto cambia. El producto es una lista numerada: las historias la nombran por número y el capítulo 3 decide dónde vive cada regla.

### 32. La regla tiene enunciado propio

![AR-S12 · §1.5](capturas/32-s12.png)

*AR-S12 · §1.5*

Una regla es algo que el negocio sostiene siempre, y conviene escribirla como enunciado y no como instrucción: «el DNI tiene 7 u 8 dígitos» en lugar de «si tiene menos de 7, mostrar un error». Escrita aparte, R2 vale para la carga y para la modificación; si viviera dentro del procedimiento de carga, la modificación podría saltearla.

### 33. Cada regla dice de dónde sale, quién la fija y cuándo cambia

![AR-R05 · Anexo D](capturas/33-p5.png)

*AR-R05 · Anexo D*

Las reglas viven en una sola hoja, 05-reglas.md (formulario F12), cada una con su número. RF2 muestra lo que se anota de cada regla: de dónde sale, quién la fija, para quién vale, en qué historia aparece y cada cuánto cambia. RF es la serie de las reglas de los recibos, RF1 a RF6; R1 a R6 son las de los clientes. En la hoja completa, con sus códigos: «Sale de: hoja 3 (entrevista 1, la gerente), parte 5; recibo mayorista D3»; «La fija: la norma del impuesto (D4)»; «Aparece en: el recibo (H8)». En el repositorio, todo lo de AN1 a AN4 sigue igual; cambian el índice y las preguntas abiertas.

## AN6 Requisitos que pesan en la arquitectura

### 34. AN6 · Los requisitos que pesan en la arquitectura

![AR-F06 · §1.6 · Diagrama 10](capturas/34-f6.png)

*AR-F06 · §1.6 · Diagrama 10*

Sexto paso: los requisitos que pesan en la arquitectura. Se buscan en lo ya escrito, las condiciones con números, los criterios de tiempo y volumen y las reglas que cambian seguido, y se completan en una charla con quien mantiene el servidor. Pesan los que obligan a decidir cómo está armado el sistema: volúmenes, tiempos de respuesta, partes que comparten datos, cosas que vienen «más adelante». Cada uno se escribe como escenario medible, en seis partes (la lámina siguiente las muestra), y la hoja dice qué decisión provoca: esas decisiones se toman en los capítulos 3 y 4.

### 35. El criterio que pesa se escribe como escenario de calidad

![AR-S13 · §1.6](capturas/35-s13.png)

*AR-S13 · §1.6*

Un criterio de aceptación con números puede pesar en la arquitectura: es un ASR, un requisito arquitectónicamente significativo (Architecturally Significant Requirement), con un efecto medible sobre la arquitectura y la calidad del sistema. El de la planilla se reescribe como escenario de calidad (quality scenario) en seis partes: quién lo dispara, qué pasa, en qué contexto, qué parte del sistema se ve afectada, qué hace el sistema y cómo se mide. El millón de filas es el caso «si son más» del criterio: más de 50 000. La decisión que provoca, cómo se hacen las tareas largas, queda en el ADR-0002 del capítulo 3 (§3.3).

### 36. Cada requisito que pesa dice qué decisión provoca

![AR-R06 · Anexo D](capturas/36-p6.png)

*AR-R06 · Anexo D*

Los requisitos que pesan en la arquitectura quedan en 06-arquitectura.md (formulario F13). Cada uno dice de dónde sale, su escenario medible y la decisión que provoca: la planilla del mes lleva a decidir cómo se hacen las tareas largas, y las dos aplicaciones, si el portal de los clientes y la herramienta de administración son una aplicación o varias. En la hoja completa, la planilla «Sale de: ficha de requisito n.º 1 (hoja 21); historia H5»; su escenario sigue: con el portal en uso, el portal sigue respondiendo; la decisión se toma después, en un ADR (§3.3), y lo pendiente es la pregunta abierta P5, cuántos clientes hay. Lo pendiente queda anotado con su pregunta abierta: cambian el índice y las preguntas abiertas de números, P5 y P9. Todo lo de AN1 a AN5 sigue igual.

## AN7 Validar con el cliente y, como anticipo de §2.4, del análisis al spec

### 37. AN7 · Validar con el cliente

![AR-F07 · §1.7 · Diagrama 11](capturas/37-f7.png)

*AR-F07 · §1.7 · Diagrama 11*

Séptimo y último paso del análisis: validar. Primero se verifica que cada requisito esté bien formado; después, una reunión con quien usa cada cosa, con ejemplos y no leyendo el documento. Lo aprobado queda en un acta fechada: el baseline. Lo que aparece en la reunión vuelve al paso que corresponde: un pedido nuevo a separar, un ejemplo que no coincide a escribir, una regla discutida a las reglas.

### 38. Verificar, validar, baseline

![AR-S14 · §1.7 · Diagrama 12](capturas/38-s14.png)

*AR-S14 · §1.7 · Diagrama 12*

Dos controles distintos antes del baseline. Verificar es confirmar que el requisito está bien escrito; validar es confirmar con quien lo va a usar que es lo que necesita. Si falta algo, se vuelve a la conversación. Lo aprobado y fechado es el baseline.

### 39. El análisis cierra con lo aprobado, fechado y marcado

![AR-R07 · Anexo D](capturas/39-p7.png)

*AR-R07 · Anexo D*

El análisis cierra con el acta de validación, en 07-validacion (formulario F14). Dice quién vino, qué se revisó y qué se aprobó. Lo que se revisó: el objetivo y el alcance, versión 2 (hoja 18); H1 a H8 con sus ejemplos; la lista de reglas (hoja 30); los requisitos que pesan en la arquitectura (hoja 32). Lo aprobado: el objetivo y el alcance, versión 2; H1, H5 y H8, con sus ejemplos; H2 a H4, H6 y H7 como enunciado (sus criterios se escriben en el refinamiento); reglas R1 a R6 y RF1 a RF6. El baseline, la línea base, es lo aprobado al 27/3: la lista de cada pieza con su hoja, su versión y su nivel. La etiqueta (en git, un tag) analisis-baseline se pone en el mismo cambio guardado que el acta, para volver a él. El pedido nuevo entra como C3 al registro de cambios (hoja 16), no a la línea base; si se aprueba, va al paso 2 como ficha nueva. De las preguntas abiertas, P5 y P9 dicen quién las trae, y P10 y P12 siguen abiertas: se responden antes de las historias que las necesitan. Todo lo de AN1 a AN6 sigue igual; cambian el índice, con el estado de cada pieza, las preguntas abiertas y el registro de cambios.

### 40. El índice es la única línea de tiempo del análisis

![AR-R28 · Anexo D · F2](capturas/40-p8.png)

*AR-R28 · Anexo D · F2*

La carpeta del análisis en el tiempo, del pedido del 2/3 al acta del 27/3. Cada número es una hoja del índice F2. La encuesta Q01 (hoja 11), el registro de cambios del análisis (hoja 16) y el acta con el baseline (hoja 35) son hojas nuevas; el mapa de interesados y el objetivo y el alcance cambian de versión en el mismo archivo, con su historial. El índice es la única línea de tiempo de la carpeta: cada fila dice qué nació ese día. La barra gruesa del eje es la encuesta: se prueba el 6/3 y está abierta del 7/3 al 9/3. Las cajas de los pasos muestran cuánto duró cada uno: AN1, escuchar, es el más largo, del 2/3 al 13/3.

### 41. Al cerrar el análisis, cada paso dejó sus hojas en la carpeta

![AR-R30 · Anexo D](capturas/41-p9.png)

*AR-R30 · Anexo D*

La última foto del capítulo 1: la carpeta del análisis el 27/3, el día de la validación. Comparada con la del 2/3 (AR-R00), cada paso dejó sus hojas en su carpeta: las entrevistas, la observación y la encuesta en 01-escuchar; las fichas de requisito, el camino, las historias, las reglas, los requisitos que pesan en la arquitectura y el acta. El índice creció hasta 35 hojas, cada una con su fecha y su estado. A la derecha, una de esas hojas terminada: la encuesta a los clientes, con su cuestionario y su resultado. El cruce con lo que dijo administración en E02 coincide, así que la propuesta sigue; lo que la encuesta no explica (por qué 5 de 22 no cargarían la dirección) queda como pregunta abierta P12. Las respuestas de cada persona no entran al repositorio. Esta carpeta, aprobada en el acta, es lo que el análisis le entrega al capítulo 2.

### 42. La encuesta no se corrige: el cambio se anota y deja su traza

![AR-R31 · §1.7 · Anexo D](capturas/42-p10.png)

*AR-R31 · §1.7 · Anexo D*

Una encuesta, como una entrevista, registra algo que pasó un día: no se versiona ni se corrige. Si la rehacés, es una hoja nueva. Lo que se deduce de esas hojas sí se versiona: el objetivo y el alcance, las historias, los casos de uso y las reglas. Cada versión nueva dice a cuál reemplaza y qué cambios incorpora, y la anterior queda en la carpeta. El cambio entra siempre por el registro de cambios del análisis, con su número. El ejercicio tiene el caso completo: administración propone en E02 que los clientes carguen su dirección; la encuesta Q01 lo confirma con los clientes; la propuesta queda como C1 en el registro, que nombra la entrevista y, en «Datos», la encuesta; la gerente la aprueba el 11/3; la versión 2 del objetivo y el alcance la incorpora, y C1 vuelve como la historia H7. Hacia atrás se recorre por la línea «Sale de» de cada hoja; hacia adelante, H7 sigue a sus criterios, sus pruebas y su código. Si la encuesta se rehace y da otra cosa, es una hoja nueva, un C nuevo y una versión 2 de la historia: nada se borra y la traza queda.

### 43. El spec no se inventa: absorbe las hojas del análisis

![AR-S19 · §2.4](capturas/43-s19.png)

*AR-S19 · §2.4*

Qué partes del análisis absorbe el spec. Ninguna se inventa: cada sección del spec.md sale de una hoja que la carpeta ya tiene. La historia H1 y su valor, de la hoja 27, van a la historia del spec, con su prioridad. Sus criterios E1 a E4 van a los escenarios Given, When, Then. Las reglas que H1 cita, R1, R2, R3 y R6, van a los requisitos funcionales numerados, FR-001 a FR-004. Las palabras del negocio, del glosario, van a las entidades clave, sin detalles de implementación. Los requisitos que pesan en la arquitectura van a los criterios de éxito medibles; para H1, la hoja 32 no trae ninguno con medida, así que la medida que falta se marca. Las preguntas abiertas que la tocan van a las marcas NEEDS CLARIFICATION; para H1, la hoja 27 dice «ninguna abierta». Lo que no va al spec es el cómo: la tecnología y la arquitectura van al plan, las decisiones a research.md, y las tareas, a tasks.md.

### 44. Cómo llegás al spec de una funcionalidad

![AR-S19b · §2.4](capturas/44-s19b.png)

*AR-S19b · §2.4*

Cómo se llega al spec de una funcionalidad, en cuatro pasos. Primero se elige la funcionalidad: en Scrum + XP, un ítem de la lista, como H1; en el Proceso Unificado, un caso de uso partido en historias. Cada historia de adentro tiene que valer por sí sola: si se implementa sólo esa, tiene que quedar algo que dé valor. Después se juntan sus hojas: la historia y sus criterios, las reglas que cita, las palabras del negocio que nombra, los requisitos que pesan en la arquitectura que la tocan y sus preguntas abiertas. Con eso se llena la plantilla, cada hoja en su sección, sin tecnología. Y lo que falta no se inventa: se marca NEEDS CLARIFICATION y se pregunta, igual que en el análisis; para H1, falta la medida del criterio de éxito, y va marcada. Recién con el spec completo siguen el plan, que trae la tecnología, las tareas y el código. A la derecha, el spec de H1 que resulta, recortado.

## Del negocio al software: los cuatro documentos de la norma

### 45. El mismo pedido, en cuatro niveles: del negocio al software

![AR-S15 · §1.8 · Diagrama 14](capturas/45-s15.png)

*AR-S15 · §1.8 · Diagrama 14*

Cierre del capítulo: el vocabulario de la norma ISO/IEC/IEEE 29148. Cuatro documentos, del negocio al software, y el mismo pedido del ejercicio en cada nivel: facturar a tiempo, la planilla de clientes activos, la exportación con su cola y su aviso, y los campos y cifras que se programan. Cada nivel traza hacia arriba, hasta el problema del negocio: cada requisito apunta al del nivel de arriba que lo justifica. Los cuatro documentos de la norma son Business, Stakeholder, System y Software requirements specification.
