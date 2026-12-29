# Presentación del capítulo 1: de la necesidad al requisito

Las láminas del capítulo 1 del [análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 33 y cuentan dos cosas a la vez:

- **El tema.** Cada paso del análisis, de AN1 a AN7, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (los slices AR-S02 a AR-S15).
- **Cómo evoluciona el proyecto.** Después de cada paso, una lámina muestra el repositorio, con lo nuevo en azul y lo que cambia en ocre, y cómo se ve el documento nuevo: un extracto del formulario lleno del [Anexo D](../Anexo-D-Formularios-Y-Repositorio.md). La primera muestra el proyecto al nacer, y la última del análisis, la carpeta en el tiempo, hoja por hoja.

**Descargas:** [PDF](Presentacion-Capitulo-1.pdf) · [PowerPoint](Presentacion-Capitulo-1.pptx).

**Los demás capítulos:** [capítulo 2](Presentacion-Capitulo-2.md) · [capítulo 3](Presentacion-Capitulo-3.md) · [capítulo 4](Presentacion-Capitulo-4.md) · [capítulo 5](Presentacion-Capitulo-5.md) · y el [póster del conjunto](AR-P00-poster-del-conjunto.jpg).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Presentacion/fuente/`](Presentacion/fuente/). [`Generadores/capturar_presentacion.py`](Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento. El estado y las reglas de las piezas están en el [LEEME](LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 4: la portada, el recorrido completo, el mapa del capítulo y el proyecto al nacer |
| AN1 Escuchar | 5 a 8 |
| AN2 Separar necesidad, solución y requisito | 9 a 13 |
| AN3 Elegir el camino | 14 a 18 |
| AN4 Escribir | 19 a 22 |
| AN5 Reglas del negocio | 23 a 25 |
| AN6 Requisitos que pesan en la arquitectura | 26 a 28 |
| AN7 Validar con el cliente | 29 a 32 |
| Del negocio al software | 33 |

## El recorrido completo, el mapa del capítulo 1 y el proyecto al nacer

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 1](Presentacion/01-portada.png)

*Presentación de los slices del capítulo 1*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 1, el análisis, paso a paso, y muestra cómo crece el proyecto en cada paso.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](Presentacion/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo; las láminas que siguen abren la zona de análisis bloque por bloque.

### 3. Mapa del capítulo 1

![AR-S01 · capítulo 1](Presentacion/03-s01.png)

*AR-S01 · capítulo 1*

El capítulo 1 en siete pasos, de escuchar a validar. Se llega con el encargo de la gerente y se sale con historias, reglas y requisitos validados, listos para el capítulo 2. Cada paso tiene después su lámina de flujo, sus ideas y lo que deja en el proyecto.

### 4. El proyecto al nacer

![AR-R00 · Anexo D](Presentacion/04-p0.png)

*AR-R00 · Anexo D*

El proyecto nace con el pedido, antes de la primera reunión: la portada (F0), la carátula y el índice (F2), el plan (F19) y la preparación de la reunión (F1 y F3). Las plantillas de F0 a F29 se copian al empezar. La carátula guarda el pedido con las palabras de la gerente.

## AN1 Escuchar: el flujo del paso, sus ideas y lo que deja en el proyecto

### 5. AN1 · Escuchar: ¿quién más tiene algo que decir?

![AR-F01 · §1.1 · Diagrama 2](Presentacion/05-f1.png)

*AR-F01 · §1.1 · Diagrama 2*

Primer paso: escuchar. Adentro nacen cuatro productos, en orden: las hojas de entrevista, empezando por quien pidió; el mapa de interesados, que dice a quién escuchar después; cómo trabaja hoy la organización; y el objetivo y alcance preliminar. Si en un paso posterior falta un dato, se vuelve acá a repreguntar.

### 6. Los jugadores en la cancha

![AR-S02 · §1.1](Presentacion/06-s02.png)

*AR-S02 · §1.1*

Antes de escribir requisitos hay que saber quién tiene algo en juego. En el ejercicio: la gerente que contrató, administración y contabilidad, los clientes que van a pedir, quien mantiene el servidor y el equipo. El operador es el caso dudoso: no estuvo en la reunión.

### 7. Meta, objetivo y alcance

![AR-S03 · §1.1](Presentacion/07-s03.png)

*AR-S03 · §1.1*

Tres niveles que no hay que mezclar. La meta es cualitativa. El objetivo dice qué, cómo se mide, quién y para cuándo; las cinco letras de Doran son la guía para revisarlo. El alcance separa lo que se va a hacer de lo que se nombró pero no es para ahora.

### 8. El proyecto después de escuchar

![AR-R01 · Anexo D](Presentacion/08-p1.png)

*AR-R01 · Anexo D*

Escuchar es el paso que más hojas deja. Una por entrevista u observación (F4), el mapa de interesados, el inventario de documentos, las preguntas abiertas, cómo trabaja la organización, el objetivo y el alcance con sus cambios, y la hoja de cierre. La encuesta a los clientes (Q01, F29) va después de las entrevistas. El mapa llega a su versión 3 y el objetivo y el alcance a la 2, en el mismo archivo y con su historial, y el registro de cambios del análisis queda en la raíz de la carpeta. La hoja de la gerente guarda sus palabras textuales y las preguntas que quedaron abiertas.

## AN2 Separar necesidad, solución y requisito

### 9. AN2 · Necesidad, solución y requisito

![AR-F02 · §1.2 · Diagrama 3](Presentacion/09-f2.png)

*AR-F02 · §1.2 · Diagrama 3*

Segundo paso: separar. Cada pedido se abre en dos: la necesidad, el para qué, y la solución que imaginó el cliente, que se anota aparte. La necesidad se traduce a las palabras del sistema y termina en un requisito con sus condiciones. El producto es una ficha por pedido; si falta el para qué o un número, se vuelve a escuchar.

### 10. La necesidad no es el artefacto

![AR-S04 · §1.2](Presentacion/10-s04.png)

*AR-S04 · §1.2*

El caso del Excel en tres preguntas. «¿De qué se trata?» trae el pedido con la solución que imagina el cliente. «¿Para qué?» llega a la necesidad: facturar cada mes sin errores. «¿Qué campos, con qué formato, cuántos registros?» llega al requisito. Las tres preguntas no compiten: se suman.

### 11. Definir es acotar

![AR-S05 · §1.2](Presentacion/11-s05.png)

*AR-S05 · §1.2*

Una analogía con la matemática: una división vale si el divisor no es cero. Un requisito vale dentro de su condición: la planilla en segundo plano vale si son más de 50 000 filas. Fuera de la condición el sistema igual hace algo, y si nadie lo escribió, queda librado al azar.

### 12. Un deseo no es un requisito

![AR-S06 · §1.2](Presentacion/12-s06.png)

*AR-S06 · §1.2*

«Que no sea lento» es un deseo: le falta la cifra. El requisito dice hasta cuántas filas, en cuánto tiempo y qué pasa si son más. Lo que no se puede validar es sólo un deseo. Abajo, la plantilla con la que se escribe cada requisito: necesidad, requisito, condiciones, limitaciones y medida.

### 13. El proyecto después de separar

![AR-R02 · Anexo D](Presentacion/13-p2.png)

*AR-R02 · Anexo D*

Separar deja una carpeta nueva, 02-requisitos, con una ficha por pedido. La ficha del Excel muestra la separación: el pedido con sus palabras, la necesidad, la solución pedida aparte, y el requisito con sus condiciones, sus limitaciones y su medida.

## AN3 Elegir el camino

### 14. AN3 · Elegir el camino

![AR-F03 · §1.3 · Diagrama 4](Presentacion/14-f3.png)

*AR-F03 · §1.3 · Diagrama 4*

Tercer paso: elegir el camino. Se parte de tres datos: cada cuánto revisa el cliente, qué tan cerrado está el acuerdo y qué sabe hacer el equipo. Con ellos se elige entre los caminos posibles y se deja una hoja de decisión con su porqué y con lo que la haría cambiar. Si cambia lo que la sostenía, se vuelve a decidir.

### 15. Dónde estás: actividades y caminos

![AR-S07 · §1.3](Presentacion/15-s07.png)

*AR-S07 · §1.3*

Las actividades son las mismas en cualquier camino; lo que cambia es cuándo y cómo se hacen. En la cascada los requisitos van todos al principio; en el Proceso Unificado pesan en las primeras fases; en Scrum + XP son historias con criterios. La tabla se lee por filas: estás en el análisis, sigas el camino que sigas.

### 16. Cómo se estructura lo ágil

![AR-S08 · §1.3 · Diagrama 6](Presentacion/16-s08.png)

*AR-S08 · §1.3 · Diagrama 6*

El Manifiesto Ágil da los valores; debajo hay dos marcos distintos: Scrum, que organiza el trabajo, y XP, que dice cómo se construye. Las historias vienen de la planificación de XP; Scrum tiene artefactos pero no dice cómo escribir los ítems. TDD viene de probar, y BDD llegó después, en 2006. Opinión del documento: el ADR no aparece porque es de arquitectura.

### 17. Cuándo se plantean los requisitos

![AR-S09 · §1.3 · Diagrama 7](Presentacion/17-s09.png)

*AR-S09 · §1.3 · Diagrama 7*

El mismo requisito vive distinto en cada camino. En la cascada se escribe entero al principio y se confirma al final. En el Proceso Unificado la unidad es el caso de uso, que se detalla de fase en fase. En lo ágil la unidad es la historia: está en el backlog desde el principio, se refina justo antes de construirla y se aclara conversando. Si los requisitos cambian, cada camino vuelve atrás a su manera.

### 18. El proyecto después de elegir el camino

![AR-R03 · Anexo D](Presentacion/18-p3.png)

*AR-R03 · Anexo D*

Elegir el camino deja una sola hoja, 03-camino.md, pero decide cómo se escribe todo lo que sigue. La decisión del ejercicio es Scrum + XP, con su porqué, sus consecuencias y lo que la haría cambiar.

## AN4 Escribir historias con criterios

### 19. AN4 · Escribir los requisitos

![AR-F04 · §1.4 · Diagrama 8](Presentacion/19-f4.png)

*AR-F04 · §1.4 · Diagrama 8*

Cuarto paso: escribir. Con las fichas y el camino elegido se arma una sesión de ejemplos con quien sabe del tema. De ahí salen las historias y sus criterios de aceptación, ejemplos con números, que se juntan en una hoja por historia. La sesión también alimenta otros pasos: las frases que valen siempre van a las reglas, los tiempos y volúmenes a la arquitectura, y las tarjetas rojas a las preguntas abiertas.

### 20. Historia, criterios y caso de uso

![AR-S10 · §1.4](Presentacion/20-s10.png)

*AR-S10 · §1.4*

Los tres aspectos de una historia, según Jeffries: la tarjeta, la conversación y la confirmación. La tarjeta H1 dice quién, qué y para qué; la conversación la aclara; la confirmación son los criterios E1 a E4, escritos como Dado, Cuando, Entonces. Si el camino fuera el Proceso Unificado, lo mismo se escribiría como el caso de uso CU-01.

### 21. Example Mapping: el caso del Excel

![AR-S11 · §1.4](Presentacion/21-s11.png)

*AR-S11 · §1.4*

Example Mapping, la técnica de Wynne, sobre la historia de la planilla. Cada color es un tipo de tarjeta: la historia en amarillo, la regla en azul, los ejemplos en verde y las preguntas en rojo. La mesa misma informa: muchas rojas dicen que falta aprender; muchas azules, que la historia es grande.

### 22. El proyecto después de escribir

![AR-R04 · Anexo D](Presentacion/22-p4.png)

*AR-R04 · Anexo D*

Escribir deja la carpeta 04-historias, con una hoja por historia. La hoja de H1 tiene la forma quién, qué y para qué, dice de qué ficha y de qué entrevista sale, y apunta a sus criterios y a sus reglas por número.

## AN5 Reglas del negocio

### 23. AN5 · Reglas de negocio

![AR-F05 · §1.5 · Diagrama 9](Presentacion/23-f5.png)

*AR-F05 · §1.5 · Diagrama 9*

Quinto paso: las reglas. Se juntan las frases que valen siempre, salidas de los criterios y de las entrevistas, y cada una se escribe como enunciado, no como instrucción. Para cada regla se anota de dónde sale, quién la fija, para quién vale y cada cuánto cambia. El producto es una lista numerada: las historias la nombran por número y el capítulo 3 decide dónde vive cada regla.

### 24. La regla tiene enunciado propio

![AR-S12 · §1.5](Presentacion/24-s12.png)

*AR-S12 · §1.5*

Una regla es algo que el negocio sostiene siempre, y conviene escribirla como enunciado y no como instrucción: «el DNI tiene 7 u 8 dígitos» en lugar de «si tiene menos de 7, mostrar un error». Escrita aparte, R2 vale para la carga y para la modificación; si viviera dentro del procedimiento de carga, la modificación podría saltearla.

### 25. El proyecto después de las reglas

![AR-R05 · Anexo D](Presentacion/25-p5.png)

*AR-R05 · Anexo D*

Las reglas viven en una sola hoja, 05-reglas.md, cada una con su número. RF2 muestra lo que se anota de cada regla: de dónde sale, quién la fija, para quién vale, en qué historia aparece y cada cuánto cambia.

## AN6 Requisitos que pesan en la arquitectura

### 26. AN6 · Los requisitos que pesan en la arquitectura

![AR-F06 · §1.6 · Diagrama 10](Presentacion/26-f6.png)

*AR-F06 · §1.6 · Diagrama 10*

Sexto paso: los requisitos que pesan en la arquitectura. Se buscan en lo ya escrito, las condiciones con números, los criterios de tiempo y volumen y las reglas que cambian seguido, y se completan en una charla con quien mantiene el servidor. Cada uno se escribe como escenario medible, en seis partes, y la hoja dice qué decisión provoca: esas decisiones se toman en los capítulos 3 y 4.

### 27. Del criterio al quality scenario

![AR-S13 · §1.6](Presentacion/27-s13.png)

*AR-S13 · §1.6*

Un criterio de aceptación con números puede pesar en la arquitectura: es un ASR. El de la planilla se reescribe como escenario de calidad en seis partes: quién lo dispara, qué pide, en qué situación, sobre qué parte, qué responde el sistema y cómo se mide. La decisión que provoca, cómo se hacen las tareas largas, queda en el ADR-0002 del capítulo 3.

### 28. El proyecto después de los requisitos que pesan

![AR-R06 · Anexo D](Presentacion/28-p6.png)

*AR-R06 · Anexo D*

Los requisitos que pesan en la arquitectura quedan en 06-arquitectura.md. Cada uno dice de dónde sale, su escenario medible y la decisión que provoca: la planilla del mes lleva a decidir cómo se hacen las tareas largas, y las dos aplicaciones, si son una o varias. Lo pendiente queda anotado con su pregunta abierta: cambian el índice y las preguntas abiertas de números, P5 y P9.

## AN7 Validar con el cliente

### 29. AN7 · Validar con el cliente

![AR-F07 · §1.7 · Diagrama 11](Presentacion/29-f7.png)

*AR-F07 · §1.7 · Diagrama 11*

Séptimo y último paso del análisis: validar. Primero se verifica que cada requisito esté bien formado; después, una reunión con quien usa cada cosa, con ejemplos y no leyendo el documento. Lo aprobado queda en un acta fechada: el baseline. Lo que aparece en la reunión vuelve al paso que corresponde: un pedido nuevo a separar, un ejemplo que no coincide a escribir, una regla discutida a las reglas.

### 30. Verificar, validar, baseline

![AR-S14 · §1.7 · Diagrama 12](Presentacion/30-s14.png)

*AR-S14 · §1.7 · Diagrama 12*

Dos controles distintos antes del baseline. Verificar es confirmar que el requisito está bien escrito; validar es confirmar con quien lo va a usar que es lo que necesita. Si falta algo, se vuelve a la conversación. Lo aprobado y fechado es el baseline.

### 31. El proyecto al terminar el análisis

![AR-R07 · Anexo D](Presentacion/31-p7.png)

*AR-R07 · Anexo D*

El análisis cierra con el acta de validación, en 07-validacion. Dice quién vino, qué se revisó y qué se aprobó, ahora también el objetivo y el alcance en su versión 2. El pedido nuevo entra como C3 al registro de cambios. De las preguntas abiertas, P5 y P9 dicen quién las trae, y P10 y P12 siguen abiertas: se responden antes de las historias que las necesitan. El baseline es la lista de cada pieza con su hoja y su versión, y la etiqueta analisis-baseline se pone en el mismo cambio guardado que el acta.

### 32. El análisis en el tiempo

![AR-R28 · Anexo D · F2](Presentacion/32-p8.png)

*AR-R28 · Anexo D · F2*

La carpeta del análisis en el tiempo, del pedido del 2/3 al acta del 27/3. Cada número es una hoja del índice F2. La encuesta Q01 (hoja 11), el registro de cambios del análisis (hoja 16) y el acta con el baseline (hoja 35) son hojas nuevas; el mapa de interesados y el objetivo y el alcance cambian de versión en el mismo archivo, con su historial. El índice es la única línea de tiempo de la carpeta.

## Del negocio al software: los cuatro documentos de la norma

### 33. Del negocio al software

![AR-S15 · §1.8 · Diagrama 14](Presentacion/33-s15.png)

*AR-S15 · §1.8 · Diagrama 14*

Cierre del capítulo: el vocabulario de la norma ISO/IEC/IEEE 29148. Cuatro documentos, del negocio al software, y el mismo pedido del ejercicio en cada nivel: facturar a tiempo, la planilla de clientes activos, la exportación con su cola y su aviso, y los campos y cifras que se programan. Cada nivel traza hacia arriba, hasta el problema del negocio.
