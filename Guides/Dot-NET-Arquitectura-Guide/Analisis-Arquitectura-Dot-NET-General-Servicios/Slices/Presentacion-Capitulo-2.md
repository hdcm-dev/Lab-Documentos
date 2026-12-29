# Presentación del capítulo 2: del *backlog* al incremento

Las láminas del capítulo 2 del [análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 19 y cuentan dos cosas a la vez:

- **El tema.** Cada paso del proceso, PL1, PL2, y EN1 y EN2, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento (Diagramas 15 a 17), con la cadena del proceso a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (AR-S21 a AR-S24 y AR-S27). Los dos caminos alternativos, Spec Kit (§2.4) y el Proceso Unificado (§2.5), van como ideas (AR-S25, AR-S26 y AR-S28).
- **Cómo evoluciona el proyecto.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve el documento nuevo: un extracto del formulario lleno del [Anexo D](../Anexo-D-Formularios-Y-Repositorio.md), de F21 a F23. La carpeta del análisis aparece resumida y la del proceso, `docs/proceso/`, crece. Otra lámina muestra lo que agrega Spec Kit si se elige el camino del *spec*.

**Descargas:** [PDF](Presentacion-Capitulo-2.pdf) · [PowerPoint](Presentacion-Capitulo-2.pptx).

**Cómo se hizo.** Igual que la [presentación del capítulo 1](Presentacion.md): las láminas se diseñaron con la herramienta de presentaciones de Claude, con el mismo estilo. Su fuente, una página HTML por lámina, está en [`Presentacion-Capitulo-2/fuente/`](Presentacion-Capitulo-2/fuente/). [`Generadores/capturar_presentacion.py`](Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento. El estado y las reglas de las piezas están en el [LEEME](LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| PL1 La lista de trabajo | 4 a 7 |
| PL2 El ciclo de trabajo | 8 a 11 |
| EN1 y EN2 Entregar y revisar | 12 a 14 |
| La bifurcación del *spec*: GitHub Spec Kit | 15 a 17 |
| La bifurcación del Proceso Unificado | 18 |
| Qué entregás al capítulo 3 | 19 |

## El recorrido completo y el mapa del capítulo 2

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 2](Presentacion-Capitulo-2/01-portada.png)

*Presentación de los slices del capítulo 2*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 2, el proceso: armar la lista de trabajo, planificar el ciclo, y entregar y revisar lo construido. Muestra también cómo crece el proyecto en cada paso.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](Presentacion-Capitulo-2/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo; las láminas que siguen abren la zona de proceso, paso por paso.

### 3. Mapa del capítulo 2

![AR-S20 · capítulo 2](Presentacion-Capitulo-2/03-s20.png)

*AR-S20 · capítulo 2*

El capítulo 2 en sus pasos: la lista de trabajo (PL1), el ciclo de trabajo (PL2), y entregar y revisar (EN1 y EN2); y dos caminos alternativos, Spec Kit y el Proceso Unificado. Se llega con la carpeta del análisis y lo aprobado el 27/3, y se sale con un Product Backlog ordenado, el primer sprint planteado y la Definition of Done. En este tramo cambiás de sombrero: organizás el trabajo con el equipo y con quien ordena la lista, que en el ejercicio es la gerente.

## PL1 La lista de trabajo: el flujo del paso, sus ideas y lo que deja en el proyecto

### 4. PL1 · La lista de trabajo, una sola y ordenada

![AR-F08 · §2.1 · Diagrama 15](Presentacion-Capitulo-2/04-f08.png)

*AR-F08 · §2.1 · Diagrama 15*

Primer paso del proceso: la lista de trabajo. Se parte del acta de validación del capítulo 1: un ítem por cada historia aprobada, más los ítems técnicos que hacen falta, que salen de los requisitos que pesan en la arquitectura y de los ADR. La lista se ordena con quien decide, el Product Owner, y se refinan los ítems del tope. Lo que deja es la lista ordenada, con el objetivo del producto; cada revisión la ajusta, y una historia que no se entiende vuelve al análisis.

### 5. Un solo backlog, funcional y técnico

![AR-S21 · §2.1](Presentacion-Capitulo-2/05-s21.png)

*AR-S21 · §2.1*

El flujo que uno imagina al empezar: las historias, después los ADR, un backlog funcional y otro técnico, y los sprints armados juntando lo técnico. La intuición de fondo es correcta: lo técnico existe para hacer posible lo funcional. Lo que se ajusta es la forma: hay un solo Product Backlog, con ítems funcionales y técnicos, que ordena el Product Owner, y el desglose técnico de cada ítem va en el Sprint Backlog.

### 6. El requisito derivado

![AR-S27 · §2.1](Presentacion-Capitulo-2/06-s27.png)

*AR-S27 · §2.1*

¿Lo funcional da origen a lo técnico? En parte. Sí para los requisitos derivados, que según ISO/IEC/IEEE 29148 se deducen al reunir y organizar los requisitos en una solución particular del sistema: la cola de trabajos sale de la solución elegida. No para la calidad y las restricciones, que traen los interesados: que el portal no se caiga, que el archivo sea .xlsx. Por eso cada ítem técnico tiene el requisito que lo pide.

### 7. El proyecto después de ordenar la lista

![AR-R08 · Anexo D · Diagrama 47](Presentacion-Capitulo-2/07-r08.png)

*AR-R08 · Anexo D · Diagrama 47*

Ordenar la lista abre una carpeta nueva, docs/proceso, al lado de la del análisis, que al 27/3 tiene treinta y cinco hojas. La primera hoja del proceso es la lista de trabajo, versión 1, del 30/3: la ordenó la gerente, con el objetivo del producto arriba. Las historias y el ítem técnico T1 están en la misma lista.

## PL2 El ciclo de trabajo

### 8. PL2 · El ciclo de trabajo

![AR-F09 · §2.2 · Diagrama 16](Presentacion-Capitulo-2/08-f09.png)

*AR-F09 · §2.2 · Diagrama 16*

Segundo paso: planificar el ciclo. Con la lista ordenada y el tope listo, la planificación responde tres preguntas: por qué, el objetivo del ciclo; qué, los ítems del tope que se pueden terminar; y cómo, cada ítem partido en tareas de un día o menos. Lo que deja es el plan del ciclo con la definición de terminado, que va a la construcción. Cada día el equipo revisa si va hacia el objetivo, y al terminar el ciclo se vuelve a la lista para el siguiente.

### 9. Las tres preguntas de la planificación

![AR-S22 · §2.2](Presentacion-Capitulo-2/09-s22.png)

*AR-S22 · §2.2*

La planificación del sprint responde tres preguntas, en este orden. Por qué: el Product Owner propone cómo puede ganar valor el producto, y de ahí sale el Sprint Goal. Qué: los Developers eligen con él ítems del tope del backlog. Cómo: cada ítem se parte en tareas de un día o menos. El resultado es el Sprint Backlog, un plan de los Developers que se actualiza a medida que aprenden.

### 10. El caso dudoso: un sprint sólo técnico

![AR-S23 · §2.2](Presentacion-Capitulo-2/10-s23.png)

*AR-S23 · §2.2*

El caso dudoso del primer ciclo: primero armar toda la infraestructura y después las historias. No cumple la definición, porque al final no hay un Increment usable que mostrar. La alternativa es una rebanada delgada de H1 que atraviese todas las capas: el esqueleto se construye mientras se construye la carga de un cliente. Ese desglose en tareas, adentro del sprint, es el «backlog técnico» que uno imagina al empezar.

### 11. El proyecto después de planificar el ciclo

![AR-R09 · Anexo D · Diagrama 47](Presentacion-Capitulo-2/11-r09.png)

*AR-R09 · Anexo D · Diagrama 47*

Planificar el ciclo suma la carpeta sprints, con un plan por ciclo. El del ciclo 1, del 31/3, dice el objetivo en una frase, las tareas de H1 y de H4, y la definición de terminado. Las tareas de H1 son el desglose técnico de la historia, de la solución al endpoint y al componente de la herramienta de administración; la definición de terminado vale para todos los ítems.

## EN1 y EN2 Entregar y revisar

### 12. EN1 y EN2 · Entregar y revisar

![AR-F10 · §2.3 · Diagrama 17](Presentacion-Capitulo-2/12-f10.png)

*AR-F10 · §2.3 · Diagrama 17*

Tercer paso, en dos partes: entregar y revisar. Lo construido tiene que ser usable y estar terminado según la definición de terminado; se muestra funcionando a quien lo va a usar, y se decide qué cambia en la lista. Lo que deja es el acta de la revisión, con dos salidas: la lista se ajusta para el ciclo siguiente, o una necesidad nueva vuelve al capítulo 1.

### 13. La revisión ajusta el backlog

![AR-S24 · §2.3](Presentacion-Capitulo-2/13-s24.png)

*AR-S24 · §2.3*

Termina el primer sprint: la gerente ve funcionando la carga de clientes y dice que la planilla de contabilidad es urgente. No es un fracaso del análisis: es el backlog ajustándose; H5 sube al tope y, como su ASR obliga a decidir la cola de trabajos, T1 sube con ella. Si aparece algo que nadie había nombrado, como los recibos del mayorista, es una necesidad nueva y el recorrido vuelve a AN1.

### 14. El proyecto después de la revisión

![AR-R10 · Anexo D · Diagrama 47](Presentacion-Capitulo-2/14-r10.png)

*AR-R10 · Anexo D · Diagrama 47*

La revisión del ciclo 1, el 13/4, suma la carpeta revisiones, con un acta por revisión, y una versión nueva de la lista. El acta dice quién vino, qué se mostró y con qué ejemplos, qué cumple la definición de terminado, qué se dijo, qué cambia en la lista, qué necesidad nueva vuelve al análisis y qué del análisis se tocó: P5 sigue abierta. El ciclo 2 sigue del 14/4 al 27/4.

## La bifurcación del spec: GitHub Spec Kit

### 15. La bifurcación del spec: GitHub Spec Kit

![AR-S28 · §2.4](Presentacion-Capitulo-2/15-s28.png)

*AR-S28 · §2.4*

Otro camino para el mismo tramo, si el equipo trabaja con asistentes de código con IA: el spec-driven development, en el que la especificación es la fuente de la que sale la implementación. GitHub Spec Kit lo lleva a un flujo de comandos: los principios, una vez por proyecto, y por cada funcionalidad especificar, planificar, partir en tareas e implementar, con controles opcionales. El spec dice qué y por qué; la tecnología va al plan.

### 16. No hay que empezar de nuevo

![AR-S25 · §2.4](Presentacion-Capitulo-2/16-s25.png)

*AR-S25 · §2.4*

Llevar el análisis a Spec Kit no obliga a empezar de nuevo: casi todo lo del capítulo 1 tiene su lugar en sus plantillas. La historia y su valor son la User Story con su prioridad; los criterios, los escenarios de aceptación; las reglas, los requisitos funcionales; el ASR, los criterios de éxito. El spec no reemplaza a las historias: las contiene, con otro formato.

### 17. El proyecto si elegís el spec

![AR-R27 · §2.4 · Anexo D](Presentacion-Capitulo-2/17-r27.png)

*AR-R27 · §2.4 · Anexo D*

Si el equipo elige el camino del spec, Spec Kit agrega sus propias carpetas, que crean sus comandos: la constitution, con los principios del proyecto, y una carpeta por funcionalidad, con el spec, el plan, la investigación, el modelo de datos, los contratos y las tareas. El spec.md de H1 dice qué hace la funcionalidad y por qué, sin tecnología. Cada spec.md se escribe con las historias y las fichas de la carpeta del análisis.

## La bifurcación del Proceso Unificado: el plan de iteración

### 18. El plan de iteración del Proceso Unificado

![AR-S26 · §2.5](Presentacion-Capitulo-2/18-s26.png)

*AR-S26 · §2.5*

El otro camino posible para este tramo. En el Proceso Unificado no hay backlog ni sprint: hay fases con hitos e iteraciones planificadas, cada una un miniproyecto que termina en un incremento. En el ejercicio, la iteración 1 de elaboration implementaría CU-01 y el listado, y su hito sería la carga funcionando de punta a punta sobre la arquitectura elegida: la architecture baseline. La diferencia con Scrum está en cuánto se planifica de antemano y en quién decide el orden.

## Qué entregás al capítulo 3

### 19. Qué entregás al capítulo 3

![AR-S29 · capítulo 2](Presentacion-Capitulo-2/19-s29.png)

*AR-S29 · capítulo 2*

Al cerrar el capítulo, la carpeta del proceso queda al lado de la del análisis, con sus hojas numeradas y fechadas: el Product Backlog ordenado con su Product Goal, el Sprint Backlog del primer sprint y la Definition of Done. Si se eligió el camino del spec, se suma el spec.md de H1, listo para el plan. Con eso empieza el capítulo 3, del requisito al código.
