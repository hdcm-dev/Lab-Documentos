---
doc_id: LAB-DOCUMENTOS-README
doc_type: indice
title: Lab-Documentos
status: vigente
origin: ia-generated
confidence: alta
owner: ACT-09 Technical Writer
last_review: 2026-12-22
audience: [humano, agente]
traces: [GUIAS-INDICE, IDX-SDEI]
---

# Lab-Documentos

Repositorio de guías de estudio y conceptos para el desarrollo de software: arquitectura, documentación técnica,
metodologías, despliegue, pruebas e IA. Todo está escrito en Markdown y se lee directamente en GitHub.

## Índice

1. [Ruta de lectura mínima](#ruta-de-lectura-mínima)
2. [Guía de arquitectura .NET](#guía-de-arquitectura-net)
3. [Estructura](#estructura)
4. [Compuerta de documentación](#compuerta-de-documentación)

## Ruta de lectura mínima

1. [Guías](Guides/README.md): el índice por categoría.
2. [Guía de estudio — Documentación técnica](Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/README.md): las
   familias de documentos, los actores y las convenciones de frontmatter que usa el resto del corpus.
3. [Sistema documentador e integración (cuerpo `SDEI`)](Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/README.md):
   siete temas, mapa, anexos, la mini demo y el proceso «Cómo intervenir». Un agente de IA empieza por
   [`AGENTS.md`](AGENTS.md).

## Guía de arquitectura .NET

La guía de arquitectura .NET y todo su material práctico están juntos en
[`Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/`](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/).

| Pieza | Qué es |
| --- | --- |
| [Arquitectura de soluciones .NET](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/Dot-NET-Arquitectura-Guide.md) | El apunte principal: guía de estudio y de criterios para diseñar una solución .NET en capas |
| [La Estancia — actividad interactiva](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/Dot-NET-Arquiectura-Interactive-Guide.md) | La actividad que pone a prueba la guía sobre un caso único, la estancia «La Ana» |
| [Taller: del requerimiento a la arquitectura](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/Interactive-Activities/README.md) | Las cuatro actividades del taller, sus contextos y la solución `LaEstancia` |
| [Laboratorio de la guía](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/Examples/Dot-NET-Arquitectura-Lab/) | El guion `lab.sh` y las capturas que respaldan cada paso del apunte |
| [Microservicios y estrategias de frontend](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/Microservicios-Guide.md) | Guía complementaria sobre arquitectura de microservicios |
| [Archivos, multimedia y video en microservicios](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/Manejo-Archivos-Guide.md) | Guía complementaria sobre gestión de archivos |

Al lado de la guía, en [`Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/`](Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/), está el análisis de arquitectura, en borrador:

| Pieza | Qué es |
| --- | --- |
| [De la conversación con el cliente al código](Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Analisis-Arquitectura-Dot-NET-General.md) | El análisis completo, borrador v0.21: un solo ejercicio, el portal de una distribuidora, desde lo que cuenta el cliente hasta el código, con Clean Architecture y Entity Framework Core |
| [Anexo D: formularios y repositorio](Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Anexo-D-Formularios-Y-Repositorio.md) | Los formularios de la carpeta del analista y cómo se guardan en el repositorio |
| [Láminas y slices](Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Slices/LEEME.md) | El diseño de las piezas gráficas y la primera imagen: el póster del conjunto (AR-P00) |
| [Notas de trabajo](Guides/Dot-NET-Arquitectura-Guide/Analisis-Arquitectura-Dot-NET-General-Servicios/Perfil-Y-Propuesta-De-Trabajo.md) | El perfil del documento, la técnica de redacción y el registro de decisiones |
| [`Exercices/`](Guides/Dot-NET-Arquitectura-Guide/Guia-Interactiva/Exercices/) | Ejercicios de práctica sobre los conceptos de la guía |

## Estructura

| Carpeta | Contenido |
| --- | --- |
| [`Guides/`](Guides/README.md) | Guías de estudio, agrupadas por categoría |
| [`Concepts/`](Concepts/Framework-Concept/README.md) | Portada del Framework Concept, que se mudó a su propio repositorio, UICascaron |
| [`scripts/`](scripts/) | Verificación local de la documentación |
| [`tools/docs-guard/`](tools/docs-guard/README.md) | Controles de la compuerta de documentación y del carril programado |
| [`CHANGELOG.md`](CHANGELOG.md) | Cambios del repositorio y delegaciones vigentes |
| [`AGENTS.md`](AGENTS.md) | Puntero para agentes de código: ruta de lectura, validación y qué no pueden cambiar solos |

## Compuerta de documentación

Cada pull request pasa por `docs-guard`: enlaces internos y anclas, esquema de frontmatter, anti-inyección, estructura
y mermaid, trazas, contrato OpenAPI y piezas fijadas, más la autoprueba de cada control
([`tools/docs-guard/`](tools/docs-guard/README.md)). Una vez por semana, `docs-enlaces-semanal` revisa los enlaces entre
repositorios y externos y deja el informe en un issue. Para correr la compuerta en local:

```bash
scripts/ci-local.sh
```
