# Workflow maestro: de la conversación a la pieza de software

> Borrador v0.1 · 26/12/2026 · para validar con el PO
> **Integrado al documento v0.14 (26/12/2026)** como Diagrama 1 y mapa de §I.3. Ahí los pasos se nombran AN1 a AN7, PL1 y PL2, DI1 a DI4, IM1 a IM4 y EN1 y EN2, para no confundirlos con los diagramas ni con los criterios E1 a E4. Este archivo queda como antecedente del diseño.
> Es el paso 0 del plan de [Perfil-Y-Propuesta-De-Trabajo.md](Perfil-Y-Propuesta-De-Trabajo.md) (decisión D-12): el hilo conductor del documento. El índice, los capítulos y los slices salen de sus pasos.

**El planteo** (PO, 26/12): «Una persona habla con alguien y de pronto tiene que analizar, diseñar y construir una pieza de software». Es la misma situación que la del *workflow* de control numérico: alguien encarga una pieza, y el *workflow* dice cómo diseñarla y fabricarla, con sus fases y sus caminos.

**Qué es y qué no es.** El *workflow* es una síntesis propia (**Opinión**), armada con piezas que el documento respalda con fuentes. La columna «Evidencia» de la tabla nombra la referencia de cada paso. Lo que todavía no está verificado se marca «pendiente».

## Índice

1. [El workflow completo](#1-el-workflow-completo)
2. [Los pasos, uno por uno](#2-los-pasos-uno-por-uno)
3. [Las bifurcaciones](#3-las-bifurcaciones)
4. [Las vueltas atrás](#4-las-vueltas-atrás)
5. [Del workflow al índice del documento](#5-del-workflow-al-índice-del-documento)
6. [Para validar](#6-para-validar)

## 1. El workflow completo

Cinco zonas, que son las actividades: análisis, planificación, diseño, implementación y prueba, y entrega. La bifurcación principal está en A3. Las flechas punteadas son las vueltas atrás.

```mermaid
flowchart TB
    START(["Alguien necesita algo<br/>y lo cuenta"])

    subgraph AN["ANÁLISIS · capítulo 1"]
        A1["A1 Escuchar el contexto<br/>y a los stakeholders"]
        A2["A2 Separar necesidad,<br/>solución y requisito"]
        A3{"A3 Elegir<br/>el camino"}
        A4a["A4 Historias con criterios<br/>Example Mapping"]
        A4b["A4 Casos de uso<br/>con extensiones"]
        A4c["A4 Spec<br/>pendiente de verificar"]
        A5["A5 Reglas de negocio<br/>con enunciado propio"]
        A6["A6 ASR y<br/>quality scenarios"]
        A7["A7 Validar con el cliente<br/>baseline"]
        A1 --> A2 --> A3
        A3 -->|"Scrum + XP"| A4a
        A3 -->|"Proceso Unificado"| A4b
        A3 -->|"spec-driven"| A4c
        A4a --> A5
        A4b --> A5
        A4c --> A5
        A5 --> A6 --> A7
    end

    subgraph PL["PLANIFICACIÓN · capítulo 2"]
        P1["P1 Product Backlog<br/>uno solo, ordenado"]
        P2["P2 Sprint Planning<br/>por qué · qué · cómo"]
        P1 --> P2
    end

    subgraph DI["DISEÑO · capítulos 3 y 4"]
        D1["D1 Decidir la arquitectura<br/>ADR desde los ASR"]
        D2["D2 Esqueleto del proyecto<br/>capas y referencias"]
        D3["D3 Traslado a clases<br/>y métodos"]
        D4["D4 Decidir el despliegue<br/>A, B o C · contrato de la API"]
        D1 --> D2 --> D3
        D1 --> D4
    end

    subgraph IM["IMPLEMENTACIÓN Y PRUEBA · capítulos 3 y 5"]
        I1["I1 Pruebas desde<br/>los criterios"]
        I2["I2 Dominio y<br/>casos de uso"]
        I3["I3 Persistencia<br/>EF Core y migraciones"]
        I4["I4 Hosts<br/>API · Blazor"]
        I1 --> I2 --> I3 --> I4
    end

    subgraph EN["ENTREGA Y REVISIÓN · capítulo 2"]
        E1["E1 Increment usable<br/>Definition of Done"]
        E2["E2 Sprint Review<br/>con el cliente"]
        E1 --> E2
    end

    START --> A1
    A7 --> P1
    A6 --> D1
    D1 -->|"ítems técnicos"| P1
    P2 --> I1
    D3 --> I1
    I4 --> E1
    A7 -.->|"falta algo"| A1
    E2 -.->|"el backlog se ajusta"| P1
    E2 -.->|"una necesidad nueva"| A1
```

## 2. Los pasos, uno por uno

La pregunta es la que se hace el lector en ese paso: si la reconoce, sabe dónde está.

| Paso | Pregunta del lector | Entra | Sale | Evidencia | Hoy en el documento |
|---|---|---|---|---|---|
| A1 Escuchar el contexto | ¿Quién necesita qué, y quién más está en la cancha? | El encargo | Necesidad en palabras del cliente; mapa de *stakeholders*; *concept of operations* | ISO/IEC/IEEE 29148 [100]; BACCM [98] | Del pedido del cliente al requisito; vocabulario |
| A2 Separar necesidad, solución y requisito | ¿Lo que me piden es la necesidad o una solución? | Lo que dijo el cliente | Necesidad enunciada; primeros requisitos con *conditions* y *constraints* | [98] [100] [101] | Del pedido del cliente al requisito |
| A3 Elegir el camino | ¿Escribo historias, casos de uso o un *spec*? | El tipo de proyecto y de equipo | El camino elegido | Scrum [61]; XP [104]; Proceso Unificado [66]; Spec Kit pendiente | §F0.2 a §F0.5; D28 |
| A4 Escribir los requisitos | ¿Cómo los escribo en mi camino? | Necesidad y requisitos | Historias con criterios, casos de uso o *spec* | [31] [32] [33] [102]; [36] [66] | §F1.3; Example Mapping |
| A5 Reglas de negocio | ¿Qué tiene que cumplirse siempre? | Historias o casos de uso | Reglas con enunciado propio (R1, R2…) | [63] [28] | §F0.7; §F1.3 |
| A6 ASR | ¿Qué requisitos pesan en la arquitectura? | Criterios de calidad | ASR y *quality scenarios* | [65] [105] [101] | §F0.7 |
| A7 Validar | ¿Es lo que necesitan? | Todo lo anterior | Requisitos validados (*baseline*) | [100] | Vocabulario de la norma |
| P1 *Product Backlog* | ¿Qué se hace primero? | Historias e ítems técnicos | *Backlog* único, ordenado por el *Product Owner* | [61] | §F0.4; §F0.7 |
| P2 *Sprint Planning* | ¿Qué entra en este *sprint* y cómo? | *Backlog* ordenado | *Sprint Goal*, ítems elegidos y tareas de un día o menos | [61] | Notas §7 y §11 (aún no está en el documento) |
| D1 Decidir la arquitectura | ¿Cómo resuelvo lo significativo, y por qué? | ASR | ADR; ítems técnicos derivados | [64] [65] [105] [100] | §F0.7; §F0.8 |
| D2 Esqueleto | ¿Qué proyectos creo y quién referencia a quién? | ADR de arquitectura | Solución con capas y referencias | [28] [2] | §F1.2 |
| D3 Traslado | ¿A qué clase y a qué método va cada cosa que escribí? | Historias, criterios, reglas | Clases, firmas de métodos, pruebas pendientes | [28] [94]; Larman pendiente | §F0.2 (D24); §F1.3; §F3.3 |
| D4 Despliegue | ¿Uno o varios hosts? ¿API? | ADR de arquitectura | ADR de despliegue; contrato de la API | [3] [10] [11] [16] | §1 a §8 |
| I1 Pruebas | ¿Cómo sé que cumple? | Criterios | Pruebas que fallan | [32] [62] [104] | §F1.3 |
| I2 Dominio y casos de uso | ¿Cómo lo construyo? | Pruebas, clases | Entidades y casos de uso que pasan las pruebas | [28] | §F1.4 |
| I3 Persistencia | ¿Cómo se guarda? | Entidades | Mapeo, migraciones, scripts | [37] a [58] | §F2; §5.1 |
| I4 Hosts | ¿Cómo se usa? | Casos de uso | API REST, Blazor | [21] [37] | §F1.5; §F1.6 |
| E1 *Increment* | ¿Está terminado? | Lo construido | *Increment* usable que cumple la *Definition of Done* | [61] | §F0.7 |
| E2 *Sprint Review* | ¿Es lo que se necesitaba? | *Increment* | *Backlog* ajustado; necesidades nuevas | [61] | §F0.6 |

## 3. Las bifurcaciones

| Dónde | Caminos | Qué cambia | Qué no cambia |
|---|---|---|---|
| A3, el camino | Scrum + XP (principal), Proceso Unificado, *spec-driven* | El producto de A4: historia, caso de uso o *spec*; y la forma de P1 y P2 | La necesidad, las reglas, los ASR y la validación |
| P1 y P2, el plan | *Backlog* y *sprint*; plan de iteración del Proceso Unificado; plan y tareas del *spec* | Cómo se ordena y se reparte el trabajo | Lo que entra: requisitos validados e ítems técnicos |
| D3, el traslado | Desde historias y criterios; desde casos de uso y clases de análisis (*boundary*, *control*, *entity*) | El camino hasta las clases | El destino: las mismas capas de Clean |
| D4, el despliegue | A: núcleo compartido; B: backend con API; C: un solo host | Hosts, contrato y versionado | El núcleo Clean |

**El camino principal se escribe completo; los otros, en las bifurcaciones** (decisión D-6). La cascada queda como contraste en A3: muestra qué pasa cuando todo el análisis va al principio [96].

## 4. Las vueltas atrás

- **A7 → A1, «falta algo»:** la validación descubre una necesidad o un caso que no se había visto.
- **D1 → P1, «ítems técnicos»:** una decisión de arquitectura genera trabajo que entra al mismo *backlog*; por ejemplo, la cola de trabajos de la exportación.
- **E2 → P1, «el backlog se ajusta»:** la revisión cambia el orden o agrega ítems [61].
- **E2 → A1, «una necesidad nueva»:** el cliente ve el incremento y pide otra cosa. El *workflow* vuelve a empezar.

**Opinión:** las vueltas son lo que distingue a un proceso iterativo. En la cascada no habría flechas punteadas, salvo la que Royce advirtió como riesgo: volver desde la prueba hasta los requisitos [96].

## 5. Del workflow al índice del documento

| Zona del *workflow* | Capítulo | Secciones, en el orden de los pasos |
|---|---|---|
| (todo) | Introducción | El encargo, el ejercicio (el ABM de usuarios) y este *workflow* como mapa |
| Análisis: A1 a A7 | 1. Análisis | 1.1 Escuchar el contexto (A1) · 1.2 Necesidad, solución y requisito (A2) · 1.3 Elegir el camino (A3) · 1.4 Escribir los requisitos (A4) · 1.5 Reglas de negocio (A5) · 1.6 Los ASR (A6) · 1.7 Validar (A7) · vocabulario de la norma, como apoyo |
| Planificación: P1 y P2; entrega: E1 y E2 | 2. Proceso | 2.1 El *Product Backlog* (P1) · 2.2 El *sprint* (P2) · 2.3 Entrega y revisión (E1, E2) · 2.4 El camino *spec* |
| Diseño: D1 a D3; implementación: I1, I2, I4 | 3. Del requisito al código | 3.1 Decidir la arquitectura (D1) · 3.2 El esqueleto (D2) · 3.3 El traslado (D3) · 3.4 Pruebas, dominio y casos de uso (I1, I2) · 3.5 Los hosts (I4) · 3.6 Desde el esquema DAO |
| Diseño: D4 | 4. Despliegue | 4.1 a 4.8 (el análisis original) |
| Implementación: I3 | 5. Persistencia | 5.1 a 5.9 |

Esta tabla ajusta la v2 de las notas: las secciones del capítulo 1 pasan a seguir los pasos A1 a A7. Si el PO valida el *workflow*, la v2 se reemplaza por esta.

## 6. Para validar

1. ¿Las cinco zonas y los pasos representan el recorrido que esperás?
2. ¿La cascada queda sólo como contraste en A3, o tiene que ser un camino completo?
3. Entrega y revisión van en el capítulo 2, con la planificación, porque las dos son eventos de Scrum. ¿Te cierra, o preferís un capítulo final de entrega?
4. El vocabulario de la norma queda como apoyo dentro del capítulo 1, y no como una sección del recorrido. ¿Está bien así?
