# Introducción y capítulo 1 · Análisis: de la necesidad al requisito — diseño de piezas

Diseño v2.1, alineado con el documento v0.15: un slice por sección, en el mismo orden. Regla de la v0.15 (D-17): ningún código ni término aparece en una pieza sin presentarse en ella o en una pieza anterior. Las reglas, el lenguaje gráfico y el backstage están en el [LEEME](LEEME.md).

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
| AR-S09 | 1.3 | Cuándo se plantean los requisitos | ¿Qué cambia entre cascada, UP y ágil? |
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
