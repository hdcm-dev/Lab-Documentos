# Changelog

Cambios relevantes de las guías del repositorio. El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## 2026-12-31 (análisis de arquitectura .NET v0.28: el ejemplo 2 de la migración, sobre un cambio que el ejercicio tiene)

El pendiente 91 venció el 31/12 a las 14:00 sin objeción del PO, y rige la recomendación técnica (opción a).

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **El ejemplo 2 de §5.9 (pendiente 91):**
  - antes pasaba el teléfono de número a texto, pero la entidad `Cliente` del ciclo 1 (§3.6) ya lo tiene como texto, así que ese cambio no podía ocurrir;
  - ahora es el tipo de cliente de H6, que se vuelve obligatorio. La tabla `Clientes` ya tiene datos desde el ciclo 1 y RF6 necesita el tipo para los recibos de H8. Agregar la columna obligatoria de una vez rompe las altas del Admin v1, o rellena un dato falso;
  - va en los tres pasos de [9]:
    - expandir: `AgregarTipoCliente`, con la columna que admite nulos;
    - migrar: los hosts de a uno, y administración indica el tipo de los clientes que ya estaban;
    - contraer: `TipoClienteObligatorio`;
  - mientras haya clientes sin tipo, los recibos de H8 no se habilitan;
  - la fecha sigue en el 10/5 (ciclo 3, hoja 43). No hace falta un cambio nuevo del registro.
- **Lo que lo repite:** la hoja 43 (en el documento y en el Anexo D), la ficha F28 vacía y llena, «Cerrar la persistencia», la tabla de casos difíciles, el repaso y la pregunta 5 del capítulo 5, y las láminas AR-R23 y AR-S59.
- **Tres pasos en todo el documento:** se fueron los «dos tiempos» que quedaban en varias copias. §4.5.1 define contraer también como dejar que la base acepte sólo lo nuevo. El póster AR-P00 dice «tres pasos».
- **El punto de partida y el ejemplo 1 de §5.9** muestran el teléfono como texto, igual que la entidad.
- **La ficha del ejemplo** supone dos aplicaciones sobre la base (esquema A), con el ADR-0004 todavía *proposed*. Va dicho antes de la ficha y rotulado **Opinión**.
- **Versión:**
  - el documento y el Anexo D pasan a la v0.28, y el Perfil suma la decisión D-71;
  - la revisión de comprensión de las láminas suma una nota: sus filas sobre el teléfono son de la versión que se probó;
  - se regeneraron s59 y r23 (pies v0.28), la presentación del capítulo 5 (md, PDF y pptx), AR-S00 a AR-S15, el póster y el PDF del documento.
- **Verificación:**
  - un autor en Opus y dos verificadores, uno del pendiente 91 y otro de regresión, cada uno con su refutador;
  - el verificador del 91 confirmó en la fuente que [9] habla de tres fases: *expand*, *migrate* y *contract*;
  - se confirmaron 7 hallazgos y se aplicaron los que tocan el repo: el orden del paso 2 frente a los recibos de H8, el póster, el supuesto fuera de la ficha, la definición de contraer y una remisión dentro de §5.9. Se descartaron 2.
- **Quedan abiertos, fuera de la decisión:**
  - el ejemplo 1 de §5.9 (el email), que la entidad del ciclo 1 ya trae;
  - el ejemplo de la API de §4.5 y la lámina s43, que también parten de un teléfono numérico.

### Design-Canvas/analisis-dotnet/

#### Cambiado

- **Cuenta B, capítulo 5:**
  - se actualizó en el mismo lugar con la v0.28: se publicaron sólo s59 y r23;
  - después se volvió a listar, y `diferencias` dio «SIN CAMBIOS»;
  - `enlaces.json` anota la versión nueva, y el README lo dice.

## 2026-12-31 (análisis de arquitectura .NET: las presentaciones, subidas a la cuenta B)

Pedido del PO del 30/12, a través de INFRA: subir todo a la cuenta B. La fuente es el repositorio, en la v0.27.

### Design-Canvas/analisis-dotnet/

#### Cambiado

- **`enlaces.json`:** cada una de las seis presentaciones (capítulos 1 a 5 y el póster) suma la cuenta B, con su enlace, su versión y la fecha de subida. Las huellas de `archivos` pasan a ser las de la v0.27: el capítulo 1 tiene ahora 47 archivos (antes 36). La cuenta A queda como estaba.
- **README:** «Las cuentas» dice que la cuenta B tiene las seis presentaciones en la v0.27 y que la copia de la cuenta A, de la v0.24, está atrás hasta que se vuelva a subir.
- **Verificación:** después de subirlas, se listó cada presentación y `design-canvas.py barrido --verificar --cuenta B` dio «SIN CAMBIOS» en las seis: los 164 archivos tienen la misma huella que el repositorio.

## 2026-12-30 (análisis de arquitectura .NET v0.27: el plazo del objetivo lo detecta el análisis, y los remanentes)

El pendiente 90, respondido por el PO el 30/12 (aprueba la opción b). El 91, el ejemplo 2 de la migración, queda para la v0.28.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **El plazo del objetivo (pendiente 90):**
  - la versión 1 del objetivo (4/3) sigue diciendo «desde el cierre de marzo», como lo pidió la gerente;
  - en la entrevista con contabilidad (hoja 13, 9/3), la respuesta a «¿es posible para marzo?» queda escrita: no, con la razón;
  - el registro de cambios suma C3: el plazo pasa al cierre de mayo, aprobado el 11/3 con la versión 2 del objetivo;
  - el aviso por correo, el pedido nuevo del acta, pasa de C3 a C4 en todas sus citas;
  - la versión 2 «incorpora los cambios C1 y C3», y la razón de H5 en la lista del 30/3 nombra el cierre de mayo;
  - así el ejercicio muestra lo que el documento anuncia: un plazo que no se puede cumplir, detectado por el análisis;
  - el porqué del plazo nuevo está en D-70: H5 entra al ciclo 2, que termina el 27/4; el servidor se actualiza los domingos (el 3/5); y el cierre de abril (30/4) queda antes.
- **§3.9:** H1 lleva el mismo nombre en tres lugares (dos carpetas y un archivo). «En una línea» lo dice igual: la carpeta en Application y, en cada host, su archivo. Lo mismo en las láminas s80 y s82.
- **§4.5.3:** *sticky sessions* y *backplane* quedan definidos, con cita textual de [18].
- **Láminas:**
  - p7 y p10 del capítulo 1, con el registro renumerado;
  - en s61 del capítulo 3, la caja «para que pueda pedir por internet» deja el amarillo, que en esa lámina marca la acción y los datos.
- **Póster AR-P00:** sus hojas siguen la numeración del índice F2. `verificar_arp00.py` vuelve a dar 0 fallas (daba 18).
- **Versión:** el documento y el Anexo D pasan a la v0.27, y el Perfil suma la decisión D-70. Se regeneraron las láminas tocadas, AR-S00 a AR-S15, el póster y el PDF del documento.
- **Verificación:** dos verificadores en Opus, uno para el 90 con la línea de tiempo y otro para la regresión, con un refutador cada uno. Confirmaron 5 hallazgos, todos aplicados: la frase de §3.9, la leyenda y la nota de s80, la cabecera v0.27 y lo generado sin regenerar. Descartaron 7.

## 2026-12-30 (análisis de arquitectura .NET v0.26: revisión general de coherencia)

El PO: «suma una revisión general para darle coherencia, si surgen correcciones, evalualas y aplicalas».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Corregido

- **Términos:**
  - «caso de uso» lleva una nota cuando nombra la clase de Application (`CargarCliente`) y no el relato de Jacobson (CU-01);
  - el plan del ciclo 1 ya no lo usa antes del ADR-0001;
  - las dos formas de llegar al código se llaman «entradas» (por historias o por casos de uso), no «caminos»;
  - el camino del ejercicio se llama Scrum + XP en todas partes;
  - la meta del producto (*Product Goal*) deja de traducirse «objetivo»;
  - *Definition of Done* y «definición de terminado» se usan igual;
  - los requisitos que pesan en la arquitectura tienen un solo nombre.
- **Línea de tiempo:**
  - el plan del ciclo 1 no anticipa la estructura que decide el ADR-0001;
  - la encuesta Q01 se prueba el 6/3 y está abierta del 7/3 al 9/3, también en la lámina p8;
  - el aviso por correo (C3) no entra a la lista antes de que la gerente lo apruebe;
  - P11 se lleva al paso 4, sin anticipar una historia que todavía no existe.
- **Numeración y remisiones:**
  - la apertura del capítulo 1 ya no ofrece la «especificación» entre los caminos;
  - los Anexos A y B no remiten a secciones que ya no existen (la «sección 0» y «Del pedido del cliente al requisito»), y sus F0 a F3 dejan de confundirse con los formularios;
  - §1.8 ubica la tabla de reglas en §1.5;
  - el Anexo C apunta el Diagrama 42 a su sección;
  - dos láminas del capítulo 5 dejan de repetir el id de la anterior.
- **Lo agregado el 29 y el 30/12:**
  - la tabla de Spec Kit de §2.4 lleva sólo las reglas de H1 (FR-001 a FR-004: R1, R2, R3 y R6);
  - §2.4 aclara que su «P1» es una prioridad y no una pregunta del análisis, y la tabla de códigos de I.4 suma los de Spec Kit (FR, SC y P);
  - la formalización conserva el actor de E2;
  - §1.7 ya no dice «desde esta versión»;
  - el ejemplo de C1 nombra la hoja de sus datos;
  - los ejemplos de F11 usan los nombres vigentes de H1;
  - la escena de la primera reunión coincide con el mapa de interesados versión 1 (hoja 4) y con la hoja E01.
- **Presentaciones:**
  - el encabezado del capítulo 1 dice 45 láminas, con sus rangos;
  - el mazo pone AR-S18 (§1.4) en AN4, después de H1, y AR-S19 y AR-S19b al final de AN7, como anticipo de §2.4;
  - el capítulo 4 sigue al documento: «Más a fondo» va de §4.1 a §4.8;
  - la lámina AR-R24 muestra la carpeta de las migraciones como ilustrativa;
  - las cinco portadas dicen v0.26;
  - cada encabezado explica que el pie de una lámina dice la versión contra la que se revisó por última vez.
- **Regenerado:**
  - las capturas, el md, el PDF y el PowerPoint de los cinco capítulos (el capítulo 1, completo, por el orden nuevo);
  - AR-S00 a AR-S15;
  - el PDF del documento.
- **Perfil:** la decisión D-69.
- **Verificación:**
  - seis revisores en Opus, uno por mirada, con un refutador cada uno, confirmaron 39 hallazgos (6 «bloquea», 19 «corrige» y 14 «menor») y descartaron 7;
  - un integrador en Fable aplicó 36;
  - un verificador final encontró 6 arreglos incompletos o al revés, y los 3 que faltaban, y se aplicaron todos;
  - verificar_presentacion da 0 fallas; en el capítulo 1 hay un aviso más que antes, por el texto del relato en la escena;
  - verificar_slices da 0 fallas;
  - ci-local queda igual que la base.
- **Queda para la fase 2596:**
  - los pendientes 90 y 91;
  - el póster AR-P00;
  - s80 y s82 del capítulo 3;
  - el color de s61.

## 2026-12-30 (análisis de arquitectura .NET v0.26: el spec se suma a un camino)

La entrada anterior dejó una pregunta para el PO: si el *spec* es un camino más o algo que se suma a un camino. El PO: «si, alinealo como algo que se suma, perfecto».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **El *spec* deja de presentarse como camino.** Los caminos son tres: Scrum + XP, el Proceso Unificado y la cascada. El *spec* con GitHub Spec Kit se suma a uno iterativo, una vez por funcionalidad, y así lo dicen ahora:
  - el mapa maestro (Diagrama 1), que pierde la rama «guiado por especificación», y su texto;
  - la tabla de capítulos de la introducción;
  - el Diagrama 4, el concepto y el Repaso de §1.3, la tabla de cuándo elegir y «¿Y el *spec*?»;
  - la apertura del capítulo 2, que separa «El *spec*, sumado al camino» de «El otro camino iterativo»;
  - §2.4, que pasa a llamarse «El *spec*, sumado al camino: GitHub Spec Kit», con «Más a fondo: el flujo del *spec*», y §2.5, que es «el otro camino iterativo»;
  - «Si le sumaste el *spec*», en lugar de «Si elegiste el *spec*», en «Qué entregás al capítulo 3» y en «El mapa: adónde va cada cosa, por los dos caminos».
- **La hoja de decisión del camino:** la hoja 25 de §1.3, su ejemplo en el Anexo D y el formulario F10 listan los tres caminos en «Opciones». La línea «Con el spec» va después de «Camino elegido», como en la formalización, y las copias dicen lo mismo.
- **Anexo D:** la tabla «Según el camino» rotula su columna «Camino, o lo que se le suma».
- **Opinión:** la clasificación del *spec* como algo que se suma, y no como camino, lleva el rótulo en §1.3 y en §2.4.
- **Láminas:** AR-F03, AR-R03 y AR-S16 en el capítulo 1; AR-S20, AR-S25, AR-S26, AR-R27, AR-S28 y AR-S29 en el capítulo 2, con la descripción de su bloque en el índice del mazo y el encabezado. Se regeneraron las capturas, el md, el PDF y el PowerPoint de los dos capítulos, las láminas AR-S00 a AR-S15 (por el hash) y el PDF del documento.
- **Perfil:** la decisión D-68.
- **Verificación:** un verificador y un refutador en Opus confirmaron 14 hallazgos y descartaron 3. Los 14 están aplicados.

## 2026-12-30 (análisis de arquitectura .NET v0.26: Spec Kit, del análisis al spec)

El PO, sobre la lámina de los tres caminos: «el spec del kit github establece alguna metologia, es una variante de todos estos? que dicen ellos o se combinan con alguna de estas tecnicas, hay definición con el requisito con respecto al concepto del spec?». Después: «a mi me cuesta un monton que aprtes del analisis absorve, cuales son sus insumos y su estructura, como llego al spec, mi problema hoy».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Añadido

- **§1.3, «¿Y el spec?» (Opinión):**
  - el Diagrama 4 y la hoja de decisión lo ofrecen como una opción más;
  - el *spec-driven development* es una forma de especificar y generar cada funcionalidad, y Spec Kit, su herramienta; los caminos ordenan el trabajo del equipo en el tiempo;
  - por eso también se puede combinar con un camino iterativo, una vez por funcionalidad; con la cascada choca;
  - se combina con BDD, con Example Mapping y con el registro de decisiones (§3.3);
  - al repositorio le suma sus carpetas, con `research.md` (Anexo D).
- **§2.4, «Requisito y spec»:**
  - la norma define el requisito (3.1.19) y cuatro especificaciones, una por nivel;
  - el spec es la colección de requisitos de una funcionalidad, entre la especificación del *stakeholder* y la del software (Opinión).
- **§2.4, «Cómo llegás al spec de una funcionalidad» (Opinión), en cuatro pasos:** elegís la funcionalidad, juntás sus hojas, llenás la plantilla sin tecnología, y lo que falta no se inventa.
- **Presentación del capítulo 1:**
  - **AR-S16** suma una franja con una cadena spec → código por historia, adentro de cada ciclo;
  - **AR-S17** suma qué archivos agrega Spec Kit;
  - **AR-S19,** «El spec no se inventa: absorbe las hojas del análisis», muestra cada insumo con su hoja (27, 30, 32 y 6) y su sección del spec;
  - **AR-S19b,** «Cómo llegás al spec de una funcionalidad», trae los cuatro pasos y el spec de H1.
- **Verificación:** dos pasadas completas, cada una con un verificador y un refutador en Opus. La primera confirmó 9 hallazgos; entre ellos, que la norma define cuatro especificaciones y no una, y que el spec se elige junto con un camino. La segunda revisó lo corregido y lo nuevo, y confirmó 12 hallazgos más, todos aplicados salvo uno, que queda para el PO: si el spec es un camino más o se suma a un camino. Hoy el documento lo presenta de las dos formas, sin contradecirse.
- **Ejemplo de H1 completo:** la formalización suma E3, E4 y FR-004 (R6). El criterio de éxito, que no tenía fuente en la carpeta, pasa a ser una marca *NEEDS CLARIFICATION*.

## 2026-12-30 (análisis de arquitectura .NET v0.26: el mismo proyecto por los tres caminos, y del caso de uso a la historia)

El PO, sobre la lámina de AN3: «no me deja en la cabeza de como avanzaria el proyecto, como estructura, como marco documental [...] yo que conoci algo de procesado unificado me cuesta mucho entender ese concepto de historias, pero teniendo alguna idea de casos de usos, y siquiero partir de ahi para entender la linea del scrum+xp con sus historia no esta eso».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Añadido

- **§1.3, «El mismo proyecto por los tres caminos»:** una tabla con la distribuidora por cascada, Proceso Unificado y Scrum + XP. Las filas dicen cómo avanza, qué pasa en marzo y en abril y mayo, qué pasa si algo cambia, y qué carpeta arma cada camino. Debajo, lo que no cambia con el camino (Opinión).
- **§1.4, «Si venís de los casos de uso: cómo se lee una historia»:** CU-01 y H1, renglón por renglón (Opinión):
  - el actor pasa a ser el «Como»;
  - el objetivo se separa en la acción y el valor;
  - la precondición pasa a ser R6 y el Dado;
  - el escenario principal sale de la conversación y queda como E1;
  - las extensiones 2a y 3a pasan a ser E2 a E4.
- **Presentación del capítulo 1, AR-S16 a AR-S18 (láminas 23 a 25), después de AR-S09:**
  - el mismo proyecto avanzando por cada camino, en una línea de tiempo de marzo a mayo;
  - la carpeta de cada camino y lo común a los tres;
  - del caso de uso a la historia, renglón por renglón.

#### Cambiado

- **Versión:** el documento y el Anexo D pasan a la v0.26, y el Perfil suma la decisión D-67. Se regeneraron las láminas AR-S00 a AR-S15, por el hash en su rótulo, y el PDF del documento.
- **Verificación:** un verificador revisó los dos bloques contra §1.3, §1.4, §2.2 a §2.5 y el Anexo D. Encontró 6 hallazgos para corregir y 6 menores, todos aplicados. Entre ellos: en el Proceso Unificado, la iteración 1 de *elaboration* ya implementa CU-01 de punta a punta (§2.5); al *baseline*, H1, H5 y H8 ya tienen sus ejemplos; y la precondición del caso de uso es la regla R6, no el Dado de los criterios.

## 2026-12-30 (análisis de arquitectura .NET: la primera reunión como escena, en la presentación del capítulo 1)

El PO, sobre la lámina del paso AN1: «despues de esa slice, inmediantamente armaria [...] un relato como seria ese primer encuentro entre el analista y la gerenete, que dialgo y como sería las preguntas [...] lo interesante que sea un cuento breve [...] con eso el lector puede ver como se va formando la idea el analista de lo que quiere lagrenete - luego stakcholder , entonces ahí el lector empieza a formalizar con lo que sigue las deifniciones que formó al leer ese dialogo».

### Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/ y Slices/

#### Añadido

- **Un tipo de pieza nuevo, la lámina de escena (`AR-Enn`):** un momento del ejercicio contado como escena breve, con diálogo y lo que va anotando el analista. Las palabras de los personajes entre comillas son textuales del documento y la puesta en escena es Opinión.
- **AR-E01 a AR-E03 (láminas 7 a 9), después del diagrama de AN1 y antes de «Los jugadores en la cancha»:** la primera reunión con la gerente, el 4/3, en tres momentos:
  - ella cuenta su trabajo y él anota sus palabras;
  - ella pide una solución y él vuelve al para qué, pregunta en lugar de suponer, y separa la necesidad, el pedido y las preguntas P3 a P6;
  - al final, él pregunta quién más tiene algo en juego, y de ahí sale el mapa de interesados versión 1.

  Lo que dice la gerente es el encargo de §I.2; las preguntas son las de la hoja 3.
- Capturas, `Presentacion-Capitulo-1.md`, PDF y PowerPoint regenerados: 40 láminas.

## 2026-12-30 (análisis de arquitectura .NET v0.25: cuando el relevamiento cambia, qué se agrega, qué se versiona y cómo queda la traza)

El PO, mirando la encuesta Q01 en la presentación del capítulo 1: «la encuestas , las hojas de encuesta se versionan - o simplementen se van agregando hojas, [...] se inventarea la trazabilidad de estos cambios?», «es decir si rehice una encuesta , yeso cambio un caso de uso y/o historia queda una trazabilidad» y «podes resolver estos interrogantes en el documento principal y trasladarlo a las slice luego».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Añadido

- **§1.7, «Cuando el relevamiento cambia: qué se agrega, qué se versiona y cómo queda la traza»:**
  - **Tres reglas:** lo que registra lo que pasó (entrevistas, observaciones, encuestas) se agrega y no se corrige; lo que se deduce (el objetivo y el alcance, las historias, los casos de uso, las reglas) se versiona, y la versión anterior queda; el cambio entra por el registro de cambios (F18).
  - **La traza en las dos direcciones,** con la cita de SWEBOK [101].
  - **El caso del ejercicio con la encuesta en el medio:** E02 → Q01 → C1 → la versión 2 del objetivo y el alcance → H7.
  - **Qué pasa si se rehace la encuesta después del *baseline*,** y la práctica de la industria. Las dos, marcadas como Opinión.
  - Remite a §1.1 para las versiones y la cadena de números, sin repetirlas.
- **Anexo D, dos formularios:**
  - el registro de cambios (F18) suma la línea «Datos: hoja ____», para nombrar la encuesta u otra hoja que sostiene el cambio; en el ejemplo, la de C1 nombra la encuesta Q01, y así desde H7 se llega a la encuesta;
  - la hoja de historia (F11) suma la línea de versión del objetivo y el alcance («Reemplaza a la hoja · Incorpora los cambios») y admite «Sale de: cambio C__».
- **Presentación del capítulo 1, AR-R31 (lámina 37), «La encuesta no se corrige: el cambio se anota y deja su traza»:** la cadena del ejercicio en cinco tarjetas, con lo que se agrega en gris, el registro en ocre y lo que se versiona en azul, y qué pasa si se rehace la encuesta.

#### Cambiado

- **Versión:** el documento y el Anexo D pasan a la v0.25, y el Perfil suma la decisión D-66.
- **El PDF del documento** se regeneró con la v0.25, y las láminas AR-S00 a AR-S15 se regeneraron con el hash nuevo en su rótulo.
- **Verificación:** un verificador revisó el bloque nuevo contra §1.1, §1.5 y los formularios del Anexo D. Encontró 7 hallazgos para corregir y 5 menores, todos aplicados; los dos más importantes llevaron a los cambios en F18 y F11.

## 2026-12-30 (análisis de arquitectura .NET: dos fotos más del proyecto en la presentación del capítulo 1)

El PO, mirando la lámina del proyecto el día del pedido: «me mostras como se ve el proyecto al iniciar, pero no al finalizar esa etapa, con los formularios de encuestas terminados», y sobre el árbol: «el 00-plan.md ? que seria?» y «si, suma».

### Design-Canvas/analisis-dotnet/presentaciones/capitulo-1/ y Slices/Capitulo-1/

#### Añadido

- **AR-R29, «El plan dice qué tarea va primero y qué hoja deja cada una»**, después de AR-R00: el árbol con `00-plan.md` marcado y, al lado, el plan del análisis (F19) como diagrama de Gantt. Son las catorce tareas del 2/3 al 27/3, con el camino crítico, y la encuesta en ocre, porque se sumó después de E02.
- **AR-R30, «Al cerrar el análisis, cada paso dejó sus hojas en la carpeta»**, después de AR-R28: la carpeta `docs/analisis/` completa al 27/3, con lo nuevo desde el pedido en azul, y al lado la encuesta Q01 (hoja 11, F29) terminada: el cuestionario, el resultado, el cruce con E02 y la pregunta que sigue.
- Capturas, `Presentacion-Capitulo-1.md`, PDF y PowerPoint regenerados: 36 láminas. Las 34 que ya estaban salieron idénticas.

## 2026-12-30 (análisis de arquitectura .NET: el documento principal en PDF)

El PO pidió: «exportame a pdf este documento `Analisis-Arquitectura-Dot-NET-General.md` asi tengo el markdown y el pdf».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Añadido

- **`Analisis-Arquitectura-Dot-NET-General.pdf`:** el documento v0.24 en A4, con 178 páginas. Tiene el índice y los 259 enlaces internos navegables, los 46 diagramas dibujados, y los enlaces a otros archivos del repositorio llevan a GitHub.
- **`Slices/Generadores/exportar_documento_pdf.py`:** el generador que lo regenera en cada versión. Usa markdown-it-py, Mermaid 11.4.1 (versión fija, comprobada por huella) y chromium.
## 2026-12-30 (análisis de arquitectura .NET: piloto del relato por lámina, capítulo 3)

El PO pidió «armar e intercalar por cada slice, un relato que cuente y explique la slice - como guion y ayuda a entender», con «un ejemplo minimalista [...] izquierda caso de uso o historia, derecha clase en codigo», y «dale, arrancá con el piloto del capítulo 3».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/Capitulo-3/

#### Añadido

- **`Relato-Piloto.md`:** el relato de las láminas 26 a 30, el traslado (DI3).
  - Por cada lámina, un relato de unas 200 palabras: qué se ve, qué significa, por qué aparece ahí y el puente a la siguiente.
  - Las cinco llevan el ejemplo en dos columnas, siempre con H1, cargar un cliente: CU-01 y `CargarCliente`; E2 y su prueba; H1 y el comando; las reglas R1 a R3 en `EjecutarAsync`; R2, R4 y R5 en `Cliente`.
  - Arranca con *Antes de empezar*, con las palabras y las piezas que vuelven en cada lámina.
  - Las 34 citas y el código son textuales del documento. Lo revisaron un verificador y un lector en frío, y se corrigió con sus hallazgos.

## 2026-12-30 (análisis de arquitectura .NET: `Slices/` ordenado por capítulo y las fuentes de las presentaciones en `Design-Canvas/`)

El PO pidió ordenar la carpeta: «que mal estructurada las carpetas en [...] Slices te quedo Capitulo-1 y luego Presentacion-Captitulo-2 y Presentacion-Captitulo-4 Presentacion-Captitulo-5 podes ordenar eso un poquito?». El contenido no cambia: es una mudanza.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Cambiado

- **Una carpeta por capítulo, `Capitulo-1/` a `Capitulo-5/`, y `Poster/`.** Cada una tiene la presentación del capítulo (`Presentacion-Capitulo-N.md`, `.pdf` y `.pptx`), sus `capturas/` y su `encabezado.md`. El capítulo 1 tiene además `Laminas/`, con AR-S00 a AR-S15, y `Capitulo-1-Analisis.md`. El póster tiene su diseño, su definición, su SVG y su JPG.
- **Nombres parejos:** la presentación del capítulo 1 pasó de `Presentacion.md` y `Presentacion/` a `Capitulo-1/Presentacion-Capitulo-1.md` y `Capitulo-1/capturas/`.
- **Los generadores leen las rutas nuevas:** `slices.py` busca las láminas en `Capitulo-1/Laminas/` y `arp00.py` trabaja en `Poster/`. Las definiciones de las láminas apuntan al documento desde su carpeta nueva. Regenerados, los SVG salen idénticos.
- **Los enlaces de los encabezados funcionan donde están:** cada `encabezado.md` quedó al lado del `.md` que genera. Antes, guardados en `fuente/`, sus 48 enlaces relativos no llevaban a ningún lado.
- **`LEEME.md`:** la sección «Cómo está ordenada esta carpeta» y los comandos para regenerar con las rutas nuevas.

### Design-Canvas/analisis-dotnet/

#### Añadido

- **Las fuentes de las presentaciones** (`deck.json`, `deck.css` y una página HTML por lámina), mudadas desde `Slices/Presentacion*/fuente/` y `Slices/Poster/fuente/` a `presentaciones/capitulo-1` a `capitulo-5` y `presentaciones/poster`. Es el lugar común de lo que se hace con herramientas de Claude atadas a una cuenta, para poder importarlo desde cualquiera.
- **`README.md` y `enlaces.json`:** el enlace y la versión de cada presentación en la cuenta A, y la huella sha256 de cada archivo. El 30/12 se compararon los 153 archivos con la copia de la cuenta A, y coinciden todos.

## 2026-12-29 (análisis de arquitectura .NET: las presentaciones, con el criterio de comprensión)

El PO fijó cómo se mide una lámina: «no se trata de recortar en 40 palabras, se trata de que se entienda el concepto - es obvio que no puede 200 palabras, hay que afinar el criterio ahi».

**El método.** Un lector en frío (un agente que sólo ve la captura, sin el documento) dijo la idea de cada lámina, y un juez la comparó con la que la lámina quería dar.

**El resultado:**
- **Antes del retrabajo:** 12 de 110 láminas pasaban.
- **Después del retrabajo:** 69 de 131 pasan y el lector llega a la idea en 129. Las dos que no se entendían (AR-S09 y AR-S81) se rehicieron y quedaron entendidas.
- **Las 57 que el lector entendió con esfuerzo** quedan registradas, con su recomendación, como línea de base de un retoque posterior.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Añadido

- **`Revision-Comprension-Laminas.md`:** el criterio, el método y el veredicto de cada lámina, antes y después del retrabajo.
- **Láminas partidas en dos:** AR-S06b, AR-S30b, AR-S44b, AR-S53b y AR-S57b.

#### Cambiado

- **Las presentaciones de los capítulos 1 a 5:**
  - títulos que dicen la idea;
  - siglas y términos en inglés glosados;
  - árboles con foco en las líneas que llevan la idea;
  - lo que explica, a las notas, sin perder contenido;
  - relaciones dibujadas.
- **Las propuestas del documento** (los árboles y formularios del capítulo 1, la plantilla de requisito, el modelo de objetivo y alcance) llevan la marca de Opinión.
- **Pies en v0.24 · c6020be4344e.** Todo regenerado: capturas, Markdown, PDF y PowerPoint.
- **Las slices AR-S08 y AR-S13** se alinean con sus láminas.
- **`LEEME.md`:** el criterio de las presentaciones, aparte del tope de 40 palabras de las slices, y las filas de estado.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literales):**
  - «no se trata de recortar en 40 palabras, se trata de que se entienda el concepto - es obvio que no puede 200 palabras, hay que afinar el criterio ahi»;
  - «ok, segui trabajando y coordinando la incorporación de cambios entre agentes y mesas».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET v0.24: el capítulo 3, del análisis a la arquitectura del código)

Lo que pidió el PO para el capítulo 3, en tres partes:
- dónde se ve cómo se traslada todo lo que definió el análisis a la arquitectura del código, por historias o por casos de uso;
- las tres arquitecturas con el puerto, para reconocerlas en un proyecto;
- una sección especial de rebanadas verticales, porque sus estudiantes trabajan con Clean y rebanadas.

Las tres partes se escribieron en paralelo y una verificación independiente las hizo coherentes entre sí y con el resto del documento.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Añadido

- **«El recorrido del código: adónde va cada requisito, qué hacés una vez y qué repetís»**, antes de §3.1:
  - por qué el software empieza recién acá;
  - el mapa de lo que definiste a su lugar en la solución, por los dos caminos (historias y casos de uso), y lo que no va al código;
  - la ficha de traslado (F25) como la hoja donde se decide;
  - qué se hace una vez, qué se repite por ciclo y por historia, y cuándo toca decidir otra cosa;
  - cómo arranca el ciclo 1 con H1, en ocho pasos;
  - el ciclo siguiente y la vuelta del código a la hoja.
- **§3.9 Clean con rebanadas verticales:**
  - qué es una rebanada y por qué existe (Bogard);
  - cómo se combina con Clean (Clean fija los proyectos; las rebanadas ordenan sus carpetas, como en las plantillas de Jason Taylor y de Steve Smith);
  - el ejercicio organizado por rebanadas;
  - de la historia a la rebanada;
  - la regla compartida;
  - las pruebas;
  - cuándo conviene.
- **Las referencias 125 a 128** (Bogard, Microsoft, Taylor, Smith), leídas en el original, y su verificación en el Anexo B, junto con la de las citas nuevas de §3.1.

#### Cambiado

- **§3.1, ahora «Hexagonal, Onion y Clean, y qué es un puerto»:**
  - la misma solución del ejercicio en tres árboles;
  - cómo reconocer cada arquitectura en un proyecto (lo que decide son las referencias, no los nombres);
  - el puerto a fondo: la necesidad, qué es (de entrada y de salida, con sus adaptadores), cómo se aplica en cinco pasos con el repositorio en memoria de las pruebas, y cuándo no hace falta.
- **La tabla de pasos del capítulo 3,** el índice, el repaso y las remisiones desde §3.5 y §3.8.
- **`Perfil-Y-Propuesta-De-Trabajo.md`:** la decisión D-65, con los literales del PO.
- **`Slices/`:**
  - la presentación del capítulo 3 pasa a 52 láminas: AR-S70 a AR-S73 (el recorrido), AR-S74 a AR-S79 (las arquitecturas y el puerto), AR-S80 a AR-S85 (las rebanadas) y AR-S30 y AR-S81 rehechas;
  - las láminas nuevas pasaron la prueba del lector en frío y se afinaron con el criterio de comprensión;
  - `Capitulos-2-a-5.md` registra los códigos nuevos;
  - la presentación y las slices AR-S00 a AR-S15, regeneradas.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literales):**
  - «en ese tenes mucho trabajo, porque tenes que dar la idea clara de como trasladar toda esa etapa de definición de requisitos en la arquitectura de codigo»;
  - «y dependiendo que camino metodlogico seguiste, si historias o casos de usos»;
  - «me gustaria que en el captitulo 3 hagas seccion introductoria de estas tres arquitecturas, quiero muestre tres arboles de proyecto de como quedaria bajo cada una - y luego la traslades alas slice»;
  - «la arquitectura de rebanadas verticlaes, hacele un sección especial dentro dle captitulo 3 a esa , porque los estudiantes mios van a atrabajar con clean y rebandasa verticales»;
  - «ok, segui trabajando y coordinando la incorporación de cambios entre agentes y mesas».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET v0.23: la segunda renumeración y la revisión de calidad)

Cierra lo que dejó abierto la mesa especial de la v0.22 y aplica una revisión de calidad independiente de todo lo publicado: revisores y refutadores separados recorrieron el documento, los anexos y las cinco presentaciones, y se corrigió lo confirmado.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **`Analisis-Arquitectura-Dot-NET-General.md`**, que pasa a la v0.23:
  - **Las hojas:** entran al índice las cuatro que no tenían número (7, objetivo y alcance v1; 14, el proceso F20; 17, objetivo y alcance v2 propuesta; 19, el mapa v3), como manda la mesa, y las demás se corren. Al 27/3 la carpeta tiene treinta y cinco hojas.
  - **La foto del 4/3** suma el objetivo y el alcance v1 y el plan.
  - **Coherencia del ejercicio:**
    - el ciclo 1 incluye Web (cinco proyectos y la tarea `Clientes.razor`);
    - los ADR que fijan la estructura van al empezar el primer ciclo, antes de la primera línea de código;
    - P10 y P11 se intercambian para seguir el orden de nacimiento, y P5, P9, P10 y P12 quedan abiertas, también en el acta del 27/3;
    - el acta del 13/4 suma «Análisis tocado»;
    - el ADR-0004 recoge las respuestas del 20/4;
    - la ficha de migración del 10/5 es sólo `AgregarTelefonoTexto`, y la columna vieja se quita cuando no queda ningún host v2;
    - el capítulo 5 ya no dice que el núcleo vive en memoria;
    - el código cita las historias H3 y H4 en lugar de casos de uso que no existen.
  - **Código:** el ejemplo de versionado pasa por el caso de uso y no consulta la base desde el host; `ValidarDni` cuida el nulo; §5.6 parte la consulta con `Include`, y las migraciones llevan fechas del ejercicio.
- **`Anexo-D-Formularios-Y-Repositorio.md`:**
  - la cabecera, en v0.23;
  - el índice F2 con las cuatro hojas nuevas;
  - el plan del análisis con la encuesta, el camino crítico recalculado (la tarea 12 depende de la 11), la columna «Deja» con las hojas que nacen y el plan sin número de hoja;
  - el Diagrama 47, con el índice y las preguntas que cambian en cada paso;
  - los formularios con los ejemplos alineados.
- **`Perfil-Y-Propuesta-De-Trabajo.md`:** la decisión D-64, que precisa D-15; D-34 y D-49 corregidas.
- **`Slices/`:**
  - **Las cinco presentaciones y el póster:** los números de hoja nuevos y las láminas corregidas por fidelidad al documento, con pies y portadas en v0.23. El póster dibuja la vuelta del despliegue a la migración como en el Diagrama 41. Todo regenerado: capturas, Markdown, PDF, PowerPoint y el póster a 300 dpi.
  - **Las slices AR-S00 a AR-S15,** regeneradas con la versión del documento.
  - **`Poster-Del-Conjunto.md`** y el **`LEEME.md`,** al día.

#### Decisiones avisadas al PO

Las que tenían más de una lectura se avisaron con plazo para objetar hasta el 31/12. Quedan para el PO el plazo del único objetivo medible del ejercicio («desde el cierre de marzo») y el ejemplo 2 de la migración del teléfono.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literales):**
  - «y cuando resuelva esos temas introduzca los cambios»;
  - «ok, segui trabajando y coordinando la incorporación de cambios entre agentes y mesas».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET: la presentación del capítulo 3)

La presentación del capítulo 3, «Del requisito al código», con el modelo del capítulo 1: el flujo de cada paso, sus ideas y cómo queda el proyecto. Suma lo que pidió el PO para Clean Architecture: cómo se ve el proyecto en cada paso, las preguntas para crear las clases y los mapas conceptuales que llevan las historias, los casos de uso, las reglas y las palabras del negocio al código.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Añadido

- **`Presentacion-Capitulo-3.md`:** 36 láminas en el orden del capítulo, cada una con un comentario breve.
- **`Presentacion-Capitulo-3/`:** las capturas y, en `fuente/`, la presentación misma.
- **`Presentacion-Capitulo-3.pdf` y `Presentacion-Capitulo-3.pptx`.**
- **Piezas:**
  - AR-F11 a AR-F15: el flujo de DI1, DI2, DI3, IM1 e IM2, e IM4 (Diagramas 21 a 24, 26 y 27);
  - AR-S30 a AR-S39: el mapa y las ideas de §3.1 a §3.8;
  - AR-S60 a AR-S69, nuevas: el traslado como asignación de responsabilidades, la historia H1 hasta su clase, las reglas a métodos, el glosario a nombres, el camino del Proceso Unificado, las preguntas de cada paso y de juicio, la ficha F25 y la inyección con la interfaz en dos lugares;
  - AR-R11 a AR-R19: el proyecto en cada paso, del 31/3 a lo que se entrega a los capítulos 4 y 5.

  Las relaciones que son lectura de la presentación llevan «(Opinión)» en la leyenda. `verificar_presentacion.py` da 0 fallas contra la v0.22; avisa sólo de títulos y rótulos propios.

#### Cambiado

- **`LEEME.md`:** la fila de estado de la presentación.
- **`Capitulos-2-a-5.md`:** los códigos AR-S60 a AR-S69.
- **`Presentacion.md`** (capítulo 1): el enlace al capítulo 3.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literales):**
  - «hace lo mismo con los demas capitulos, por cada uno de los captitulos»;
  - «en la parte de arquitectura clean, juga un poco como queda el proyecot, como se veria, las preguntas que debo hacer para crear las clases y trasladar las historias , o casos de usos a clases, mapas concpetuales como se traduce esos elementos de analisis al codigo , inverti diseño en esos temas»;
  - «ok, segui trabajando y coordinando la incorporación de cambios entre agentes y mesas».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET v0.22: la carpeta del análisis en el tiempo)

Aplica lo que resolvió la mesa especial 2548, pedida por el PO, sobre cómo un par de desarrolladores con poca experiencia lleva la evolución documental del análisis. La mesa tuvo cinco comisiones con fuentes, un refutador y un jurado, y dejó un plan de 59 cambios. Se aplicaron 53 en el documento y el Anexo D y los 6 de la presentación del capítulo 1.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **`Analisis-Arquitectura-Dot-NET-General.md`**, que pasa a la v0.22:
  - **Las entrevistas:** se pasan en limpio y se confirman con el entrevistado.
  - **La encuesta:** es la quinta técnica, va después de las entrevistas y en el ejemplo es la Q01.
  - **Las palabras:** cambio guardado, versión y *baseline*, cada una definida.
  - **El registro de cambios del análisis** cubre también los requisitos, con su impacto.
  - **El acta del 27/3** fija el *baseline* como una lista de pieza, hoja y versión, con su etiqueta en el repositorio.
  - **Después del *baseline*,** todo cambio entra al registro, lo decide la gerente y llega al *backlog*.
  - **Cada paso** tiene su fila «En la carpeta» (*Creás*, *Actualizás*, *Revisás*).
  - **«Qué entregás al capítulo 2»** suma los productos vivos: qué dispara volver a cada uno y cuándo se mira.
  - **Las hojas** se renumeran desde la 10.
  - **Las fuentes** que no se leyeron en el original no se citan; las verificadas van al Anexo A (120 a 124) y el Anexo B lo registra.
  - **Coherencia:** el nombre de las migraciones del ejemplo 2, «Usuario y Rol» en el repaso del capítulo 5 y «un mayorista» en §2.3.
- **`Anexo-D-Formularios-Y-Repositorio.md`:**
  - el índice F2 con «Código» y «Estado», y su ejemplo extendido hasta la hoja 31, que es la única línea de tiempo de la carpeta;
  - F29 nuevo, la encuesta;
  - F4, F14, F16, F18, F21 y F23 ajustados;
  - la regla de los datos de personas ampliada (P0 de la mesa);
  - el apartado «El historial»;
  - la línea «cambia:» en cada caja del Diagrama 47;
  - el registro en la raíz de `docs/analisis/`.
- **`Perfil-Y-Propuesta-De-Trabajo.md`:** la decisión D-63 con los literales del PO; «F0 a F29» y las referencias a hojas.
- **`Slices/`:**
  - **La presentación del capítulo 1:** las láminas de proyecto marcan lo nuevo en azul y lo que cambia en ocre. AN1 suma la encuesta Q01 y el registro en la raíz, el acta muestra el *baseline* con su etiqueta, y la lámina nueva AR-R28 es «El análisis en el tiempo».
  - **Las presentaciones de los capítulos 2, 4 y 5 y el póster:** números de hoja nuevos, «F0 a F29», la leyenda de dos marcas y pies en v0.22. Todo regenerado: capturas, Markdown, PDF y PowerPoint.
  - **El diseño del póster:** dice «diecinueve pasos».
  - **El capítulo 2, AR-S24:** la cita «¿y si un mayorista quiere ver sus recibos?», como en §2.3.
  - **Los generadores de captura y exportación:** ya no le piden nada a la red a chromium. Las fuentes se bajan a una caché local (`Generadores/fuentes_locales.py`, nuevo), y cada llamada usa perfiles propios y tiene un tiempo límite. El 29/12, con una ruta IPv6 caída, chromium se colgaba sin error.
  - **`LEEME.md`:** el apartamiento A9 (el ocre), AR-R28, las filas de estado y la nota de los generadores.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literales):**
  - «podes pedirle a una mesa especial que trate esos temas»;
  - «y cuando resuelva esos temas introduzca los cambios»;
  - «podes tambien ir actualizando el contenido del captitulo en este sentido»;
  - «ok, segui trabajando y coordinando la incorporación de cambios entre agentes y mesas».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET: la presentación del capítulo 2)

La presentación del capítulo 2, «Proceso: del *backlog* al incremento», con el modelo del capítulo 1: el flujo de cada paso, sus ideas y cómo queda el proyecto.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Añadido

- **`Presentacion-Capitulo-2.md`:** 19 láminas en el orden del capítulo, cada una con un comentario breve.
- **`Presentacion-Capitulo-2/`:** las capturas y, en `fuente/`, la presentación misma (el `deck.css` del capítulo 1, con clases nuevas al final).
- **`Presentacion-Capitulo-2.pdf` y `Presentacion-Capitulo-2.pptx`.**
- **Piezas:**
  - AR-F08 a AR-F10: el flujo de PL1, PL2, y EN1 y EN2 (Diagramas 15 a 17);
  - AR-S20 a AR-S29: el mapa, las ideas de §2.1 a §2.5 y qué se entrega;
  - AR-R08 a AR-R10: el proyecto después de cada paso, con F21, F22 y F23;
  - AR-R27: lo que agrega la bifurcación del *spec* (§2.4), ilustrativo.

  `verificar_presentacion.py` da 0 fallas; avisa sólo de títulos propios.

#### Cambiado

- **`LEEME.md`:** la fila de estado de la presentación.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literal):** «hace lo mismo con los demas capitulos, por cada uno de los captitulos».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET: el póster del conjunto, v2)

El póster AR-P00, rediseñado con la herramienta de presentaciones de Claude, a pedido del PO.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Cambiado

- **`AR-P00-poster-del-conjunto.jpg`:** la v2. Es A3 vertical, de 3508 × 4961 px, a 300 dpi. Muestra:
  - el viaje en cinco tramos;
  - los pasos;
  - la cadena de conceptos;
  - la carpeta, hoja por hoja;
  - las vueltas atrás;
  - el idioma;
  - las ideas que sostienen todo.
  `verificar_presentacion.py` da 0 fallas y 0 avisos.
- **`Poster-Del-Conjunto.md`:** la §5 (la v1) queda como antecedente, con el aviso de que `arp00.py` vuelve a escribir la v1. La §6 nueva describe la v2 y cómo se regenera.
- **`Generadores/capturar_presentacion.py`:** captura otros tamaños, según `"size"` en `deck.json`, a otra escala (`--escala`) y en JPG (`--jpg`).
- **`LEEME.md`:** la fila de estado del póster y la nota sobre el capturador.

#### Añadido

- **`Poster/fuente/`:** la lámina misma (`deck.json`, `deck.css` y `slides/poster.html`).

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literal):** «el poster este AR-P00-poster-del-conjunto.jpg lo podes rediseñar con las herramientas de claude y actualizarlo».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET: la presentación del capítulo 4)

La presentación del capítulo 4, «Despliegue: núcleo compartido o backend con API», con el modelo del capítulo 1: el flujo del paso DI4, sus ideas y cómo queda el proyecto.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Añadido

- **`Presentacion-Capitulo-4.md`:** 15 láminas en el orden del capítulo, cada una con un comentario breve.
- **`Presentacion-Capitulo-4/`:** las capturas y, en `fuente/`, la presentación misma. El `deck.css` es el del capítulo 1, más una clase al final (`.form.llave`) para la columna de claves de F27.
- **`Presentacion-Capitulo-4.pdf` y `Presentacion-Capitulo-4.pptx`.**
- **Piezas:**
  - AR-S40 a AR-S49: el mapa y las ideas de §4.1 a §4.8;
  - AR-F16: el flujo de DI4, del Diagrama 31;
  - AR-R20 y AR-R21: el proyecto, con la lista de control del despliegue (F27) y el ADR-0004, y qué se entrega.
  `verificar_presentacion.py` da 0 fallas; avisa sólo de dos rótulos propios.

#### Cambiado

- **`LEEME.md`:** la fila de estado de la presentación.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literal):** «hace lo mismo con los demas capitulos, por cada uno de los captitulos».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET: la presentación del capítulo 5)

La presentación del capítulo 5, «Persistencia con Entity Framework Core», con el modelo del capítulo 1: el flujo del paso IM3, sus ideas y cómo queda el proyecto.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Añadido

- **`Presentacion-Capitulo-5.md`:** 16 láminas en el orden del capítulo, cada una con un comentario breve.
- **`Presentacion-Capitulo-5/`:** las capturas y, en `fuente/`, la presentación misma. El `deck.css` es el del capítulo 1, más clases al final para el código (`.mono`, `.codigo` y sus hijas), que evitan que la fuente una «=>» en una flecha.
- **`Presentacion-Capitulo-5.pdf` y `Presentacion-Capitulo-5.pptx`.**
- **Piezas:** AR-S50 a AR-S59 (el mapa y las ideas de §5.1 a §5.9), AR-F17 (el flujo de IM3, Diagrama 41) y AR-R23 a AR-R25 (el proyecto: la ficha de migración F28, la carpeta de migraciones con su código y qué se entrega). `verificar_presentacion.py` da 0 fallas; avisa sólo de tres rótulos propios.

#### Cambiado

- **`LEEME.md`:** la fila de estado de la presentación.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literal):** «hace lo mismo con los demas capitulos, por cada uno de los captitulos».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET: los códigos de las láminas de flujo y de proyecto)

Corrección de la entrada siguiente. Las láminas nuevas de la presentación del capítulo 1 se habían numerado como slices, AR-S16 a AR-S30. Esos códigos chocaban con los que el diseño de los capítulos 2 a 5 ya tenía reservados (desde AR-S20). Ahora cada clase de lámina tiene su código: el flujo de un paso es AR-Fnn y el proyecto después de un paso es AR-Rnn, de corrido para todo el documento.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Cambiado

- **`Presentacion/fuente/slides/`:** f1 a f7 pasan de AR-S16 a AR-S22 a AR-F01 a AR-F07; p0 a p7, de AR-S23 a AR-S30 a AR-R00 a AR-R07.
- **`Presentacion/`, `Presentacion.md`, `Presentacion-Capitulo-1.pdf` y `Presentacion-Capitulo-1.pptx`:** regenerados con los códigos nuevos.
- **`LEEME.md`:** los dos tipos nuevos en la tabla de piezas, la regla de numeración, la corrección y la fila de estado.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literal):** «hace lo mismo con los demas capitulos, por cada uno de los captitulos». Las presentaciones de esos capítulos necesitan los códigos que su diseño reserva.
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (análisis de arquitectura .NET: la presentación del capítulo 1)

La carpeta `Slices/` del análisis suma la presentación del capítulo 1. Son 32 láminas que cuentan el tema y, a la vez, cómo evoluciona el proyecto: cada paso del análisis abre con su flujo, sigue con sus ideas y cierra con el repositorio y el formulario que deja.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Añadido

- **`Presentacion.md`:** las 32 láminas, en el orden del capítulo, cada una con un comentario breve.
- **`Presentacion/`:** las capturas, de 1920 × 1080, y en `fuente/` la presentación misma: el índice, el estilo, una página HTML por lámina y el encabezado de `Presentacion.md`.
- **`Presentacion-Capitulo-1.pdf` y `Presentacion-Capitulo-1.pptx`:** la presentación para descargar.
- **Piezas nuevas:** AR-S16 a AR-S22, el flujo de cada paso, de AN1 a AN7, tomado de los diagramas Mermaid «paso a paso» del documento. AR-S23 a AR-S30, el proyecto al nacer y después de cada paso, con el árbol del repositorio y un extracto del formulario lleno del Anexo D. Los slices AR-S00 a AR-S15 se rediseñaron con los mismos textos de sus definiciones.
- **`Generadores/`:** `capturar_presentacion.py`, `exportar_presentacion.py`, `armar_presentacion_md.py` y `verificar_presentacion.py`. El verificador da 0 fallas: toda cita entre «» está textual en el documento o en el Anexo D. Avisa sólo de los ocho títulos de las láminas de proyecto.

#### Cambiado

- **`LEEME.md`:** la presentación, los códigos AR-S16 a AR-S30, los apartamientos A7 (la tipografía) y A8 (el azul de acento), cómo se regenera y su fila en el estado.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literales):** «vos tenes una herramienta para hacer slices propia de claude porque no la usas para diseñarlas - y luego las cpaturas incluilas en un markdown , podes agregarle breves comentarios a cada una y entonces me quedaria la presentación lista»; «inclui alguna slice de los wokrflow que hiciste con mermaida en el documento»; «estaria bueno que fase a fase del analisis, intercales como quedaria el proyecto»; «cuando termines, tambien genera el pdf y el powerpoint y dejalo en slices»; «cuando termines con todo hace el PR automatico».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-29 (se borra Concepts/)

El PO pidió borrar `Concepts/`. Desde el 28/12 sólo tenía la portada del Framework Concept, que ya vive en [UICascaron-Framework/UICascaron](https://github.com/UICascaron-Framework/UICascaron). La última versión de la carpeta completa sigue en el commit `00eb564` y la entrada del 28/12 cuenta la mudanza.

### Concepts/

#### Quitado

- **`Framework-Concept/README.md`**, la portada, y con ella la carpeta `Concepts/`.

### Raíz y guías

#### Cambiado

- **`README.md`:** sale la fila de `Concepts/` de la tabla de estructura.
- **`Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/`:** `DocsAsCode-Developer-Guide-Parte-II.md` cita este CHANGELOG en lugar de la portada; `DocsAsCode-Developer-Guide-Parte-V-a.md` y `Examples/Como-Intervenir-Lab-Documentos.md` dicen que las guías viven en `Guides/`.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-29. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (29/12, literal):** «este `/LAB/Lab-Documentos/Lab-Documentos/Concepts` podes borrarlo».
- **Alcance:** este PR.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (el Framework Concept se muda a UICascaron: cierre del paso 7)

Cierra el paso 7 de la propuesta de creación de UICascaron (versión 1.2, aprobada por el PO el 3/12/2026): el Framework Concept sale de Lab-Documentos y queda una portada que apunta a su repositorio. El paso 2, copiar el material a UICascaron, ya estaba hecho, y el material siguió creciendo allá.

### Concepts/Framework-Concept/

#### Quitado

- **La carpeta entera** (280 archivos: el marco, los temas 00 a 08, el anexo 99, las guías, los conocimientos, las decisiones y la demo). Su última versión está en el commit `00eb564` (14/12/2026), y la historia completa queda en este repositorio.

#### Añadido

- **`README.md`:** la portada nueva. Apunta a [UICascaron-Framework/UICascaron](https://github.com/UICascaron-Framework/UICascaron), a la última versión de la carpeta en `00eb564` y a los prompts y la bitácora en Lab-Documentos.Documentacion.

### .github/

#### Quitado

- **`workflows/framework-concept-demo.yml`** (la compuerta de la demo: `alcance`, `compuerta`, `apk` y `fw-ok`) y **`workflows/framework-concept-ios.yml`** (la compilación de iOS al llegar a `main`). Eran de la demo y se fueron con ella.

#### Cambiado

- **La protección de `main`:** el control exigido pasa de `fw-ok` a `docs-guard`, en modo estricto, como antes. Se cambió en la configuración del repositorio antes del merge, con el OK del PO, porque sin el workflow `fw-ok` no se reporta más y ningún PR podría fusionarse.
- **`pull_request_template.md`:** quedan los dos campos generales. Los dos de tienda eran de la demo.

### Raíz, herramientas y guías

#### Cambiado

- **`README.md`:** la fila de `Concepts/` apunta a la portada.
- **`.gitignore`:** sale la excepción de `versiones.env` de la demo.
- **`tools/docs-guard/prefijos.txt`:** el prefijo `FC` queda reservado, con la mudanza anotada.
- **`Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/`:** `DocsAsCode-Developer-Guide-Parte-II.md` y `TEM-01-Sistema-Documentador.md` dicen que el cuarto workflow era la compuerta del Framework Concept y que se mudó. Las salidas registradas de los ensayos no se tocan, porque son de commits anteriores.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (28/12, literal):** a la propuesta de cerrar el paso 7, con el cambio del control exigido de `fw-ok` a `docs-guard`: «dale tomo tu propuesta». Antes: «esta `/LAB/Lab-Documentos/Lab-Documentos/Concepts` no debia desaparecer, eso se traladaba a UICascaron , se hizo?».
- **Alcance:** este PR y el cambio del control exigido en la protección de `main`.
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: cada archivo del proyecto después de la primera reunión)

El responsable del producto (PO) pidió que, después del árbol del proyecto de la primera reunión (§1.1), el análisis muestre un ejemplo breve de cada documento, para entender su dimensión.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **`Analisis-Arquitectura-Dot-NET-General.md`:** en §1.1, debajo del árbol y su tabla, «Cómo se ve cada archivo el 4/3». Muestra la portada, la preparación (lista y pedido de reunión), la carátula, el índice, la entrevista 1 recortada, el mapa de interesados versión 1, el inventario y las preguntas abiertas P1 a P6. Cada uno es un recorte del ejemplo lleno de su formulario en el Anexo D, en el estado de ese día.
- **`Slices/`:** el póster y los slices, regenerados porque cambió el hash del documento. El contenido de las imágenes no cambia.
- **`Perfil-Y-Propuesta-De-Trabajo.md`:** la decisión D-62.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (28/12, literal):** «despues del arbol de proyecto no me construis los ejemplos de cada uno de los documento brevemente para entener la dimensión de cada documento»; antes: «cuando termina hace el PR con lo que tenes así voy viendo como queda».
- **Alcance:** este PR (los ejemplos de cada archivo del 4/3).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: el mapa del proyecto en su evolución, en el Anexo D)

El responsable del producto (PO) pidió que el Anexo D empiece con un *workflow* de todo el proyecto en Mermaid: un mapa del proyecto en su evolución.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **`Anexo-D-Formularios-Y-Repositorio.md`:** la sección nueva «El proyecto en su evolución: el mapa», al principio, con el Diagrama 47. Sigue el recorrido del Diagrama 1. En cada paso muestra la fecha del ejercicio, el archivo o la carpeta del repositorio, el formulario y la hoja de la carpeta, del pedido del 2/3 a la ficha de migración del 10/5. Incluye las vueltas atrás. Los diagramas que seguían pasan a ser el 48 y el 49, con sus referencias.
- **`Analisis-Arquitectura-Dot-NET-General.md`:** el Anexo C (la lista de diagramas) suma el 47 y renumera los dos siguientes.
- **`Slices/`:** el póster y los slices, regenerados porque cambió el hash del documento. El contenido de las imágenes no cambia.
- **`Perfil-Y-Propuesta-De-Trabajo.md`:** la decisión D-61.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (28/12, literal):** «incluime en […] Anexo-D-Formularios-Y-Repositorio.md en el inicio un wokflow de todo el proyecto, la idea es tener una concepto o mapa del proyecto en su evlución, hacelo en mermaid»; antes: «cuando termina hace el PR con lo que tenes así voy viendo como queda».
- **Alcance:** este PR (el mapa del Anexo D).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: el proyecto después de la primera reunión)

El responsable del producto (PO) pidió que, después del ejemplo del pedido de la primera reunión (§1.1), el análisis muestre cómo se ve el proyecto inicial: los primeros documentos, con qué formulario se arma cada uno y la referencia al Anexo D.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Cambiado

- **`Analisis-Arquitectura-Dot-NET-General.md`:** en §1.1, «Preparar el escenario», un ejemplo nuevo: el árbol del repositorio el 4/3, con sólo lo que ya existe, y una tabla con el archivo, la hoja y su fecha, el formulario (con enlace a su sección del Anexo D) y qué queda escrito.
- **`Slices/`:** el póster AR-P00 y los dieciséis slices, regenerados porque cambió el hash del documento que llevan en el rótulo. El contenido de las imágenes no cambia.
- **`Perfil-Y-Propuesta-De-Trabajo.md`:** la decisión D-60.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (28/12, literal):** «despues de ejemplo, mostrabme un arbo como se veria el proyecto inicial, con los primeros documentos de la reunión y como, que formularios, pone referencia de cada uno al anexo»; antes: «cuando termina hace el PR con lo que tenes así voy viendo como queda».
- **Alcance:** este PR (el árbol del proyecto después de la primera reunión).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: AR-S09, cómo evoluciona el requisito en cada camino)

El responsable del producto (PO) pidió que el slice AR-S09 muestre, de forma sintética y como imagen evolutiva, cómo evoluciona el requisito en cada camino. El slice pasa a tres carriles sobre un mismo eje de tiempo: cascada, Proceso Unificado y ágil. En cada carril, el mismo requisito, la carga del cliente, recorre las etapas del Diagrama 7 con lo que le pasa en cada una y su ejemplo. La vuelta punteada dice qué pasa si el requisito cambia.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Cambiado

- **`Capitulo-1/AR-S09-cuando-se-plantean-los-requisitos`** (definición, SVG y PNG): el nuevo diseño. Pasa el tope de 40 palabras por decisión del PO (`tope_motivo`).
- **`Capitulo-1-Analisis.md` y `../Perfil-Y-Propuesta-De-Trabajo.md`** (decisión D-59): el apartamiento de AR-S09.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre esta unidad (28/12, literal):** «cuando termina hace el PR con lo que tenes así voy viendo como queda».
- **Alcance:** este PR (AR-S09).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: AR-S04, pregunta, respuesta y ejemplo)

El responsable del producto (PO) pidió que el slice AR-S04 («La necesidad no es el artefacto») trabaje con la pregunta, la respuesta y el ejemplo. El slice pasa a tres filas, una por cada pregunta de §1.2. En cada una, la pregunta lleva a su respuesta (el pedido, la necesidad, el requisito) y la respuesta a su ejemplo del caso del Excel. Al pie va la síntesis de «En una línea».

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Cambiado

- **`Capitulo-1/AR-S04-la-necesidad-no-es-el-artefacto`** (definición, SVG y PNG): el nuevo diseño. Pasa el tope de 40 palabras por decisión del PO (`tope_motivo`).
- **`Generadores/slices.py`:** una cifra con separador de miles («50 000») no se corta entre dos líneas. Los demás slices no cambian.
- **`Capitulo-1-Analisis.md` y `../Perfil-Y-Propuesta-De-Trabajo.md`** (decisión D-58): el apartamiento de AR-S04.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (28/12, literal):** «aqui tambien, juga con la pregunta, la respuesta, y el ejemplo, sintentico que conceptualice toda la idea».
- **Alcance:** este PR (AR-S04).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: AR-S03 con un ejemplo en cada bloque)

El responsable del producto (PO) pidió un ejemplo corto en cada bloque del slice AR-S03 (meta, objetivo y alcance). Debajo de la definición de cada bloque va, en gris, el ejemplo del ejercicio de §1.1 del documento.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Cambiado

- **`Capitulo-1/AR-S03-meta-objetivo-y-alcance`** (definición, SVG y PNG): un ejemplo en la meta, el objetivo, lo que incluye y lo que no incluye el alcance. El slice pasa el tope de 40 palabras por decisión del PO (`tope_motivo`).
- **`Generadores/slices.py`:** el campo `ejemplo` de una caja (en gris, debajo del texto) y un ancho máximo de texto (`w_texto`). Los otros quince slices no cambian.
- **`Generadores/verificar_slices.py`:** cuenta las palabras del ejemplo en el tope de cada caja.
- **`Capitulo-1-Analisis.md` y `../Perfil-Y-Propuesta-De-Trabajo.md`** (decisión D-57): el apartamiento de AR-S03.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (28/12, literal):** «agregale un ejemplo corto en cada item o bloque en /AR-S03-meta-objetivo-y-alcance.png».
- **Alcance:** este PR (los ejemplos de AR-S03).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: AR-S00 con una descripción de cada paso)

El responsable del producto (PO) pidió que el mapa del recorrido completo, el slice AR-S00, lleve una descripción corta de cada paso. Cada paso muestra ahora, debajo de su código, el texto de su caja en el Diagrama 1 del documento.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Cambiado

- **`Capitulo-1/AR-S00-el-recorrido-completo`** (definición, SVG y PNG): cada paso lleva su descripción. El slice pasa el tope de 40 palabras por decisión del PO, y la definición lo dice en `tope_motivo`.
- **`Generadores/slices.py`:** un margen interior por caja (`pad`), para que entren dos líneas en las cajas chicas.
- **`Generadores/verificar_slices.py`:** un tope de palabras propio por pieza, que sólo se acepta si la definición dice quién lo decidió.
- **`LEEME.md`, `Capitulo-1-Analisis.md` y `../Perfil-Y-Propuesta-De-Trabajo.md`** (decisión D-56): la excepción al tope y el apartamiento de AR-S00.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre esta unidad (28/12, literal):** «ya hacel el pr cuando termines».
- **Alcance:** este PR (las descripciones de AR-S00).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: las imágenes de los slices del capítulo 1)

Las dieciséis piezas del capítulo 1 del análisis, de AR-S00 a AR-S15, pasan de diseño a imagen, con un compositor y un verificador comunes. Lo autorizó el responsable del producto (PO) el 28/12. Las imágenes esperan su revisión.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/

#### Agregado

- **`Capitulo-1/`:** por cada pieza, su definición (`AR-Snn-….def.json`), el SVG maestro y el PNG de 1920 × 1080. Cada elemento de la definición lleva el fragmento textual del documento que lo respalda.
- **`Generadores/slices.py`:** el compositor de los slices. Pone el estilo de las láminas y falla si un texto no entra en su caja.
- **`Generadores/verificar_slices.py`:** el verificador. Comprueba el tamaño, la tipografía y la sección de origen; que cada respaldo y cada cita estén textuales en el documento; las 40 palabras por slice y las 25 por caja; que los textos no se pisen, y el hash del documento en el rótulo.

#### Cambiado

- **`LEEME.md`:** el backstage de los slices y el estado.
- **`Capitulo-1-Analisis.md`:** la sección «Imágenes v1», con lo que cada imagen se aparta del diseño v2.1 y por qué. Las piezas se armaron contra el documento v0.21; donde el diseño había quedado viejo, manda el documento.
- **`../Perfil-Y-Propuesta-De-Trabajo.md`:** la decisión D-55.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre el trabajo (28/12, literal):** «si queres crear las imagenes independiente de cada slice podes».
- **Alcance:** este PR (las imágenes de los slices del capítulo 1).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-28 (análisis de arquitectura .NET: primera versión publicada, borrador v0.21)

El análisis «De la conversación con el cliente al código: análisis, proceso y arquitectura en .NET» entra al repositorio al lado de la guía, en `Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/`, tal como lo trabajó el responsable del producto (PO) hasta el 28/12. Es un borrador: los cinco capítulos están escritos con la misma técnica y el registro de decisiones sigue abierto.

### Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/

#### Agregado

- **`Analisis-Arquitectura-Dot-NET-General.md`:** el análisis, borrador v0.21. Un solo ejercicio, el portal de una distribuidora, recorre cinco tramos: análisis, proceso, diseño y código, despliegue y persistencia.
- **`Anexo-D-Formularios-Y-Repositorio.md`:** los formularios de la carpeta del analista y su lugar en el repositorio.
- **`Perfil-Y-Propuesta-De-Trabajo.md`:** las notas de trabajo: el perfil del documento, la técnica de cada paso y el registro de decisiones (D-1 a D-54).
- **`Workflow-Maestro.md`:** el *workflow* maestro, de la conversación a la pieza de software; es el antecedente del Diagrama 1 y del mapa de §I.3.
- **`Slices/`:** el diseño de las láminas y slices (`LEEME.md`, `Capitulo-1-Analisis.md`, `Capitulos-2-a-5.md`, `Poster-Del-Conjunto.md`) y la primera imagen, el póster del conjunto AR-P00: su definición (`AR-P00-poster-del-conjunto.def.json`), el SVG maestro, el JPG A3 de 300 dpi y, en `Generadores/`, el compositor y el verificador que la regeneran. La imagen espera la revisión del PO.

#### Cambiado

- **`README.md`:** la sección «Guía de arquitectura .NET» suma las piezas del análisis.
- **`Guides/README.md`:** la fila «Arquitectura» enlaza el análisis.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-28. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`». **Sobre esta unidad (28/12, literal):** «el pr conformado de forma automatica de `/LAB/Lab-Documentos/Lab-Documentos` lo hiciste?».
- **Alcance:** este PR (el análisis de arquitectura .NET y sus piezas).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-22 (guía de arquitectura .NET: el material pasa a `Guia-Interactiva/`)

Por pedido del responsable del producto (PO), la guía de arquitectura .NET y todo su material práctico bajan un nivel, a `Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/`. La carpeta `Dot-NET-Arquitectura-Guide/` queda como raíz del tema, para alojar otros documentos al lado de la guía. El contenido de los archivos no cambia: sólo su ubicación y las rutas que los nombran.

### Guides/Dot-NET-Arquitectura-Guide/

#### Movido

- **A `Guia-Interactiva/`, con `git mv`** (164 archivos, la historia de cada uno se conserva): `Dot-NET-Arquitectura-Guide.md`, `Dot-NET-Arquiectura-Interactive-Guide.md`, `Manejo-Archivos-Guide.md`, `Microservicios-Guide.md` y las carpetas `Interactive-Activities/`, `Exercices/` y `Examples/`. Los enlaces relativos entre estas piezas siguen valiendo, porque se mueven juntas.

#### Cambiado

- **Rutas que nombran la guía:** el `related` de la guía de la capa de IA (`Guides/IA/Dot-Net-Integration-AI-Layer-Guide/`) y el de la guía de metodología del entorno de desarrollo (`Guides/Metodologia-Entorno-Desarrollo/`); la fila «Arquitectura» del índice de guías (`Guides/README.md`); el mapa de archivos y el `cd` de `Interactive-Activities/Contextos/Contexto.md`, y las dos rutas de `Interactive-Activities/Contextos/README.md`.
- **`Guides/Testing/Lab-E2E.WebBlazor-Guides/Nomenclatura-Convensiones-Arquitecture-Dot-Net.md`:** la ruta al criterio general apuntaba a `Guides/Arquitectura/Dot-NET-Arquitectura-Guide.md`, que no existe; ahora apunta a la guía en su nueva ubicación.
- **`README.md`:** nueva sección «Guía de arquitectura .NET», con cada pieza de `Guia-Interactiva/` y qué es.
- **Sin cambiar:** las entradas anteriores de este CHANGELOG, que son registro y conservan las rutas de su fecha.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-22. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`».
- **Alcance:** este PR (mudanza de la guía de arquitectura .NET a `Guia-Interactiva/`).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-19 (guía de la capa de IA en .NET 1.3.1: nombra a IA.Knowledge.Base)

La guía hablaba de «la base de conocimientos» sin decir cuál. Desde ahora la primera mención la nombra: IA.Knowledge.Base, el repositorio de conocimientos que usan los agentes de la casa; después sigue como «la base de conocimientos». Lo aprobó el PO el 2026-12-19.

### Guides/IA/Dot-Net-Integration-AI-Layer-Guide/

#### Cambiado

- **`Dot-Net-Integration-AI-Layer-Guide.md`** (1.3.1): la cabecera nombra a IA.Knowledge.Base con su explicación. El capítulo 0 ya no repite «(base de conocimientos)» después de decirlo.
- **`Conocimientos/README.md`** y **`Laminas/LEEME.md`**: la primera mención nombra a IA.Knowledge.Base con la misma explicación.

## 2026-12-15 (guía de API REST con JWT Bearer 1.1.0: lo que faltaba comprobar)

Siete afirmaciones que la guía rotulaba como «No verificado» pasan a tener una captura. En una se confirma que el fallo de la guía no se reproduce, y en otra se corrige lo que se suponía.

### Guides/RestAPI/

#### Agregado

- **`tools/RestApiJwt.Concurrencia`:** herramienta fuera de la solución. Comprueba que diez pedidos simultáneos con el token por vencer producen una sola renovación (captura 17, §9).
- **Capturas 18 y 20 a 24:**
  - quitar `UseAuthentication()` no cambia nada visible en .NET 10 (§6);
  - el cliente con los servicios caídos (§9 y §12);
  - `Authorization` sin `Bearer` o con comillas (§12);
  - la cultura del mensaje de validación, que sale de `LANG` (§12);
  - qué puerto rige cuando hay `Urls` y `applicationUrl` (§4.6);
  - un intento de reproducir `NU1507` que no lo mostró (§4.4.3 y §12).

#### Corregido

- **§4.6:** cuando `appsettings.json` trae `Urls`, ese puerto rige también con el perfil de `launchSettings.json`. Antes figuraba como «No verificado».
- **Control anti-inyección (AI-1):** los bloques citados de `.csproj` y `.props` se muestran sin los comentarios XML, y su cita lo dice.

#### Pendiente

- **Comandos de §10** rotulados como ilustrativos: usan `jq`, que la imagen del SDK no trae, así que no se capturaron.
- **Windows, macOS y Visual Studio:** siguen sin verificar.

#### Integración a main (2026-12-22)

- **Un solo PR:** las dos entradas del 2026-12-15 llegan juntas a `main` (los PR #86 y #87, que iban apilados), con `main` fusionado en la rama: el índice de guías conserva la fila «Arquitectura» con la ruta nueva de la guía de arquitectura .NET y suma la fila «APIs REST».
- **`RestAPI-Guide.md`:** el `related` apuntaba a `Dot-NET-Arquitectura-Guide.md` como si estuviera en la misma carpeta. Ahora apunta a `../Dot-NET-Arquitectura-Guide/Guia-Interactiva/Dot-NET-Arquitectura-Guide.md`.
- **`tools/docs-guard/dominios.txt` (clase P):** los cuatro dominios que suma esta guía (`tools.ietf.org`, `auth.ejemplo.local`, `json.schemastore.org` y `scalar.com`) necesitan la aprobación explícita de una persona en el PR. Sin esa aprobación, el PR no se fusiona.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-22. **Decidió:** el responsable del producto (PO), que pidió llevar a `main` por conformación automática los PR abiertos del repositorio. **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`».
- **Alcance:** este PR (guía de API REST con JWT Bearer, 1.0.1 y 1.1.0).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual. Los dominios de clase P se fusionan sólo con la aprobación de una persona asentada en el PR.

## 2026-12-15 (guía de API REST con JWT Bearer: primera publicación, en borrador)

Se publica la guía `Guides/RestAPI/` (1.0.1, `status: borrador`), con su ejemplo de tres servicios `Ejemplos/RestApiJwt/`: un servicio de autenticación, una API REST con ABM y un cliente de consola, en .NET 10. Antes del primer envío se revisó que no tuviera secretos, direcciones, nombres de equipos ni rutas locales: las únicas claves son de demostración y lo dicen.

### Guides/RestAPI/

#### Agregado

- **La guía y el ejemplo**, con las capturas que respaldan cada salida citada.
- **Entrada en `Guides/README.md`**, en la categoría «APIs REST».

#### Corregido

- **`Microsoft.Bcl.Cryptography` 10.0.16** (GHSA-jhxf-6qff-p2jg): `JwtBearer` 10.0.14 traía la 10.0.2 y, con los avisos como error, el ejemplo dejó de compilar (NU1903). Se fija con *pinning* transitivo en `Directory.Packages.props`, sin tocar los `.csproj`. La guía cita el archivo nuevo y suma la captura `16-parche-nu1903.txt`.
- **Metadatos:** `doc_type`, `origin`, `confidence` y `audience` pasan al vocabulario del esquema, y se agregan `traces` y `description`.

#### Pendiente

- **Control anti-inyección (PR-3):** quedan 12 comentarios XML dentro de bloques citados (AI-1), que se resuelven citando los tramos sin comentarios. También quedan 35 direcciones de dominios fuera de la lista (AI-4): casi todas salen de capturas literales, como el campo `type` que escribe ASP.NET y el emisor de demostración del token, y su alta en `tools/docs-guard/dominios.txt` necesita la aprobación de una persona.

## 2026-12-14 (demo de Framework Concept: parches de dos dependencias transitivas)

El 2026-12-10 se publicaron dos vulnerabilidades altas en paquetes que la demo usa en forma indirecta. La auditoría de NuGet las informa como NU1903, y como en CI los avisos son error, la compuerta `fw-ok` quedó en rojo para todo PR que toque `Concepts/Framework-Concept/Demo/`. El código de la demo no cambia.

### Concepts/Framework-Concept/Demo/

#### Corregido

- **`Microsoft.Bcl.Cryptography` 10.0.16** (GHSA-jhxf-6qff-p2jg, CVE-2026-128145, denegación de servicio): `Microsoft.AspNetCore.Authentication.JwtBearer` traía la 10.0.2. Se fija con una referencia directa en `tools/FrameworkConcept.Receptor`.
- **`Microsoft.Extensions.Validation` 10.0.16** (GHSA-rqwp-67g9-2w53, CVE-2026-136568, denegación de servicio en ASP.NET Core): `Microsoft.AspNetCore.Components.WebAssembly` traía la 10.0.11. Se fija con una referencia directa en `src/FrameworkConcept.Content`.
- **Dónde:** las dos versiones van en `Directory.Build.props`, en un bloque propio de parches, fuera del bloque de la cadena de herramientas. No cambian el SDK, el workload ni `MauiVersion`. Cada referencia se quita cuando el paquete que trae la dependencia pida la versión corregida o una mayor.
- **Sin cambiar:** las demás versiones de paquetes y la versión del contenido (`versionado/contenido.json`, 1.0.0). La demo v1 → v2 sigue publicando la 1.1.0 con `-p:ContenidoVersion`.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-14. **Decidió:** el responsable del producto (PO), que el 2026-12-12 aceptó fijar estas dos versiones y fusionar después, tal cual, el PR de las guías sin nombres de host. **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`».
- **Alcance:** este PR (parches de dos dependencias transitivas de la demo).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras fusionar.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.


## 2026-12-12 (guías sin nombres de host: el runner de GitHub y una etiqueta de ejemplo)

El repositorio es público: en sus guías no van nombres de host ni IP de la casa. Desde el 2026-12-09 la CI del repositorio corre en `ubuntu-latest`, y las guías que describen esa CI todavía prescribían el runner propio.

#### Cambiado

- **`Concepts/Framework-Concept/`** (`00-Marco.md`, `03-Integracion-Y-Versionado.md`, `04-Estrategia-De-Pruebas.md`, `06-Procedimientos-PR-Integracion-Versionado.md`, `99-Anexos.md`, `Developer-Guide.md`): la compuerta corre en el runner de GitHub (`ubuntu-latest`). Los hechos de octubre conservan sus cifras y su fecha, y los runners propios de entonces dejan de nombrarse por su host. El emulador de las mediciones pasa a ser «el emulador de Android del laboratorio», también en `Demo/README.md`, `Demo/DISENO-RED-Y-AUTENTICACION.md` y dos comentarios de `Demo/` (`scripts/guion.sh` e `infra/keycloak/keycloak.sh`).
- **`Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/`** (`TEM-06-Compuertas-Y-CI.md` y `DocsAsCode-Developer-Guide-Parte-IV.md`): `docs-guard` corre en el runner de GitHub, efímero por construcción. Antes decía que el runner era propio.
- **Guías de GitFlow, de GitHub Actions y de pruebas E2E** (`Guides/GitFlow/`, `Guides/Despliegue/GitHub-Action-Guide/`, `Guides/Testing/`): los ejemplos que enseñan a usar un runner autoalojado usan la etiqueta de ejemplo `mi-runner` en lugar de la etiqueta con el nombre de un host. No cambia lo que enseñan: siguen siendo un runner autoalojado, con las mismas condiciones.
- **Sin cambiar:** las entradas anteriores de este CHANGELOG, que son registro.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-12. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`».
- **Alcance:** este PR (guías sin nombres de host).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras fusionar.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-12 (guía de la capa de IA en .NET 1.3.0: panorama de embeddings y vectores en memoria)

### Guides/IA/Dot-Net-Integration-AI-Layer-Guide/

#### Agregado

- **§8.8 «Vectores en memoria, a mano, en producción»:** la alternativa sin almacén para un corpus chico que sale de la aplicación, con un caso real anonimizado y sus cinco decisiones. Fragmentos por título con tope de caracteres, filtro por rol antes de puntuar, léxico y coseno fusionados por RRF (k = 60), caché por SHA-256 del modelo y el texto, y sólo léxico si no hay modelo de embeddings. Suma lo que cuesta y lo que no se midió.
- **§8.1, proveedor sin modelo de embeddings:** Anthropic no ofrece uno propio, nombra a Voyage AI y pide evaluar varios proveedores (REF-234). De ahí sale un modelo por función, a veces de dos proveedores, con su efecto en CTX-NUBE.
- **Referencias:** REF-234 (Anthropic, «Embeddings») y REF-235 (`DistributedCachingEmbeddingGenerator` de M.E.AI), verificadas en la fuente el 2026-12-12.

#### Cambiado

- **ADR-05 (§14.6):** alternativa (e), vectores en memoria a mano, y criterios explícitos para elegir entre memoria y almacén (origen del corpus, tamaño, instancias, búsqueda híbrida y permisos). La decisión del caso no cambia: (c); (e) queda para CTX-PROD con un corpus que sale de la aplicación y una sola instancia.
- **Capítulo 8:** la tabla 8.1 suma el caso de dos servicios en CTX-NUBE; la decisión del capítulo y los criterios de calidad nombran la §8.8. Las secciones 8.8 a 8.12 pasan a ser 8.9 a 8.13: sus anclas no cambian y las referencias que mostraban el número viejo se corrigen.
- **Versión 1.3.0**, `last_review` 2026-12-12.
- **Extensión** (`tools/contar.sh`, contra `main`): la Parte IV pasa de 5.861 a 6.443 palabras, sobre su tope de 6.000 (107 %); la Parte VII, de 10.823 a 11.069 (de 144 % a 148 %); los Anexos, de 13.638 a 13.692; el total, de 67.809 a 68.691 (de 113 % a 114 %). En `main` ya superaban su tope las Partes II (207 %) y VII, el Cierre, los Anexos y el total.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-12-12. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`».
- **Alcance:** este PR (panorama de embeddings en la guía de la capa de IA).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras fusionar.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-12-09 (la CI pasa al runner de GitHub)

### .github/workflows/

#### Cambiado

- **Runner:** `framework-concept-demo`, `mini-demo-movilidad`, `docs-guard` y `docs-enlaces-semanal` corren en `ubuntu-latest`, el runner de GitHub, y ya no en un runner propio. El repositorio es público: un runner propio dejaría correr en una máquina propia el código de un pull request de terceros. La guarda de mismo repositorio se conserva.
- **Cadena de herramientas en el workflow:** antes la ponía el runner. Ahora el SDK de .NET 10.0.403 se instala con `actions/setup-dotnet` (fijada por SHA) en una carpeta propia del job, para que la imagen no cuele otro parche, y el job del APK suma el workload set 10.0.403 con `maui-android`: son las versiones del último verde de la compuerta y del APK. La mini demo, que no tiene `global.json`, tomaba el SDK más alto del runner (10.0.404) y ahora usa el 10.0.403. Siguen saliendo de la imagen el JDK 21 (sólo queda fija la versión mayor), el Android SDK, Python y Node.js.
- **Sin cambiar:** `framework-concept-ios` ya corría en `macos-15` de GitHub.


## 2026-11-27 (guía de desarrollo y demo: servicio de subas reanudables con tus en .NET 10)

### Guides/Media-File/Tus-Service/

#### Agregado

- **`Tus-Net-Service-Devel-Guide.md`:** guía de estudio autocontenida, con índice y glosario, para quien nunca armó un servicio de archivos: el protocolo tus 1.0.0 pedido por pedido, el servidor con tusdotnet 2.12.0 (almacén, eventos, autenticación, estado de una suba, fila de archivo después de la suba, API con controllers, OpenAPI y Scalar), un cliente de navegador escrito a mano, la página Blazor Interactive Server, un cliente .NET con corte simulado, el contenedor y lo medido. Los fragmentos de código salen de la demo y se comprobaron línea por línea contra ella.
- **`Demos/`:** solución .NET 10 con `TusDemo.Web` (tus + API + Blazor) y `TusDemo.ClienteConsola`, `Dockerfile` con imágenes de parche fijo (`sdk:10.0.404`, `aspnet:10.0.15`), `compose.yaml` y `scripts/probar.sh`. Compilada y probada el 2026-11-27 en contenedores efímeros con turno de INFRA: 35 comprobaciones del servicio (entre ellas un corte a mitad de trozo que se retoma con la misma huella SHA-256), cliente .NET con corte y retoma, tres contrapruebas que quitan una validación por vez (id y `filetype`), imagen con uid 1654 y volumen que sobrevive al contenedor. Antes del merge pasó por una revisión independiente con verificación adversarial; lo confirmado se corrigió en el código, en las pruebas y en la guía.

#### Cambiado

- **`Guides/README.md`:** fila «Archivos y multimedia» en el índice.

#### Delegación del merge (Conformacion-Pull-Request-Automatico)

- **Fecha:** 2026-11-27. **Decidió:** el responsable del producto (PO). **Responsable de ejecutarla:** el agente que conduce la unidad.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`».
- **Alcance:** este PR (guía y demo tus).
- **Guarda:** G1–G4 (estado `clean` y todos los controles de la cabeza en éxito), techo de espera 120 minutos e intervalo de relectura 30 segundos. **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras leer que el merge dio.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-11-19 (conocimientos mudados a la base de conocimientos)

### Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Conocimientos/ y Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Conocimientos/

#### Quitado

- **Los ocho conocimientos de la capa de IA en .NET** (K1 a K8: `AI-Layer-Integration-Designing-Specification`, `AI-Layer-Console-Assistant-Building`, `AI-Layer-Verification-And-Acceptance`, `AI-Layer-Integration-Working-Method`, `AI-Layer-Conversational-Design`, `AI-Layer-Retrieval-Corpus-Functions-And-Deeplinks`, `AI-Layer-Testing-Strategy` y `AI-Layer-Chat-Console-Interface`) se mudaron a la base de conocimientos de la organización (repositorio privado), con versión 2.0 y secciones renumeradas a la forma de la base.
- **El conocimiento de especificación del sistema documentador** (`DocsAsCode-Designing-Specification` 1.4) y su plantilla A-01 se mudaron a la misma base: la pieza sale como 1.5, sin renumerar, con A-01 dentro de su §5.1. Los `doc_id` `ANX-SDEI-ESPECIFICACION` y `ANX-SDEI-FICHA-VACIA` quedan retirados.

#### Cambiado

- **Punteros:** en cada carpeta `Conocimientos/` queda un `README.md` que nombra los alias, dice cómo se citan hoy («`<Alias>` §N (base de conocimientos)»), cómo se leen las citas anteriores (contra el commit `8791fb1`) y, para la familia K, la correspondencia de secciones.
- **Referencias:** la guía de la capa de IA (`related`, cabecera, 0.6 y el caso de 13), el `LEEME.md` de las láminas, el README, el Marco y el esquema de frontmatter del cuerpo SDEI, el glosario, el colofón, las marcas «Compilado» de 17 y el anexo de verificación del libro DocsAsCode citan ahora por alias. 17.4 lleva una nota: describe la 1.4 tal como se compiló. Las procedencias fijadas por SHA (láminas, historial de la guía de diseño conversacional) no se reescriben. La versión del cuerpo SDEI y la edición 1.2.0 de la guía no cambian.


## 2026-11-18 (Framework Concept: la entrega de iOS corre en macos-15 de GitHub)

### .github/workflows/framework-concept-ios.yml

#### Cambiado

- **Runner:** el workflow corre sólo en `macos-15` de GitHub, por decisión del PO del 2026-11-18 para los repositorios públicos. El uso de los runners estándar de GitHub en un repositorio público es gratuito y sin límite de minutos ([documentación de GitHub](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)), y GitHub desaconseja los runners propios en repositorios públicos ([seguridad de Actions](https://docs.github.com/en/actions/reference/security/secure-use)). Se quitan el input `runner`, el job `elegir` y la rama del runner propio. Esto supera la elección de runner del 2026-11-02.
- **Versiones fijas:** se mantienen. El Xcode es el `.xip` fijado por SHA-256 y comprobado por `XCODE_BUILD`; el runtime de iOS se comprueba por `IOS_RUNTIME_BUILD`; el manifiesto de herramientas sigue registrando la imagen. La delegación del merge del 2026-10-25 (expediente 0001 de Framework Concept) cubre este PR.


## 2026-11-11 (Guía de diseño conversacional 1.0.0)

### Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Conversational-Design-Framework-Guide.md

- **Nueva guía de estudio (`GUIA-DISENO-CONVERSACIONAL` 1.0.0):** guía académica y general, para estudiantes, docentes y profesionales, sobre cómo diseñar la conversación de un asistente de producto por anillos de competencia (operar, dominio, lo de al lado, afuera). Capítulos 0–19 en cinco partes (fundamentos, marco, método por etapas E0–E7, producción y medición, integración), plantillas A.1–A.7, listas por perfil, glosario, 13 referencias verificadas (Google Conversation Design, Microsoft Learn, NN/g, arXiv), recorrido guiado y procedencia. Tres casos ilustrativos: Movilidad Urbana, Geometría y PushDispatch, este último presentado como producto diseñado desde cero. Enlaza con la guía de capa de IA (`Dot-Net-Integration-AI-Layer-Guide.md`) para la construcción.


## 2026-11-10 (Guía 18: cierre de deudas PD-01 y PD-02)

### Guides/IA/IA-Model/ — expediente 0001, folios 022–023

#### Cambiado

- **`06-Ajuste-Fino-Y-Alineacion.md`:** el tramo final del laboratorio 6.B quedó **servido de verdad** contra el banco: los dos bloques antes «[Ilustrativo]» llevan salidas reales (creación de `taller-qwen`/`taller-qwen-base` por API y comparación del paso 6 con `temperature 0, seed 42`); la corrida completa de entrenamiento se cortó por costo medido (~229 min proyectados) y rige la reducida con apartamiento declarado; `entorno_validado` 2026-11-10, `confidence: alta` (sigue `status: borrador`). Los modelos de prueba se borraron del banco con comprobación.
- **`09-Bases-Vectoriales-Y-RAG.md`:** la revisión del modelo de *embeddings* (`e8f8c211226b894fcb81acc59f3b34ba3efd5f42`, observada en descarga fresca) quedó fijada en los tres bloques «Protocolo de la cifra»; los descargos de vigencia remiten ahora a esa revisión.
- **`Cohesion-Global.md` §5:** la condición vigente del 6.B (decisión de ACT-03) se dio y quedó cerrada.

Constancias `verif-06b`/`verif-09b` y folios 022–023 en el expediente 0001 (`hdcm-dev/Lab-Documentos.Documentacion`). Compuerta local verde. La delegación del merge del 2026-11-07 cubre este PR.

## 2026-11-07 (Guía 18: guía de estudio sobre modelos de IA)

### Guides/IA/IA-Model/ — expediente 0001 (Guia-De-Estudio-IA-Model) de `hdcm-dev/Lab-Documentos.Documentacion`, `PROMPTs/Guides/18-IA-Model/OUTPUTs/`

#### Agregado

- **Guía de estudio sobre modelos de IA (15 piezas, 8 880 líneas):** raíz `IA-Model-Guide.md` (índice y mapa de lectura), `Marco-De-Referencia.md` (escenarios/contextos/actores y glosario), `Cohesion-Global.md`, `Convenciones.md` y los núcleos `01`–`11` (`IAM-01`…`IAM-11`: representación del lenguaje, transformer, del modelo base al asistente, datos y corpus, preentrenamiento y leyes de escala, ajuste fino y alineación, evaluación y métricas, inferencia local, bases vectoriales y RAG, multimodalidad, panorama abierto). Laboratorios corridos contra un banco Ollama local con salidas reales transcriptas; primera familia de `Guides/IA/` con frontmatter propio (`doc_id`, `owner`, `entorno_validado`, `traces`). Piezas en `status: borrador`; deudas declaradas PD-01 y PD-02 en el folio 021 del expediente.

### Delegación del merge (Conformacion-Pull-Request-Automatico 2.0, expediente 0001 de la guía 18)

- **Fecha:** 2026-11-07. **Responsable:** el responsable del producto (PO), por su regla general asentada en este CHANGELOG el 2026-11-01 (fila del PR común del expediente 0003 de DocsAsCode) («siempre para conformar los pr sigue `KB-privada/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`»; antes: «vos te encargas de todos los pr»). **Asiento del caso:** folio 021 §4 del expediente 0001 (`PROMPTs/Guides/18-IA-Model/OUTPUTs/Expedientes/0001-Guia-De-Estudio-IA-Model/`, en `hdcm-dev/Lab-Documentos.Documentacion`).
- **Alcance:** los PR del expediente 0001 de la guía 18 en `hdcm-dev/Lab-Documentos` y `hdcm-dev/Lab-Documentos.Documentacion`, incluido este PR común, que asienta la fila.
- **Guarda:** G1–G4; techo de espera 120 minutos; intervalo de relectura 30 segundos; estado `clean` y controles de la cabeza en éxito (al menos uno).
- **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras leer que el merge dio. El merge se anuncia a las otras sesiones que comparten el repositorio.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual; lo irreversible con consecuencia externa sale al PO.

## 2026-11-04 (SDEI: libro DocsAsCode Developer Guide y archivado de la guía de un solo archivo)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — resolución 099 del expediente 0003 de DocsAsCode, §5.6, PR 8

#### Agregado

- **`DocsAsCode-Developer-Guide.md` (`DOC-SDEI-LIBRO`):** el libro del cuerpo, edición de lectura sobre las fuentes en `31660d3`. Partido por Parte (resolución 99 del expediente 0003, 2026-11-07): la raíz lleva el índice general y el glosario-índice (anexo A); nueve piezas `DocsAsCode-Developer-Guide-Parte-0`, `-I` a `-IV`, `-V-a`, `-V-b`, `-VI` y `-Anexos` (B a J), con navegación «anterior · índice · siguiente», ninguna por encima de 100 KB ni de 7 mermaid; las anclas internas y la entrante del conocimiento se remapean.
- **Referencias (AC-39):** 24 entradas nuevas, secciones «Software» e «Industria y estándares», y la reverificación del 2026-11-01 en 23 entradas existentes.

#### Cambiado

- **Co-cambios de las intervenciones editoriales** en temas, anexos, ejemplos, `tools/docs-guard/README.md` y el conocimiento: control y compuerta (P-13), atraso y deriva (P-18), `CL-08` en los cuatro escenarios, `mermaid-arroba` en PR-4, la regla R-06 en `Como-Decidir.md`.
- **Remisiones a la guía de un solo archivo (AC-38):** apuntan a la etiqueta `sdei-v2.0.0-borrador`; las trazas de `README.md` y `Guides/README.md` van a `IDX-SDEI`.

#### Eliminado

- **`Sistema-Documentador-Tecnico-Guide.md` (`DOC-SDT-0001`):** queda archivada en la etiqueta `sdei-v2.0.0-borrador` (P-08).

## 2026-11-02 (SDEI: prueba extendida de ayuda por rol, audiencias y entrega)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/Prueba-Ayuda-Por-Rol/ — resolución 399 del expediente 0003 de DocsAsCode (ciclo 3), §5.2.3, paso 4

#### Agregado

- **`Audiencias/` (A-15, B-12; E-1 a E-6), con contenido ficticio declarado:** registro `AUD-DEMO-AYR` con tres roles en jerarquía y el integrador (E-1); dos alcances resueltos en un servidor en memoria (E-2); panel y paquete, con el `.resources` compilado revisado (E-3); dos documentos OpenAPI con `AddOpenApi`, el de integradores detrás de autorización (E-4); formulario con `[Display]`, pista y error interpolados desde `RN-DEMO-ASUNTO` y traza desde su ficha (E-5); visibilidad del repositorio contra el nivel de cada página (E-6). Ocho pares rojo/verde; la consola sale con 0 sólo si todos se comportan como se espera. Lo `restringido` y lo `interno` se plantan en memoria y no quedan como archivo.
- **`_requisitos.md`:** filas `RD-28` a `RD-32` para las páginas de la prueba extendida.

#### Cambiado

- **`README.md` de la prueba:** sección «La prueba extendida: audiencias y entrega», con la tabla de pares y lo medido (`ValidationMessage` sin `id`; `InputText` con `aria-invalid` y sin `aria-describedby`). El empaquetado de satélites `.resx` en MAUI Android sigue sin medir.
- **`TEM-05`:** §3.3 cita la prueba extendida; la prueba pareada y la medición de `aria-describedby` remiten a su salida.
- **`.devcontainer/devcontainer.json`:** restaura también `Audiencias/`.

## 2026-11-02 (SDEI: temas de lectura por agentes, ayuda en el punto de uso y familias de controles)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — resolución 399 del expediente 0003 de DocsAsCode (ciclo 3), §5.2.1, paso 3

#### Agregado

- **`TEM-05` §3.5 «Ayuda en el punto de uso» (C-07; B-01 a B-11):** capas `etiqueta · pista · info · ejemplo · validacion`; números interpolados desde la regla y letra escrita por una persona; traza desde la ficha de la regla con `muestra`, `valida` y `contiene`; `contexto: <app>/<id>` con el mapa derivado; paneles y portales (resolvedor en el servidor, el enlace no transfiere permiso, el paquete lleva sólo `publico`); plataformas de guía sólo como canal que dirige; WCAG 2.2 3.3.1, 3.3.2 y 3.3.3, con `aria-describedby` en las pruebas de la interfaz; asistente condicional como propuesta rotulada. Es sección, no tema nuevo (B-04b).
- **`TEM-04` §3.6 (C-06; A-04, A-10, B-10):** el agente lee con la audiencia de su usuario; filtro único para página, `.md`, `llms.txt` y MCP con el token del usuario; `canal_agente` como propuesta de la mesa sin puntuar; la trifecta como riesgo.
- **`TEM-06` §1.3 (C-08; A-11, B-05):** las trece familias de controles de la resolución, todas en «avisa» hasta tener su par rojo/verde corrido; ninguna implementada.
- **Referencias:** W3C, criterios 3.3.1 y 3.3.3 de WCAG 2.2, citados por `TEM-05` §3.5.

#### Cambiado

- **`TEM-04` (C-06; A-04):** se renombra «Lectura por agentes»; «Doble audiencia» queda como nombre anterior. El archivo conserva su nombre hasta el PR del libro, para no romper enlaces.
- **`01-Mapa.md` (C-10):** `TEM-04` con su nombre nuevo y fila «Necesito… escribir la ayuda de un campo» hacia `TEM-05` §3.5.
- **`README.md` del cuerpo (C-11):** tabla de contenido con el nombre nuevo de `TEM-04` y la sección nueva de `TEM-05`; versión `2.0.0-borrador.2`.
- **Remisiones:** la navegación de `TEM-03` y `TEM-05` nombra el tema 04 por su nombre nuevo.
- **`TEM-05` (C-07; A-05 a A-09; P-15 intacto):** `roles` pasa a la regla de entrega con jerarquía (`incluye:`), tipo de alcance, superficies, cuatro niveles con su punto de aplicación y la prueba pareada, y la API por exposición; se reescriben la definición de «Rol» (ahora «Audiencia y regla de entrega») y la columna de la tabla por escenario, sin tocar a qué traza `ESC-SDEI-3`; título, diagrama, preguntas, criterios y plantilla hablan de regla de entrega; `agente` sale de `audience` (A-04); la asociación con `aria-describedby` ya no se atribuye a criterios de WCAG sin entrada en las referencias.

## 2026-11-02 (SDEI: vocabulario de audiencias y entrega)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ y tools/docs-guard/ — resolución 399 del expediente 0003 de DocsAsCode (ciclo 3), §5.2.1, paso 2

#### Agregado

- **Glosario (C-01; A-01, A-02, A-04 a A-06, A-12, B-01, B-04, B-07):** audiencia (orienta, no da ni quita acceso; la cita ISO/IEC/IEEE 26514:2022 queda «sin verificar»), regla de entrega, dimensiones de entrega, nivel de acceso, punto de aplicación, jerarquía, lector, registro de audiencias, punto de uso, microtexto, capa e identificador de contexto; «Doble audiencia» queda como nombre anterior de `TEM-04`; «Rol» remite primero a audiencia (y después a la regla de entrega) y «Contexto» se distingue de `contexto:`.
- **Esquema (C-05; A-12, B-07):** campo opcional `delivery:` (regla de entrega, cerrado al registro de audiencias), `contexto: <app>/<id>` en la página de ayuda, `doc_type: registro-audiencias` y prefijo `AUD-` (en el anexo, en `prefijos.txt` y en `cuerpo.schema.json` y `ayuda.schema.json`, que sólo comprueban la forma). Sin migración. Los controles `audiencia-vocabulario`, `delivery-clave-cercana` y `contexto-resuelve` quedan descritos como «avisa» y sin implementar: entran con el expediente de herramienta, cada uno con su par.
- **Referencias (C-09):** sección 9 con las fuentes de §3.4 de la resolución y las 16 que reabrió la refutación 385, cada una con su fecha de consulta (2026-11-01 o 2026-11-02); la ayuda de campo de Salesforce queda «sin verificar» y sin entrada (403).

#### Cambiado

- **Referencias (C-09):** la cita ISO/IEC/IEEE 26514:2022 pasa de «Verificación: V» a «sin verificar», como dice el glosario.
- **Marco §2.5 (C-02; A-03, A-09):** la fila «Audiencias» pasa a «Audiencias típicas» y pierde «agente»; filas nuevas «Superficies» y «Canales de ayuda»; la confidencialidad de `ESC-SDEI-2` dice que el paquete lleva sólo `publico`, en texto y en recursos compilados. Las descripciones de `ESC-SDEI-1` y `ESC-SDEI-4` dejan de contar al agente como audiencia.
- **Marco §4 (C-03; A-05, A-07, B-04):** exponer o ensanchar la documentación de una API es H por cambio y cambiar la jerarquía es H (`ACT-SDEI-1`); desarrollo decide la clave y la ubicación del microtexto, no su letra (`ACT-SDEI-3`); un actor no es una audiencia.
- **`agente` sale de `audience` (C-04; A-04, R3-04 c)** en `00-Marco.md:11`, `TEM-04-Doble-Audiencia.md:11` y el ejemplo de `TEM-04-Doble-Audiencia.md:263`. El valor sigue en el vocabulario del esquema como heredado, porque la resolución no migra.

## 2026-11-01 (SDEI: ajustes de coherencia del cuerpo)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — cuerpo `SDEI`, expediente 0003 de DocsAsCode, ajustes AC-01 a AC-36 (salvo AC-24)

#### Cambiado

- **Términos (AC-01 a AC-10, P-13 y P-14):** el «comentario» de `TEM-01` pasa a «nombre de una localidad»; el ejemplo de fila del RRD es la `RD-01` real; letra, intención y comportamiento quedan fijados; «deriva» es contenido frente a código y el SHA frente a la rama principal es «atraso» (las 12 apariciones de «desfase»); control, compuerta y compuerta de escalón; PR-7 «fijadas y referencias» y «siete grupos más `autoprueba`»; fila `FC` en el registro del anexo; glosario con seis familias de siglas, los `AK` que existen y 17 entradas nuevas, en orden alfabético.
- **Datos vencidos (AC-11 a AC-17, P-10 y P-12):** `traces: []` contado en pasado; cita del workflow por SHA y bloque; enlace al tema 07; sin «en redacción»; motivo de `TEM-SDEI-nn` con el caso vigente; `080f158` pasa a «PR #19, merge `e3841b6`» con nota de equivalencia, y el guion de `TEM-07` hace `checkout` de `e3841b6`; las remisiones a `evidencia/E1-U4b/` llevan URL al SHA de la corrida U25 de Lab-Documentos.Documentacion, y la fila de Docusaurus de `04-adopciones.sh` queda «no reproducido».
- **Ayuda por rol (AC-18 y AC-19, P-15):** `TEM-05` dice a qué traza la página según el escenario y suma la pregunta por la unidad de la pantalla; las siete páginas en castellano de `Prueba-Ayuda-Por-Rol` trazan a `CU-1000x@versión` de la unidad Web de Lab-Geometria en `5f07b12`, con RRD propio (`RD-21` a `RD-27`), `translation_of` alineado, el paso de previsualizar y el aviso de la baja. **Desvío de AC-19:** la comprobación «sin avisos `traza-no-verificable`» se sustituye por la corrida con `--fuente` contra ese SDD (8 de 8 resueltas), porque cerrar los avisos en la CI exige el `source.lock` que P-15 deja para después; el trabajo de CI con `--fuente` queda como deuda, que se cierra con el expediente de herramienta que lo agregue junto con el `source.lock` de la prueba.
- **Marco y temas (AC-20 a AC-23, P-16 a P-18 y P-21):** escenarios compuestos por unión; fila «Clases activas por defecto» con altas y bajas con motivo y lo no presente en el ejemplo, medido en su SHA; quién decide 1b en `ESC-SDEI-1` (`ACT-SDEI-2`); el carril programado cuenta atraso y A1 mide la deriva por símbolo (deuda: A1 sin programar); `TEM-07` con el hecho fechado de IA.SDD@`bac7e48`.
- **Ejemplos (AC-25 a AC-31):** línea del error de la demo (`:63`); clases CL-05 y CL-01 en la tabla de la demo; frontmatter, ancla y encabezado de ficha reales en el anexo del esquema y en `TEM-03`; marca `[Salida registrada: …]`; `Como-Decidir` cita `PE-02`; el Marco cuenta las tres aplicaciones de MovilidadUrbana; `Examples/Lanzar-Example.md` reescrito como guía práctica genérica, con versiones fijas y sin datos del entorno (el tool-prompt saneado vive en Lab-Documentos.Documentacion).
- **Forma (AC-32 a AC-36, P-05 y P-11):** «una etiqueta por versión»; la etiqueta de runner deja de escribirse en la prosa del cuerpo y se nombra como parámetro por plataforma; H1 «Tema 0n — …» y sección «Fuentes y observaciones» en los siete temas; pie de navegación uniforme e índice en la instancia de «Cómo intervenir»; fila «Estilo y lengua» en las convenciones del Marco.

## 2026-11-01 (DocsAsCode: PR común del expediente 0003)

### tools/docs-guard/, scripts/ y Guides/ — resolución 099 del expediente 0003 de DocsAsCode, §5.6, PR 3

#### Agregado

- **Control `mermaid-arroba` en PR-4** (`dg.py mermaid-arroba`, llamado desde `estructura` en `scripts/ci-local.sh`; P-20): en un bloque mermaid, una arroba seguida de un nombre con punto (`ID@1.0`) da rojo. GitHub la toma como autoenlace de correo y el diagrama sale con «Unsupported markdown: link», aunque `mermaid.parse` dé verde. También da rojo `ID#64;1.0` en una etiqueta con HTML (`<br/>`, `<b>`): ahí la entidad vuelve a ser arroba antes del markdown y el diagrama se rompe igual. Se escribe `ID#64;1.0` en una etiqueta sin HTML, que dibuja el literal válido `ID@1.0`. Los comentarios `%%` no se miran. La autoprueba suma su par rojo y verde (`fixtures/mermaid-arroba/`).

#### Corregido

- **`prefijos.txt`: `PE` es «patrón de ejemplo»** (P-14), como dice el anexo del esquema; el registro decía «pregunta de evaluación».
- **Dos diagramas que GitHub no dibujaba** (AC-24): las etiquetas con `ID@1.0` del anexo `Esquema-Frontmatter-Y-Prefijos.md` y de `docs/_requisitos.md` de la mini demo pasan a `ID#64;1.0`, como pide la resolución, y el texto que iba después de `<br/>` se parte en un nodo propio: con HTML en la misma etiqueta la entidad vuelve a ser arroba y el dibujo sigue roto. Sin HTML, GitHub dibuja el literal válido `traces: [ID@1.0]`.

#### Delegación del merge (Conformacion-Pull-Request-Automatico 2.0)

- **Fecha:** 2026-10-25. **Decidió:** el responsable del producto (PO). **Asiento:** folio 006 §1 del expediente 0003 de DocsAsCode (`PROMPTs/DEVs/Enchacement/01-Replanteo-Y-Analisis/OUTPUTs/Expedientes/0003-Reedicion-DocsAsCode-Y-Especificacion/actuaciones/006-providencia-delegacion-y-lote-del-po.md`, en `hdcm-dev/Lab-Documentos.Documentacion`), que responde la P-09 de la resolución 099.
- **Testimonio del PO (regla general, literal):** «siempre para conformar los pr sigue `KB-privada/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md`»; antes había dicho: «vos te encargas de todos los pr».
- **Alcance:** los PR del expediente 0003 en este repositorio, incluido el primer merge (este PR común, que asienta la fila), y la creación de la etiqueta de archivo `sdei-v2.0.0-borrador` (folio 006 §1).
- **Guarda:** G1–G4: estado `clean` y al menos un control de la cabeza, todos en éxito; techo de espera 120 minutos e intervalo de relectura 30 segundos, los de la delegación del expediente 0002 en este repositorio, que el folio 006 no cambia. Cuando corresponde, el merge se anuncia a las otras sesiones que comparten el repositorio (folio 006 §1).
- **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras leer que el merge dio.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual; también lo irreversible con consecuencia externa, que sale al PO con sugerencias y valor por defecto, como en la delegación del expediente 0002.

## 2026-11-01 (Framework Concept: libro unificado y Conocimiento)

### Concepts/Framework-Concept/ — prompt 04 del PO

#### Agregado

- **`MAUI-Framework-Developer-Guide.md` (FC-GUIA-LIBRO):** el libro unificado y autocontenido que reúne la guía, los temas 00–08, el anexo y la demo. Tiene índice, cinco partes (fundamentos, mecanismo, ingeniería, práctica e industria) y anexos A–H. Pasó por las seis intervenciones editoriales: contenido, académica, estilo, ortotipográfica con diseño editorial, y corrección de pruebas. Una mesa de especialistas lo revisó por núcleos conceptuales y lo verificó de forma adversarial. Lo que es propuesta (dictámenes 050–058, E04/V1S) o especulación (el caso BNA+) va marcado como tal.
- **`Conocimientos/Knowledge-App-Hibrida-OTA-Offline-First.md`** y su README: conocimiento reutilizable para construir una app con estos principios.
- La portada y el Developer-Guide enlazan al libro, y el Developer-Guide sigue siendo el índice.

## 2026-10-30 (Framework Concept: login tradicional y botón «Bloquear»)

### Concepts/Framework-Concept/Demo — pedido del PO

#### Agregado

- **Login tradicional, puente 1.2.0** (`TablaDeMetodos`, `contrato.json`, `versionado/puente.json`, `auth.session` 1.1.0): la app arranca con su precarga y muestra un formulario propio de usuario y clave, sin navegador. Usa un método nuevo, `auth.signInWithPassword`. La credencial cruza una sola vez y el cascarón la canjea en el emisor y la descarta (`SesionDelUsuario`, `ClienteDelEmisor`, `FlujoOidc.CuerpoDelIngresoConClave`). Es ROPC solo porque Keycloak no trae el endpoint del borrador IETF «OAuth 2.0 for First-Party Applications». `-p:FcModoDeIngreso=Formulario|Navegador` (por defecto `Formulario`) llega al contenido como `SesionInformada.modoDeIngreso`.
- **Revisión del login tradicional:** el id_token se valida (`iss`, `aud`/`azp`, `exp`) en los dos ingresos (`FlujoOidc.ValidarIdToken`); espera creciente tras cada `invalid_grant` y `bruteForceProtected` en el realm de ensayo; el `error_description` del emisor no llega al log; «Bloquear» suelta el access y sólo aparece con `auth.session` ≥ 1.1.0 (`SesionDelContenido.PuedeBloquear`); `auth.signIn` informa siempre «Completá el ingreso en el navegador…». La §3.7 aclara que es un bloqueo de la app y que `FcPantallasDeSesion=Cascaron` ingresa por navegador.
- **`auth.lock` y el botón «Bloquear»** (`PuertaDeSesion.razor`): con la sesión activa y el desbloqueo activado, bloquea la app enseguida. Al desbloquear se abre el diálogo del sistema (en el g42, el patrón).
- **Realm de ensayo** (`infra/keycloak/realm-fc-demo.json`): `directAccessGrantsEnabled` en `fc-demo-app`, solo para el emisor de ensayo. Un Keycloak ya levantado hay que reimportarlo.

#### Corregido

- **Las páginas tocaban datos antes de la sesión** (`PuertaDeSesion.razor`, `SesionDelContenido.cs`, `Inicio.razor`, `Localidades.razor`): mientras `auth.status` estaba en vuelo, la puerta dejaba pasar la página e `Inicio` llegaba a `documents.put` (-32005 «Ingresá con tu cuenta»). Ahora la página se monta solo cuando la sesión ya se conoce y está abierta (o en modo Dispositivo).

### Concepts/Framework-Concept — documentación para desarrolladores

#### Cambiado

- Guía, demo y capítulos al día con `main` 5b7c230: puente 1.2.0 y `auth.session` 1.1.0; ingreso por defecto con el formulario del contenido (`FcPantallasDeSesion=Contenido`, `FcModoDeIngreso=Formulario`), variantes Navegador (RFC 8252) y Cascaron; ROPC sólo con el emisor de ensayo (en producción, OAuth 2.0 for First-Party Applications); «Bloquear» y bloqueo a los 5 min en segundo plano; `FC_KC_HOSTNAME` para teléfonos por túnel.
- TPR del g42 con APK Release (folio 049, NO CUMPLE); dictamen 050 aprobado (C-min no se adopta); E04 y V1S registrados como ensayos en ramas no fusionadas, con las decisiones abiertas del PO (folios 050, 052, 053); dictamen UX 054 registrado como propuesta sin implementar.

#### Agregado

- «Empezá acá» en la portada, tabla de modos de compilación, receta para teléfono real por túnel, tabla ensayo/producción (FC-TEM-07) y equivalentes de la industria en el glosario.

## 2026-10-30 (Framework Concept: el login es una página del contenido)

### Concepts/Framework-Concept/Demo — decisión del PO

#### Cambiado

- **La cara del ingreso y del desbloqueo pasa al contenido dinámico** (`Shell/Auth/PresentadorDeSesion.cs`, `ConfiguracionDelCascaron.cs`, `FrameworkConcept.Shell.csproj`, `DISENO-RED-Y-AUTENTICACION.md`): la puerta de sesión del contenido (`Content/Auth/PuertaDeSesion.razor`) ya no queda tapada por las pantallas XAML del cascarón y se actualiza sin tienda. El canje, los tokens y el diálogo del sistema siguen en el cascarón (`auth.session`). Nueva propiedad `-p:FcPantallasDeSesion=Contenido|Cascaron` (por defecto `Contenido`). Verificado en el moto g42.

## 2026-10-29 (Framework Concept: TPR del g42 medido por el cascarón)

### Concepts/Framework-Concept/ — expediente 0001, folio 049

#### Cambiado

- **Marca `primer-render` por el cascarón** (`Shell/Pages/ContenidoPage.xaml.cs`, `Tools/LectorDeTpr.cs`, `LectorDeTprTests`): al llegar «Listo», el cascarón lee del WebView la hora de la marca y la escribe con la etiqueta `FC` y el `tpr=` contado desde el inicio del proceso. El lector usa ese valor cuando está. No cambia el contrato del puente.
- **TPR en el moto g42** (`99-Anexos.md` §6, `Developer-Guide.md`, `01-Actualizacion-Sin-Tienda.md`, `Demo/README.md`): pasa de **NO OBTENIDO** a **NO CUMPLE**. Con el APK Release: 6 874 a 7 309 ms en régimen y 9 152 ms en el primer arranque; el umbral es 5 000 ms. Se abre la condición de revisión (2) de P1.

## 2026-10-29 (Framework Concept: estado del tramo A5)

### Concepts/Framework-Concept/ — expediente 0001, folio 048

#### Cambiado

- **Tramo A5** (`03` §7, `06` y §9, `Developer-Guide.md`, `99-Anexos.md` §6): la guía decía que no había corrida del workflow con `run_id` y que `main` no estaba protegida. Las dos cosas ya están, verificadas por la API. La corrida completa con compuerta y APK es la `40847315104`, en `hpdev-runner-dev`; la omisión declarada (PR sin `Demo/`), la `40738280836`; y `main` exige `fw-ok` (estricto y también para administradores). Sigue pendiente la prueba de un PR en rojo con M-13.

## 2026-10-29 (Framework Concept: runner de hpdev, Keycloak y TPR en el g42)

### Concepts/Framework-Concept/ y el comentario de framework-concept-demo.yml — expediente 0001, folios 046 y 047

#### Cambiado

- **TPR en el moto g42** (`99-Anexos.md` §6, `Developer-Guide.md`, `01-Actualizacion-Sin-Tienda.md`, `Demo/README.md`): pasa de «sin medir» a **NO OBTENIDO**, con las cotas medidas el 2026-10-28 (folio 047). El contenido llega a «puente Listo» de 7,3 a 7,7 s, pero la marca `primer-render` no llega al logcat porque el WebView del teléfono no reenvía la consola: el TPR queda acotado entre 4,4 y 7,7 s. La condición (2) de P1 sigue abierta.
- **Runner**: el glosario, la fila `run_id` del anexo, `03` §8, `06` §8.2 y el comentario del workflow nombran `hpdev-runner-dev`. Ese runner lleva la misma etiqueta `[self-hosted, i7infra-dev]`, que no cambia, y su entorno se verificó: SDK 10.0.403, maui-android 10.0.110, sin `docker.sock` ni KVM. `i7infra-runner-dev` volvió con la misma etiqueta: el campo `runner_name` dice cuál corrió.
- **Keycloak** (`Demo/README.md`, `Demo/infra/keycloak/keycloak.sh`): la IP de ejemplo se describe por su función («la máquina que sirve Keycloak»), no por la máquina del laboratorio.

## 2026-10-28 (Framework Concept: IDs en su propio espacio)

### Concepts/Framework-Concept/ y tools/docs-guard/prefijos.txt — expediente 0001

#### Cambiado

- **IDs del Framework Concept** con prefijo propio: `TEM-01`…`TEM-08`, `GUIA-INDICE`, `MARCO-REFERENCIA` y `ANEXO-99` pasan a `FC-TEM-01`…`FC-TEM-08`, `FC-GUIA-INDICE`, `FC-MARCO-REFERENCIA` y `FC-ANEXO-99` (`doc_id`, `traces` y citas en el texto, 215 apariciones en 12 archivos). Chocaban con los IDs del cuerpo SDEI y de otras guías, y el control `id-duplicado` de docs-guard (PR #31) los marcaba en rojo. Se quita de `00-Marco.md` la traza a `MAPA-CONCEPTUAL`, que el Framework Concept no declara.
- **`tools/docs-guard/prefijos.txt`**: registra el prefijo `FC` (interno).

## 2026-10-28 (Framework Concept: enlaces del folio 042 en el anexo)

### Concepts/Framework-Concept/ — expediente 0001, constancia 043

#### Añadido

- **`99-Anexos.md`**, tabla «Enlaces a los folios y ensayos citados»: fila del **folio 042** (la guía lo cita en cuatro lugares y no tenía enlace) y enlace «TPR en emulador» a `E03-Red-Y-Autenticacion/P1-TPR-EN-EMULADOR.md` en la fila E03. Es lo único del PR #14 que `main` no tenía; el resto de ese PR quedó superado por el folio 042 y se cierra sin fusionar.

## 2026-10-28 (compuerta E1-G: frontmatter que un lector YAML acepta)

### tools/docs-guard/ y scripts/ci-local.sh — expediente 0002 de DocAsCode, compuerta E1-G

#### Añadido

- **`dg.py esquema`** (grupo `PR-2`): regla `frontmatter-no-yaml`. Un valor sin comillas que contiene «: » no es YAML válido y un lector estricto (un generador de sitio, un agente) rechaza todo el frontmatter. Bloquea en el cuerpo nuevo y avisa en lo heredado. Fixtures `esquema-yaml/rojo` y `verde` en la autoprueba.

#### Cambiado

- **`README.md`** del cuerpo `SDEI`, **`TEM-03-Topologia-Y-Versionado.md`** y **`TEM-06-Compuertas-Y-CI.md`**: `description` entre comillas. El README además actualiza la fila «Estado»: los siete temas ya están escritos.
- **`fixtures/url-fecha/obsoleto/a.md`**: `description` entre comillas.

## 2026-10-28 (compuerta E1-G: reparaciones de cierre del escalón 1)

### .github/workflows/ y punteros de lectura — expediente 0002 de DocAsCode, compuerta E1-G

#### Cambiado

- **`docs-guard.yml`**: corre también en `push` a `main` y por `workflow_dispatch`, para que la corrida sobre el commit de merge quede registrada (criterio G-b).
- **`framework-concept-demo.yml`**: `actions/checkout` fijada por SHA (v4.2.2), como el resto de los workflows.
- **`README.md`** raíz y **`Guides/README.md`**: la ruta de lectura apunta al README del cuerpo `SDEI` en lugar de la guía de un solo archivo, que está `obsoleta`. El README raíz nombra `AGENTS.md` como entrada para agentes.
- **`README.md`** del cuerpo `SDEI`: el diagrama de rutas ya no marca los temas «en redacción»; los siete tienen archivo.
- **`00-Marco.md`** (definición de traza), **`01-Mapa.md`** §3 y **`README.md`** del cuerpo (ruta «intervenir»): aclaraciones que pidió la prueba de lectura de E1-G: qué comprueba una traza sin versión, que `traces-resolve` no depende de `corpus_id`, qué hacer con una página desactualizada que no traza a ninguna ficha y por qué ruta entra alguien que recién llega.

## 2026-10-27 (la guía de un solo archivo pasa a obsoleta; `url-fecha` ampliado)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — cuerpo `SDEI`, expediente 0002 de DocAsCode, unidad E1-U4f

#### Cambiado

- **`Sistema-Documentador-Tecnico-Guide.md`** (`DOC-SDT-0001`): `status: obsoleto`. Suma un aviso con su reemplazo (el cuerpo `SDEI`) y una tabla de destinos «sección vieja → `doc_id` nuevo» con las 47 secciones, el ancla de destino y la cobertura (completa o parcial, con lo que no se trasladó). El texto original no cambia; se archiva en la versión siguiente del cuerpo.
- **`README.md`** del cuerpo y **`01-Mapa.md`**: la ruta «aprender» ya no pasa por la guía de un solo archivo; su fila de la tabla de contenido dice `obsoleto` y enlaza la tabla de destinos.
- **`TEM-06-Compuertas-Y-CI.md`** y **`99-Anexos/Criterios-De-Calidad.md`** (`CQ-11`): `url-fecha` está en `PR-7` y bloquea en el cuerpo nuevo.
- **`TEM-07-Marco-SDD.md`**: la cita de las reglas del marco SDD lleva fecha de consulta.

### tools/docs-guard/ y scripts/ci-local.sh — unidad E1-U4f (E-F7)

#### Añadido

- **`dg.py url-fecha`** (grupo `PR-7`): toda URL y toda cita por dominio en un code span lleva, en su párrafo o fila, la fecha de consulta o la cita enlazada al anexo de referencias. Bloquea en el cuerpo nuevo salvo en documentos `obsoleto`; avisa en lo heredado. Fixtures `url-fecha/rojo`, `verde` y `obsoleto` en la autoprueba.

## 2026-10-27 (temas 04 a 06 del cuerpo del sistema documentador)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — cuerpo `SDEI`, expediente 0002 de DocAsCode, unidad E1-U4c

#### Añadido

- **`TEM-04-Doble-Audiencia.md`** (`TEM-SDEI-04`): una fuente para personas y agentes; canales por escenario y contexto, `AGENTS.md` como puntero, índice derivado del frontmatter y la compuerta anti-inyección, con ensayo reproducible.
- **`TEM-05-Ayuda-Al-Usuario-Final.md`** (`TEM-SDEI-05`): ayuda derivada de la especificación, traza con versión, divergencias declaradas y rol como contexto que se resuelve en el servidor, con ensayo de `traces-resolve` sobre la mini demo.
- **`TEM-06-Compuertas-Y-CI.md`** (`TEM-SDEI-06`): los dos carriles, la regla de bloqueo de cinco condiciones, pares rojo/verde, seguridad del runner y plantilla para dar de alta un control.
- **`99-Anexos/Referencias.md`**: entrada `ref-gitlab-testing-sf` (GitLab, *Documentation testing*).

#### Cambiado

- **`README.md`** del cuerpo: las filas de `TEM-04` a `TEM-06` de la tabla de contenido enlazan a sus archivos.
- **`TEM-03-Topologia-Y-Versionado.md`** y **`TEM-07-Marco-SDD.md`**: sus pies enlazan a `TEM-04` y a `TEM-06` (antes «en redacción»). Los temas 04 a 06 usan los seis encabezados sin número, igual que 01 a 03 (VER-T07).
- **`00-Marco.md`** §6, **`PE-01`** y **`EJR-SDEI-04`**: el caso 60/80 es el largo del nombre de una localidad (`RN-LOC-01`), como dice la ficha verificada contra el código, no el de un comentario.

## 2026-10-27 (TEM-07 y proceso «Cómo intervenir»)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — expediente 0002 de DocAsCode, unidad E1-U4d

#### Añadido

- **`TEM-07-Marco-SDD.md`** (`TEM-SDEI-07`, borrador hasta el escalón 2): integración del sistema documentador con un marco SDD, con los seis encabezados del tema en la forma de los temas 01 a 03, la frontera «se cita / se agrega / decide una persona» por clase de pieza y un ensayo de `traces-resolve` contra el SDD de Lab-Geometria en `5f07b12` (las versiones congeladas en `_legacy/` vuelven ambiguo el registro).
- **`Examples/Como-Intervenir.md`** (`GP-SDEI-INTERVENIR`): plantilla del proceso en cinco pasos con bloques `entradas` / `salidas` / `validaciones`; el paso «validar» corre `scripts/ci-local.sh`.
- **`Examples/Como-Intervenir-Lab-Documentos.md`** (`GP-SDEI-INTERVENIR-LD`): la instancia de una página para este repositorio, con las guías prácticas de los ejemplos.
- **`99-Anexos/Referencias.md`**: GitHub (2026) Spec Kit, Kiro (s. f.) y Nygard (2011).

#### Cambiado

- **`README.md`** y **`01-Mapa.md`** del cuerpo: filas de la tabla de contenido y enlaces de la ruta «intervenir».

## 2026-10-27 (temas 01 a 03 del cuerpo del sistema documentador)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — cuerpo `SDEI`, expediente 0002 de DocAsCode, unidad E1-U4b

#### Añadido

- **`TEM-01-Sistema-Documentador.md`** (`TEM-SDEI-01`): qué es un sistema documentador, arquitectura de referencia, el portal de un proveedor de notificaciones como caso de industria, adopciones públicas con fecha (docs as code, referencia desde OpenAPI, lint de prosa) y un inventario hecho por comando.
- **`TEM-02-Ciclo-Documental.md`** (`TEM-SDEI-02`): las fases 1a a 5 y el control de deriva, el registro de requerimientos documentales con criterio Dado/Cuando/Entonces, estados del documento y la plantilla de cláusula.
- **`TEM-03-Topologia-Y-Versionado.md`** (`TEM-SDEI-03`): las cuatro topologías, las anclas de versión, la regla del mismo pull request y adopciones públicas con fecha (documentación junto al código, rama por versión, copias versionadas).
- **`99-Anexos/Referencias.md`** §7: SemVer, Keep a Changelog, Diátaxis, GivenWhenThen y doce repositorios públicos citados por commit.

#### Cambiado

- **`README.md`** del cuerpo: la tabla de contenido enlaza los tres temas. **`01-Mapa.md`**: su siguiente documento es el tema 01.

## 2026-10-27 (AGENTS.md de la raíz)

### Raíz, scripts/ y tools/docs-guard/ — expediente 0002 de DocAsCode, unidad E1-U4e

#### Añadido

- **`AGENTS.md`**: puntero para agentes de código y puerta de la ruta «agente» del cuerpo `SDEI` (D27). Dice qué es el repositorio, qué leer y en qué orden (README del cuerpo, convenciones del Marco, esquema de frontmatter, glosario, Mapa), cómo validar con `scripts/ci-local.sh`, qué puede proponer un agente y qué es clase H, y enlaza los anexos de referencia. Cambiarlo es clase H.
- **`tools/docs-guard/excepciones.txt`**: primera excepción con huella (AK-3): `AGENTS.md` queda fuera de AI-3 mientras su SHA-256 no cambie.

#### Cambiado

- **`scripts/ci-local.sh`**: los grupos `enlaces`, `ai` y `estructura` revisan también el `AGENTS.md` de la raíz del repositorio que se verifica, si existe (CL-03); si falta, `enlaces` avisa.
- **README del cuerpo `SDEI`** y **README de la raíz**: enlazan `AGENTS.md`; la caja de la ruta «agente» ya no figura «en redacción».

## 2026-10-27 (mini demo MovilidadUrbana)

### Guides/, .github/ y tools/docs-guard/ — expediente 0002 de DocAsCode, unidad E1-U3

#### Añadido

- **`Examples/MovilidadUrbana-Mini-Demo/`** en la guía del sistema documentador: documentación de MovilidadUrbana.MAUI escrita desde este repositorio, con el código fijado por SHA en `source.lock` (Lab-E2E.WebBlazor, `8fb4c3a`). RRD, fichas `RN-LOC-01` y `RN-LOC-02` con anclas `ruta#Símbolo@SHA`, ayuda al usuario (CL-06), técnica (CL-07), el contrato OpenAPI extraído en ejecución y un README con el tutorial.
- **`.github/workflows/mini-demo-movilidad.yml`** y **`verificar.sh`**: bajan el SHA con `git archive`, compilan y arrancan la ApiWeb, extraen `GET /openapi/v1.json` y comprueban contrato (bloquea), contrato con una operación plantada (tiene que dar rojo), trazas de nivel 1 y 2 (bloquea), la ficha RN-LOC-01 sin corregir (tiene que dar rojo) y la deriva contra `main` (avisa).
- **`tools/docs-guard/`**: anclas de nivel 2 en `dg.py trazas --fuente` (y `--deriva`); IDs `RD-nn` del RRD en el registro; prefijo `DEMO`; fixtures `anclas/` (par rojo/verde y la negativa real `real-rn-loc-01/`).

#### Cambiado

- **`dg.py contratos`**: un contrato con `source.lock` que declara `workflow:` lo compara ese workflow; `docs-guard` ya no lo marca como «sin extracción».

## 2026-10-27 (esqueleto del cuerpo del sistema documentador)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/ — cuerpo `SDEI` 2.0.0-borrador, expediente 0002 de DocAsCode, unidad E1-U4a

#### Añadido

- **`README.md`** del cuerpo: `corpus_id: SDEI`, `version: 2.0.0-borrador`, objetivos de aprendizaje `OBJ-SDEI-01` a `05`, las tres rutas de lectura (aprender, intervenir, agente) y la tabla de contenido completa. Al declarar `corpus_id`, la carpeta pasa a ser cuerpo nuevo para `docs-guard`: frontmatter obligatorio y `reflint` bloqueante.
- **`00-Marco.md`**: los cuatro escenarios `ESC-SDEI-1` a `4` (corpus de guías, app sin roles, panel con roles, servicio con paquetes), los contextos `CTX-SDEI-1` a `4`, los actores `ACT-SDEI-1` a `6` y las convenciones del cuerpo.
- **`01-Mapa.md`**: tablas «estoy acá → qué aplico» por escenario, contexto, artefacto (catálogo CL-01 a CL-14) y actor, e índice de anexos.
- **`99-Anexos/`**: esquema de frontmatter y registro de prefijos; glosario; referencias APA 7 con anclas `ref-…` y fecha de consulta; criterios de calidad `CQ-01` a `CQ-14`; patrones de ejemplos `PE-01` a `PE-12`; lista de verificación `VER-*`; «Cómo decidir» con la escala anclada y una matriz trabajada; ejercicios `EJR-SDEI-01` a `05` con claves.
- **`tools/docs-guard/prefijos.txt`**: prefijo `GP` (guía práctica de un ejemplo).

#### Cambiado

- **`Examples/Lanzar-Example.md`**: suma frontmatter (`GP-SDEI-LANZAR`), que el cuerpo nuevo exige. El texto no cambia.

## 2026-10-27 (docs-guard completo: grupos PR-1 a PR-7 y carril programado)

### .github/, scripts/ y tools/docs-guard/ — expediente 0002 de DocAsCode, unidad E1-U2

#### Añadido

- **`tools/docs-guard/`**: los controles del carril PR, portados de los prototipos de las comisiones y reescritos sin dependencias (`dg.py`, Python 3 con biblioteca estándar; mermaid por lockfile). PR-1 relativos que salen del repositorio; PR-2 esquema de frontmatter (diez campos más `description`), registro cerrado de prefijos y esquema del RRD; PR-3 anti-inyección AI-1 a AI-5 con excepciones con huella; PR-5 `traces-resolve`; PR-6 diff del contrato OpenAPI; PR-7 piezas fijadas con su SHA-256 y `reflint`. Ver `tools/docs-guard/README.md`.
- **`tools/docs-guard/fixtures/`**: un par rojo/verde por control que bloquea y el fixture permanente AK-7, que tiene que dar rojo en cada corrida. El paso `autoprueba` los corre en cada PR.
- **`tools/docs-guard/dominios.txt`**: lista de dominios permitidos (AK-4), clase P con aprobación explícita. **`prefijos.txt`**, **`excepciones.txt`**, **`esquemas/`** y **`arbol.tsv`** (tabla repo → ruta del carril programado).
- **`.github/workflows/docs-enlaces-semanal.yml`** y **`tools/docs-guard/semanal.sh`**: carril programado, sólo aviso. Arma el árbol del workspace con los repos públicos (clon anónimo), corre `lychee --root-dir` con red, el atraso de `base_commit` y `source.lock`, la deriva de piezas fijadas y la frescura de `last_review`, y abre o actualiza un issue. Declara `issues: write` sólo para eso.

#### Cambiado

- **`.github/workflows/docs-guard.yml`**: un solo job con un paso por grupo (PR-1 a PR-7, autoprueba y avisos) y un agregador estricto al final. Cada grupo corre aunque otro falle, para que el PR vea todos sus defectos en una corrida. Las herramientas se toman de `scripts/` y `tools/docs-guard/`.
- **`scripts/ci-local.sh`**: los mismos pasos, en el mismo orden; `todo` corre todos los grupos y agrega. Los pasos `herramientas`, `enlaces` y `estructura` conservan el nombre.
- **Guía del sistema documentador**: suma `description` al frontmatter, para que la línea de base del esquema sea 0.

## 2026-10-27 (medición del TPR de la demo)

### Concepts/Framework-Concept/ — expediente 0001 de Framework Concept, folio 042

#### Corregido

- **Medición del TPR (P1)**: la falta de la marca `primer-render` en el cierre era la pantalla apagada del emulador (el WebView no carga sin la actividad al frente), no la marca. `Demo/scripts/guion.sh tpr` mide con la pantalla encendida y sin bloqueo, y `FrameworkConcept.Tools tpr` calcula el TPR por proceso y explica una corrida sin marca. El cascarón deja escrito a los 10 s si el WebView no pidió el contenido. `Gate.Tests/Medicion/` lo cubre (4 pruebas).
- **Guía**: `99-Anexos.md` §6, `Developer-Guide.md` §8, `01-Actualizacion-Sin-Tienda.md` §8 y el README de la demo con la causa, la medición del emulador (9 641–12 451 ms, no juzga el umbral) y el TPR del moto g42, que sigue sin medir.

## 2026-10-27 (saneamiento de la guía del sistema documentador)

### Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion — expediente 0002 de DocAsCode, unidad E1-U1

#### Corregido

- **Enlaces**: los ocho enlaces de la guía que apuntaban a `../Documentacion-Tecnica/` (ruta duplicada desde la reorganización por categoría) ahora apuntan a `../Creacion-Guias-Tecnicas/`. La compuerta ya no los excluye.
- **Frontmatter**: `status: borrador`, `origin: ia-generated`, `confidence: alta` y `audience: [humano, agente]`, según las convenciones del corpus; `owner: fernandofilipuzzi` como en las otras guías; `DOC-ADR` ya no se repite en `traces`.
- **Citas**: la de `ACT-10` pasa a ser literal; la de Docusaurus cita la fuente fijada por commit y no la rama `main`; la enumeración de atributos DITA se ajusta a la página citada (`@props` en lugar de `@product`).
- **`llms.txt`**: deja de llamarse «adoptada»; es una propuesta publicada en `llmstxt.org`.
- **Prueba de concepto**: recuento de páginas (7 fuentes + 2 traducciones; el log cuenta pares), nombres que difieren del árbol propuesto, `302` observado frente al `401` previsto, y los dos mecanismos de `translation_of`.
- **Contrato del frontmatter de la ayuda**: una sola tabla (7.3), con `owner` y `last_review`.
- **`Examples/Lanzar-Example.md`**: rutas del ejemplo (`$P` y la invocación) con la carpeta actual.

#### Añadido

- **`README.md`** y **`Guides/README.md`**, que estaban vacíos: ruta de lectura mínima hasta la guía.

### scripts/

- **`docs-guard.lychee.toml`**: quedan sólo las exclusiones permanentes y con motivo: el defecto plantado de la consola y los dos enlaces de respaldo de cultura de `Web/Ayuda/en/`.

## 2026-10-27 (compuerta de documentación y delegación del merge)

### .github/ y scripts/ — `docs-guard` (expediente 0002 de DocAsCode, unidad E1-U0a)

#### Añadido

- **`.github/workflows/docs-guard.yml`**: compuerta mínima de documentación. Corre en `pull_request` y como workflow reutilizable (`workflow_call`) en el runner propio `[self-hosted, i7infra-dev]`, con `timeout-minutes: 10`. Verifica la guía del sistema documentador (`Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/`) con `lychee --offline --include-fragments` (enlaces internos y anclas) y `markdownlint-cli2` con reglas sólo estructurales. Seguridad: `permissions: contents: read`, sin `pull_request_target`, actions fijadas por SHA y un PR desde un fork no corre en el runner propio.
- **`scripts/ci-local.sh`**: los mismos tres pasos, en el mismo orden, para correr la compuerta antes de empujar.
- **`scripts/docs-guard.lychee.toml`** y **`scripts/docs-guard.markdownlint-cli2.jsonc`**: la configuración de ambos. La de lychee excluye, con nombre, los ocho enlaces rotos de la línea de base: siete los sanea la unidad siguiente (E1-U1) y uno es el defecto plantado de la prueba de concepto, que se conserva.

#### Delegación del merge (Conformacion-Pull-Request-Automatico 2.0)

- **Fecha:** 2026-10-27. **Decidió:** el responsable del producto (PO). **Asiento:** folio 130 §2 del expediente 0002 de DocAsCode (`130-respuestas-del-po-y-asiento.md`, en `hdcm-dev/Lab-Documentos.Documentacion`).
- **Testimonio del PO (fila L2, literal):** «esto surgió porque despues de un avance surgia preguntas y confirmaciones tontas … Mi objetivo es que se enriquesca de tal forma el conocimiento analitico que los subagentes con este conocimiento puedan orquestar de forma automatica todo el proceso de desarrollo».
- **Alcance:** los PR del expediente 0002 en este repositorio, incluido el primer merge (esta unidad), por pedido explícito del PO (folio 130 §3).
- **Guarda:** techo de espera 120 minutos; intervalo de relectura 30 segundos; estado `clean` y al menos un control de la cabeza, todos en éxito. El techo duplica el de la delegación anterior porque el runner `i7infra-dev` es único y lo comparten otros proyectos.
- **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras leer que el merge dio.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual; también lo irreversible con consecuencia externa (configuración de la organización, publicación de paquetes ajenos al caso, compras), que sale al PO con sugerencias y valor por defecto.

## 2026-10-26 (guía nueva)

### Concepts/Framework-Concept/ — v1.0.0 (nueva, borrador)

#### Añadido

- **`Developer-Guide.md`** (`GUIA-INDICE`, único índice): guía de estudio para apps .NET MAUI con pantallas Blazor WebAssembly que se actualizan desde un servidor propio sin pasar por las tiendas, con el marco (`00-Marco.md`), siete temas (`01` a `07`), la cohesión (`08-Cohesion-Global.md`) y los anexos (`99-Anexos.md`). Sale del expediente 0001 de Framework Concept (tramo A4 del folio 037).
- **`Demo/`**: la demo compilable que ilustra la guía (cascarón MAUI, contenido Blazor WASM, herramientas de firma, receptor de prueba y tres suites), con su compuerta en `.github/workflows/framework-concept-demo.yml` (check `fw-ok`, runner propio).
- `.github/pull_request_template.md`: plantilla de PR.
- `README.md` como portada; `Framework-APP.md` es el borrador del PO y queda fuera del conjunto.

#### Delegación del merge (Conformacion-Pull-Request-Automatico 2.0)

- **Fecha:** 2026-10-25. **Decidió:** el responsable del producto (PO). **Asiento:** folio 007 del expediente 0001 de Framework Concept (`PROMPTs/Concepts/01-Framework-Concept/OUTPUTs/Expedientes/0001-Framework-Concept-Maui-Autoactualizable/actuaciones/007-providencia-delegacion-del-merge.md`, en `hdcm-dev/Lab-Documentos.Documentacion`).
- **Alcance:** los PR del expediente 0001 en `hdcm-dev/Lab-Documentos` y `hdcm-dev/Lab-Documentos.Documentacion`.
- **Guarda:** techo de espera 60 minutos; intervalo de relectura 30 segundos; estado `clean` y controles de la cabeza en éxito (al menos uno).
- **Método:** commit de merge atado al SHA de la cabeza, nunca `squash`; la rama remota se borra tras leer que el merge dio.
- **Excepción:** un cuestionamiento particular del PO sobre la unidad la vuelve manual.

## 2026-09-21 (reorganización y guía nueva)

### Guides/Git-Flow-Guides/ — reubicación

#### Cambiado

- `Guides/GitFlow-Practice-Guide/` y `Guides/GitHubFlow-Practice-Guide/` pasan a `Guides/Git-Flow-Guides/`, que las agrupa como las dos variantes del mismo tema. Es una mudanza pura: los cuatro archivos no cambian un carácter y ningún documento del repositorio citaba las rutas viejas.

### Guides/Sistema-Documentador-Tecnico-Guide/ — v1.0.0 (nueva)

#### Añadido

- **`Sistema-Documentador-Tecnico-Guide.md`** (759 líneas, `DOC-SDT-0001`, estado `draft`): apunte que responde si un portal de documentación como el de OneSignal nace de Markdown renderizado, y qué hace falta para montar uno propio. Verificado contra el sitio: lo genera Mintlify desde MDX más OpenAPI, y el fuente de cada página se obtiene agregando `.md` a la URL (§1). Sobre esa evidencia desarrolla el modelo *docs as code* (§2), las piezas de un sistema documentador (§3), audiencias y privilegios con la distinción entre papel de usuario y confidencialidad (§5), el caso de un panel .NET con Lab-Geometria —mismo repositorio o auxiliar, coherencia de ramas, quién renderiza— (§6), la documentación como fase del ciclo de desarrollo con sus estados, sus tres formas de envejecer y el deprecado (§8), preguntas guía para diseñar uno propio (§9), glosario (§11) y registro de evidencias (§12).
- **§7 «Ayuda por rol en Lab-Geometria»**: propuesta completa —arquitectura, contrato del frontmatter, derivación desde la especificación, dónde se decide el papel, idiomas y validaciones en CI—, con prueba de concepto ejecutada.
- **`Examples/Prueba-Ayuda-Por-Rol/`**: la prueba de concepto, en devcontainer reproducible (`dotnet:1-10.0`, puerto 5190). `Consola/` es el motor aislado —catálogo, filtro por papel, `llms.txt` y validador— y termina con `Validador: 3 fallas` y `[exit=1]` **a propósito**: dos defectos plantados y un tercero que encontró el validador por su cuenta. `Web/` es un panel Blazor .NET 10 con ingreso simulado por papel, ayuda contextual, `404` por rol que no filtra el título en el HTML, fuente `.md` servido, `llms.txt` recortado a la sesión y dos idiomas. El contenido deriva de los casos de uso CU-00022, CU-00023, CU-00024, CU-00026, CU-00028 y CU-00029 (v1.1) de Lab-Geometria, declarados en `traces`. Siete capturas del 2026-09-19.
- **`Examples/Lanzar-Example.md`**: tool-prompt para levantar la prueba, exponerla por un túnel de Cloudflare y entregar la URL, con las variantes `--bajar` y `--estado`.

## 2026-09-21 (mesa de editores, ciclo 4)

### Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md — v2.4.0

Ciclo abierto por una instrucción del Product Owner: «no dudes en incluir citas … y si podés explicaciones de esas citas, con algún snippet de código que materialice esa idea». Norma que queda escrita en §0.5: **toda cita de un mecanismo viene con el texto de la fuente, qué implica para quien diseña y el código que lo materializa**; una cita va sola sólo cuando habla del método de la guía. Ninguna fuente se recorta por presupuesto: lo que cede es prosa propia.

#### Corregido

- **Atribuciones.** *Service Layer* es de **Randy Stafford** (PoEAA **p. 133**, no 135) y así se lo nombra en §4.1, §4.3 y §9.6; *Repository*, de **Edward Hieatt y Rob Mee** (§4.1 lo dice ahora, como ya hacía §4.4); el **decorador** de §4.9 remite a Gamma et al.; «composition root» se atribuye a **Mark Seemann**, con su definición textual y entrada nueva en el Anexo E.
- **§9.6 paso 7**: se reemplaza la cita de Evans 2003 de segunda mano por el «Therefore» de *Layered Architecture* (Evans, 2015, p. 10), que además manda lo que la sección necesita —aislar el dominio de la lógica de aplicación—, y se materializa con el `Handle` compilado de §4.10. La entrada `ref-evans-2003` se retira: ya no se cita nada de ese libro.
- **§3.8 y Anexo A**: V06 regenerada. Los cinco números pasan a 4.559,2 ms / 296,0 B contra 30,8 ms / 0,0 B, factor **148x**, y 764,2 contra 848,1 ms en las altas válidas; la derivada «4,3 µs» pasa a 4,6 µs. La deuda declarada de V06 queda saldada: las seis capturas se regeneran juntas.
- **§0.3** deja de prometer una plantilla que tres secciones no cumplen; **§7.2 e** nombra al *Presentation Model* como padre del ViewModel.

#### Cambiado

- **Una sola clasificación de reglas.** La misma regla se clasificaba en cuatro tablas (§3.2, §3.6 y dos en §3.7). Ahora §3.7 es la única que clasifica reglas una por una —con las tres del producto sin precio absorbidas—, §3.2 decide si la regla es del negocio y §3.6 de qué tipo es; las dos remiten.
- **§4.10 se parte en dos**: el *Use Case* con dos *Entities* queda en §4.10 y «¿Cuándo `SaveChanges` sube del Repository al Handler?» pasa a ser §4.11, con la pregunta de cierre en §4.12. Trece remisiones actualizadas.

#### Añadido

- **Citas que faltaban, con su explicación y su código**: Evans, *Layered Architecture* p. 10, para la regla de dependencia (§2.1, materializada con `IProductoRepository`/`ProductoRepository` y el CS0234 de L07); Evans, *Repositories* p. 17 («the entities and value objects become mere data containers») para el *Anemic Domain Model* (§3.5); la definición de *Service Layer* de Stafford (§4.1); *Data Mapper* como el nombre de lo que §5.4 describe; la *trust region* de Wirfs-Brock como respaldo conceptual del criterio de no validar al materializar (§5.4); *Document Message* de Hohpe y Woolf para el Response DTO (§7.2 d); *Presentation Model* (§7.2 e); y los niveles de objetivo de Cockburn en el enunciado de §4.10.
- **Dos secciones que citaban sin mostrar código**: §3.6, con las nueve citas del Business Rules Group, recibe un bloque compilado donde se ven los tres tipos —*Structural Assertion*, *Action Assertion*, *Derivation*— con su tabla «línea → concepto»; §4.7, con las cinco de CQS, contrasta `PrecioDeVenta()` contra `Desactivar()` y nombra la excepción consciente de `Handle`.
- **§5.6**: el cuerpo `ProblemDetails` **medido** de L21, y el contraste en una línea con el `code` que agregaría un dominio por resultado. **§3.8**: la señal de cuándo el predicado se saca del objeto (el criterio que tiene que valer en memoria y en la base). **§6.3**: se nombra al serializador materializando el `record` posicional por su constructor, que §5.4 afirma y L22 ya tenía capturado.
- **§9.6**: los pasos 5 y 6 de la escalera pasan a tener código (interfaz, doble de prueba y el `PostAsJsonAsync` del cliente), cerrando PE-08 del ciclo 1. **Anexo B**: tres preguntas nuevas (cómo rechaza el dominio, el catálogo de códigos como contrato, el camino de materialización y los conjuntos cerrados). **§9.3**: la señal «el borde necesita distinguir motivos de rechazo».
- **Anexo A**: queda dicho qué **no** construye el laboratorio por decisión —un segundo ABM compilado y una variante de cliente—, con su fundamento.
- Anexo E: Seemann (2011) y Fowler (2004c) *Presentation Model*.

## 2026-09-21 (mesa de editores, ciclo 3)

### Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md — v2.3.0

Tercer ciclo de la mesa, sobre las tres preguntas del Product Owner: quién propuso la refactorización del constructor a la fábrica, qué es exactamente una *Invariant* y qué son Dapper y el serializador. La guía crece 60 líneas y 2 bloques, el tope del ciclo; el volumen vuelve a ir al laboratorio.

#### Añadido

- **§3.6**: tabla de las tres piezas que sostienen una *Invariant* —el *Factory Method* la establece, el setter privado impide romperla, cada método que toca el dato la reverifica— con la columna «si falta», y el cierre como **Criterio de esta guía**.
- **§3.7**: tabla de siete ejemplos y contraejemplos clasificados con las tres condiciones del §3.1 como filtro, incluidos los cuatro que **no** son *Invariant* (DNI repetido, precio de venta, longitud de columna, autorización) y por qué fallan.
- **§4.10**: para qué sirve el borde del *Aggregate*, con «Define properties and invariants for the aggregate as a whole…» (Evans, 2015); «un pedido confirmado tiene al menos un ítem» como *Invariant* del agregado, que `ItemPedido` no puede verificar y `Pedido` sí.
- **§5.4**: tabla de los cuatro materializadores —`Create`, EF Core, Dapper, `System.Text.Json`— con para qué sirve cada uno, cómo construye y qué pasa sin constructor sin parámetros, y un bloque compilado que reúne las cuatro líneas del mismo programa. Dapper aporta lo que EF Core no muestra: falla en silencio si la columna no se llama como la propiedad, y sin seguimiento de cambios el *Repository* y la *Unit of Work* vuelven a ser código propio (V09).
- **§5.1, §6.1 y Anexo D**: definiciones de **ORM**, **micro-ORM** y **serializador** —la guía usaba «ORM» ocho veces sin expandirlo— con sus tres filas de glosario.
- **§7.4**: bloque compilado del modo de falla medido del serializador y la medición que lo acompaña (`NO lanzó: el objeto llegó entero en su valor por omisión`); con el constructor privado lanza `NotSupportedException` y con `[JsonConstructor]` materializa sin tocar un setter.
- **`Variantes/FabricaYResultado/`**: escenario `materializadores` (`ProductosDeMaterializacion.cs` y dos escenarios nuevos del Demo), con **Dapper 2.1.86** como primer y único paquete de terceros del laboratorio; captura **V09**, listada en el Anexo A, y fila nueva en el Anexo C con su licencia verificada en el `.nuspec`. Compila en Debug y Release con 0 advertencias. V09 cubre los dos lados del serializador: los tres modos de falla y el caso positivo —un `record` posicional y una clase de sólo lectura materializadas por constructor, con cero setters públicos disponibles—.
- Anexo E: Bloch (2018) *Effective Java*, 3.ª ed., Dapper (2026) y Microsoft (2026o) *Use immutable types and properties*, que es la fuente de la regla del constructor que usa `System.Text.Json` (uno solo con parámetros, o `[JsonConstructor]` cuando hay varios).

#### Cambiado

- **§3.1**, viñeta *Factory Method*: la procedencia queda completa —catalogada desde la 1.ª edición de *Refactoring* (1999) como *Replace Constructor with Factory Method* y renombrada en la 2.ª (2018)— y Bloch entra como convergencia posterior e independiente («Consider static factory methods instead of constructors»), no como origen.
- **§3.1**, viñeta *Invariant*, y su fila del glosario: la definición suma la tercera condición que la vuelve criterio de diseño —si se rompe, el objeto no debería existir, y por eso se verifica al construirlo—, junto con las dos que ya tenía.
- **§7.4**: «setters públicos y constructor sin parámetros» era una condición suficiente presentada como necesaria; ahora dice «un camino de escritura que el serializador alcance: setters públicos, **o** un constructor cuyos parámetros se llamen como las propiedades».
- No se cita la frase de Evans de 2003 sobre las invariantes «whenever data changes»: no está en la *DDD Reference* 2015, que es la fuente que la guía declara para Evans.

#### Deuda declarada

- **V06 no se regeneró** al ampliar la variante y §3.8 quedó citando cinco números de una corrida anterior. *(Saldada en v2.4.0: V06 se regeneró y los números se actualizaron.)*

## 2026-09-20 (mesa de editores, ciclo 2)

### Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md — v2.2.0

Segundo ciclo de la mesa (comisiones Fowler y .NET), sobre el pedido del Product Owner acerca de las fábricas estáticas con constructor privado, las guardas, los resultados tipados y los valores. `MyProject/`, `lab.sh`, `Conceptos-DI/` y las capturas L00–L24 siguen sin cambios; la guía crece 147 líneas y 3 bloques de código, dentro del tope del ciclo.

#### Añadido

- **§3.8 «¿Se rechaza lanzando o devolviendo?»** (sección nueva; la pregunta de cierre del capítulo pasa a §3.9). Las dos formas de rechazar con criterio para elegir: tabla de cuatro preguntas, las dos citas de Fowler (2014) —lo esperable no va por excepción; el contexto decide—, el bloque compilado de `Create` devolviendo `DomainResult<T>` con `TryGetValue`, y las dos mediciones que forman el par: 4.357,0 ms/296,0 B contra 30,6 ms/0,0 B por millón de rechazos (**142x**, V06) y el resultado que se puede descartar sin un solo aviso ni siquiera con `AnalysisMode=All` (V04), frente a la excepción que corta el proceso. Se nombra la *Notification* de Fowler (2004b) como la forma que junta **todos** los motivos —un resultado de un solo código no lo es— y la consulta sin efecto que informa el motivo sin mutar (CQS y *Side-Effect-Free Function*), que es el `isValidForCheckIn` que §3.7 ya predica; no es *Specification* ni *Guard Clause*.
- **§3.9**: el conjunto cerrado que de verdad está cerrado. El `enum` admite `(EstadoProducto)99`, se relee desde una columna entera con `IsDefined = False` sin lanzar y viaja como número en JSON; el *Value Object* con constructor privado y fábrica no admite un valor imposible (bloque compilado de `Moneda`, con `MonedaSinRegla` como contraste y V08 como medición). El umbral «un valor se vuelve tipo cuando tiene una regla» se declara más estricto que Evans y que PoEAA, y §7.1 remite a esa marca en lugar de afirmarlo en seco.
- **§4.2**: la línea de pensamiento entidad → intención → hecho consumado, con el **Diagrama 4.1** (mermaid) y las dos preguntas que la cruzan sin ser etapas: «¿qué valores admite?» y «¿qué contesta cuando no puede?». El hecho consumado se distingue en sus dos formas: *Domain Event* si lo que importa es que ocurrió, *Entity* si tiene identidad y ciclo de vida (Evans, 2015). §7.1 remite al diagrama.
- **§5.4**: el constructor privado como **costura del ORM**, con la documentación de EF Core que lo respalda (Microsoft, 2026m) y la medición del ciclo completo (constructor elegido, dos ejecuciones —alta y relectura—, setters privados escritos igual; V05); qué pasa sin ese constructor (`InvalidOperationException: No suitable constructor was found`, V07); por qué el camino de materialización **no valida**, con sus tres razones y el desvío para el escenario E-C, declarado **Criterio de esta guía**; y cómo se persiste un `enum` (texto, o entero con valores explícitos; nunca entero sin ellos).
- **§7.2 d**: el contrato de error también es contrato —códigos del vocabulario del dominio, sin texto de presentación (Fowler, 2004b)—, con dos filas nuevas del cuadro ✅/❌ y la advertencia sobre el `const string`: los compiladores propagan las constantes, así que cambiar un código obliga a recompilar a quien lo consume (Microsoft, 2026n).
- **`Examples/Dot-NET-Arquitectura-Lab/Variantes/FabricaYResultado/`** (especialista .NET): el mismo `Producto` con las dos estrategias de rechazo, `DomainResult`/`DomainResult<T>` como `readonly record struct` con `TryGetValue`, el `enum` con valores explícitos, `Moneda` como *Value Object* con fábrica, las dos entidades de contraste que EF Core no puede materializar y el mapeo desde afuera con `HasConversion`. Compila en Debug y Release con 0 advertencias; capturas **V04–V08**, listadas en el Anexo A.
- Anexo E: Fowler (2014) *Replacing Throwing Exceptions with Notification in Validations*, Fowler (2004b) *Notification*, Fowler (s. f.) catálogo de *Refactoring* (*Replace Constructor with Factory Function* y *Replace Nested Conditional with Guard Clauses*), Evans y Fowler (1997) *Specifications*, Microsoft (2026m) *Entity types with constructors* y Microsoft (2026n) *The `const` keyword*. Anexo D: cinco entradas nuevas (conjunto cerrado, *Domain Event*, *Factory Function*, *Notification*, resultado de dominio).

#### Cambiado

- **§3.1**: la viñeta *Factory Method* dice «único camino **desde afuera de la clase**» —adentro, `Create` usa el constructor privado por inicializador— y admite más de una fábrica, una por acto de constitución; se cita el «Therefore» completo de Evans, con la frontera a partir de la cual la fábrica se muda a un objeto aparte (colaboradores, varias piezas, clases concretas), y se nombra la refactorización catalogada. La viñeta *Value Object* enumera lo que **no** es el patrón aunque viva en una carpeta `Values/`: el `enum`, el catálogo de constantes y la función de normalización.
- **§3.3**: una nota aclara que el constructor privado sin parámetros no es un segundo camino de alta —no sabe recibir datos—, sino el camino del motor de datos; si alguna vez hay dos constructores, el de parámetros es el de constitución.
- **§3.4**: fila nueva ❌ con la segunda razón del setter privado, medida: una propiedad `{ get; }` compila, no avisa y **desaparece del modelo**, así que el dato no se guarda ni se relee (V07).
- **§5.6**: qué cambia en el borde cuando el dominio devuelve resultado en lugar de lanzar —no hay excepción que traducir, el código de condición se mapea a estado y viaja en un miembro de extensión del `ProblemDetails`, y el texto de presentación deja de vivir en `Domain`—.

## 2026-09-19 (mesa de editores)

### Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md — v2.1.0

Reedición por la mesa de editores (editor, pedagogía, Fowler, .NET, refutador; bitácora de la mesa en el repositorio de documentación del laboratorio). Objetivo: que cada concepto tenga definición, explicación, código y la asociación explícita entre los dos. `MyProject/`, `lab.sh`, `Conceptos-DI/` y las capturas L00–L24 no cambian.

#### Cambiado

- **Fuentes y precisión técnica (R-4).** Las citas de PoEAA llevan capítulo y página cuando son del libro (§3.5, §4.1, §9.6: pp. 111, 119, 133, 135, 137; *Service Layer* atribuido a Randy Stafford) y el Anexo E distingue el libro del catálogo en línea. *Use Case*/Handler tienen fuente: *Service Layer* en su forma *operation script* y «cada Transaction Script en su propia clase con el patrón Command»; §9.6 paso 7 ya no dice que el *Service Layer* «desaparece» sino que cambia de forma. «DTO (Fowler, 2002)» queda reservado para `Contracts` (§5.1, Anexo D vuelven a «entre procesos»); §4.3 y §7.4 dejan de llamar DTO al Command y a la Query; el modelo de lectura se declara **Criterio de esta guía** con *LocalDTO* (Fowler, 2004) citado. *Factory Method* se apoya en la *Factory* de Evans (2015), con GoF como salvedad; *Entity* y *Value Object* citan a Evans y al catálogo; `Dinero` se identifica como el núcleo del patrón *Money*. §3.5 cita la duplicación entre transacciones y la advertencia de que el corte no se cuantifica (p. 111). Correcciones de .NET: la igualdad de un `record` es miembro a miembro y una colección se compara por referencia (§4.3, §3.1); `[Index]` vive en `Microsoft.EntityFrameworkCore.Abstractions` (§5.4, §7.4); `[FromServices]` se infiere desde ASP.NET Core 7 y la guía lo escribe por legibilidad (§5.2, Microsoft 2026l); `decimal?` produce una columna opcional por convención (§3.7); `IProductoRepository.AddAsync` usa `DbSet.Add` adentro (§5.5). §2.2 pasa a la marca nueva **[Compilado sin captura]** de §0.5.
- **`AsNoTracking` y *Unit of Work* (R-3).** §5.5 muestra `ProductoRepository` y declara `AsNoTracking()` como apartamiento: correcto para las Queries, no para un Command que obtiene, cambia y confirma; la variante lo mide (V03: 1 fila con seguimiento, 0 sin). §4.10 agrega la pregunta «¿Cuándo `SaveChanges` sube del Repository al Handler?» con las dos firmas compiladas lado a lado, distingue «confirmaciones» (llamadas a `SaveChangesAsync`) de `Pedido.Confirmar()`, nombra *Success/Minimal Guarantee* como las *Postconditions* del *Use Case* y explicita por qué 2a es `DomainException`. §9.6: `Id` vale `0` hasta `SaveChanges` y el índice único llega como `DbUpdateException` → 500.
- **Definiciones con remisión (R-1).** §1.1, §3.1, §4.1, §5.1 y §6.1 abren diciendo en qué bloque se ven todos sus términos y cada viñeta termina con «→ §n.m, `Archivo.cs`» y la firma cuando cabe. Debajo de los bloques **[Compilado]** de §2.5, §3.3, §4.5, §4.6, §4.10, §5.2, §5.4, §5.5, §5.6 y §6.3 hay una tabla «línea o miembro → concepto → dónde se define» (≤ 4 filas). §0.3 describe la plantilla por parte y la Parte III como tabla → preguntas → criterio y ejercicios.
- **Forma (R-6).** Marcas **[Compilado]** con archivo y rango de líneas; los dos bloques que citaban una carpeta separan sus archivos con `// — Archivo.cs —`; §2.2 restituye el comentario original `// composition root: …`; diagramas numerados por capítulo (2.1, 2.2, 2.3, 5.1, 6.1, 7.1, 9.1); §7.1 pasa a llamarse «Los siete objetos y su pregunta»; §9.6 pierde la marca «Respuesta» (su título no es pregunta); Booch queda como paréntesis; §3.7 nombra la *validación contextual*; §7.2 e corrige «el único objeto» por «uno de los tres». Glosario: columna «Código» (sección y archivo del bloque), los cuatro «2.» pasan a «2.1», once entradas nuevas (ciclo de vida, DAO, `DelegatingHandler`, `HttpClient`, `internal`, *Main Success Scenario*, *Minimal Guarantee*, *Money*, *primary constructor*, prueba del papel, *Table Data Gateway*) y *Service Layer* → 4.1, 4.3, 9.6. §9.7 «El criterio, en una línea» pasa a §9.8.

#### Añadido

- **Archivos del laboratorio que nunca se mostraban (R-2).** Bloques **[Compilado]** de `Program.cs` (composition root, §2.5, con la tabla de ciclos de vida Singleton/Scoped/Transient y el dato de que `InMemoryProductoRepository` es Singleton en L13), `ProductoTests.cs` (la *Postcondition* de `Create` y la igualdad de `Dinero`, §3.3), `ObtenerProductosQuery` + `Handle` + `ProductoDto.From` (§4.5), `FakeProductoRepository` (§4.6), `GetById` con `ActionResult<T>` y el `404` (§5.2), `ProductoRepository` (§5.5), `IUnitOfWork` como la interfaz de servicio técnico del laboratorio e `ItemPedido` con su constructor `internal` (§4.10); `IEmailService`/`ICurrentUserService` quedan como ejemplos hipotéticos. §0.5 reescribe la fila «Tipo nombrado sin código»: los tipos que dan nombre a una definición se muestran; los intermedios viven en `lab.sh` con su línea.
- **Variante `Variantes/Pedidos/` extendida a `Infrastructure`** (EF Core sobre SQLite en memoria; especialista .NET): `AppDbContext : DbContext, IUnitOfWork` sin adaptador, `ProductoRepository` con seguimiento y `PedidoRepository` que solo marcan, `PedidoConfiguration` con `OwnsMany`, el *Use Case* de modificación `CambiarPrecioProducto` y `ProductoRepositorySinSeguimiento` como contraste; el Demo registra los handlers con lifetimes reales y abre un scope por *Use Case*. V01/V02 regeneradas (salida de §4.10 idéntica) y **V03** nueva (`cambiar-precio`), citadas en §4.10 y §5.5; Anexo A las lista.
- **El lector ejercita (R-5).** §9.7 «Ejercicios de transferencia»: los turnos de un consultorio y la regla del stock que §4.10 dejaba abierta, con respuesta diferida al final. Dos contraejemplos en código **[Fragmento ilustrativo: contraejemplo]**: el Handler con el `if` del precio (§4.3) y el handler que solo reenvía (§4.11). §4.2 reescribe el «antes» con el cuerpo real de `RegistrarPedido` y remite al Handler compilado de §4.10 y al paso 7 de §9.6. En las siete secciones con paso ⚠ (§1.4, §1.5, §2.3, §3.4, §4.6, §5.5, §5.6) una línea «Antes de ejecutar, anotá» precede a la respuesta. §2.2 avisa que el `if` del precio está en `AltaDeProducto` a propósito; §6.3 explica por qué el cliente de consola está exento del ❌ de §6.2; la fila «varias instancias» de §3.6 remite a §9.6.
- **Objetos de cliente (R-7).** Fragmentos ilustrativos de `IProductoApiService` (§6.2), `ProductoListItemViewModel` (§7.2 e) y `ProductoFormModel` con `ToRequest()` (§7.2 f).
- Anexo E: Fowler (2004) *LocalDTO*; Microsoft (2026l) *What's new in ASP.NET Core in .NET 7*.

## 2026-09-19

### Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md — v2.0.2

#### Cambiado

- El laboratorio pasa de `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Lab/` a `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`; la guía actualiza sus cinco referencias (convenciones de §0, L00 y anexo A). `lab.sh` no depende de su ubicación y las capturas quedan como se registraron.
- Terminología: los términos de la literatura se escriben en inglés y sin traducir, en cursiva la primera vez (*Entity*, *Value Object*, *Business Rule*, *Invariant*, *Precondition*, *Factory Method*, *Use Case*, *Repository*, *Unit of Work*, *Aggregate*…). Se aplica en §3.1 y §4.1 (definiciones), en los títulos de §3.2, §3.5, §4.9, §5.2, §5.4 y §5.5 (con sus anclas y remisiones), en el resto de la prosa técnica, en el diagrama 6 y en el glosario, cuyas entradas pasan a ser el término en inglés con su equivalente en castellano.
- §0.4: «el precio no puede ser cero ni negativo» se presenta como decisión de esta tienda para el laboratorio («un producto se da de alta con su precio»), y anuncia la variante de §3.7. El laboratorio no se regenera: L09–L21 siguen valiendo.
- §3.2: la prueba del papel se corrige (el cuaderno del depósito sí anota mercadería sin precio; lo que el mostrador no hace es venderla); se agrega la pregunta «¿vale siempre o solo antes de una acción?» (ahora son cuatro) y la fila «no se vende un producto sin precio». §3.1 separa los ejemplos de *Business Rule* e *Invariant* y define *Precondition* y *Postcondition*.
- §4: se renumera por las secciones nuevas (§4.2→§4.5, §4.3→§4.6, §4.4→§4.8, §4.5→§4.9, §4.6→§4.11), y §3.6→§3.8 y §9.6→§9.7, con sus remisiones en el texto, §7.1, anexo A y glosario.
- §0.5: las marcas *Salida registrada* y **[Compilado]** admiten las variantes (`Variantes/…`, `Variantes/capturas/Vnn-….txt`). Índice, §9.5 y anexo A remiten a lo nuevo.

#### Añadido

- §3.2 «¿Cómo se reconoce una regla de negocio?»: definición (Martin, 2017, cap. 20), tres preguntas en orden (¿vale en papel?, ¿vale llegue por donde llegue el dato?, ¿el error se entiende en términos del negocio?), tabla de condiciones que lo son y que no lo son con su lugar, y la distinción con las reglas específicas de la aplicación de Martin (2012), que la guía trata como pasos del caso de uso. Se suma la definición a §3.1, la entrada al glosario y la referencia Martin (2017); la invariante pasa a definirse como una regla de negocio sobre un solo objeto. §3.2–§3.5 se renumeran a §3.3–§3.6 (con sus remisiones en §7.1, anexo A y glosario).
- §2.2 «Los tres conceptos en un programa de consola»: regla de dependencia, inversión e inyección en tres pasos (la regla nombra el detalle → la regla declara la interfaz → el contenedor hace los `new`), con un diagrama que separa la dependencia de código de la llamada en ejecución y una tabla de qué responde cada concepto y cómo puede darse sin los otros. El código está en `Examples/Dot-NET-Arquitectura-Lab/Conceptos-DI/` (Paso0–Paso2; compilados con SDK 10.0.400, cero advertencias). §2.2–§2.7 se renumeran a §2.3–§2.8 con sus remisiones; la marca «Fragmento ilustrativo» de §0.5 admite programas aparte.
- §3.6 «¿Dónde vive una *Business Rule* en un programa orientado a objetos?»: los tres tipos del Business Rules Group (2000) —*Structural Assertion*, *Action Assertion*, *Derivation*—, el objeto y el *Message* (Booch, 1994; Kay, 1998), *Design by Contract* (Meyer, 1988; Eiffel Software, s. f.; Evans, 2015), *Responsibility* (Wirfs-Brock, 2006) y una tabla de síntesis tipo de regla → dónde vive, con ejemplos de la tienda.
- §3.7 «¿Vale siempre o solo antes de una acción? El producto sin precio»: la objeción del producto que llega sin manifiesto de precios; *Invariant* frente a *Precondition* y la validación contextual (Fowler, 2005b); variante compilada `Precio decimal?` + `AsignarPrecio` + `PrecioDeVenta` en `Examples/Dot-NET-Arquitectura-Lab/Variantes/ProductoSinPrecio/`, con su salida V01.
- §4.2 «¿Cómo se pasa de un *Use Case* a un Command y un Handler?»: el método de servicio `VentasService.Vender` partido en firma (Command) y cuerpo (Handler), la frase «tengo un producto y quiero venderlo» descompuesta en piezas y el orden en que conviene pensarlas.
- §4.3 «¿Cómo se reconoce un Command y un Handler?»: señales de cada uno, prueba rápida, con qué se confunden (Request DTO, servicio, método de la *Entity*) y la analogía de la orden de trabajo.
- §4.4 «¿Cómo se reconoce un *Repository*?»: definición (Fowler, 2002; Evans, 2015), cinco preguntas de criterio con su respuesta (objetos y no tablas, uno por *Aggregate Root*, dónde vive, sin reglas, cuándo hace falta con EF Core) y con qué se confunde.
- §4.7 «¿De dónde vienen los nombres Command y Query?»: *Command-Query Separation* (Meyer, 1988, vía Fowler, 2005a), el patrón Command (Gamma et al., 1994) y *Command Message* (Hohpe y Woolf, 2003); remite a §4.8 (CQRS) sin repetirlo.
- §4.10 «Un *Use Case* con dos *Entities*: RegistrarPedido»: `Producto` y `Pedido` como *Entities*, `Pedido` como *Aggregate Root* con `ItemPedido` (que copia el precio del día), «vender» como *Use Case* (Martin, 2012), enunciado completo al estilo de Cockburn (2001) con extensiones enlazadas al código, y `RegistrarPedidoHandler` con `IUnitOfWork` y una sola confirmación. Código compilado en `Examples/Dot-NET-Arquitectura-Lab/Variantes/Pedidos/` sobre el `Producto` de la variante sin precio, con su salida V02.
- §7.4 «¿Cómo se traduce el vocabulario de siempre al de esta guía?»: tabla de equivalencias (DTO → Command/Query y Request/Response, método del servicio → Handler, clase plana de `Models/` → *Entity*, *Value Object* sin cambios, `DbContext` → *Repository*), los tres papeles que cumple una clase plana mientras no hay reglas y por qué chocan cuando aparecen, y la distinción entre las dos particiones: la del transporte, que sí crea una clase nueva, y la de la persistencia, que se resuelve sacando las anotaciones del ORM a la Fluent API (§5.4) y solo crea un *Persistence Model* con esquema ajeno (§7.2 g). §7.4 y §7.5 se renumeran a §7.5 y §7.6, con sus remisiones en §7.3, §9.1 y el anexo B; §4.3 y §5.4 remiten a la sección nueva.
- §4.10: `IUnitOfWork` declara `Task<int> SaveChangesAsync(CancellationToken ct = default)`, la firma de `DbContext.SaveChangesAsync`, de modo que `AppDbContext` la implementa sin adaptador; la prosa lo dice así. El código de la variante y la captura V02 se regeneraron: la salida es idéntica.
- §9.6 «La escalera en código: del dato a los *Use Cases*»: un ABM de personas en siete pasos, cada uno con su señal, la pieza que agrega, el delta de código (fragmento ilustrativo) y lo que dice Fowler (*Transaction Script*, *Service Layer*, *Anemic Domain Model*, *Repository* y *Unit of Work* dentro del `DbContext`), con remisiones a §3, §4, §5 y §6 en lugar de repetirlos.
- `Examples/Dot-NET-Arquitectura-Lab/Variantes/`: `ProductoSinPrecio/` (Domain + Demo), `Pedidos/` (Domain + Application + Demo), `global.json` (10.0.400, `latestFeature`), `variantes.sh` y `capturas/` V01–V02 (compilados con SDK 10.0.400 en `mcr.microsoft.com/dotnet/sdk:10.0`, cero advertencias). No forman parte de `MyProject/` ni de `lab.sh`; el anexo A las lista aparte.
- Anexo E: Booch (1994), Business Rules Group (2000), Cockburn (2001), Eiffel Software (s. f.), Evans (2003, 2015), Fowler (2003, 2005a, 2005b), Gamma et al. (1994), Hohpe y Woolf (2003), Kay (1998), Meyer (1988) y Wirfs-Brock (2006). Anexo D: 18 entradas nuevas (*Action Assertion*, *Aggregate*, *Aggregate Root*, *Anemic Domain Model*, *Command Message*, *Command-Query Separation*, *Derivation*, *Design by Contract*, *Domain Model*, *Extension*, *Message*, *Precondition*, *Postcondition*, *Primary Actor*, *Responsibility*, *Service Layer*, *Structural Assertion*, validación contextual).

## 2026-09-18 (reedición)

### Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md — v2.0.1

#### Cambiado

- Reedición íntegra como guía de estudio y de consulta de criterios (1425 líneas): §0 cómo usarla, problema conductor y escenarios E-A..E-D; Parte I fundamentos (solución, proyecto, referencia; regla de dependencia); Parte II construcción capa por capa (Domain, Application, Infrastructure y WebAPI, clientes); Parte III criterio (§7 «Cada objeto responde una pregunta» con las siete respuestas explicativas, §8 estructura física y nombres, §9 del problema a la estructura); anexos A–E (hoja de ruta del laboratorio, lista de verificación, versiones y licencias fechadas, glosario, referencias autor-fecha).
- Cada capítulo sigue el patrón definiciones → decisiones como pregunta con respuesta en una línea → práctica → cierre «¿cuándo no?».
- Toda salida mostrada proviene de una ejecución registrada; todo bloque de C# está rotulado [Compilado] o [Fragmento ilustrativo]; las afirmaciones volátiles llevan fuente y fecha de consulta.
- Base tecnológica: .NET 10 LTS, EF Core 10, `.slnx`, plantilla `webapi` sin Swashbuckle. MediatR y AutoMapper salen del ejemplo (handlers propios y mapeo manual) y pasan a §9.4 como caso de evaluación de dependencias (licencia dual desde 13.0/15.0; vulnerabilidad alta en AutoMapper 14.0.0).
- Estructura física `src/Backend`, `src/Clients`, `src/Contracts`; `Contracts` nace con el primer cliente .NET; el controller traduce entre contrato y mensajes (el Command deja de ser el cuerpo HTTP); `IProductoRepository` en Domain; regla de referencias del front condicionada por escenario.
- Correcciones técnicas sobre la versión anterior: `CreatedAtAction` apunta a una acción existente; `Add` + `SaveChangesAsync` en el repositorio; Blazor Hybrid descrito según la documentación (nativo + Web View, sin WebAssembly); configuración de WASM en `wwwroot` rotulada como visible al usuario; sin afirmar que Identity emita JWT.

#### Añadido

- `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Lab/`: `lab.sh` (25 pasos L00–L24 en `mcr.microsoft.com/dotnet/sdk:10.0`), `capturas/` (salidas literales con encabezado de fecha, imagen, digest y SDK), `aserciones.log` (74 PASS, 1 FAIL provocado a propósito) y `MyProject/` (la solución final que compila con cero advertencias).

## 2026-09-18

### Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md

#### Añadido

- Entrada **Clean Architecture** en el glosario: diagrama de anillos concéntricos, tabla de qué sabe e ignora cada anillo y nota de inversión de dependencias.
- Aclaración de que los anillos expresan **dependencia, no ubicación**: `Domain`, `Application` e `Infrastructure` son proyectos y espacios de nombres hermanos, y la cebolla se ve en sus referencias (`Infrastructure → Application → Domain`).

#### Cambiado

- Los diagramas ASCII (flujo de MediatR, visión general de la solución y otros) pasan a Mermaid.
- La interfaz del repositorio (`IProductoRepository`) vive en `Domain` en toda la guía; antes el glosario y la nota de inversión la ubicaban en `Application`, en contradicción con el árbol del proyecto `Domain`. Las interfaces de servicios técnicos (`IEmailService`, `ICurrentUserService`) quedan en `Application`.
- Convención de nombres: los términos de arquitectura, capas y patrones van en inglés y los conceptos del dominio del problema en español.
  - Anillos: `Entities (Domain)`, `Use Cases (Application)`, `Interface Adapters`, `Frameworks & Drivers`; grupos de la solución: `Presentation`, `Core`.
  - Operaciones estándar del patrón en inglés: repositorio `GetByIdAsync` / `AddAsync` / `RemoveAsync`; controller `GetAll` / `Create`; servicios de API del front `GetAllAsync` / `GetByIdAsync` / `CreateAsync` / `DeleteAsync`; factory `Producto.Create`.
  - Páginas de scaffold: `Details.razor`, `Form.razor`, `Home.razor`.
  - `ProductoListaViewModel` y `ProductoListaItemViewModel` se unifican en `ProductoListItemViewModel`, bajo `ViewModels/`.
  - Los casos de uso siguen en español porque expresan intenciones del usuario: `CrearProductoCommand`, `ObtenerProductosQuery`.

### Guides/references/arquitectura

#### Eliminado

- `guia-arquitectura-.net.md`, `guia-arquitectura-microservicios.md` y `guia-manejo-recursos.md`: eran copias idénticas de `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`, `Microservicios-Guide.md` y `Manejo-Archivos-Guide.md`.
