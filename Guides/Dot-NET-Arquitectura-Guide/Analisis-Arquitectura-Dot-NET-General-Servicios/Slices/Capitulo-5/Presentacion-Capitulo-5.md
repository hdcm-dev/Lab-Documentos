# Presentación del capítulo 5: persistencia con Entity Framework Core

Las láminas del capítulo 5 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 18 y cuentan dos cosas a la vez:

- **El tema.** El capítulo es un solo paso, el IM3. Abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento (Diagrama 41), con la cadena del paso a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas, de §5.1 a §5.9 (AR-S51 a AR-S59, con AR-S53b y AR-S57b; AR-S50 es el mapa del capítulo).
- **Cómo evoluciona el proyecto.** Al cerrar el paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve la ficha de migración: el formulario lleno F28 del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md). Otra muestra la carpeta de las migraciones en el código, con un fragmento de la migración del documento, y la última, qué se entrega.

**Descargas:** [PDF](Presentacion-Capitulo-5.pdf) · [PowerPoint](Presentacion-Capitulo-5.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude, con el estilo de la [presentación del capítulo 1](../Capitulo-1/Presentacion-Capitulo-1.md). Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-5/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-5/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos y las reglas fiscales, inventadas, como en el documento; el código es ilustrativo y no se compiló. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| IM3 La persistencia | 4: el flujo del paso |
| El mapeo (§5.1 a §5.5) | 5 a 10 |
| Del modelo al SQL (§5.6 a §5.9) | 11 a 15 |
| Cerrar la persistencia | 16 a 18: el proyecto después de IM3, la carpeta de las migraciones (ilustrativa) y qué entregás |

## El recorrido completo y el mapa del capítulo 5

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 5](capturas/01-portada.png)

*Presentación de los slices del capítulo 5*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 5, la persistencia con Entity Framework Core: un solo paso, el IM3, sus ideas y cómo queda el proyecto al terminarlo.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](capturas/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo; en este, las láminas que siguen abren un solo paso de la zona de diseño y código: IM3, la persistencia.

### 3. El capítulo 5 guarda el modelo en una base de datos

![AR-S50 · capítulo 5](capturas/03-s50.png)

*AR-S50 · capítulo 5*

El capítulo 5 es un solo paso, el IM3: la persistencia, el tercer paso de la implementación (IM) en el mapa del recorrido (Diagrama 1, §I.3). Se llega con las entidades del capítulo 3 y con lo que el capítulo 1 dejó sobre el tipo de cliente (H6), el domicilio (H7), los recibos (H8) y la regla de acceso de administración (R6). Abre con lo esencial, sigue más a fondo con el mapeo, la herencia, las consultas y las migraciones (§5.1 a §5.9), y cierra con los casos difíciles. El §5.4 compara TPH, TPT y TPC, las tres formas de guardar la herencia. Se sale con el modelo persistido: el mapeo, las migraciones y los scripts.

## IM3 La persistencia: el flujo del paso

### 4. Persistir es guardar el modelo y que la base cambie con él

![AR-F17 · capítulo 5 · Diagrama 41](capturas/04-f17.png)

*AR-F17 · capítulo 5 · Diagrama 41*

El capítulo entero es un solo paso, el IM3: el núcleo ya tiene sus entidades y ya guarda en la base desde el capítulo 3; este paso afina el mapeo, las relaciones, la herencia, las consultas y las migraciones. Persistir es guardar el modelo en la base con un mapeo explícito, y hacer que la base cambie con el modelo, en migraciones versionadas. Se decide cómo se mapea cada relación, herencia y composición; cada cambio del modelo queda en una migración versionada, y sus scripts se revisan antes de aplicarlos en producción. Al terminar, lo construido va completo a la revisión del ciclo (§2.3). Si un cambio del modelo rompe a una aplicación que todavía no se actualizó, se vuelve al capítulo 4, el de cómo se despliega (ADR-0004), a coordinar el despliegue: la flecha punteada llega a las migraciones.

## El mapeo: las tres formas, las relaciones, la herencia y la composición (§5.1 a §5.5)

### 5. Tres formas de mapear

![AR-S55 · §5.1](capturas/05-s55.png)

*AR-S55 · §5.1*

EF Core arma el modelo con convenciones, y después se ajusta con data annotations o con la Fluent API. Las tres formas conviven, y la Fluent API tiene la mayor precedencia. Para Clean Architecture, el documento opina que conviene la Fluent API, en una clase de configuración dentro de Infrastructure: las anotaciones dejan detalles de la base dentro de Domain.

### 6. En la base, cada relación es una FK y una regla de borrado

![AR-S51 · §5.2 · Diagrama 42](capturas/06-s51.png)

*AR-S51 · §5.2 · Diagrama 42*

En la base, cada relación del modelo se vuelve una clave foránea del lado que depende, y una regla de borrado. El domicilio es uno a uno, una composición: Cliente es el principal; Domicilio, el dependiente que lleva la FK, y con Cascade borrar el cliente borra su domicilio. Los recibos son uno a muchos: la FK ClienteId está en cada recibo, y Restrict impide borrar un cliente que tiene recibos. La cuenta de usuario y sus roles son muchos a muchos: sin una clase para la tabla de unión, EF la crea por convención, y acá se le da nombre con UsingEntity(j => j.ToTable("UsuarioRoles")). Y un cliente no es un usuario: puede tener una cuenta, si entra al sistema; la FK UsuarioId queda en Clientes. En el Diagrama 42 las asociaciones se llaman composición, emite, asociación y su cuenta, con las multiplicidades 1 y 0..1, 1 y *, * y *, y 0..1 y 0..1. La herencia de los recibos sigue en §5.3.

### 7. Cada tipo de recibo calcula su propio impuesto

![AR-S56 · §5.3](capturas/07-s56.png)

*AR-S56 · §5.3*

La herencia, primero en el dominio: la clase base, ReciboCompra, tiene lo común (Id, Numero, ClienteId, FechaUtc, ImporteUsd e ImpuestoUsd) y deja el cálculo del impuesto a cada subtipo: cada subtipo sabe qué impuesto le corresponde. Las reglas son las de facturación del capítulo 1 (RF, §1.5). El minorista paga el 50 % si la compra supera los USD 1.000 (RF1): sobre el total, por recibo, y exactamente USD 1.000 no paga; en el código, TopeSinImpuestoUsd = 1000m y TasaSiExcede = 0.50m. El mayorista paga el 5 % (RF2, Tasa = 0.05m) e informa un código de importación con formato IMP-000000 (RF3), el campo CodigoImportacion que vuelve en §5.4. El impuesto se calcula una vez, al emitir, y queda guardado (RF5). Las reglas son inventadas para el ejemplo.

### 8. Para los recibos conviene una sola tabla (TPH)

![AR-S52 · §5.4 · Diagramas 43 a 45](capturas/08-s52.png)

*AR-S52 · §5.4 · Diagramas 43 a 45*

La misma jerarquía de recibos se puede guardar de tres maneras, y las reglas del dominio no cambian: cambia sólo la forma de las tablas. TPH (table per hierarchy) usa una sola tabla con una columna discriminadora, Tipo, que dice de qué tipo es cada fila; CodigoImportacion queda NULL en los minoristas. TPT (table per type) usa una tabla para la base y una por subtipo. TPC (table per concrete type) usa una tabla completa por cada tipo concreto, y el Id sale de una secuencia compartida. El documento opina que para los recibos conviene TPH: son dos subtipos que se diferencian en una sola columna, y la consulta más común, todos los recibos de un cliente, mezcla los dos tipos. La velocidad no es la razón de la elección. En el benchmark publicado [47], TPT es el más lento: 149,0 ms para TPH, 312,9 ms para TPT y 158,2 ms para TPC.

### 9. El domicilio es composición: no existe sin el cliente

![AR-S53 · §5.5](capturas/09-s53.png)

*AR-S53 · §5.5*

Herencia y composición expresan cosas distintas; el principio clásico es preferir la composición antes que la herencia. La herencia es «es un»: un recibo mayorista es un recibo, y conviene cuando los subtipos tienen datos o comportamiento propios, como CodigoImportacion y su forma de calcular el impuesto. La composición es «tiene un», y la parte no vive sin el todo: el domicilio no existe sin el cliente. Por eso el domicilio es composición, no herencia. Cómo se guarda en EF Core sigue en la lámina siguiente.

### 10. Si sólo importa su valor, el domicilio va como tipo complejo

![AR-S53b · §5.5](capturas/10-s53b.png)

*AR-S53b · §5.5*

La composición es una idea del dominio. En EF Core se puede guardar de tres maneras. Como entidad 1 a 1 (§5.2), con su tabla propia, Domicilios, y su Id propio. Como tipo propio, con OwnsOne: las columnas quedan dentro de la tabla Clientes, con el patrón Navegación_Propiedad, por ejemplo Direccion_Calle, y la identidad depende del dueño. Como tipo complejo, con ComplexProperty (EF Core 8 o posterior): las columnas quedan en la tabla del dueño, no tiene identidad propia y las propiedades se copian; EF no lo descubre por convención. El documento opina que, si el domicilio sólo importa por su valor (nadie lo busca por su cuenta ni lo comparte), el tipo complejo expresa mejor la composición. Si se consulta solo o crece con historia propia (domicilios anteriores, validaciones postales), conviene la entidad 1 a 1.

## Del modelo al SQL: las consultas, los scripts y las migraciones (§5.6 a §5.9)

### 11. EF Core traduce cada consulta a SQL

![AR-S57 · §5.6](capturas/11-s57.png)

*AR-S57 · §5.6*

Lo que EF hace con las consultas: cada consulta LINQ se traduce a SQL. Include sirve «para indicar qué related data se incluyen en los resultados de la consulta»: el cliente con su domicilio, en una sola consulta (carga anticipada). La consulta de todos los recibos de un cliente trae minoristas y mayoristas mezclados: cada elemento es ReciboMinorista o ReciboMayorista. En la de mayoristas, «al consultar derived entities que usan el patrón TPH, EF Core agrega un predicate» sobre la columna discriminadora, Tipo. ToQueryString devuelve «el SQL que ejecutaría la consulta», sin ejecutarla; sirve para comparar el SQL de TPH, TPT y TPC con la misma consulta. El SQL de la lámina es ilustrativo: resume ese comportamiento y no se generó corriendo EF.

### 12. Compilar consultas o el modelo mejora poco: medí antes

![AR-S57b · §5.7](capturas/12-s57b.png)

*AR-S57b · §5.7*

Preparar una consulta tiene un costo que EF ya ahorra: «EF guarda las consultas en caché según la forma del query tree». Para una consulta muy usada existe la consulta compilada (EF.CompileAsyncQuery), que se saltea la búsqueda en la caché y es la forma más optimizada de ejecutar una consulta en EF Core. La mejora es chica: en el benchmark de la documentación, 564,2 µs contra 671,6 µs, y la propia página pide «hacé un benchmark en tu plataforma antes de tomar cualquier decisión». El modelo compilado (dotnet ef dbcontext optimize) puede mejorar el tiempo de arranque en aplicaciones con modelos grandes, pero hay que regenerarlo cada vez que cambia el modelo y tiene limitaciones, como los Global query filters. El documento opina que con un modelo chico como este no hace falta: conviene medir el arranque antes de agregarlo.

### 13. Antes de aplicar una migración, EF da su SQL para revisarlo

![AR-S58 · §5.8](capturas/13-s58.png)

*AR-S58 · §5.8*

Del modelo al SQL que se revisa y se entrega. Los comandos completos del documento son: dotnet ef migrations add RolesDomicilioYRecibos, para generar la migración con roles, domicilio y recibos; dotnet ef migrations script <última aplicada> RolesDomicilioYRecibos, el SQL de esa migración, para revisarlo o entregarlo a un DBA, quien administra la base; dotnet ef migrations script --idempotent, el SQL idempotente, que sirve para una base en cualquier punto del historial porque consulta el historial y aplica sólo lo que falta; y dotnet ef dbcontext script, que da el esquema completo sin pasar por las migraciones: no sirve para actualizar una base existente, pero sí para mirarlo. Como ejercicio, el documento propone cambiar la estrategia de la jerarquía (TPH, TPT, TPC), correr dotnet ef dbcontext script con cada una y comparar el SQL: es la forma más directa de ver qué hace cada estrategia.

### 14. Cada cambio del modelo sigue el mismo ciclo hasta la base

![AR-S54 · §5.9 · Diagrama 46](capturas/14-s54.png)

*AR-S54 · §5.9 · Diagrama 46*

Cada cambio del modelo sigue el mismo ciclo. Se genera la migración, que deja tres archivos en la carpeta Migrations: la migración, el Designer y el snapshot; se revisa y se hace el commit. La CI controla que nadie cambió el modelo sin generar su migración, con dotnet ef migrations has-pending-model-changes. Se prepara un script o un bundle, un ejecutable autónomo, y se aplica en la base, que la anota en su tabla de historial, __EFMigrationsHistory: «EF Core anota todas las migrations aplicadas en una history table especial». Hay versionado en dos lugares: en el código, donde cada migración es un archivo cuyo nombre empieza con una marca de tiempo, y en cada base. Pero no es versionado semántico: es una secuencia lineal de cambios, y cada migración se aplica una sola vez por base, en orden.

### 15. Nunca cambiar ni quitar lo que todavía lee una versión en uso

![AR-S59 · §5.9](capturas/15-s59.png)

*AR-S59 · §5.9*

Es el ejemplo 2 del documento; la regla se repite en los dos ejemplos (el 1, agregar el email, se ve como código, también ilustrativo, en la lámina de la carpeta Migrations/): nunca cambiar ni quitar algo que todavía lee un host vivo. Cambiar el tipo del teléfono en el lugar haría caer a los hosts que siguen en la versión 1, así que el cambio se hace en tres tiempos. Primero se expande, con la migración AgregarTelefonoTexto: se agrega una columna de texto, la vieja pasa a admitir nulos y se copian los datos; v1 no nota el cambio. Después se migra: los hosts pasan a la versión 2 de a uno y escriben las dos columnas; al terminar, la migración CopiaFinalTelefono repite la copia. Al final se contrae, en dos pasos: en el 3a se despliega la versión 3, que deja de usar la columna vieja, cuando no queda ningún v1; la migración BorrarTelefonoViejo se genera, pero no se aplica. En el 3b se aplica y se borra la columna, cuando ya no queda ningún host v2 que la lea. Ilustrativo, para el esquema A: el Portal y el Admin comparten la entidad y la base.

## Cerrar la persistencia: el proyecto después de IM3 y qué entregás

### 16. Cada migración va al código; si va a producción, con su ficha

![AR-R23 · Anexo D](capturas/16-r23.png)

*AR-R23 · Anexo D*

La persistencia deja dos cosas en el repositorio: en el código, las migraciones, dentro de Distribuidora.Infrastructure; y en la carpeta del diseño, docs/diseno/migraciones/, una ficha por cada migración que se aplica en producción (el formulario F28 del Anexo D, Diagrama 47). El resto del árbol no cambia: docs/ tiene además analisis/ y proceso/, decisiones/ (F24), diseno/traslado/ (F25), diseno/pruebas/ (F26) y despliegue.md (F27); src/ tiene Distribuidora.Domain, Application, Api y Web; y está tests/. La ficha es la Hoja 43 · 10/5 (ciclo 3): la de la primera migración del teléfono, AgregarTelefonoTexto (§5.9, ejemplo 2, paso 1: expandir); CopiaFinalTelefono y BorrarTelefonoViejo llevan su propia ficha cuando se apliquen. Dice que el cambio rompe a las aplicaciones v1, cómo se hace en dos tiempos (expand/contract; la columna vieja se quita en el paso 3b de §5.9), quién hace el respaldo y cómo se vuelve atrás. Además, el script se generó con EF Core y lo revisó el equipo antes de aplicar, y la ventana fue el domingo 10/5, a la mañana. La aplicó quien mantiene el servidor, y quedó verificada el 10/5.

### 17. Cómo queda la carpeta de las migraciones

![AR-R24 · §5.9](capturas/17-r24.png)

*AR-R24 · §5.9*

En el código, al generar una migración se agregan tres archivos a la carpeta Migrations de Infrastructure: la migración, con Up para aplicar y Down para revertir; sus metadatos; y el snapshot, la foto del modelo con la que se compara la próxima. La de agregar el email suma la columna admitiendo nulos, porque los hosts de la versión 1 insertan sin ella.

### 18. Al cerrar la persistencia entregás tres cosas

![AR-R25 · capítulo 5](capturas/18-r25.png)

*AR-R25 · capítulo 5*

Al cerrar el capítulo se entregan tres cosas: el modelo de dominio persistido, con clientes, domicilios, recibos y las cuentas de usuario con sus roles (§5.1 a §5.5), en Distribuidora.Domain/ y Distribuidora.Infrastructure/; el ADR-0003, el registro de decisión que deja la herencia de recibos con TPH (§5.4), en decisiones/ (F24); y las migraciones, con los scripts para revisar o entregar a un DBA (§5.8, §5.9), en Distribuidora.Infrastructure/Migrations/, con su ficha en diseno/migraciones/ (F28). Lo construido queda completo y va a la revisión del ciclo (§2.3); la ficha de cada migración queda en la carpeta del diseño, junto a las demás.
