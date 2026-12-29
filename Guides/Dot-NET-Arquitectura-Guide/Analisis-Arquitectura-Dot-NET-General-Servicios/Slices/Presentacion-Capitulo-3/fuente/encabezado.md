# Presentación del capítulo 3: del requisito al código

Las láminas del capítulo 3 del [análisis de arquitecturas](../Analisis-Arquitectura-Dot-NET-General.md), en el orden del capítulo, con un comentario breve debajo de cada una. Son 45 y cuentan cuatro cosas a la vez:

- **El tema.** Antes de los pasos, el recorrido del código de un vistazo: el mapa de las carpetas a la solución, los tres caminos que llegan a las mismas capas y el ciclo, qué se hace una vez y qué se repite (AR-S71, AR-S72 y AR-S70). Después, los fundamentos: de las capas a Clean, el puerto, la inversión de dependencias y la regla de dependencias (AR-S31, AR-S69 y AR-S32). Después, cada paso del diseño y el código, de DI1 a IM4, abre con su lámina de flujo: el diagrama Mermaid «paso a paso» del documento, con la cadena completa a la izquierda y el paso abierto a la derecha. Le siguen las láminas de sus ideas (los slices AR-S30 a AR-S39) y, en el traslado, las nuevas de los mapas y las preguntas (AR-S60 a AR-S68). Antes del cierre, Clean con rebanadas verticales (§3.9): el mismo cambio por capas y por rebanadas, cómo se combinan, el árbol del ejercicio, de la historia a la rebanada, la regla que comparten dos rebanadas y el precio de saltear una capa (AR-S80 a AR-S85).
- **Cómo queda el proyecto, y cómo se ve.** Después de cada paso, una lámina muestra el repositorio con lo que se agrega, en azul, y cómo se ve: el formulario lleno del [Anexo D](../Anexo-D-Formularios-Y-Repositorio.md) o un fragmento textual del código del documento. Se ve crecer la solución: el esqueleto vacío, las clases ubicadas por el traslado, las pruebas, el núcleo y las aplicaciones (AR-R11 a AR-R19).
- **Las preguntas para crear las clases.** Un recorrido de preguntas, con el ejemplo de H1 al lado: la ficha de traslado campo por campo, dónde va cada regla, las preguntas de juicio y las preguntas de cada paso (AR-S65 a AR-S68).
- **Los mapas conceptuales.** Cómo se traduce cada elemento del análisis al código: la historia al caso de uso, el caso de uso a la clase, la regla al método, la palabra del negocio al nombre de la clase, el criterio a la prueba, el ASR al ADR y *boundary*, *control* y *entity* a Clean (AR-S33, AR-S35 a AR-S37 y AR-S60 a AR-S64).

**Descargas:** [PDF](Presentacion-Capitulo-3.pdf) · [PowerPoint](Presentacion-Capitulo-3.pptx).

**Cómo se hizo.** Las láminas se diseñaron con la herramienta de presentaciones de Claude. Su fuente, una página HTML por lámina, está en [`Presentacion-Capitulo-3/fuente/`](Presentacion-Capitulo-3/fuente/). [`Generadores/capturar_presentacion.py`](Generadores/capturar_presentacion.py) escribe las capturas. [`Generadores/verificar_presentacion.py`](Generadores/verificar_presentacion.py) comprueba que cada cita entre «» esté textual en el documento o en el Anexo D. Los ejemplos del ejercicio son hipotéticos, como en el documento; las relaciones que el documento marca como Opinión, y las pocas que son lectura de la presentación, lo dicen en la leyenda. El estado y las reglas de las piezas están en el [LEEME](LEEME.md).

| Bloque | Láminas |
|---|---|
| Apertura | 1 a 7: la portada, el recorrido completo, el mapa del capítulo, el recorrido del código (el mapa de las carpetas a la solución, los tres caminos y el ciclo) y el proyecto al llegar al diseño |
| Antes de los pasos | 8 a 10: el puerto, la inyección y la inversión, y la regla de dependencias |
| DI1 Decidir la arquitectura | 11 a 13 |
| DI2 El esqueleto | 14 a 16 |
| DI3 El traslado | 17 a 29: los mapas, las preguntas y dónde vive cada clase |
| IM1 e IM2 Pruebas, dominio y casos de uso | 30 a 33 |
| IM4 Las aplicaciones | 34 a 36 |
| Un puente | 37: si venís del esquema entidad–DAO–servicio–controlador |
| Clean con rebanadas verticales | 38 a 43: el mismo cambio, cómo se combinan, el árbol, de la historia a la rebanada, la regla compartida y el precio de saltear una capa |
| Cierre | 44 y 45: qué preguntás en cada paso y qué entregás a los capítulos 4 y 5 |
