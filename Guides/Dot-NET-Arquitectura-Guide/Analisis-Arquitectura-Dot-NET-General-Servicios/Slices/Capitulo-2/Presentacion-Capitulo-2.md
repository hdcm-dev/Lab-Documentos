# Presentación del capítulo 2: del *backlog* al incremento

Las láminas del capítulo 2 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 19 y cuentan dos cosas a la vez:

- **El tema.** Cada paso del proceso, PL1, PL2, y EN1 y EN2, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento (Diagramas 15 a 17), con la cadena del proceso a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (AR-S21 a AR-S24 y AR-S27). Los dos apartados, el *spec*, que se suma al camino (§2.4), y el otro camino iterativo, el Proceso Unificado (§2.5), van como ideas (AR-S25, AR-S26 y AR-S28).
- **Cómo evoluciona el proyecto.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve el documento nuevo: un extracto del formulario lleno del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md), de F21 a F23. La carpeta del análisis aparece resumida y la del proceso, `docs/proceso/`, crece. Otra lámina muestra lo que agrega Spec Kit si se le suma el *spec* al camino.

**Descargas:** [PDF](Presentacion-Capitulo-2.pdf) · [PowerPoint](Presentacion-Capitulo-2.pptx).

**Cómo se hizo.** Igual que la [presentación del capítulo 1](../Capitulo-1/Presentacion-Capitulo-1.md): las láminas se diseñaron con la herramienta de presentaciones de Claude, con el mismo estilo. Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-2/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-2/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| PL1 La lista de trabajo | 4 a 7 |
| PL2 El ciclo de trabajo | 8 a 11 |
| EN1 y EN2 Entregar y revisar | 12 a 14 |
| El *spec*, sumado al camino: GitHub Spec Kit | 15 a 17 |
| La bifurcación del Proceso Unificado | 18 |
| Qué entregás al capítulo 3 | 19 |

## El recorrido completo y el mapa del capítulo 2

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 2](capturas/01-portada.png)

*Presentación de los slices del capítulo 2*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 2, el proceso: armar la lista de trabajo, planificar el ciclo, y entregar y revisar lo construido. Muestra también cómo crece el proyecto en cada paso.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](capturas/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo; las láminas que siguen abren la zona de proceso, paso por paso.

### 3. Ya no escuchás a la organización: organizás el trabajo

![AR-S20 · capítulo 2](capturas/03-s20.png)

*AR-S20 · capítulo 2*

En este tramo del viaje cambiás de sombrero: ya no escuchás a la organización, organizás el trabajo con el equipo, junto con quien ordena la lista de trabajo, el Product Owner; en el ejercicio, la gerente. Ella decide el orden, y vos la ayudás a decidir, explicando qué hace falta y por qué. El capítulo 2 en sus pasos: la lista de trabajo (PL1, por planificación), el ciclo de trabajo (PL2), y entregar y revisar (EN1 y EN2, por entrega); y dos apartados: el spec, que se suma al camino (§2.4), y el otro camino iterativo, el Proceso Unificado (§2.5). Se llega con la carpeta del análisis: el acta de validación con lo aprobado y fechado, el baseline del 27/3. Se sale con la lista de trabajo (Product Backlog) ordenada, el primer ciclo (sprint) planteado y la definición de terminado (Definition of Done): cada nombre en castellano, con su término de Scrum entre paréntesis.

## PL1 La lista de trabajo: el flujo del paso, sus ideas y lo que deja en el proyecto

### 4. PL1 · La lista de trabajo, una sola y ordenada

![AR-F08 · §2.1 · Diagrama 15](capturas/04-f08.png)

*AR-F08 · §2.1 · Diagrama 15*

Primer paso del proceso: la lista de trabajo. Se parte de lo aprobado en el capítulo 1, el acta de validación con el baseline del 27/3: un ítem por cada historia aprobada, más los ítems técnicos que hacen falta. Esos ítems técnicos salen de los requisitos que pesan en la arquitectura (los ASR, requisitos arquitectónicamente significativos, de §1.6) y de los ADR, los registros de las decisiones de arquitectura (§3.3). La lista se ordena con quien decide, el Product Owner, y se refinan los ítems del tope: detalle, orden y tamaño. Lo que deja es la lista ordenada, con la meta del producto. La lista no se cierra nunca: una historia que no se entiende vuelve al análisis (la línea punteada), y cada revisión, en EN2, la ajusta y vuelve a ordenarla; esa vuelta se ve en la lámina de entregar y revisar.

### 5. Hay un solo backlog, con ítems funcionales y técnicos

![AR-S21 · §2.1](capturas/05-s21.png)

*AR-S21 · §2.1*

El flujo que uno imagina al empezar: las historias, después los ADR, un backlog funcional a partir de las historias y uno técnico a partir de los ADR, y los sprints armados juntando lo técnico. La intuición de fondo es correcta: lo técnico existe para hacer posible lo funcional. Lo que se ajusta es la forma: hay un solo Product Backlog, con ítems funcionales y técnicos, que ordena el Product Owner, y el desglose técnico de cada ítem va en el Sprint Backlog. Los otros ajustes del planteo: las historias también traen criterios de calidad, y de ahí salen los ASR, los requisitos que pesan en la arquitectura (§1.6); los ADR no se escriben todos al principio: los que fijan la estructura van al empezar el primer ciclo, antes de la primera línea de código, y los demás a medida que aparecen (§3.3); y el sprint se arma con un objetivo, y cada uno entrega algo usable (§2.2), que desarrollan las láminas del ciclo de trabajo, PL2. En el dibujo, H es una historia y T un ítem técnico, en el orden de la lista del ejercicio.

### 6. Cada ítem técnico tiene el requisito que lo pide

![AR-S27 · §2.1](capturas/06-s27.png)

*AR-S27 · §2.1*

¿Lo funcional da origen a lo técnico? En parte. Sí para los requisitos derivados: ISO/IEC/IEEE 29148 llama derived requirement al que se deduce «al reunir y organizar los requisitos en una configuración y una solución particulares del sistema»; la cola de trabajos (T1) es eso: sale de la solución elegida. No para la calidad y las restricciones (las constraints): no se deducen de los funcionales, las traen los interesados (los stakeholders); una constraint es «impuesta desde afuera». El operador (el operator) pide que el portal no se caiga; contabilidad, que el archivo sea .xlsx. Los dos caminos terminan en lo mismo: cada ítem técnico de la lista tiene el requisito que lo pide, y si no hay requisito que lo pida, no va.

### 7. Ordenar la lista abre docs/proceso/backlog.md

![AR-R08 · Anexo D · Diagrama 47](capturas/07-r08.png)

*AR-R08 · Anexo D · Diagrama 47*

Ordenar la lista abre una carpeta nueva, docs/proceso, al lado de la del análisis, que al 27/3 tiene treinta y cinco hojas; además del análisis, docs/ tiene las plantillas, los formularios F0 a F29. La primera hoja del proceso es la lista de trabajo, versión 1, la hoja 36 del 30/3, hecha con el formulario F21: la ordenó la gerente, que cumple el papel del Product Owner, con la meta del producto arriba: que la distribuidora deje de perder días con las planillas: pedidos por internet y la facturación del mes sin carga a mano. El orden: H1 Cargar un cliente nuevo, H4 Ver la lista de clientes, H6 Indicar si el cliente es minorista o mayorista, H8 El recibo de cada venta, con su impuesto, y H5 La planilla de fin de mes para contabilidad. Las historias y el ítem técnico T1, la cola de trabajos para exportaciones grandes, están en la misma lista: T1 va en el sexto lugar. Después de T1 siguen H2 Modificar los datos de un cliente, H3 Dar de baja a un cliente y H7 El cliente carga la dirección de su comercio.

## PL2 El ciclo de trabajo

### 8. PL2 · Planificar el ciclo: por qué, qué y cómo

![AR-F09 · §2.2 · Diagrama 16](capturas/08-f09.png)

*AR-F09 · §2.2 · Diagrama 16*

Segundo paso: planificar el ciclo. Con la lista ordenada y el tope listo, la planificación responde tres preguntas: por qué, el objetivo del ciclo (el Sprint Goal); qué, los ítems del tope que se pueden terminar; y cómo, cada ítem partido en tareas de un día o menos. Lo que deja es el plan del ciclo (el Sprint Backlog) con la definición de terminado, que va a la construcción, en los capítulos 3 a 5. Cada día el equipo revisa si va hacia el objetivo y ajusta el plan: es la Daily Scrum. Al terminar el ciclo, después de mostrar lo construido, se vuelve a la lista para planificar el siguiente. La lámina que sigue desarrolla las tres preguntas.

### 9. Las tres preguntas de la planificación

![AR-S22 · §2.2](capturas/09-s22.png)

*AR-S22 · §2.2*

La planificación del sprint responde tres preguntas, en este orden. Por qué: el Product Owner propone cómo puede ganar valor el producto, y de ahí sale el Sprint Goal. Qué: los Developers eligen con él ítems del tope del backlog. Cómo: cada ítem se parte en tareas de un día o menos; por ejemplo, H1 se parte en siete tareas, de crear la solución al componente de la herramienta de administración. El resultado es el Sprint Backlog, un plan de los Developers que se actualiza a medida que aprenden.

### 10. Un sprint sólo técnico no entrega nada; una rebanada, sí

![AR-S23 · §2.2](capturas/10-s23.png)

*AR-S23 · §2.2*

El caso dudoso del primer ciclo: primero armar toda la infraestructura y después las historias. No cumple la definición, porque al final no hay un Increment usable que mostrar; la guía de Scrum lo dice así: «para dar valor, el Increment tiene que ser usable.» La alternativa es una rebanada delgada de H1 que atraviese todas las capas: el esqueleto se construye mientras se construye la carga de un cliente. Las tareas de H1 en cada capa son: la entidad Cliente con R1 y R2; la carga de un cliente (CargarCliente) con R3, y el acceso a los clientes, con la estructura que fije el ADR-0001; el repositorio con EF Core e índice único por DNI (§3.6), y su migración (capítulo 5); el endpoint POST /api/v1/clientes, sólo para administración (R6); y el componente Clientes.razor, para cargar y listar clientes. Ese desglose en tareas, adentro del sprint, es el «backlog técnico» que uno imagina al empezar.

### 11. Planificar suma sprints/: ahí vive el desglose técnico

![AR-R09 · Anexo D · Diagrama 47](capturas/11-r09.png)

*AR-R09 · Anexo D · Diagrama 47*

Planificar el ciclo suma la carpeta sprints, con un plan por ciclo. El del ciclo 1, la hoja 37 del 31/3, hecha con el formulario F22, dice el objetivo en una frase, las tareas de H1 y de H4, y la definición de terminado. Las tareas de H1 son el desglose técnico de la historia, de la solución al endpoint y al componente de la herramienta de administración; completas: crear la solución con los proyectos que fije el ADR-0001 (§3.3 y §3.4); las pruebas de E1 a E4, que fallan (§3.6); la entidad Cliente con R1 y R2; la carga de un cliente (CargarCliente) con R3, y el acceso a los clientes, con la estructura que fije el ADR-0001; el repositorio con EF Core e índice único por DNI (§3.6), y su migración (capítulo 5); el endpoint POST /api/v1/clientes, sólo para administración (R6); y el componente Clientes.razor, para cargar y listar clientes. Las de H4: el caso de uso ListarClientes y su prueba, y el endpoint GET /api/v1/clientes. La definición de terminado vale para todos los ítems: los criterios de la historia son pruebas automáticas y pasan; el código está integrado en la rama principal y compila; la migración se aplica sobre una base vacía sin errores; y el Product Owner vio la historia funcionando.

## EN1 y EN2 Entregar y revisar

### 12. EN1 y EN2 · Mostrar lo terminado y decidir qué cambia

![AR-F10 · §2.3 · Diagrama 17](capturas/12-f10.png)

*AR-F10 · §2.3 · Diagrama 17*

Tercer paso, en dos partes: entregar y revisar. Lo construido tiene que ser usable y estar terminado según la definición de terminado; se muestra funcionando a quien lo va a usar, y se decide qué cambia en la lista. No se muestran diagramas ni tablas creadas: se muestra algo que anda. Lo que deja es el acta de la revisión, con dos salidas: la lista se ajusta para el ciclo siguiente, en PL1, o una necesidad nueva vuelve al capítulo 1, paso 1.

### 13. La revisión ajusta el backlog

![AR-S24 · §2.3](capturas/13-s24.png)

*AR-S24 · §2.3*

Termina el primer sprint: la gerente ve funcionando la carga de clientes y dice que la planilla de contabilidad es urgente, porque el cierre se adelantó. No es un fracaso del análisis: es el backlog ajustándose, y para eso está la revisión. H5, la planilla de fin de mes, sube al primer lugar de la lista, y con ella el ítem técnico T1, la cola de trabajos: como el ASR de H5, el requisito que pesa en la arquitectura, obliga a decidir la cola de trabajos, T1 sube con ella. Queda la lista de trabajo, versión 2. Si en la revisión aparece algo que nadie había nombrado, como los recibos del mayorista, es una necesidad nueva y el recorrido vuelve al análisis, al paso AN1 (§1.1).

### 14. La revisión deja un acta y la lista en versión 2

![AR-R10 · Anexo D · Diagrama 47](capturas/14-r10.png)

*AR-R10 · Anexo D · Diagrama 47*

La revisión del ciclo 1, el 13/4, suma la carpeta revisiones, con un acta por revisión, y una versión nueva de la lista: la lista de trabajo, versión 2. El acta es la hoja 40 de la carpeta, hecha con el formulario F23. Dice quién vino (la gerente y administración); qué se mostró y con qué ejemplos (H1, la carga de un cliente, con los ejemplos E1 a E4 y Ana, y H4, la lista); qué cumple la definición de terminado (H1 y H4); qué se dijo, con las palabras textuales, que la hoja marca con [DICHO]; qué cambia en la lista (H5 sube al primer lugar, y con ella T1); qué necesidad nueva vuelve al análisis (los recibos del mayorista); y qué del análisis se tocó: P5 sigue abierta, porque el número del cierre de marzo no llegó y se vuelve a pedir, sin cambios en el mapa versión 3 ni en el objetivo y el alcance versión 2. El ciclo 2 sigue del 14/4 al 27/4.

## El spec, sumado al camino: GitHub Spec Kit

### 15. Con asistentes de IA, el spec puede ser la fuente del código

![AR-S28 · §2.4](capturas/15-s28.png)

*AR-S28 · §2.4*

El spec-driven development, el desarrollo guiado por la especificación, no es otro camino: se suma al camino elegido, una vez por funcionalidad, si el equipo trabaja con asistentes de código con IA. Invierte la relación de siempre: la especificación no se descarta cuando empieza el código, sino que es la fuente de la que sale la implementación. GitHub Spec Kit lo lleva a un flujo de comandos: los principios (/speckit.constitution), una vez por proyecto, y por cada funcionalidad especificar (/speckit.specify), planificar (/speckit.plan), partir en tareas (/speckit.tasks) e implementar (/speckit.implement, y /speckit.converge, que agrega lo que falte construir). Los controles son opcionales: aclarar (/speckit.clarify) antes de planificar, y revisar (/speckit.checklist y /speckit.analyze, la consistencia entre spec, plan y tareas). El spec dice qué y por qué; la tecnología va al plan. Las decisiones de diseño siguen siendo tuyas: van al plan, no al spec.

### 16. El spec contiene las historias: no hay que empezar de nuevo

![AR-S25 · §2.4](capturas/16-s25.png)

*AR-S25 · §2.4*

Llevar el análisis a Spec Kit no obliga a empezar de nuevo: casi todo lo del capítulo 1 tiene su lugar en sus plantillas. La historia y su valor (H1) son la User Story con su prioridad (Priority: P1, con Why this priority); los criterios de aceptación (E1 a E4), los escenarios de aceptación, con Dado, Cuando y Entonces; las reglas del negocio (R1 a R6), los requisitos funcionales (FR-001…, numerados en cada spec; en el de H1, FR-001 a FR-004, sólo las reglas que cita); y las entidades (Cliente, su tipo, Domicilio, ReciboCompra), las entidades clave (Key Entities), sin detalles de implementación. Las demás piezas también tienen su lugar: el ASR de H5, el requisito que pesa en la arquitectura, va a los criterios de éxito medibles (Success Criteria) y, en el plan, a Performance Goals y Constraints; las preguntas rojas de Example Mapping, a las marcas NEEDS CLARIFICATION y al paso /speckit.clarify; la decisión de la cola de trabajos, a la investigación del plan (Decision, Rationale, Alternatives considered), que, en opinión del documento, cumple la función de un ADR; y las tareas del Sprint Backlog, a tasks.md, agrupadas por historia. ¿El spec reemplaza a las historias? No: las contiene, con otro formato.

### 17. Spec Kit suma un spec.md por funcionalidad, sin tecnología

![AR-R27 · §2.4 · Anexo D](capturas/17-r27.png)

*AR-R27 · §2.4 · Anexo D*

Si el equipo le suma el spec al camino, Spec Kit agrega sus propias carpetas, que crean sus comandos: .specify/memory/constitution.md, con los principios del proyecto, y una carpeta por funcionalidad, specs/001-cargar-cliente/, con spec.md, plan.md, research.md (la investigación), data-model.md (el modelo de datos), contracts/, quickstart.md y tasks.md (las tareas). La carpeta docs/ sigue con el análisis y el proceso. El spec.md de H1 dice qué hace la funcionalidad y por qué, sin decir con qué tecnología: eso va al plan. Cada spec.md se escribe con las historias y las fichas de la carpeta del análisis: la historia de usuario es H1 («Como persona de administración, quiero cargar un cliente nuevo con su DNI, nombre, teléfono y email, para que pueda pedir por internet»), y el requisito FR-003 es la regla R3. La hoja completa también trae Why this priority (sin clientes cargados no hay pedidos), Independent Test (cargar a Ana y verla activa), el escenario 1, FR-001 y FR-002, Key Entities (Cliente: DNI, nombre, teléfono, email, activo) y Success Criteria (SC-001: administración carga un cliente en menos de un minuto).

## La bifurcación del Proceso Unificado: el plan de iteración

### 18. Frente a Scrum, cambia cuánto se planifica y quién ordena

![AR-S26 · §2.5](capturas/18-s26.png)

*AR-S26 · §2.5*

El otro camino iterativo para este tramo. En el Proceso Unificado no hay backlog ni sprint: hay fases con hitos, inicio, elaboración, construcción y transición (en inglés, inception, elaboration, construction y transition), e iteraciones planificadas, cada una un miniproyecto que termina en un incremento. En el ejercicio, la iteración 1 de elaboration implementaría CU-01, el caso de uso de la carga de un cliente, y el listado, y su hito sería la carga funcionando de punta a punta sobre la arquitectura elegida: la architecture baseline. La diferencia con Scrum no está en lo que se construye, sino en cuánto se planifica de antemano y en quién decide el orden: el plan del proyecto en el Proceso Unificado; el Product Owner, sprint a sprint, en Scrum. En el repositorio, el backlog y los sprints se reemplazan por plan-de-fases.md y una carpeta iteraciones/, con un plan por iteración.

## Qué entregás al capítulo 3

### 19. Qué entregás al capítulo 3

![AR-S29 · capítulo 2](capturas/19-s29.png)

*AR-S29 · capítulo 2*

Al cerrar el capítulo, la carpeta del proceso queda al lado de la del análisis, con sus hojas numeradas y fechadas: el Product Backlog ordenado con su Product Goal, el Sprint Backlog del primer sprint y la Definition of Done. Si se le sumó el spec al camino, se agrega el spec.md de H1, listo para el plan. Con eso empieza el capítulo 3, del requisito al código.
