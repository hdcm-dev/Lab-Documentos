# Introducción y capítulo 1 · Análisis: de la necesidad al requisito — diseño de piezas

Diseño v2.1, alineado con el documento v0.15: un slice por sección, en el mismo orden. Regla de la v0.15 (D-17): ningún código ni término aparece en una pieza sin presentarse en ella o en una pieza anterior. Las reglas, el lenguaje gráfico y el backstage están en el [LEEME](../LEEME.md).

## Índice de piezas

| Código | Sección | Título | Pregunta que responde |
|---|---|---|---|
| AR-S00 | Introducción, I.3 | El recorrido completo | ¿Dónde estoy y qué viene? |
| AR-P01 | Capítulo 1 | Póster: de la necesidad al requisito | ¿Cómo paso de lo que cuenta el cliente a un requisito construible? |
| AR-S01 | Capítulo 1 | Mapa del capítulo 1 | ¿Qué pasos tiene el análisis? |
| AR-S02 | 1.1 | Los jugadores en la cancha | ¿Quién más tiene algo que decir? |
| AR-S03 | 1.1 | Meta, objetivo y alcance | ¿Cómo sé que salió bien y qué queda afuera? |
| AR-S04 | 1.2 | La necesidad no es el artefacto | ¿«Exportar a Excel» es la necesidad? |
| AR-S05 | 1.2 | Definir es acotar | ¿Por qué un requisito necesita sus condiciones? |
| AR-S06 | 1.2 | Un deseo no es un requisito | ¿Qué le falta a «que no sea lento»? |
| AR-S07 | 1.3 | Dónde estás: actividades y caminos | ¿En qué actividad estoy, sigo el camino que sigo? |
| AR-S08 | 1.3 | Cómo se estructura lo ágil | ¿Scrum o XP? ¿Dónde están las historias? |
| AR-S09 | Es una imagen evolutiva: tres carriles sobre un mismo eje de tiempo, uno por camino, cada uno con su unidad (la especificación, el caso de uso, la historia). En cada carril, el requisito pasa por sus etapas: al principio, diseño y código, y prueba (cascada); *inception*, *elaboration*, *construction* y *transition* (Proceso Unificado); *backlog*, refinamiento, *Sprint Planning*, *Sprint* y *Sprint Review* (ágil). Cada etapa dice qué le pasa al requisito y lleva su ejemplo de la carga. La vuelta punteada dice qué pasa si cambia. Al pie, «En una línea» de §1.3. Tiene 152 palabras, con un tope propio de 155 | Lo pidió el PO el 28/12: «dame globalmente como iria evolucionado el requisito en cada uno de esos caminos de forma sintentica, de tal manera que me quede una imagen evolutiva». Las etapas salen del Diagrama 7; lo que pasa en cada una, de la tabla por camino de §1.3; los ejemplos, de «Ejemplo en el ABM». Reemplaza a la versión de las franjas oscuras, que mostraba cuándo se trabaja en requisitos pero no cómo cambia el requisito |
| AR-S10 | 1.4 | Historia, criterios y caso de uso | ¿Cómo escribo un requisito que se pueda probar? |
| AR-S11 | 1.4 | Example Mapping: el caso del Excel | ¿Cómo se enriquece la conversación? |
| AR-S12 | 1.5 | La regla tiene enunciado propio | ¿La regla es un paso o una ley? |
| AR-S13 | 1.6 | Del criterio al *quality scenario* | ¿Qué requisitos pesan en la arquitectura? |
| AR-S14 | 1.7 | Verificar, validar, *baseline* | ¿Está bien escrito? ¿Es lo que necesitan? |
| AR-S15 | 1.8 | Del negocio al software | ¿En qué nivel va cada requisito? |

---

## AR-S00 · El recorrido completo

- **Fuente:** Diagrama 1 y la tabla de actividades de §I.3.
- **Composición:** las zonas del Diagrama 1 (análisis, proceso, diseño y código), con los pasos AN1 a AN7, PL1, PL2, DI1 a DI4, IM1 a IM4, EN1 y EN2. Las vueltas atrás, punteadas.
- **Marca:** el número de capítulo sobre cada zona. Es el mapa que reaparece, recortado, en cada mapa de capítulo.
- **Leyenda** (§I.3, «Cómo leer el mapa»): las letras de los códigos (AN análisis, PL planificación, DI diseño, IM implementación, EN entrega) y «no hace falta entender ahora cada caja».

## AR-P01 · Póster del capítulo 1

- **Formato:** A3 vertical. Se lee de arriba hacia abajo, en el orden AN1 a AN7.
- **Encabezado:** «El cliente trae una necesidad; el analista la define: la enuncia con sus reglas y sus condiciones, y la valida con el cliente».
- **Zonas:** Z1 Escuchar (AN1: *stakeholders*, objetivo, alcance) · Z2 Necesidad, solución y requisito (AN2) · Z3 La bifurcación (AN3: actividades × caminos) · Z4 Escribir (AN4: historia, criterios, Example Mapping) · Z5 Reglas (AN5) · Z6 ASR (AN6) · Z7 Validar (AN7).
- **Pie:** las ocho preguntas de repaso del capítulo 1, con su respuesta corta.

## AR-S01 · Mapa del capítulo 1

- **Fuente:** el encabezado del capítulo («estás acá», «venís de», «vas a»).
- **Composición:** el recorte de AR-S00 con la zona de análisis resaltada y los siete pasos con su nombre en castellano (la tabla de la apertura del capítulo). A la izquierda, «venís de: el encargo de la gerente»; a la derecha, «vas a: historias, reglas, requisitos que pesan en la arquitectura y validación, para el capítulo 2».

## AR-S02 · Los jugadores en la cancha

- **Fuente:** §1.1, el concepto y la tabla de *stakeholders*.
- **Encabezado:** «*stake*: lo que alguien tiene en juego». El término se presenta en el slice antes de usarlo.
- **Composición:** un rectángulo «*stakeholders*» con cinco figuras: *acquirer* (la gerente), *customer* (administrador y contabilidad), usuarios finales (minoristas y mayoristas), *operator* (quien mantiene el servidor) y *developer* (el equipo).
- **Marca:** el *operator* resaltado con trazo a trazos: «el que nadie invitó a la reunión».

## AR-S03 · Meta, objetivo y alcance

- **Fuente:** §1.1, formalización, punto 4: «El objetivo y el alcance».
- **Composición:** tres bandas. Meta (cualitativa) → objetivo (con las cinco letras de Doran marcadas) → alcance (dos columnas: incluye / no incluye).

## AR-S04 · La necesidad no es el artefacto

- **Fuente:** §1.2, el caso del Excel.
- **Composición:** tres bandas: lo que pide el cliente («exportar a Excel»: una solución) → la necesidad (facturar cada mes) → el requisito (campos, formato, volumen, tiempo). Al costado, las tres preguntas: «¿de qué se trata?», «¿para qué?», «¿qué campos?, ¿cuántos?».

## AR-S05 · Definir es acotar

- **Fuente:** §1.2, el planteo de quien escribe y la *condition* de ISO/IEC/IEEE 29148.
- **Composición:** dos columnas unidas por «≈». Izquierda: «a ÷ b», «vale si b ≠ 0», «fuera de esas condiciones, no sabemos». Derecha: «generar la planilla en segundo plano», «si son más de 50 000 filas (h)», «la *condition* dice cuándo vale el requisito».

## AR-S06 · Un deseo no es un requisito

- **Fuente:** §1.2, SWEBOK y la plantilla de requisito.
- **Composición:** dos tarjetas enfrentadas: «que no sea lento», tachada; «hasta 50 000 filas en menos de 10 s; si son más, en segundo plano y con aviso (h)». Debajo, la plantilla de cinco renglones: necesidad, requisito, *conditions*, *constraints*, medida.

## AR-S07 · Dónde estás: actividades y caminos

- **Fuente:** la tabla completa de §1.3, «Dónde estás, según el camino» (en §I.3 queda la versión corta, sin los caminos).
- **Composición:** una grilla de seis filas (análisis, planificación, diseño, implementación, prueba, entrega) por tres columnas (cascada, Proceso Unificado, Scrum + XP). La fila de análisis resaltada: «estás acá». La columna Scrum + XP marcada como camino principal.

## AR-S08 · Cómo se estructura lo ágil

- **Fuente:** Diagrama 6.
- **Composición:** tres niveles: Manifiesto → Scrum (equipo, artefactos, eventos) y XP (planificar, probar, codificar) → prácticas (historias, BDD, TDD). Una nota al costado: «el ADR no está acá: es de arquitectura».

## AR-S09 · Cuándo se plantean los requisitos

- **Fuente:** Diagrama 7.
- **Composición:** tres franjas sobre un mismo eje de tiempo: cascada (todo al principio), UP (alto en *inception* y *elaboration*), ágil (bloques chicos en cada *sprint*). Pie: «la pregunta no es si hay requisitos, sino cuándo se detallan».

## AR-S10 · Historia, criterios y caso de uso

- **Fuente:** §1.4.
- **Composición:** H1 arriba, en formato «Como… quiero… para…»; debajo, la tabla E1 a E4 (Dado / Cuando / Entonces); a la derecha, CU-01 en miniatura con «la bifurcación del UP». Rótulo: «la tarjeta es una ficha; la conversación la completa; los criterios la confirman».

## AR-S11 · Example Mapping: el caso del Excel

- **Fuente:** §1.4, el mapa del Excel.
- **Composición:** el mapa sobre una mesa vista desde arriba; tarjetas amarilla, azules, verdes y rojas (apartamiento A6).
- **Pie:** «muchas rojas: falta aprender; muchas azules: la historia es grande».

## AR-S12 · La regla tiene enunciado propio

- **Fuente:** §1.5.
- **Composición:** dos columnas: «procedural» («si la longitud es menor que 7, mostrar un error») tachada, y «declarativa» («el DNI tiene 7 u 8 dígitos»). Debajo, R2 conectada a la carga y a la modificación: «vale en los dos; vive en un solo lugar».

## AR-S13 · Del criterio al *quality scenario*

- **Fuente:** §1.6.
- **Composición:** el criterio de H5 a la izquierda; una flecha «es un ASR»; a la derecha, las seis partes del *quality scenario* en seis casilleros. Al pie: «→ ADR-0002, en el capítulo 3».

## AR-S14 · Verificar, validar, *baseline*

- **Fuente:** §1.7 y Diagrama 12.
- **Composición:** el flujo de la necesidad al requisito validado, con dos controles marcados: verificación («¿está bien formado?») y validación («¿es lo que necesitan?»). Lo aprobado cae en una caja «*baseline*, fechada».

## AR-S15 · Del negocio al software

- **Fuente:** Diagrama 14.
- **Composición:** cuatro escalones que bajan: *business* → *stakeholder* → *system* → *software*, con el ejemplo del portal en cada uno (h). Una flecha punteada sube: «traza». Rótulo: «lectura propia de las definiciones de ISO/IEC/IEEE 29148».

---

## Imágenes v1 (28/12/2026)

El PO, el 28/12: «si queres crear las imagenes independiente de cada slice podes». Las dieciséis piezas de AR-S00 a AR-S15 están en [`Capitulo-1/`](Laminas/), cada una con su definición (`.def.json`), su SVG y su PNG de 1920 × 1080. Se generaron contra el documento v0.21, no contra la v0.15 de este diseño. Cuando el documento cambió, manda el documento (LEEME, §2, regla 1). El verificador da 0 fallas y 0 avisos en las dieciséis. AR-P01, el póster del capítulo, sigue en diseño.

**Dónde la imagen se aparta de este diseño, y por qué:**

| Pieza | Apartamiento | Motivo |
|---|---|---|
| AR-S00 | Cada paso lleva su código y una descripción corta, que es el texto de su caja en el Diagrama 1. El slice pasa las 40 palabras: tiene 123, con un tope propio de 130. AN4 aparece una vez, con la rama principal («Historias con criterios»), y quedan afuera la vuelta «falta algo» y los ítems técnicos | Las descripciones las pidió el PO el 28/12 («agregues una breve descripción, muy cortita, pero representativa de cada cosa»), y el tope propio lo decide él (LEEME, §1). Con las tres ramas de AN4 y las dos relaciones que faltan, el mapa no entra en 1920 × 1080 con letra legible; la leyenda dice que es el Diagrama 1 resumido |
| AR-S03 | Muestra la plantilla (qué es cada parte) y, debajo de cada bloque, en gris, el ejemplo del ejercicio: meta, objetivo, lo que incluye y lo que no incluye el alcance. El objetivo lleva las cinco letras de Doran, sin ejemplo por letra. El slice tiene 96 palabras, con un tope propio de 100 | Los ejemplos los pidió el PO el 28/12 («agregale un ejemplo corto en cada item o bloque»), y el tope propio lo decide él. Salen del bloque «En el ejercicio» de §1.1. En el del objetivo, «desde el cierre de marzo» queda como «desde marzo», y en el del alcance cae «(con su tipo y su dirección)», para que cada caja quede en 25 palabras. Las letras no llevan ejemplo porque el documento no los da: dice que el objetivo «tiene área, medida, responsable y plazo», y no hay nada para la R |
| AR-S04 | Tres filas, una por pregunta: «¿De qué se trata?», «¿Para qué?» y «¿Qué campos?, ¿con qué formato?, ¿cuántos registros?». Cada pregunta lleva a su respuesta (el pedido, la necesidad, el requisito) y la respuesta lleva a su ejemplo del caso del Excel. Las respuestas se encadenan hacia abajo, y al pie va la síntesis de «En una línea». El slice tiene 71 palabras, con un tope propio de 80 | Lo pidió el PO el 28/12: «juga con la pregunta, la respuesta, y el ejemplo, sintentico que conceptualice toda la idea». El diseño original tenía tres bandas y las preguntas al costado. La síntesis acorta la de §1.2, «la solución es una forma de resolverlo», a «la solución, una forma de resolverlo», para que entre en una línea |
| AR-S07 | Sólo la fila de análisis tiene texto; la columna de Scrum + XP lleva «camino principal» | La tabla completa pasa las 40 palabras. «Camino principal» sale de §I.3 |
| AR-S08 | Las prácticas se reducen a historias, TDD y BDD (2006). Se suma la flecha «Scrum no dice cómo escribir los ítems» | Son las que el diseño nombra; la flecha está en el Diagrama 6 |
| AR-S09 | El pie es «El camino decide cómo se escriben los requisitos y cuándo se detallan» | La frase del diseño («la pregunta no es si hay requisitos, sino cuándo se detallan») no está en el documento; la del pie sale del repaso de §1.3 |
| AR-S10 | Se organiza con los tres aspectos de Jeffries (*Card*, *Conversation*, *Confirmation*) y muestra sólo E2 de los criterios | La tabla E1 a E4 completa pasa las 40 palabras |
| AR-S11 | Una regla, dos ejemplos y una pregunta del mapa del Excel; al pie, las dos citas de Wynne sobre la mesa | El mapa completo pasa las 40 palabras |
| AR-S12 | R2 es «el nombre es obligatorio» | En el documento v0.21, R2 es esa regla; la del DNI es R1 |
| AR-S13 | El ASR lleva «→ ADR-0002, en §3.3» | Es donde el documento presenta el ADR |
| AR-S14 | Es el Diagrama 12 resumido: necesidad, conversación, requisito, verificación, validación y *baseline* | Con el pedido y la ficha, pasa las 40 palabras |

