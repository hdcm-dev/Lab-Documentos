# Presentación del capítulo 5: persistencia con Entity Framework Core

Las láminas del capítulo 5 del [análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 16 y cuentan dos cosas a la vez:

- **El tema.** El capítulo es un solo paso, el IM3. Abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento (Diagrama 41), con la cadena del paso a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas, de §5.1 a §5.9 (AR-S51 a AR-S59; AR-S50 es el mapa del capítulo).
- **Cómo evoluciona el proyecto.** Al cerrar el paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve la ficha de migración: el formulario lleno F28 del [Anexo D](../Anexo-D-Formularios-Y-Repositorio.md). Otra muestra la carpeta de las migraciones en el código, con un fragmento de la migración del documento, y la última, qué se entrega.

**Descargas:** [PDF](Presentacion-Capitulo-5.pdf) · [PowerPoint](Presentacion-Capitulo-5.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude, con el estilo de la [presentación del capítulo 1](Presentacion.md). Su fuente, una página HTML por lámina, está en [`Presentacion-Capitulo-5/fuente/`](Presentacion-Capitulo-5/fuente/). [`Generadores/capturar_presentacion.py`](Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos y las reglas fiscales, inventadas, como en el documento; el código es ilustrativo y no se compiló. El estado y las reglas de las piezas están en el [LEEME](LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 3: la portada, el recorrido completo y el mapa del capítulo |
| IM3 La persistencia | 4: el flujo del paso |
| El mapeo (§5.1 a §5.5) | 5 a 9 |
| Del modelo al SQL (§5.6 a §5.9) | 10 a 13 |
| Cerrar la persistencia | 14 a 16: el proyecto después de IM3, el código y qué entregás |

## El recorrido completo y el mapa del capítulo 5

### 1. De la conversación con el cliente al código

![Presentación de los slices del capítulo 5](Presentacion-Capitulo-5/01-portada.png)

*Presentación de los slices del capítulo 5*

Portada. El documento recorre un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código. Esta presentación cubre el capítulo 5, la persistencia con Entity Framework Core: un solo paso, el IM3, sus ideas y cómo queda el proyecto al terminarlo.

### 2. El recorrido completo

![AR-S00 · §I.3 · Diagrama 1](Presentacion-Capitulo-5/02-s00.png)

*AR-S00 · §I.3 · Diagrama 1*

El mapa de todo el recorrido, en tres zonas: análisis, proceso, y diseño y código. Las flechas punteadas son las vueltas atrás: cuando falta algo, la lista se ajusta o aparece una necesidad nueva. El mapa reaparece al empezar cada capítulo; en este, las láminas que siguen abren un solo paso de la zona de diseño y código: IM3, la persistencia.

### 3. Mapa del capítulo 5

![AR-S50 · capítulo 5](Presentacion-Capitulo-5/03-s50.png)

*AR-S50 · capítulo 5*

El capítulo 5 es un solo paso, el IM3: la persistencia. Se llega con las entidades del capítulo 3 y con lo que el capítulo 1 dejó sobre el tipo de cliente, el domicilio, los recibos y la regla de acceso de administración. Abre con lo esencial, sigue más a fondo con el mapeo, la herencia, las consultas y las migraciones (§5.1 a §5.9), y cierra con los casos difíciles. Se sale con el modelo persistido: el mapeo, las migraciones y los scripts.

## IM3 La persistencia: el flujo del paso

### 4. IM3 · La persistencia

![AR-F17 · capítulo 5 · Diagrama 41](Presentacion-Capitulo-5/04-f17.png)

*AR-F17 · capítulo 5 · Diagrama 41*

El capítulo entero es un solo paso, el IM3: el núcleo ya tiene sus entidades y ya guarda en la base desde el capítulo 3; este paso afina el mapeo, las relaciones, la herencia, las consultas y las migraciones. Se decide cómo se mapea cada relación, herencia y composición; cada cambio del modelo queda en una migración versionada, y sus scripts se revisan antes de aplicarlos en producción. Al terminar, lo construido va completo a la revisión del ciclo. Si un cambio del modelo rompe a una aplicación que todavía no se actualizó, se vuelve al capítulo 4 a coordinar el despliegue.

## El mapeo: las tres formas, las relaciones, la herencia y la composición (§5.1 a §5.5)

### 5. Tres formas de mapear

![AR-S55 · §5.1](Presentacion-Capitulo-5/05-s55.png)

*AR-S55 · §5.1*

EF Core arma el modelo con convenciones, y después se ajusta con data annotations o con la Fluent API. Las tres formas conviven, y la Fluent API tiene la mayor precedencia. Para Clean Architecture, el documento opina que conviene la Fluent API, en una clase de configuración dentro de Infrastructure: las anotaciones dejan detalles de la base dentro de Domain.

### 6. Relaciones: uno a uno, uno a muchos y muchos a muchos

![AR-S51 · §5.2 · Diagrama 42](Presentacion-Capitulo-5/06-s51.png)

*AR-S51 · §5.2 · Diagrama 42*

El domicilio es uno a uno: la clave foránea la lleva el domicilio y, con Cascade, se borra junto con el cliente. Los recibos son uno a muchos, con Restrict: no se puede borrar un cliente que tiene recibos. La cuenta de usuario y sus roles son muchos a muchos, con una tabla de unión que EF crea por convención. Y un cliente no es un usuario: puede tener una cuenta, si entra al sistema.

### 7. Herencia: recibos minoristas y mayoristas

![AR-S56 · §5.3](Presentacion-Capitulo-5/07-s56.png)

*AR-S56 · §5.3*

La herencia, primero en el dominio: la clase base, ReciboCompra, tiene lo común y deja el cálculo del impuesto a cada subtipo. El minorista paga el 50 % si la compra supera los USD 1.000; el mayorista paga el 5 % e informa un código de importación. El impuesto se calcula una vez, al emitir, y queda guardado. Las reglas son inventadas para el ejemplo.

### 8. TPH, TPT y TPC

![AR-S52 · §5.4 · Diagramas 43 a 45](Presentacion-Capitulo-5/08-s52.png)

*AR-S52 · §5.4 · Diagramas 43 a 45*

La misma jerarquía de recibos se puede guardar de tres maneras, y las reglas del dominio no cambian: cambia sólo la forma de las tablas. TPH usa una sola tabla con una columna discriminadora; TPT, una tabla para la base y una por subtipo; TPC, una tabla completa por cada tipo concreto, con la clave de una secuencia compartida. En el benchmark publicado, TPT es el más lento. El documento opina que para los recibos conviene TPH: son dos subtipos que se diferencian en una sola columna, y la consulta más común mezcla los dos tipos.

### 9. ¿El domicilio es herencia o composición?

![AR-S53 · §5.5](Presentacion-Capitulo-5/09-s53.png)

*AR-S53 · §5.5*

Herencia y composición expresan cosas distintas. La herencia es «es un»: un recibo mayorista es un recibo, y conviene cuando los subtipos tienen datos o comportamiento propios. La composición es «tiene un», y la parte no vive sin el todo: el domicilio no existe sin el cliente. En EF Core se puede guardar como entidad 1 a 1, como tipo propio o como tipo complejo; el documento opina que, si el domicilio sólo importa por su valor, el tipo complejo expresa mejor la composición.

## Del modelo al SQL: las consultas, los scripts y las migraciones (§5.6 a §5.9)

### 10. Compilación: del modelo al SQL

![AR-S57 · §5.6 y §5.7](Presentacion-Capitulo-5/10-s57.png)

*AR-S57 · §5.6 y §5.7*

Lo que EF hace con las consultas. Include trae los datos relacionados en la misma consulta; la de todos los recibos de un cliente trae minoristas y mayoristas mezclados; la de mayoristas agrega un filtro sobre la columna discriminadora; y ToQueryString muestra el SQL sin ejecutarlo, útil para comparar TPH, TPT y TPC. EF guarda cada consulta en caché según su forma; la consulta compilada mejora poco, y el modelo compilado, opina el documento, no hace falta con un modelo chico como este.

### 11. Generación de scripts

![AR-S58 · §5.8](Presentacion-Capitulo-5/11-s58.png)

*AR-S58 · §5.8*

Del modelo al SQL que se revisa y se entrega: primero se genera la migración y después su SQL, para revisarlo o entregarlo a un DBA. El script idempotente sirve para una base en cualquier punto del historial. El script del DbContext da el esquema completo sin pasar por las migraciones: no sirve para actualizar una base existente, pero sí para mirarlo. Como ejercicio, el documento propone generarlo con TPH, TPT y TPC y comparar el SQL.

### 12. El ciclo de una migración

![AR-S54 · §5.9 · Diagrama 46](Presentacion-Capitulo-5/12-s54.png)

*AR-S54 · §5.9 · Diagrama 46*

Cada cambio del modelo sigue el mismo ciclo. Se genera la migración, que deja tres archivos en la carpeta Migrations; se revisa y se hace el commit; la CI controla que nadie cambió el modelo sin generar su migración; se prepara un script o un bundle y se aplica en la base, que la anota en su tabla de historial. Hay versionado en dos lugares, en el código y en cada base, pero no es versionado semántico: es una secuencia lineal de cambios.

### 13. Ejemplo 2: el teléfono pasa de entero a texto

![AR-S59 · §5.9](Presentacion-Capitulo-5/13-s59.png)

*AR-S59 · §5.9*

Cambiar el tipo del teléfono en el lugar haría caer a los hosts que siguen en la versión 1, así que el cambio se hace en tres tiempos. Primero se expande: se agrega una columna de texto, la vieja pasa a admitir nulos y se copian los datos. Después se migra: los hosts pasan a la versión 2 de a uno y escriben las dos columnas. Al final se contrae, en dos pasos: la versión 3 deja de usar la columna vieja, y se la borra cuando ya no queda ningún host v2 que la lea.

## Cerrar la persistencia: el proyecto después de IM3 y qué entregás

### 14. El proyecto después de la persistencia

![AR-R23 · Anexo D](Presentacion-Capitulo-5/14-r23.png)

*AR-R23 · Anexo D*

La persistencia deja dos cosas en el repositorio: en el código, las migraciones, dentro de Distribuidora.Infrastructure; y en la carpeta del diseño, una ficha por cada migración que se aplica en producción. La ficha del 10/5 es la de la primera migración del teléfono, la que agrega la columna nueva; las otras dos llevan su propia ficha cuando se aplican. Dice que el cambio rompe a las aplicaciones v1, cómo se hace en dos tiempos, quién hace el respaldo, en qué ventana se aplica, cómo se vuelve atrás y quién la aplicó.

### 15. El código después de la persistencia

![AR-R24 · §5.9](Presentacion-Capitulo-5/15-r24.png)

*AR-R24 · §5.9*

En el código, al generar una migración se agregan tres archivos a la carpeta Migrations de Infrastructure: la migración, con Up para aplicar y Down para revertir; sus metadatos; y el snapshot, la foto del modelo con la que se compara la próxima. La de agregar el email suma la columna admitiendo nulos, porque los hosts de la versión 1 insertan sin ella.

### 16. Qué entregás

![AR-R25 · capítulo 5](Presentacion-Capitulo-5/16-r25.png)

*AR-R25 · capítulo 5*

Al cerrar el capítulo se entregan tres cosas: el modelo de dominio persistido, con clientes, domicilios, recibos y las cuentas de usuario con sus roles; el ADR-0003, que registra la herencia de recibos con TPH; y las migraciones, con los scripts para revisar o entregar a un DBA. Lo construido queda completo y va a la revisión del ciclo; la ficha de cada migración queda en la carpeta del diseño, junto a las demás.
