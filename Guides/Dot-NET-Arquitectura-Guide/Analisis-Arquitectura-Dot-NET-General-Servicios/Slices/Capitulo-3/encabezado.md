# Presentación del capítulo 3: del requisito al código

Las láminas del capítulo 3 del [análisis de arquitecturas](../../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 53 y cuentan cuatro cosas a la vez:

- **El tema.** Al abrir, el recorrido del código: el mapa de lo que definiste a su lugar en la solución, las dos entradas (historias o casos de uso) que llegan a las mismas capas, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1 (AR-S71, AR-S72, AR-S70 y AR-S73). Antes de los pasos, los fundamentos: las tres arquitecturas, hexagonal, Onion y Clean, como tres árboles de la misma solución y con las señales para reconocerlas en un proyecto (AR-S74 y AR-S75); el puerto, por qué hace falta, qué es, sus dos lados y cómo se aplica (AR-S76, AR-S77, AR-S31 y AR-S78); la inyección y la inversión de dependencias (AR-S69); cuándo sobra un puerto (AR-S79), y la regla de dependencias (AR-S32). Después, cada paso del diseño y el código, de DI1 a IM4, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (los slices AR-S30 a AR-S39) y, en el traslado, las nuevas de los mapas y las preguntas (AR-S60 a AR-S68). Antes del cierre, Clean con rebanadas verticales (§3.9): el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa (AR-S80 a AR-S85).
- **Cómo queda el proyecto, y cómo se ve.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve: el formulario lleno del [Anexo D](../../Anexo-D-Formularios-Y-Repositorio.md) o un fragmento textual del código del documento. Se ve crecer la solución: el esqueleto vacío, las clases ubicadas por el traslado, las pruebas, el núcleo y las aplicaciones (AR-R11 a AR-R19).
- **Las preguntas para crear las clases.** Un recorrido de preguntas, con el ejemplo de H1 al lado: la ficha de traslado campo por campo, dónde va cada regla, las preguntas de juicio y las preguntas de cada paso (AR-S65 a AR-S68).
- **Los mapas conceptuales.** Cómo se traduce cada elemento del análisis al código: la historia al caso de uso, el caso de uso a la clase, la regla al método, la palabra del negocio al nombre de la clase, el criterio a la prueba, el ASR al ADR y *boundary*, *control* y *entity* a Clean (AR-S33, AR-S35 a AR-S37 y AR-S60 a AR-S64).

**Descargas:** [PDF](Presentacion-Capitulo-3.pdf) · [PowerPoint](Presentacion-Capitulo-3.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Design-Canvas/analisis-dotnet/presentaciones/capitulo-3/`](../../../../../Design-Canvas/analisis-dotnet/presentaciones/capitulo-3/). [`Generadores/capturar_presentacion.py`](../Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](../Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento; las relaciones que el documento marca como Opinión, y las pocas que son lectura de la presentación, lo dicen en la leyenda. El estado y las reglas de las piezas están en el [LEEME](../LEEME.md). El pie de cada lámina dice la versión del documento y su huella (los primeros 12 caracteres del sha256 del texto) contra la que se hizo o se revisó esa lámina por última vez; puede ser anterior a la versión vigente.

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 9: la portada, el recorrido completo, el mapa del capítulo, el recorrido del código (el mapa, las dos entradas, qué se hace una vez y qué se repite, y cómo arranca el ciclo 1) y el proyecto al llegar al diseño |
| Antes de los pasos | 10 a 18: las tres arquitecturas en tres árboles, cómo reconocerlas, el puerto (la necesidad, qué es, sus dos lados y cómo se aplica), la inyección y la inversión, cuándo hace falta un puerto y la regla de dependencias |
| DI1 Decidir la arquitectura | 19 a 21 |
| DI2 El esqueleto | 22 a 24 |
| DI3 El traslado | 25 a 37: los mapas, las preguntas y dónde vive cada clase |
| IM1 e IM2 Pruebas, dominio y casos de uso | 38 a 41 |
| IM4 Las aplicaciones | 42 a 44 |
| Un puente | 45: si venís del esquema entidad–DAO–servicio–controlador |
| Clean con rebanadas verticales | 46 a 51: el mismo cambio por tipo de archivo y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla compartida y el precio de saltear una capa |
| Cierre | 52 y 53: qué preguntás en cada paso y qué entregás a los capítulos 4 y 5 |
