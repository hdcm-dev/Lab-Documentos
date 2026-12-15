---
doc_id: GUIA-RESTAPI-JWT
doc_type: guia-de-estudio
title: API REST con JWT Bearer en .NET 10 — guía para quien se inicia, con ejemplo de tres servicios
version: 1.0.1
status: borrador
origin: ia-assisted
confidence: alta
owner: Lab-Documentos
last_review: 2026-12-15
audience: [estudiante, desarrollo]
prerequisites: ["C# básico (clases, records, interfaces, async/await)", "uso de una terminal"]
sdk_validado: ".NET SDK 10.0.403, runtimes Microsoft.NETCore.App y Microsoft.AspNetCore.App 10.0.14 (el equipo tiene además 8.0.33)"
related: [Dot-NET-Arquitectura-Guide.md, Ejemplos/RestApiJwt/README.md]
traces: [GUIA-NET-ARQ]
description: "Guía de estudio de APIs REST con autenticación JWT Bearer en .NET 10, construida sobre un ejemplo de tres servicios que compila y cuyas salidas se capturaron."
---

# API REST con JWT Bearer en .NET 10

Guía para quien recién empieza con APIs REST y JWT y ya sabe C# básico. Explica los fundamentos (HTTP, REST, autenticación, tokens) y recorre, proyecto a proyecto, un ejemplo ejecutable de tres servicios dentro de una solución: un servicio de autenticación que emite y valida tokens, una API REST con un controlador de ABM protegida con JWT Bearer y documentada con Scalar, y un cliente de consola que pide el token, lo renueva y maneja su vencimiento. Todo dato sobre el framework o los protocolos lleva su fuente; lo que se ejecutó se muestra con la salida capturada y lo que es criterio propio o no se pudo comprobar está rotulado.

## Índice

- **[0. Cómo usar esta guía](#0-cómo-usar-esta-guía)**: alcance, conocimientos previos, entorno validado, mapa de los tres proyectos y cómo se rotula la evidencia.
- *Parte I — Fundamentos*
- **[1. Fundamentos de HTTP y REST](#1-fundamentos-de-http-y-rest)**: cliente y servidor, URL, verbos, códigos de estado, JSON, recurso, idempotencia y el ABM como mapa a verbos.
- **[2. Autenticación, autorización y tokens](#2-autenticación-autorización-y-tokens)**: qué es un JWT, claims, firma, esquema Bearer, vencimiento, access y refresh token, y sus límites.
- *Parte II — El ejemplo, proyecto a proyecto*
- **[3. Arquitectura del ejemplo: tres servicios](#3-arquitectura-del-ejemplo-tres-servicios)**: flujo completo con diagrama, puertos, responsabilidades y lo que comparten los servicios.
- **[4. La solución y los proyectos en .NET 10](#4-la-solución-y-los-proyectos-en-net-10)**: `global.json`, `.slnx`, `.csproj`, paquetes con versión fija, configuración y `Program.cs`.
- **[5. El servicio de autenticación (RestApiJwt.Auth)](#5-el-servicio-de-autenticación-restapijwtauth)**: validar credenciales, emitir el access token, refresh con rotación y endpoint de validación.
- **[6. El servicio REST: autenticación JWT Bearer](#6-el-servicio-rest-autenticación-jwt-bearer)**: `AddJwtBearer`, parámetros de validación, orden del pipeline, `[Authorize]`, roles, políticas y la diferencia entre 401 y 403.
- **[7. El controlador del ABM](#7-el-controlador-del-abm)**: la clase `ProductsController` de arriba abajo: atributos, inyección, DTO, validación, `ActionResult<T>`, `ProblemDetails` y `CancellationToken`.
- **[8. Documentar la API: OpenAPI nativo y Scalar](#8-documentar-la-api-openapi-nativo-y-scalar)**: `AddOpenApi`, `MapOpenApi`, transformer del esquema Bearer, `MapScalarApiReference` y prueba con token desde Scalar.
- **[9. El cliente de consola: token, vencimiento y renovación](#9-el-cliente-de-consola-token-vencimiento-y-renovación)**: `IHttpClientFactory`, `DelegatingHandler`, almacén de token, margen de seguridad, renovación proactiva y reactiva, concurrencia y re-login.
- *Parte III — Operar y criterio*
- **[10. Ejecutar y comprobar](#10-ejecutar-y-comprobar)**: comandos reales y salidas capturadas: sin token, vencido, 403, rotación y ABM completo.
- **[11. Qué simplifica el ejemplo y qué cambia en producción](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción)**: HTTPS, secretos, claves asimétricas, refresh tokens, revocación y límites de uso.
- **[12. Problemas frecuentes y cómo diagnosticarlos](#12-problemas-frecuentes-y-cómo-diagnosticarlos)**: síntomas, causas y comprobaciones, solo de lo reproducido o documentado.
- *Anexos*
- **[Anexo A. Glosario](#anexo-a-glosario)**: términos con definición breve.
- **[Anexo B. Versiones y entorno validado](#anexo-b-versiones-y-entorno-validado)**: SDK, runtime, paquetes y su origen.
- **[Anexo C. Referencias](#anexo-c-referencias)**: fuentes citadas en formato autor-año, con URL.
- **[Anexo D. Lista de verificación para un servicio REST con JWT](#anexo-d-lista-de-verificación-para-un-servicio-rest-con-jwt)**: puntos a marcar antes de dar por terminado un servicio.

## 0. Cómo usar esta guía

**Qué se aprende.** A quién se dirige la guía, qué conviene saber antes de empezar, con qué entorno se comprobó todo lo que contiene, cómo están organizados los tres proyectos del ejemplo y cómo distinguir un dato comprobado de una opinión.

**Qué se necesita.** Nada instalado todavía. Esta sección solo orienta.

### 0.1 Alcance y destinatario

Esta guía enseña a construir y consumir una **API REST** (una interfaz para que programas se hablen por HTTP, definida en la sección [1](#1-fundamentos-de-http-y-rest)) protegida con **JWT Bearer** (un tipo de credencial que se envía en cada petición, definida en la sección [2](#2-autenticación-autorización-y-tokens)) usando .NET 10 y ASP.NET Core 10.

Está escrita para una persona que **recién empieza con APIs REST y JWT**, pero que ya sabe C# básico (clases, interfaces, `async`/`await`, records). No se asume conocimiento previo de HTTP, de tokens ni de ASP.NET Core.

La guía cubre:

- Los conceptos mínimos de HTTP, REST, autenticación y JWT.
- Un ejemplo completo y ejecutable: un servicio que emite tokens, un servicio REST que los exige y un cliente de consola que los usa y los renueva.
- Cómo operar el ejemplo, qué cambia en producción y cómo diagnosticar problemas.

La guía **no** cubre: bases de datos reales, interfaces gráficas, OAuth 2.0 completo con proveedores externos, ni despliegue.

### 0.2 Cómo está organizada

| Parte | Secciones | Contenido |
|---|---|---|
| I. Fundamentos | 0 a 2 | Esta orientación, HTTP/REST y autenticación/tokens |
| II. El ejemplo, proyecto a proyecto | 3 a 9 | Arquitectura, solución, servicio de autenticación, servicio REST, controlador, OpenAPI/Scalar y cliente |
| III. Operar y criterio | 10 a 12 | Ejecución y pruebas, producción, problemas frecuentes |
| Anexos | A a D | Glosario, versiones, referencias y lista de verificación |

**Cada sección se entiende sola.** Si un término ya se explicó en otra sección, se vuelve a definir brevemente donde aparece. Se puede leer en cualquier orden; el orden propuesto es el más cómodo para quien empieza.

### 0.3 Conocimientos previos

| Se necesita saber | Nivel |
|---|---|
| C# (clases, records, interfaces, `async`/`await`, LINQ básico) | Básico |
| Usar una terminal y ejecutar comandos | Básico |
| Qué es un navegador y una URL | Básico |
| HTTP, REST, JWT, ASP.NET Core | No se asume; se explica |

### 0.4 Entorno validado

Todo lo que la guía muestra como "Compilado" o "Capturado" se ejecutó en este entorno (fuente: `Ejemplos/RestApiJwt/capturas/00-entorno.txt`, `global.json` y `Directory.Packages.props` del ejemplo):

| Elemento | Valor |
|---|---|
| SDK de .NET | 10.0.403 (fijado en `global.json` con `rollForward: latestPatch`) |
| Runtime de ASP.NET Core | 10.0.14 (comprobado con `dotnet --list-runtimes`) |
| Sistema operativo | Debian 12, Linux x64 |
| Formato de solución | `.slnx` (el que genera `dotnet new sln` en el SDK 10.0.403) |
| Paquetes (versiones fijas) | `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.14, `Microsoft.AspNetCore.OpenApi` 10.0.14, `Scalar.AspNetCore` 2.18.0, `Microsoft.Extensions.Hosting` 10.0.14, `Microsoft.Extensions.Http` 10.0.14; y `Microsoft.Bcl.Cryptography` 10.0.16, fijado como parche de seguridad (ver [4.4.2](#442-directorypackagesprops-versiones-fijas-en-un-solo-lugar)) |

[Compilado: Ejemplos/RestApiJwt/Directory.Packages.props, l. 1–28]

```xml
<Project>
  <!--
    Central Package Management (CPM): las versiones de TODOS los paquetes se declaran aquí, con número fijo
    (sin comodines). Los .csproj solo escriben <PackageReference Include="..." /> sin Version.
  -->
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Microsoft.AspNetCore.Authentication.JwtBearer" Version="10.0.14" />
    <PackageVersion Include="Microsoft.AspNetCore.OpenApi" Version="10.0.14" />
    <PackageVersion Include="Scalar.AspNetCore" Version="2.18.0" />
    <PackageVersion Include="Microsoft.Extensions.Hosting" Version="10.0.14" />
    <PackageVersion Include="Microsoft.Extensions.Http" Version="10.0.14" />
  </ItemGroup>
  <!--
    Parche de seguridad (2026-12-15): JwtBearer 10.0.14 trae Microsoft.Bcl.Cryptography 10.0.2, con una
    vulnerabilidad alta (GHSA-jhxf-6qff-p2jg); NuGet la informa como NU1903 y aquí los avisos son error.
    Con el pinning transitivo de CPM, la versión de abajo reemplaza a la transitiva sin tocar los .csproj.
    Se quita cuando JwtBearer pida la 10.0.16 o una mayor.
  -->
  <PropertyGroup>
    <CentralPackageTransitivePinningEnabled>true</CentralPackageTransitivePinningEnabled>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Microsoft.Bcl.Cryptography" Version="10.0.16" />
  </ItemGroup>
</Project>
```

El archivo completo se explica en la [sección 4](#4-la-solución-y-los-proyectos-en-net-10).

**No verificado:** el comportamiento en otros sistemas operativos (Windows, macOS) y con otras versiones del SDK. Las diferencias previsibles se rotulan donde corresponda.

### 0.5 Mapa de los tres proyectos

El ejemplo vive en `Ejemplos/RestApiJwt/` (ruta relativa a la carpeta de esta guía) y es una solución de Visual Studio con tres proyectos:

| Proyecto | Carpeta | Rol | Puerto |
|---|---|---|---|
| `RestApiJwt.Auth` | `src/RestApiJwt.Auth` | Servicio de autenticación: valida usuario y contraseña y emite los tokens | 5101 |
| `RestApiJwt.Api` | `src/RestApiJwt.Api` | Servicio REST: el ABM de productos, protegido; exige el token | 5102 |
| `RestApiJwt.Client` | `src/RestApiJwt.Client` | Aplicación de consola: pide el token, llama a la API y lo renueva | no escucha |

Fuente: `Ejemplos/RestApiJwt/README.md`.

```mermaid
flowchart LR
    C["Cliente de consola<br/>RestApiJwt.Client"] -- "1. usuario y contraseña" --> A["Servicio Auth<br/>:5101"]
    A -- "2. access token + refresh token" --> C
    C -- "3. petición con Authorization: Bearer" --> P["Servicio REST<br/>:5102"]
    P -- "4. respuesta" --> C
```

La arquitectura completa se explica en la sección [3](#3-arquitectura-del-ejemplo-tres-servicios).

### 0.6 Cómo se rotulan los fragmentos y las afirmaciones

La guía sigue el principio "no inventar, basarse en evidencias". Por eso cada dato lleva una marca de su origen:

| Marca | Significa |
|---|---|
| `[Compilado: Ejemplos/RestApiJwt/<ruta>, l. x–y]` | Copia literal de las líneas x a y de un archivo del ejemplo, que compila y se ejecutó |
| `[Capturado: Ejemplos/RestApiJwt/capturas/<archivo>, l. x–y]` | Salida real de un comando, copiada literalmente |
| `[Fragmento ilustrativo: motivo]` | Código o texto que ayuda a entender pero que no sale del ejemplo; el motivo se indica |
| Referencia (autor-fecha), por ejemplo (IETF, 2015a) | Dato leído de una fuente oficial; se resuelve en el Anexo C |
| `Criterio de esta guía` | Opinión o recomendación de la guía, no una cita de fuente |
| `No verificado` | Algo que no se pudo comprobar; se dice explícitamente |

**Error típico del principiante:** tomar un fragmento ilustrativo por código del ejemplo. Los fragmentos ilustrativos nunca llevan ruta de archivo.

### Puntos clave

- La guía parte de cero en HTTP y JWT y supone solo C# básico.
- El ejemplo son tres proyectos en una solución `.slnx`: Auth (5101), Api (5102) y Client (consola).
- Todo se validó con el SDK 10.0.403 y runtime 10.0.14 en Linux.
- Cada fragmento indica su procedencia (archivo y líneas, o captura de salida).
- Lo que no es dato de fuente se rotula "Criterio de esta guía"; lo no comprobado, "No verificado".

---

## 1. Fundamentos de HTTP y REST

**Qué se aprende.** Qué es HTTP, cómo es una petición y una respuesta, qué significan los verbos y los códigos de estado, qué es JSON, qué es una API REST y cómo un ABM (alta, baja, modificación) se traduce a verbos HTTP.

**Qué se necesita.** Saber qué es una URL y una terminal. Opcional: la herramienta `curl` para repetir los ejemplos.

### 1.1 Cliente y servidor

**Definición.** En una comunicación HTTP hay dos roles. El **cliente** inicia la conversación enviando una **petición** (request). El **servidor** la recibe, la procesa y devuelve una **respuesta** (response). Cliente y servidor pueden ser programas cualesquiera: un navegador, una aplicación de consola o un servicio.

**Por qué importa.** Todo lo que sigue (tokens, controladores, renovación) se ubica en uno de esos dos lados. En el ejemplo de esta guía el servicio REST y el servicio de autenticación son servidores, y la consola es el cliente.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor
    C->>S: Petición (verbo + URL + cabeceras + cuerpo opcional)
    S-->>C: Respuesta (código de estado + cabeceras + cuerpo opcional)
```

**Error típico.** Creer que el servidor puede "avisar" al cliente por su cuenta. En HTTP clásico solo el cliente inicia: el servidor únicamente responde.

### 1.2 La URL

**Definición.** Una **URL** es la dirección de un recurso. Se compone de esquema, anfitrión, puerto opcional, ruta y, opcionalmente, parámetros de consulta.

[Fragmento ilustrativo: anatomía de una URL del ejemplo, con la ruta y el puerto reales del servicio REST]

```text
http://localhost:5102/api/products/4?x=1
└─┬─┘   └────┬────┘└┬─┘└────┬─────┘ └┬─┘
esquema  anfitrión puerto   ruta     consulta
```

| Parte | En el ejemplo | Para qué sirve |
|---|---|---|
| Esquema | `http` | Protocolo. `https` es HTTP cifrado con TLS |
| Anfitrión | `localhost` | Máquina a la que se llama; `localhost` es la propia |
| Puerto | `5102` | Programa que escucha en esa máquina |
| Ruta | `/api/products/4` | Recurso concreto (el producto de identificador 4) |
| Consulta | `?x=1` | Parámetros opcionales (el `x=1` es solo ilustrativo; el ejemplo no usa consultas) |

**Error típico.** Olvidar el puerto: `localhost` solo apunta a la máquina, no al programa.

> El ejemplo usa `http` (sin cifrado) únicamente porque es una demostración local. El token viaja en claro por `http`; qué exige el estándar al respecto se explica en [2.6](#26-el-esquema-bearer).

### 1.3 Anatomía de una petición y de una respuesta

**Definición.** Un mensaje HTTP tiene tres partes: una **línea inicial** (en la petición, el verbo y la ruta; en la respuesta, el código de estado), las **cabeceras** (pares nombre: valor con metadatos) y un **cuerpo** opcional (los datos).

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 111–118] (respuesta real a un alta correcta; la línea de petición se muestra en [1.8](#18-el-abm-y-su-mapa-a-verbos-http))

```text
HTTP/1.1 201 Created
Content-Type: application/json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Location: http://localhost:5102/api/products/4
Transfer-Encoding: chunked

{"id":4,"name":"Cable HDMI","description":"2 m","price":3.5,"stock":10}
```

Cómo leerlo:

- `HTTP/1.1 201 Created`: versión del protocolo, código de estado y su texto.
- `Content-Type: application/json`: el cuerpo está en formato JSON.
- `Location`: dirección del recurso recién creado.
- Línea en blanco y luego el cuerpo.

Las cabeceras que más importan en esta guía:

| Cabecera | Sentido | Para qué |
|---|---|---|
| `Authorization` | Petición | Lleva la credencial; con JWT, `Bearer <token>` (sección [2.6](#26-el-esquema-bearer)) |
| `Content-Type` | Ambos | Formato del cuerpo (por ejemplo `application/json`) |
| `Location` | Respuesta | Dónde está el recurso creado |
| `WWW-Authenticate` | Respuesta | Con un 401, indica qué esquema de credencial se espera |

**Error típico.** Enviar un cuerpo JSON sin la cabecera `Content-Type: application/json`; el servidor puede no interpretarlo como JSON. Por eso los comandos `curl` de esta guía la incluyen.

### 1.4 Verbos HTTP, seguridad e idempotencia

**Definición.** El **verbo** (o método) indica la intención de la petición. Según RFC 9110 (IETF, 2022), los métodos GET, HEAD, OPTIONS y TRACE son **seguros** (su semántica es esencialmente de solo lectura), y PUT, DELETE y los métodos seguros son **idempotentes** (repetir la misma petición tiene el mismo efecto previsto en el servidor que enviarla una vez). POST no figura entre los idempotentes (IETF, 2022, secciones 9.2.1 y 9.2.2).

| Verbo | Intención | Seguro | Idempotente |
|---|---|---|---|
| GET | Obtener un recurso | Sí | Sí |
| POST | Enviar información para que el servidor la procese (típicamente, crear) | No | No |
| PUT | Reemplazar el estado del recurso con el contenido enviado | No | Sí |
| DELETE | Eliminar el recurso | No | Sí |

Fuente de la tabla: IETF (2022), secciones 9.2.1, 9.2.2 y 9.3.

**Por qué importa la idempotencia.** Si una conexión se corta y el cliente no sabe si la petición llegó, puede repetirla sin riesgo cuando es idempotente. Si se repite un POST, podría crearse el recurso dos veces. Por eso el cliente de consola del ejemplo reintenta un PUT (idempotente) tras renovar el token, como se explica en la sección [9](#9-el-cliente-de-consola-token-vencimiento-y-renovación).

Una aclaración sobre DELETE: idempotente se refiere al **efecto en el servidor**, no a la respuesta. Un segundo DELETE sobre el mismo recurso devuelve otro código: en la captura, el primero responde 204 y el repetido 404 [Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 139–146]. El estado final del servidor es el mismo (el producto no existe).

**Error típico.** Usar GET para operaciones que modifican datos. GET debe ser de solo lectura.

### 1.5 Códigos de estado

**Definición.** El **código de estado** es un número de tres cifras con el que el servidor resume el resultado. La primera cifra define la clase. RFC 9110 describe la clase 4xx como "el cliente parece haberse equivocado" y la 2xx como "recibida, entendida y aceptada con éxito" (IETF, 2022, sección 15); la 5xx indica que el servidor falló ante una petición aparentemente válida.

| Clase | Significado |
|---|---|
| 2xx | Éxito |
| 4xx | Error del cliente |
| 5xx | Error del servidor |

Los códigos que aparecen en el ejemplo, con su evidencia:

| Código | Nombre | Cuándo lo devuelve el ejemplo | Evidencia |
|---|---|---|---|
| 200 | OK | Lectura o modificación correcta | [Capturado: capturas/11-curl-flujos.txt, l. 79–87] |
| 201 | Created | Alta correcta; incluye `Location` | [Capturado: capturas/11-curl-flujos.txt, l. 110–119] |
| 204 | No Content | Baja correcta, sin cuerpo | [Capturado: capturas/11-curl-flujos.txt, l. 139–146] |
| 400 | Bad Request | Datos de entrada inválidos | [Capturado: capturas/11-curl-flujos.txt, l. 121–128] |
| 401 | Unauthorized | Falta el token o no es válido | [Capturado: capturas/11-curl-flujos.txt, l. 69–77] |
| 403 | Forbidden | Token válido pero sin permiso para esa operación | [Capturado: capturas/11-curl-flujos.txt, l. 100–108] |
| 404 | Not Found | El recurso no existe | [Capturado: capturas/11-curl-flujos.txt, l. 130–137] |

Qué dice la fuente sobre algunos de ellos (IETF, 2022): 201 indica que la petición se cumplió y creó uno o más recursos nuevos, identificados por la cabecera `Location` (sección 15.3.2); 204 indica que se cumplió sin contenido adicional (sección 15.3.5); un POST que crea recursos debería responder 201 con `Location` (sección 9.3.3); un DELETE exitoso puede responder 202, 204 o 200 (sección 9.3.5). **No verificado:** el texto literal de las secciones 15.5.1 a 15.5.5 de RFC 9110 (400, 401, 403, 404): la página oficial se truncó en la lectura. Lo que se afirma de esos códigos sale de las capturas y de la documentación de ASP.NET Core citada en [2.2](#22-autenticación-vs-autorización).

Un detalle útil: las respuestas de error del ejemplo traen en el campo `type` la dirección de la sección de RFC 9110 que describe ese código (por ejemplo `https://tools.ietf.org/html/rfc9110#section-15.5.4` para el 403) [Capturado: capturas/11-curl-flujos.txt, l. 108].

**Error típico.** Responder siempre 200 y poner el error dentro del cuerpo. Un cliente automático (como el del ejemplo) decide por el código de estado.

### 1.6 JSON y el recurso

**Definición de JSON.** JSON es un formato de texto para datos estructurados: objetos entre llaves (`{"clave": valor}`), arreglos entre corchetes, cadenas, números, booleanos y `null`. Es el formato de intercambio del ejemplo (`Content-Type: application/json`).

**Definición de recurso.** Un **recurso** es "una cosa" que la API expone y que tiene dirección propia: un producto, un usuario, un pedido. En el ejemplo el recurso es el **producto**, y cada producto tiene su propia URL.

[Fragmento ilustrativo: equivalencia entre un producto en C# y su representación en JSON; los nombres y valores salen de las capturas del ejemplo]

```text
C#:    new ProductResponse(4, "Cable HDMI", "2 m", 3.5m, 10)
JSON:  {"id":4,"name":"Cable HDMI","description":"2 m","price":3.5,"stock":10}
```

Convención observable: el JSON del ejemplo usa nombres en minúscula inicial (`id`, `name`), aunque las propiedades de C# se escriben con mayúscula inicial [Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Models/ProductDtos.cs, l. 18] y [Capturado: capturas/11-curl-flujos.txt, l. 118].

```csharp
public sealed record ProductResponse(int Id, string Name, string? Description, decimal Price, int Stock)
```

> Esa línea es la declaración (sin su cuerpo) del record de salida; el archivo completo se explica en la sección [7](#7-el-controlador-del-abm).

**Error típico.** Confundir el recurso con su representación: el recurso es el producto; el JSON es una forma de describirlo en el mensaje.

### 1.7 Qué es una API REST

**Definición.** Una **API** (interfaz de programación de aplicaciones) es el conjunto de operaciones que un servicio ofrece a otros programas. Una **API REST** es, en la práctica cotidiana, una API sobre HTTP que:

1. Organiza la información en **recursos** con direcciones (URL) propias.
2. Usa los **verbos HTTP** para expresar la operación sobre el recurso.
3. Usa los **códigos de estado** para informar el resultado.
4. Intercambia **representaciones** (casi siempre JSON).
5. No guarda sesión del cliente entre peticiones: cada petición lleva todo lo necesario, incluida la credencial. Esta propiedad se llama **sin estado** (stateless).

*Criterio de esta guía:* esta es una definición práctica para empezar. REST se define originalmente como un estilo arquitectónico con más restricciones; esta guía no las desarrolla y **no se consultó la fuente original** (la tesis de Fielding) en esta tarea.

**Por qué "sin estado" importa aquí.** Como el servidor no recuerda quién es el cliente, el cliente debe enviar su credencial en **cada** petición. Eso es exactamente lo que resuelve el token de la sección [2](#2-autenticación-autorización-y-tokens).

**Convenciones de nombres de rutas** (*Criterio de esta guía*, observables en el ejemplo):

| Criterio | Ejemplo del proyecto |
|---|---|
| Sustantivos en plural, no verbos | `/api/products`, no `/api/getProducts` |
| El verbo HTTP expresa la acción | `GET`, `POST`, `PUT`, `DELETE` sobre la misma ruta base |
| El identificador va en la ruta | `/api/products/4` |

**Error típico.** Diseñar rutas como llamadas a funciones (`/api/crearProducto`). Con REST, la ruta nombra la cosa y el verbo la acción.

### 1.8 El ABM y su mapa a verbos HTTP

**Definición.** **ABM** (alta, baja, modificación) es el nombre habitual en español de las operaciones de mantenimiento de un registro. Su equivalente en inglés es **CRUD** (Create, Read, Update, Delete: crear, leer, actualizar, eliminar). El ABM del ejemplo agrega además el listado y la consulta de uno, que forman la "lectura".

Mapa del ejemplo (rutas, verbos y códigos son los del controlador del ejemplo; verificados con las capturas):

| Operación | Verbo y ruta | Éxito | Fallos posibles | Controlador |
|---|---|---|---|---|
| Listar | `GET /api/products` | 200 | 401 | `ProductsController.cs`, l. 27–33 |
| Consultar uno | `GET /api/products/{id}` | 200 | 401, 404 | l. 37–44 |
| Alta | `POST /api/products` | 201 + `Location` | 400, 401, 403 | l. 47–57 |
| Modificación (reemplazo) | `PUT /api/products/{id}` | 200 | 400, 401, 403, 404 | l. 60–70 |
| Baja | `DELETE /api/products/{id}` | 204 | 401, 403, 404 | l. 73–82 |

Las líneas son de `Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs`.

Un alta con `curl`, en forma ilustrativa (la contraseña y el token son datos de demostración, no secretos; el ejemplo está documentado como "solo desarrollo"):

[Fragmento ilustrativo: orden `curl` armada con la URL, el verbo y los campos del ejemplo; la respuesta real equivalente es la captura de [1.3](#13-anatomía-de-una-petición-y-de-una-respuesta)]

```bash
curl -si -X POST http://localhost:5102/api/products \
  -H 'Authorization: Bearer <TOKEN>' \
  -H 'Content-Type: application/json' \
  -d '{"name":"Cable HDMI","description":"2 m","price":3.5,"stock":10}'
```

**PUT reemplaza, no "parchea".** Según RFC 9110, PUT crea o reemplaza el estado del recurso con el contenido enviado (IETF, 2022, sección 9.3.4). Por eso el `PUT` del ejemplo recibe el producto completo. **No verificado en el ejemplo:** el verbo PATCH (modificación parcial) no se usa ni se probó.

**Error típico.** Enviar en un PUT solo el campo que cambió, esperando que el resto se conserve. Con PUT hay que enviar la representación completa.

### Puntos clave

- HTTP es petición/respuesta: el cliente inicia, el servidor responde.
- Una petición se compone de verbo, URL, cabeceras y cuerpo; la respuesta, de código de estado, cabeceras y cuerpo.
- GET es seguro e idempotente; PUT y DELETE son idempotentes; POST no lo es (IETF, 2022).
- Los códigos de estado informan el resultado: 2xx éxito, 4xx error del cliente, 5xx error del servidor.
- Una API REST organiza recursos con URL propias, usa verbos y códigos, intercambia JSON y no guarda sesión.
- El ABM se traduce a POST (alta), PUT (modificación), DELETE (baja) y GET (consulta y listado).

---

## 2. Autenticación, autorización y tokens

**Qué se aprende.** La diferencia entre autenticación y autorización, por qué se usan tokens, cómo es un JWT por dentro, qué es el esquema Bearer, la diferencia entre firma simétrica y asimétrica, el vencimiento y la renovación con refresh token, y qué puede y qué no puede garantizar un JWT.

**Qué se necesita.** Haber leído (o conocer) la sección [1](#1-fundamentos-de-http-y-rest): petición, cabecera y código de estado. No se necesita ningún programa.

### 2.1 El problema: HTTP no recuerda quién es el cliente

**Definición.** Un servicio REST no guarda sesión (sección [1.7](#17-qué-es-una-api-rest)): cada petición debe demostrar por sí sola quién la envía. Reenviar usuario y contraseña en cada llamada sería inseguro e incómodo; la solución habitual es canjear una vez las credenciales por un **token** y enviar ese token en las peticiones siguientes.

**Por qué existe el token.** El token es una credencial **temporal** y de **alcance limitado**: si se filtra, vale poco tiempo, y no revela la contraseña.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant A as Servicio de autenticación
    participant R as Servicio REST
    C->>A: Usuario y contraseña (una vez)
    A-->>C: Token
    C->>R: Petición + token
    R-->>C: Respuesta
    C->>R: Otra petición + el mismo token
    R-->>C: Respuesta
```

**Error típico.** Guardar la contraseña en el cliente para reenviarla en cada petición. El ejemplo la usa solo para pedir el token y para el re-login cuando todo lo demás falla (sección [9](#9-el-cliente-de-consola-token-vencimiento-y-renovación)).

### 2.2 Autenticación vs autorización

**Definiciones.** Según la documentación de ASP.NET Core (Microsoft, 2026a): *autenticación* es el proceso de determinar la identidad de un usuario; *autorización* es el proceso de determinar si ese usuario tiene acceso a un recurso. La autorización es distinta de la autenticación, pero depende de ella (Microsoft, 2026b).

| | Autenticación | Autorización |
|---|---|---|
| Pregunta | ¿Quién eres? | ¿Qué puedes hacer? |
| Ejemplo del proyecto | Verificar el token y reconstruir la identidad de `ana` | Permitir que `ana` (rol Admin) cree productos y que `luis` (rol Reader) no |
| Si falla | 401 Unauthorized | 403 Forbidden |

**Por qué 401 y 403 son distintos.** La documentación de ASP.NET Core describe dos acciones del esquema de autenticación: el *challenge*, que se invoca cuando un usuario **no autenticado** pide un recurso que lo exige (por ejemplo, un esquema JWT bearer devuelve 401 con la cabecera `www-authenticate: bearer`), y el *forbid*, que se invoca cuando un usuario **autenticado** intenta acceder a lo que no tiene permitido (un esquema JWT bearer devuelve 403) (Microsoft, 2026a).

Se comprobó en el ejemplo:

- Sin token → 401 con `WWW-Authenticate: Bearer` [Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 69–77].
- `luis` (Reader) intenta crear con un token válido → 403 [Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 100–108].

Los nombres de las piezas de ASP.NET Core que intervienen (Microsoft, 2026a):

| Pieza | Qué es |
|---|---|
| Esquema de autenticación (*scheme*) | Un nombre al que corresponden un manejador de autenticación y sus opciones |
| Manejador (*handler*) | El tipo que implementa el comportamiento del esquema: autenticar, *challenge* y *forbid* |
| `AddAuthentication` + `AddJwtBearer` | Registran el esquema JWT bearer en `Program.cs` |
| `UseAuthentication` | Agrega el middleware que usa los esquemas registrados |

> Cómo se configuran estas piezas en el ejemplo se explica en la sección [6](#6-el-servicio-rest-autenticación-jwt-bearer).

**Error típico.** Devolver 403 cuando no hay token. Sin identidad el código correcto es 401; el 403 se reserva para quien ya fue identificado y no tiene permiso.

### 2.3 Qué es un JWT

**Definición.** JWT (JSON Web Token) es, según RFC 7519, una cadena que representa un conjunto de **claims** (afirmaciones) como objeto JSON, codificado dentro de una estructura firmada (JWS) o cifrada (JWE) (IETF, 2015a). En el ejemplo se usa la forma **firmada**.

Un JWT firmado en su forma compacta son tres partes en **base64url** separadas por puntos (IETF, 2015a; IETF, 2015b, sección 3.1):

```text
BASE64URL(cabecera) . BASE64URL(contenido) . BASE64URL(firma)
```

[Fragmento ilustrativo: estructura de un JWT; los segmentos reales están en la captura de abajo]

| Parte | Qué contiene | Quién la produce |
|---|---|---|
| Cabecera (*header*) | Metadatos del token: algoritmo de firma (`alg`) y tipo (`typ`) | El emisor |
| Contenido (*payload*) | Los *claims*: quién, para quién, hasta cuándo, qué roles | El emisor |
| Firma (*signature*) | Prueba de que cabecera y contenido no fueron alterados | El emisor, con su clave |

**Un JWT firmado no es secreto.** La firma da **integridad** (detectar alteraciones), no confidencialidad: cualquiera que tenga el token puede leer el contenido. La propia captura del ejemplo lo recuerda: "el token es legible por cualquiera". RFC 7519 admite que el JWT sea una estructura cifrada (JWE) en lugar de firmada (IETF, 2015a); **No verificado:** el detalle de JWE (su RFC no se leyó en esta guía). Por eso no deben ponerse contraseñas ni datos sensibles en un JWT firmado.

Ejemplo real: el token que emitió el servicio de autenticación del ejemplo para el usuario `ana`, decodificado.

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 12–15]

```text
## Cabecera y cuerpo del JWT de ana (decodificados; el token es legible por cualquiera)
$ jwt decode
{"alg":"HS256","typ":"at+jwt"}
{"aud":"restapijwt-api","iss":"https://auth.ejemplo.local","exp":1795544480,"iat":1795544460,"nbf":1795544460,"sub":"ana","name":"ana","role":["Reader","Admin"],"jti":"6759f6e58c5f4a4a8884e5197f24e052"}
```

> La decodificación fue hecha por una herramienta externa a la solución; el ejemplo no incluye ese comando. `https://auth.ejemplo.local` es solo un identificador textual del emisor, no una dirección que se consulte.

Cómo se arma ese contenido en el código del servicio de autenticación:

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Services/TokenService.cs, l. 24–42]

```csharp
        var descriptor = new SecurityTokenDescriptor
        {
            Issuer = _jwt.Issuer,                 // claim iss
            Audience = _jwt.Audience,             // claim aud
            IssuedAt = now.UtcDateTime,           // claim iat
            NotBefore = now.UtcDateTime,          // claim nbf
            Expires = expires.UtcDateTime,        // claim exp
            // Cabecera "typ": at+jwt = access token JWT (RFC 9068). La Api exige este valor.
            TokenType = "at+jwt",
            Claims = new Dictionary<string, object>
            {
                ["sub"] = user.Username,                  // sujeto
                ["name"] = user.Username,
                ["role"] = user.Roles,                    // arreglo: un claim "role" por cada rol
                ["jti"] = Guid.NewGuid().ToString("N"),   // identificador único del token
            },
            // HS256 = HMAC con SHA-256: la misma clave firma y verifica (simétrica).
            SigningCredentials = new SigningCredentials(Key, SecurityAlgorithms.HmacSha256),
        };
```

> Este bloque es una parte del método `Issue` de la clase `TokenService`; el método y la clase completos se explican en la sección [5](#5-el-servicio-de-autenticación-restapijwtauth).

**Error típico.** Creer que un JWT está "cifrado" porque parece ilegible. Es solo base64url: cualquiera puede decodificarlo; lo que no puede hacer es modificarlo sin que la firma deje de coincidir.

### 2.4 Claims: registrados y propios

**Definición.** Un **claim** es una afirmación dentro del contenido del token: un par nombre-valor (por ejemplo, `sub` = `ana`). RFC 7519 define un conjunto de claims **registrados** (nombres reservados con significado común) (IETF, 2015a, sección 4.1); los demás se llaman **propios** (o privados): los define la aplicación.

Los registrados que usa el ejemplo, con la definición de la fuente y el valor real de la captura:

| Claim | Definición (IETF, 2015a, sección 4.1) | Valor en el token de `ana` |
|---|---|---|
| `iss` (emisor) | Identifica quién emitió el JWT | `https://auth.ejemplo.local` |
| `sub` (sujeto) | Identifica el sujeto del JWT | `ana` |
| `aud` (audiencia) | Identifica los destinatarios a quienes está dirigido | `restapijwt-api` |
| `exp` (vencimiento) | Instante a partir del cual el JWT NO debe aceptarse | `1795544480` |
| `nbf` (no antes de) | Instante antes del cual el JWT NO debe aceptarse | `1795544460` |
| `iat` (emitido en) | Instante de emisión | `1795544460` |
| `jti` (identificador) | Identificador único del JWT | `6759f6e5...` |

Las fechas son **NumericDate**: la cantidad de segundos desde el 1 de enero de 1970 UTC (IETF, 2015a, sección 2). En la captura `exp` − `iat` = 1795544480 − 1795544460 = 20, es decir, un token de 20 segundos de vida (valor de demostración).

Los claims **propios** del ejemplo:

| Claim | Uso |
|---|---|
| `name` | Nombre visible (en el ejemplo repite el usuario) |
| `role` | Arreglo con los roles: `["Reader","Admin"]` |

**Por qué `iss` y `aud` importan.** El servicio REST debe comprobar que el token lo emitió quien espera (`iss`) y que está dirigido a él (`aud`). Sin esa comprobación aceptaría tokens emitidos para otro servicio. La configuración concreta se explica en la sección [6](#6-el-servicio-rest-autenticación-jwt-bearer).

**Observación sobre RFC 9068.** El ejemplo coloca `typ: at+jwt` en la cabecera. Es el valor que RFC 9068 indica para access tokens JWT (IETF, 2021, sección 2.1), y esa norma obliga a que quien recibe verifique ese valor (sección 4). Pero RFC 9068 también marca como obligatorios los claims `iss`, `exp`, `aud`, `sub`, `client_id`, `iat` y `jti` (sección 2.2), y **el token del ejemplo no incluye `client_id`**. *Criterio de esta guía:* el ejemplo toma de RFC 9068 solo el `typ`; no pretende cumplir ese perfil completo.

**Error típico.** Poner en el JWT datos que cambian seguido (por ejemplo, saldo): el token no se actualiza hasta que se emite otro.

### 2.5 Firma: simétrica (HS256) y asimétrica

**Definición.** La **firma** se calcula con un algoritmo y una clave. El campo `alg` de la cabecera dice cuál. Según RFC 7518, `HS256` es "HMAC con SHA-256" y es de implementación obligatoria; `RS256` es "RSASSA-PKCS1-v1_5 con SHA-256" y es recomendada (IETF, 2015c, sección 3.1). Para HS256 se debe usar una clave de al menos 256 bits (IETF, 2015c, sección 3.2).

| | Simétrica (HS256) | Asimétrica (por ejemplo RS256) |
|---|---|---|
| Claves | Una sola, **compartida** | Un par: privada (firma) y pública (verifica) |
| Quién firma | Quien tiene la clave | Solo quien tiene la privada |
| Quién puede verificar | Quien tiene la clave, que **también podría firmar** | Cualquiera con la pública, que **no** puede firmar |
| En el ejemplo | Sí: Auth y Api comparten la clave | No se usa |

**Por qué el ejemplo usa HS256.** *Criterio de esta guía:* porque es la opción más sencilla para aprender: dos servicios, una clave de desarrollo en la configuración. La contrapartida es que cada servicio que verifica podría también emitir tokens falsos. Esa diferencia y el camino de producción se tratan en la sección [11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción).

**La clave del ejemplo es de demostración.** Está rotulada "solo desarrollo" y no debe reutilizarse. Dato del código: el ejemplo restringe los algoritmos válidos a HS256 en la validación [Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Services/TokenService.cs, l. 65–66]:

```csharp
            // Solo HS256: evita aceptar un token firmado con otro algoritmo (p. ej. "none").
            ValidAlgorithms = [SecurityAlgorithms.HmacSha256],
```

> Es una parte del método `ValidateAsync`; se explica completo en la sección [5](#5-el-servicio-de-autenticación-restapijwtauth).

**Qué pasa si se altera el token.** Se modificó la firma de un token del ejemplo y el servicio lo rechazó [Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 59–67]:

```text
## /auth/validate con token manipulado (se altera la firma)
{
  "valid": false,
  "error": "SecurityTokenSignatureKeyNotFoundException",
  "subject": null,
  "roles": null,
  "expiresAt": null,
  "claims": null
}
```

El nombre de la excepción es el que informó el servicio del ejemplo tal cual; no se analizó por qué esa excepción y no otra.

**Error típico.** Poner una clave corta (`"secreto"`) con HS256: el estándar exige al menos 256 bits (IETF, 2015c, sección 3.2).

### 2.6 El esquema Bearer

**Definición.** *Bearer* ("portador") significa que **quien posee el token puede usarlo**, sin demostrar nada más (IETF, 2012a, sección 1.2). El cliente lo envía en la cabecera `Authorization` con la forma `Bearer` + espacio + token (IETF, 2012a, sección 2.1).

[Fragmento ilustrativo: forma de la cabecera; el token se abrevia]

```text
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6ImF0K2p3dCJ9.<contenido>.<firma>
```

**Qué responde el servidor** (IETF, 2012a, sección 3): ante un token vencido, revocado, malformado o inválido, el código de error es `invalid_token` y la respuesta debería ser 401; ante un token que no alcanza para lo pedido, `insufficient_scope` con 403. El ejemplo lo respeta para el caso del vencimiento: la API respondió 401 con la cabecera siguiente [Capturado: Ejemplos/RestApiJwt/capturas/12-token-vencido.txt, l. 7–9]:

```text
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
WWW-Authenticate: Bearer error="invalid_token", error_description="The token expired at '11/24/2026 18:21:21'"
```

**Seguridad.** Como quien posee el token puede usarlo, RFC 6750 exige que el cliente use siempre TLS (https) al enviar tokens bearer (IETF, 2012a, sección 5.3). **El ejemplo de esta guía usa `http` sin TLS solo para demostrar localmente.** *Criterio de esta guía:* en cualquier entorno real se debe usar https.

**Error típico.** Escribir `Authorization: <token>` sin la palabra `Bearer`, o `Bearer<token>` sin el espacio. En ambos casos el servicio no reconoce el esquema.

### 2.7 Vencimiento: `exp`, margen de reloj y por qué vence

**Definición.** El claim `exp` marca el instante en que el token deja de ser aceptable: la fecha y hora actuales deben ser **anteriores** a `exp` (IETF, 2015a, sección 4.1.4). RFC 7519 admite que quien valida conceda "una pequeña tolerancia, normalmente no más de unos pocos minutos" para compensar diferencias de reloj entre máquinas (IETF, 2015a, sección 4.1.4). En ASP.NET Core esa tolerancia se llama *clock skew*.

**Por qué vence.** Un access token filtrado solo sirve hasta su `exp`. Cuanto más corto, menor el daño; cuanto más corto, más renovaciones. *Criterio de esta guía:* los 20 segundos del ejemplo son para ver el vencimiento durante una demostración; en un servicio real se usan valores de minutos.

Comportamiento observado en el ejemplo (token de 20 s y tolerancia de 5 s en la API): tras 27 s de espera la API respondió 401 con `invalid_token`. La captura: [Capturado: Ejemplos/RestApiJwt/capturas/12-token-vencido.txt, l. 1–11]. Que la tolerancia se suma al vencimiento (de modo que entre los 20 s y los 25 s el token aún se acepta) es la consecuencia del diseño descrito arriba; **no se capturó** una llamada dentro de ese intervalo.

Línea de tiempo del access token de 20 s con tolerancia de 5 s en la API:

- **t = 0 s:** emisión (`iat`, `nbf`).
- **t = 20 s:** `exp`; el emisor ya lo considera vencido.
- **t = 25 s:** fin de la tolerancia; desde aquí la API responde 401.

**Error típico.** Probar con un token y asombrarse de que "vencido" todavía funcione unos segundos: es la tolerancia de reloj, no un error.

### 2.8 Access token y refresh token

**Definiciones.** RFC 6749 define: los *access tokens* son credenciales usadas para acceder a recursos protegidos; los *refresh tokens* son credenciales usadas para **obtener access tokens**; emitir un refresh token es opcional a criterio del servidor de autorización (IETF, 2012b, secciones 1.4 y 1.5).

| | Access token | Refresh token |
|---|---|---|
| Para qué | Llamar a la API | Pedir un access token nuevo sin volver a escribir la contraseña |
| A quién se presenta | Al servicio REST | Solo al servicio de autenticación |
| Vida | Corta | Más larga |
| Forma en el ejemplo | JWT firmado | Cadena opaca aleatoria (no es un JWT) |

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 3–10] (la respuesta real de `POST /auth/token`; el token se muestra completo en la captura y es de demostración)

```text
$ curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{"username":"ana","password":"Ana-solo-desarrollo-1"}'
{
  "accessToken": "eyJhbGciOiJIUzI1NiIsInR5cCI6ImF0K2p3dCJ9.eyJhdWQiOiJyZXN0YXBpand0LWFwaSIsImlzcyI6Imh0dHBzOi8vYXV0aC5lamVtcGxvLmxvY2FsIiwiZXhwIjoxNzk1NTQ0NDgwLCJpYXQiOjE3OTU1NDQ0NjAsIm5iZiI6MTc5NTU0NDQ2MCwic3ViIjoiYW5hIiwibmFtZSI6ImFuYSIsInJvbGUiOlsiUmVhZGVyIiwiQWRtaW4iXSwianRpIjoiNjc1OWY2ZTU4YzVmNGE0YTg4ODRlNTE5N2YyNGUwNTIifQ.Kq4nQo2mKpz3wi_-0bGrAR-oYfGQGEJ0HC7WQD7X_fI",
  "refreshToken": "y1Lp14TOaNC6gXzlPNR8mrBTJMpVwGa0raiPCnHaiMY",
  "tokenType": "Bearer",
  "expiresIn": 20,
  "refreshExpiresIn": 120
}
```

> Las credenciales y el token son de demostración ("solo desarrollo" en el ejemplo).

**Ciclo de vida.** El diagrama resume qué hace el cliente en cada situación:

```mermaid
flowchart TD
    A["Llamar a la API con el access token"] --> B{"Respuesta"}
    B -- "2xx" --> OK["Seguir"]
    B -- "401 por vencimiento" --> R["Pedir un access token nuevo con el refresh token"]
    R --> C{"¿Refresh válido?"}
    C -- "Sí" --> A
    C -- "No: vencido, usado o revocado" --> L["Iniciar sesión de nuevo con usuario y contraseña"]
    L --> A
```

**Rotación del refresh token.** *Rotar* es entregar, en cada renovación, un refresh token **nuevo** e invalidar el anterior. RFC 6749 indica que el servidor puede emitir un nuevo refresh token junto con el access token (IETF, 2012b, sección 1.5); **No verificado:** si el RFC exige invalidar el anterior (la sección 6 no se alcanzó en la lectura). El ejemplo rota de esta forma y se comprobó que reutilizar un refresh token ya consumido da 401 [Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 148–164]:

```text
## Refresh con rotacion: primer uso OK
$ curl -s -X POST http://localhost:5101/auth/refresh -d '{"refreshToken":"<RA>"}'
{
  "tokenType": "Bearer",
  "expiresIn": 20,
  "refreshExpiresIn": 120,
  "accessToken": "eyJhbGciOiJIUzI1NiIs...",
  "refreshToken": "J2BSY4rf..."
}
## Refresh REUTILIZADO (ya rotado) -> 401
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Refresh token inválido, vencido o ya usado.","status":401,"traceId":"00-b2e9faf31159cf9aa60f91fde8b5ee23-3887fb5e3968d3fe-00"}
```

*Criterio de esta guía:* la rotación sirve para detectar y limitar el uso de un refresh token robado, porque un segundo uso del mismo valor ya no funciona. Los detalles de cómo el servicio de autenticación lo consume de forma atómica están en la sección [5](#5-el-servicio-de-autenticación-restapijwtauth).

**Error típico.** Guardar el refresh token en un lugar menos protegido que la contraseña: tiene vida más larga que el access token, así que su robo es más grave.

### 2.9 Qué puede y qué no puede hacer un JWT

**Qué sí permite** (Criterio de esta guía, apoyado en lo descrito arriba):

- El servicio REST puede verificar la firma y los claims **sin consultar** al servicio de autenticación en cada petición (el ejemplo lo hace así en la API).
- Lleva roles y vencimiento dentro de sí.
- Detecta alteraciones de cabecera o contenido (IETF, 2015b).

**Qué no hace:**

| Limitación | Consecuencia | Evidencia o criterio |
|---|---|---|
| No es confidencial | Cualquiera que lo tenga lo lee | Captura de [2.3](#23-qué-es-un-jwt); IETF (2015b) |
| Es bearer: quien lo posee lo usa | Un token robado sirve hasta su `exp` | IETF (2012a, sección 1.2) |
| No se puede "retirar" a mitad de vida por sí solo | Revocar exige una consulta adicional o esperar al `exp` | Criterio de esta guía |
| No se actualiza | Un cambio de rol no se refleja hasta emitir otro token | Criterio de esta guía |
| No reemplaza HTTPS | Sin TLS el token viaja a la vista | IETF (2012a, sección 5.3) |

**Sobre la revocación en el ejemplo.** El servicio de autenticación revoca **refresh tokens** (`/auth/revoke`), no access tokens ya emitidos: un access token revocado sigue siendo aceptado por la API hasta su `exp` más la tolerancia. Esa conducta se deduce del diseño: la API valida localmente y no consulta al servicio de autenticación. **No verificado con una captura:** no se ejecutó una prueba específica de "access token tras revocar el refresh".

**Error típico.** Pensar que "cerrar sesión" invalida un JWT ya emitido. Quita el refresh token del cliente (o lo revoca), pero el access token sigue válido hasta vencer.

### Puntos clave

- Autenticación responde "quién eres" (falla con 401); autorización responde "qué puedes hacer" (falla con 403).
- Un JWT firmado son tres partes base64url: cabecera, contenido (claims) y firma; es legible por cualquiera, pero no modificable sin romper la firma.
- Se envía en la cabecera `Authorization: Bearer <token>`; con Bearer, quien lo posee lo usa, por lo que debe viajar siempre por TLS.
- HS256 usa una clave compartida (simple, es la del ejemplo); los algoritmos asimétricos separan firmar de verificar.
- El access token vence (`exp`, más una tolerancia de reloj); el refresh token, de vida más larga, sirve para pedir otro y se rota en cada uso.
- Un JWT no es confidencial ni revocable por sí mismo: el diseño debe asumirlo.

## 3. Arquitectura del ejemplo: tres servicios

**Qué se aprende.** Cuáles son las tres piezas del ejemplo, qué responsabilidad tiene cada una, cómo viaja un token entre ellas, qué datos deben coincidir y qué decisiones de diseño se tomaron a propósito.

**Qué se necesita.** Nada instalado todavía. Basta saber que un servicio es un programa que escucha peticiones HTTP en un puerto y que un cliente es un programa que las envía (ver [sección 1](#1-fundamentos-de-http-y-rest)).

### 3.1 Los tres servicios

El ejemplo es una solución de Visual Studio con tres proyectos independientes. Cada uno es un programa distinto que se ejecuta en su propio proceso.

| Proyecto | Rol | Tipo de programa | Puerto | Respuesta a la pregunta |
|---|---|---|---|---|
| `RestApiJwt.Auth` | Servicio de autenticación: comprueba usuario y contraseña y emite los tokens | Minimal API (ASP.NET Core) | 5101 | "¿Quién eres?" |
| `RestApiJwt.Api` | Servicio REST: ABM de productos protegido con JWT Bearer, documentado con OpenAPI y Scalar | Web API con controlador (ASP.NET Core) | 5102 | "¿Qué puedes hacer?" |
| `RestApiJwt.Client` | Cliente de consola: pide el token, llama a la API y renueva el token cuando vence | Aplicación de consola con Generic Host | no escucha | "Quien consume" |

Los puertos, los nombres de proyecto y la separación en tres piezas salen de `README.md` y de los archivos de configuración del ejemplo (ver [sección 4](#4-la-solución-y-los-proyectos-en-net-10)). Que el servicio de autenticación use Minimal API y el servicio REST use un controlador es una decisión del ejemplo: el controlador lo pide el requisito, y Minimal API se eligió para el Auth porque solo tiene cuatro endpoints. La documentación oficial recomienda Minimal APIs para proyectos nuevos y presenta los controladores como alternativa para quien necesita funciones propias de MVC (Microsoft, 2026n).

**Definiciones mínimas**

- *Servicio de autenticación* (a veces *servidor de autorización* o *emisor de tokens*): programa que verifica credenciales y entrega un token. No guarda productos ni conoce el negocio.
- *Servicio REST* o *API de recursos*: programa que expone los datos del negocio (aquí, productos) y exige un token válido para atenderlos.
- *Cliente*: programa que usa la API en nombre de un usuario. Aquí es una consola; podría ser una página web o una aplicación móvil.
- *Token de acceso* (*access token*): texto firmado, de vida corta, que el cliente presenta a la API para demostrar quién es. Aquí es un JWT (ver [sección 2](#2-autenticación-autorización-y-tokens)).
- *Token de renovación* (*refresh token*): valor opaco, de vida más larga, que sirve solo para pedir un access token nuevo sin volver a escribir la contraseña.

**Por qué separar el Auth de la API.** Criterio de esta guía: separar quien emite de quien consume muestra con claridad dos responsabilidades distintas (identificar y atender) y permite ver que la API no necesita conocer las contraseñas. La documentación oficial describe la misma separación de papeles: la API concede o niega acceso según el token que recibe y no se ocupa de cómo se obtuvo; quien consume la API es responsable de conseguir un token adecuado (Microsoft, 2026c).

**Error típico del principiante.** Creer que la API llama al Auth en cada petición para preguntar si el token vale. En este ejemplo no ocurre: la API valida la firma por sí misma con una clave que comparte con el Auth (ver [3.3](#33-qué-comparten-y-qué-no)). Se comprobó con una búsqueda en el código de `RestApiJwt.Api` y `RestApiJwt.Client`: ninguno de los dos llama a `/auth/validate` [Compilado].

### 3.2 El flujo completo

El diagrama muestra el recorrido de un cliente que inicia sesión, usa la API, y cuando el access token vence lo renueva. Los nombres de ruta son los reales del ejemplo (`/auth/token`, `/auth/refresh`, `/api/products`).

```mermaid
sequenceDiagram
    autonumber
    participant C as Cliente (consola)
    participant A as Auth :5101
    participant P as Api :5102

    C->>A: POST /auth/token {username, password}
    A-->>C: 200 {accessToken, refreshToken, expiresIn}
    C->>P: GET /api/products  Authorization: Bearer accessToken
    Note over P: Valida firma, emisor, destinatario y vencimiento con la clave compartida
    P-->>C: 200 lista de productos
    Note over C: Pasa el tiempo y el access token vence
    C->>P: GET /api/products  Authorization: Bearer accessToken vencido
    P-->>C: 401 WWW-Authenticate: Bearer error="invalid_token"
    C->>A: POST /auth/refresh {refreshToken}
    A-->>C: 200 {accessToken nuevo, refreshToken nuevo}
    C->>P: GET /api/products  Authorization: Bearer accessToken nuevo
    P-->>C: 200 lista de productos
```

Lectura paso a paso:

1. El cliente envía usuario y contraseña al Auth. Solo en este paso viaja la contraseña.
2. El Auth responde con dos tokens: uno de acceso (corto) y uno de renovación (largo).
3. En cada llamada a la API el cliente envía el token de acceso en la cabecera `Authorization` con el esquema `Bearer` (ver [sección 2](#2-autenticación-autorización-y-tokens)).
4. La API valida el token localmente. No consulta al Auth.
5. Cuando el token vence, la API responde 401. El cliente de este ejemplo también renueva por anticipado, antes de que llegue ese 401 (ver [sección 9](#9-el-cliente-de-consola-token-vencimiento-y-renovación)).
6. Con el refresh token, el cliente pide un par nuevo al Auth. Cada refresh token sirve una sola vez: es la *rotación* (ver [5.6](#56-el-almacén-de-refresh-tokens-y-la-rotación)).

Las respuestas 401 con `WWW-Authenticate: Bearer error="invalid_token"` ante token vencido y la rotación (un refresh reutilizado devuelve 401) se capturaron al ejecutar el ejemplo (`capturas/11-curl-flujos.txt`, `capturas/12-token-vencido.txt`) [Capturado].

### 3.3 Qué comparten y qué no

Los tres programas no comparten código ni referencias entre proyectos: la solución no tiene referencias de proyecto a proyecto (ver los `.csproj` en [4.5](#45-los-archivos-csproj)). Lo que comparten es un **acuerdo** que se escribe en la configuración de cada servicio:

| Valor | Dónde se configura | Para qué sirve | Debe coincidir en |
|---|---|---|---|
| `Jwt:Issuer` | `appsettings.json` del Auth y de la Api | Nombre de quien emite (claim `iss`) | Auth y Api |
| `Jwt:Audience` | ídem | Para quién es el token (claim `aud`) | Auth y Api |
| `Jwt:SigningKey` | ídem | Clave que firma (Auth) y verifica (Api) | Auth y Api |
| URL del Auth y de la Api | `appsettings.json` del Client | A quién llamar | Client |

Fuente de los valores: `src/RestApiJwt.Auth/appsettings.json`, `src/RestApiJwt.Api/appsettings.json` y `src/RestApiJwt.Client/appsettings.json` [Compilado].

Si el `Issuer`, el `Audience` o la clave difieren, la API rechaza los tokens con 401 aunque el Auth los haya emitido correctamente. Es una causa posible (Criterio de esta guía) del síntoma "me autentico bien pero la API no me deja" (ver [sección 12](#12-problemas-frecuentes-y-cómo-diagnosticarlos)).

**Qué no se comparte, a propósito.** El Auth guarda los usuarios y los refresh tokens; la API guarda los productos. Ninguno lee los datos del otro.

### 3.4 Decisiones de diseño y límites del ejemplo

| Decisión | Motivo | Rotulado |
|---|---|---|
| Clave simétrica (HS256) compartida | Es lo más corto de configurar para aprender | Criterio de esta guía. En producción, la documentación oficial indica que al crear access tokens deben usarse claves asimétricas (Microsoft, 2026c); ver [sección 11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción) |
| Usuarios y refresh tokens en memoria | Evita montar una base de datos | Criterio de esta guía. Al reiniciar el Auth se pierden los refresh tokens |
| HTTP sin cifrado (sin TLS) | Evita configurar certificados | Criterio de esta guía. Solo para aprendizaje |
| Access token de 20 s y refresh de 120 s | Permite ver el vencimiento y la renovación en una demostración corta | Valores de `appsettings.json` del Auth [Compilado]. En la práctica se usan minutos u horas |
| El Auth emite tokens a partir de usuario y contraseña | Es lo pedido para el ejemplo | La documentación oficial de Microsoft advierte que no se debe crear un access token a partir de una solicitud de usuario y contraseña y que debe usarse OpenID Connect o un flujo estándar de OAuth (Microsoft, 2026c). Por eso el ejemplo es **solo didáctico** y no un emisor de producción |

**Advertencia.** Las claves y contraseñas que aparecen en esta guía son de ejemplo, de **solo desarrollo**. No deben reutilizarse.

### Puntos clave

- Son tres programas: Auth (puerto 5101), Api (5102) y Client (consola, no escucha).
- El Auth emite tokens; la Api los valida **por sí misma** con la clave compartida; el Client los pide y los renueva.
- Lo que debe coincidir entre Auth y Api: `Issuer`, `Audience` y `SigningKey`.
- La API no llama al Auth en cada petición (comprobado en el código).
- El ejemplo es didáctico: la documentación oficial desaconseja emitir tokens desde usuario y contraseña propios en producción.

## 4. La solución y los proyectos en .NET 10

**Qué se aprende.** Cómo está organizada la solución, qué hace cada archivo de configuración (`global.json`, `.slnx`, `Directory.Build.props`, `Directory.Packages.props`, `nuget.config`, `.csproj`, `appsettings.json`, `launchSettings.json`) y cómo arranca una aplicación ASP.NET Core con `WebApplication.CreateBuilder`.

**Qué se necesita.** El SDK de .NET 10 instalado. En el entorno validado fue la versión 10.0.403 (Anexo B). Conocimientos básicos de C#.

### 4.1 Mapa de carpetas

```text
RestApiJwt/
├── global.json                  # fija la versión del SDK
├── RestApiJwt.slnx              # la solución (formato XML)
├── Directory.Build.props        # propiedades comunes a los tres proyectos
├── Directory.Packages.props     # versiones de los paquetes NuGet, en un solo lugar
├── nuget.config                 # origen de paquetes
├── README.md
├── capturas/                    # salidas reales de comandos
└── src/
    ├── RestApiJwt.Auth/         # servicio de autenticación
    ├── RestApiJwt.Api/          # servicio REST (ABM de productos)
    └── RestApiJwt.Client/       # cliente de consola
```

Procedencia: lista de archivos del ejemplo [Compilado: Ejemplos/RestApiJwt/RestApiJwt.slnx, l. 1–7] y estructura de carpetas observada en el repositorio.

**Definiciones**

- *Solución*: archivo que agrupa varios proyectos para abrirlos y compilarlos juntos (en Visual Studio o con `dotnet build`).
- *Proyecto*: una unidad que se compila a un ensamblado (`.dll` o ejecutable). Se describe en un archivo `.csproj`.
- *Paquete NuGet*: biblioteca de terceros o de Microsoft que se descarga e incorpora a un proyecto.

### 4.2 `global.json`: fijar la versión del SDK

El **SDK** (*Software Development Kit*) es el conjunto de herramientas (`dotnet build`, `dotnet run`...) con el que se compila. No es lo mismo que el *runtime* (lo que ejecuta el programa compilado). El archivo `global.json` indica qué SDK debe usarse al ejecutar comandos `dotnet` dentro de la carpeta (Microsoft, 2026k).

[Compilado: Ejemplos/RestApiJwt/global.json, l. 1–6]

```json
{
  "sdk": {
    "version": "10.0.403",
    "rollForward": "latestPatch"
  }
}
```

- `version` exige el número completo (por ejemplo `10.0.403`); no admite `10`, `10.0` ni comodines (Microsoft, 2026k).
- `rollForward: latestPatch` usa el parche más reciente instalado que coincida con el mismo major, minor y banda de funciones y con parche igual o mayor al indicado; si no existe, falla (Microsoft, 2026k).

**Por qué existe.** Para que todo el equipo compile con la misma versión del SDK. **Error típico:** escribir `"version": "10.0"`; la documentación indica que es un valor no válido (Microsoft, 2026k).

### 4.3 `RestApiJwt.slnx`: la solución

Desde el SDK 10, `dotnet new sln` genera por defecto el formato `.slnx`, una solución en XML. Evidencia: la ayuda de la plantilla muestra `-f, --format <sln|slnx>` con `Predeterminado: slnx`, y el comando generó `RestApiJwt.slnx` [Capturado: Ejemplos/RestApiJwt/capturas/00-entorno.txt, l. 58–62 y 64–65]. (No se pudo comprobar este dato en una página de documentación oficial: la URL consultada devolvió error. El respaldo es la ejecución local.)

[Capturado: Ejemplos/RestApiJwt/capturas/00-entorno.txt, l. 58–62, 64–65]

```text
  -f, --format <sln|slnx>  Elija el formato del archivo de solución: sln o slnx.
                           Tipo: choice
                             sln   Archivo de solución
                             slnx  Archivo de solución XML
                           Predeterminado: slnx
$ dotnet new sln -n RestApiJwt
La plantilla "Archivo de la solución" se creó correctamente.
```

El archivo de solución del ejemplo, con los tres proyectos dentro de la carpeta lógica `/src/`:

[Compilado: Ejemplos/RestApiJwt/RestApiJwt.slnx, l. 1–7]

```xml
<Solution>
  <Folder Name="/src/">
    <Project Path="src/RestApiJwt.Api/RestApiJwt.Api.csproj" />
    <Project Path="src/RestApiJwt.Auth/RestApiJwt.Auth.csproj" />
    <Project Path="src/RestApiJwt.Client/RestApiJwt.Client.csproj" />
  </Folder>
</Solution>
```

- `<Folder Name="/src/">` es una carpeta lógica de la solución (organiza lo que se ve en el Explorador de soluciones; no crea carpetas en disco).
- Cada `<Project Path="...">` apunta a un `.csproj` con ruta relativa.

Comandos con los que se creó el esqueleto de la solución y los proyectos (las plantillas de .NET 10 generan `net10.0`):

[Capturado: Ejemplos/RestApiJwt/capturas/01-plantillas-generadas.txt, l. 1–2, 11–12, 21–22, 31–34]

```text
$ dotnet new webapi -n RestApiJwt.Auth -o src/RestApiJwt.Auth --no-https
La plantilla "ASP.NET Core Web API" se creó correctamente.
$ dotnet new webapi --use-controllers -n RestApiJwt.Api -o src/RestApiJwt.Api --no-https
La plantilla "ASP.NET Core Web API" se creó correctamente.
$ dotnet new console -n RestApiJwt.Client -o src/RestApiJwt.Client
La plantilla "Aplicación de consola" se creó correctamente.
$ dotnet sln add
Se ha agregado el proyecto "src/RestApiJwt.Auth/RestApiJwt.Auth.csproj" a la solución.
Se ha agregado el proyecto "src/RestApiJwt.Api/RestApiJwt.Api.csproj" a la solución.
Se ha agregado el proyecto "src/RestApiJwt.Client/RestApiJwt.Client.csproj" a la solución.
```

- `--use-controllers` (alias `-controllers`) hace que la plantilla `webapi` use controladores en lugar de Minimal API; consta en la ayuda de la plantilla [Capturado: Ejemplos/RestApiJwt/capturas/00-entorno.txt, l. 102–103].
- `--no-https` desactiva HTTPS en la plantilla; es una simplificación del ejemplo (ver [sección 11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción)).

**Error típico:** abrir solo un `.csproj` y olvidar que los tres servicios deben ejecutarse a la vez. La solución sirve para compilarlos juntos; para ejecutarlos hacen falta tres terminales (ver [sección 10](#10-ejecutar-y-comprobar)).

### 4.4 Propiedades y paquetes comunes

#### 4.4.1 `Directory.Build.props`

MSBuild (el motor de compilación) busca `Directory.Build.props` subiendo por la estructura de carpetas desde cada proyecto, importa el primero que encuentra y se detiene (Microsoft, 2026l). Sirve para dar valores por defecto a todos los proyectos. En Linux, el nombre distingue mayúsculas (Microsoft, 2026l).

[Compilado: Ejemplos/RestApiJwt/Directory.Build.props, l. 1–14]

```xml
<Project>
  <!--
    Propiedades comunes a los tres proyectos (se aplican solas: MSBuild busca este archivo hacia arriba).
    Estándar .NET 10: net10.0, C# 14 (versión por defecto de net10.0; por eso NO se fija LangVersion),
    tipos referencia que no admiten null y usings implícitos.
  -->
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <!-- Cero advertencias: cualquier warning rompe la compilación. -->
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
  </PropertyGroup>
</Project>
```

| Propiedad | Qué hace | Evidencia |
|---|---|---|
| `TargetFramework` = `net10.0` | Versión de .NET a la que apunta el proyecto | Las plantillas de .NET 10 generan `net10.0` [Capturado: Ejemplos/RestApiJwt/capturas/01-plantillas-generadas.txt, l. 76–88] |
| `Nullable` = `enable` | El compilador distingue tipos que admiten `null` (`string?`) de los que no (`string`) y advierte de posibles errores | Generada por la plantilla (misma captura). La definición es de esta guía y no se contrastó con documentación en esta tarea |
| `ImplicitUsings` = `enable` | El SDK agrega automáticamente `using` habituales; por eso `Program.cs` usa `WebApplication`, `Results` o `TimeProvider` sin escribirlos | Generada por la plantilla; el comportamiento se observa en que el proyecto compila [Compilado]. La lista exacta de espacios de nombres: No verificado |
| `TreatWarningsAsErrors` = `true` | Cualquier advertencia rompe la compilación | Criterio de esta guía |

**C# 14 por defecto.** La documentación indica que la versión de C# por defecto sigue al `TargetFramework` y que no se recomienda fijar `LangVersion` en `latest` (Microsoft, 2026m). En el entorno validado, un proyecto `net10.0` con la directiva `#error version` informó `Versión de lenguaje: 14.0` (CS8304) con el SDK 10.0.403 [No se conserva captura de esta comprobación; **no verificado** por el lector sin repetirla con la directiva `#error version`]. Por eso el ejemplo **no** fija `LangVersion`.

**Error típico:** poner `<LangVersion>latest</LangVersion>`; la documentación advierte que el valor puede cambiar de una máquina a otra (Microsoft, 2026m).

#### 4.4.2 `Directory.Packages.props`: versiones fijas en un solo lugar

*Central Package Management* (CPM, "administración central de paquetes") consiste en declarar la versión de cada paquete NuGet una sola vez, en `Directory.Packages.props`, con `ManagePackageVersionsCentrally` en `true`; cada `.csproj` escribe `<PackageReference Include="..." />` **sin** `Version` (Microsoft, 2025).

[Compilado: Ejemplos/RestApiJwt/Directory.Packages.props, l. 1–28]

```xml
<Project>
  <!--
    Central Package Management (CPM): las versiones de TODOS los paquetes se declaran aquí, con número fijo
    (sin comodines). Los .csproj solo escriben <PackageReference Include="..." /> sin Version.
  -->
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Microsoft.AspNetCore.Authentication.JwtBearer" Version="10.0.14" />
    <PackageVersion Include="Microsoft.AspNetCore.OpenApi" Version="10.0.14" />
    <PackageVersion Include="Scalar.AspNetCore" Version="2.18.0" />
    <PackageVersion Include="Microsoft.Extensions.Hosting" Version="10.0.14" />
    <PackageVersion Include="Microsoft.Extensions.Http" Version="10.0.14" />
  </ItemGroup>
  <!--
    Parche de seguridad (2026-12-15): JwtBearer 10.0.14 trae Microsoft.Bcl.Cryptography 10.0.2, con una
    vulnerabilidad alta (GHSA-jhxf-6qff-p2jg); NuGet la informa como NU1903 y aquí los avisos son error.
    Con el pinning transitivo de CPM, la versión de abajo reemplaza a la transitiva sin tocar los .csproj.
    Se quita cuando JwtBearer pida la 10.0.16 o una mayor.
  -->
  <PropertyGroup>
    <CentralPackageTransitivePinningEnabled>true</CentralPackageTransitivePinningEnabled>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Microsoft.Bcl.Cryptography" Version="10.0.16" />
  </ItemGroup>
</Project>
```

- Las versiones son fijas, sin comodines: la compilación es repetible. (Criterio de esta guía; ver Anexo B.)
- Los paquetes Microsoft usan `10.0.14` porque la plantilla de .NET 10 referenciaba `Microsoft.AspNetCore.OpenApi` 10.0.14 y coincide con el runtime instalado [Capturado: Ejemplos/RestApiJwt/capturas/01-plantillas-generadas.txt, l. 85 y 99].
- `Scalar.AspNetCore` 2.18.0 era la versión disponible en la caché local de NuGet al construir el ejemplo; no se evaluó si existe una más reciente.
- **El parche de las líneas 16 a 27.** El 2026-12-10 se publicó una vulnerabilidad alta en `Microsoft.Bcl.Cryptography` (GitHub, 2026), que `JwtBearer` 10.0.14 trae en su versión 10.0.2 como dependencia transitiva (es decir, indirecta: el ejemplo no la referencia, la trae otro paquete). NuGet la informa como `NU1903` y, como `Directory.Build.props` trata los avisos como errores, el ejemplo dejó de compilar. *Pinning* transitivo (`CentralPackageTransitivePinningEnabled`) hace que una versión declarada aquí también rija para las dependencias transitivas, sin tocar los `.csproj`. Con la 10.0.16 la solución compila sin avisos y los dos servicios la usan [Capturado: Ejemplos/RestApiJwt/capturas/16-parche-nu1903.txt, l. 1–14]. *Criterio de esta guía*: el bloque se quita cuando `JwtBearer` pida la 10.0.16 o una mayor.

#### 4.4.3 `nuget.config`: un único origen

[Compilado: Ejemplos/RestApiJwt/nuget.config, l. 1–12]

```xml
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <!--
    Un único origen de paquetes (nuget.org). Con Central Package Management, NuGet emite la advertencia NU1507
    si hay varios orígenes sin "package source mapping"; como el ejemplo compila con TreatWarningsAsErrors,
    esa advertencia rompería la restauración en equipos con más de un origen configurado.
  -->
  <packageSources>
    <clear />
    <add key="nuget.org" value="https://api.nuget.org/v3/index.json" />
  </packageSources>
</configuration>
```

Con CPM, NuGet emite la advertencia `NU1507` si hay más de un origen de paquetes configurado; la solución propuesta es el *package source mapping* o dejar un único origen (Microsoft, 2025). Como el ejemplo trata las advertencias como errores, en una máquina con dos orígenes la restauración falló con ese error y con este `nuget.config` restaura bien (observación hecha al construir el ejemplo; la captura del fallo no se conservó, por lo que se rotula como **No verificado**).

**Error típico:** `NU1507` al restaurar en una máquina con varios orígenes.

### 4.5 Los archivos `.csproj`

Un `.csproj` describe un proyecto. Los tres del ejemplo son cortos porque las propiedades comunes viven en `Directory.Build.props` y las versiones en `Directory.Packages.props`.

**Auth.** Usa el SDK `Microsoft.NET.Sdk.Web`, el que generó la plantilla de ASP.NET Core [Capturado: Ejemplos/RestApiJwt/capturas/01-plantillas-generadas.txt, l. 76].

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/RestApiJwt.Auth.csproj, l. 1–8]

```xml
<Project Sdk="Microsoft.NET.Sdk.Web">

  <ItemGroup>
    <!-- Trae Microsoft.IdentityModel.JsonWebTokens (JsonWebTokenHandler), usado para firmar y validar JWT. -->
    <PackageReference Include="Microsoft.AspNetCore.Authentication.JwtBearer" />
  </ItemGroup>

</Project>
```

**Api.** Mismo SDK, con OpenAPI nativo y Scalar:

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/RestApiJwt.Api.csproj, l. 1–9]

```xml
<Project Sdk="Microsoft.NET.Sdk.Web">

  <ItemGroup>
    <PackageReference Include="Microsoft.AspNetCore.Authentication.JwtBearer" />
    <PackageReference Include="Microsoft.AspNetCore.OpenApi" />
    <PackageReference Include="Scalar.AspNetCore" />
  </ItemGroup>

</Project>
```

**Client.** SDK base `Microsoft.NET.Sdk` (no es un servicio web), `OutputType` `Exe` y copia de `appsettings.json` junto al ejecutable:

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/RestApiJwt.Client.csproj, l. 1–17]

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="Microsoft.Extensions.Hosting" />
    <PackageReference Include="Microsoft.Extensions.Http" />
  </ItemGroup>

  <ItemGroup>
    <!-- appsettings.json debe copiarse junto al ejecutable. -->
    <Content Include="appsettings.json" CopyToOutputDirectory="PreserveNewest" />
  </ItemGroup>

</Project>
```

| Paquete | Proyecto | Para qué |
|---|---|---|
| `Microsoft.AspNetCore.Authentication.JwtBearer` | Auth y Api | En la Api valida tokens Bearer; en el Auth aporta `JsonWebTokenHandler` para firmarlos (comentario del `.csproj` y uso en `TokenService.cs`) [Compilado] |
| `Microsoft.AspNetCore.OpenApi` | Api | Generación nativa del documento OpenAPI |
| `Scalar.AspNetCore` | Api | Interfaz web de documentación (ver [sección 8](#8-documentar-la-api-openapi-nativo-y-scalar)) |
| `Microsoft.Extensions.Hosting` y `Microsoft.Extensions.Http` | Client | Generic Host e `IHttpClientFactory` (ver [sección 9](#9-el-cliente-de-consola-token-vencimiento-y-renovación)) |

El paquete `JwtBearer` 10.0.14 declara en su `.nuspec` una dependencia de `Microsoft.IdentityModel.Protocols.OpenIdConnect` 8.19.2 [Compilado: lectura del `.nuspec` en la caché local de NuGet]. La versión final resuelta de `Microsoft.IdentityModel.JsonWebTokens` no pudo confirmarse con `project.assets.json` porque la carpeta `obj/` no estaba presente al redactar: No verificado.

### 4.6 Configuración: `appsettings.json` y `launchSettings.json`

**Definiciones**

- `appsettings.json`: archivo de configuración que ASP.NET Core lee al arrancar. Sus secciones se leen como `IConfiguration` y pueden enlazarse a clases tipadas (patrón *Options*; ver [5.3](#53-las-opciones-tipadas-jwtoptions)).
- `launchSettings.json`: archivo usado por las herramientas (Visual Studio, `dotnet run`) para decidir la URL y el entorno al lanzar el proyecto en desarrollo. Criterio de esta guía: no es parte de la configuración de la aplicación publicada.
- *Entorno* (`ASPNETCORE_ENVIRONMENT`): nombre como `Development` o `Production` que activa comportamientos distintos. En el ejemplo, OpenAPI y Scalar solo se mapean en `Development` (ver [sección 8](#8-documentar-la-api-openapi-nativo-y-scalar)).

El `appsettings.json` del Auth:

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/appsettings.json, l. 1–28]

```json
{
  "Logging": {
    "LogLevel": { "Default": "Information", "Microsoft.AspNetCore": "Warning" }
  },
  "AllowedHosts": "*",
  "Urls": "http://localhost:5101",

  "Jwt": {
    "Issuer": "https://auth.ejemplo.local",
    "Audience": "restapijwt-api",
    "SigningKey": "SOLO-DESARROLLO-clave-simetrica-de-ejemplo-minimo-32-bytes!",
    "AccessTokenSeconds": 20,
    "RefreshTokenSeconds": 120
  },

  "DemoUsers": [
    {
      "Username": "ana",
      "PasswordHash": "AQAAAAIAAYagAAAAEA5X7jWut7kRKKADupaHUmE8iMmx11eiiZVp7W1PsySnhk+PrAoUQC3sb17wUEzunw==",
      "Roles": [ "Reader", "Admin" ]
    },
    {
      "Username": "luis",
      "PasswordHash": "AQAAAAIAAYagAAAAEF5pIFvob+N2iKV9AS8rVNy08xeppVRLBLeqRoPAWgyeYFsCHm9vw5bIq5B/EjbNEQ==",
      "Roles": [ "Reader" ]
    }
  ]
}
```

- `Urls` fija el puerto. Se repite en `launchSettings.json` para que el puerto sea el mismo desde Visual Studio y desde `dotnet run`. Cuál de los dos prevalece cuando ambos existen: No verificado.
- `Jwt` agrupa la configuración del token (ver [5.3](#53-las-opciones-tipadas-jwtoptions)). La `SigningKey` empieza con `SOLO-DESARROLLO` para que no se confunda con un secreto real.
- `DemoUsers` contiene los usuarios de demostración con el **hash** de la contraseña, no la contraseña (ver [5.7](#57-los-usuarios-y-la-verificación-de-contraseñas)).

El `launchSettings.json` del Auth:

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Properties/launchSettings.json, l. 1–14]

```json
{
  "$schema": "https://json.schemastore.org/launchsettings.json",
  "profiles": {
    "http": {
      "commandName": "Project",
      "dotnetRunMessages": true,
      "launchBrowser": false,
      "applicationUrl": "http://localhost:5101",
      "environmentVariables": {
        "ASPNETCORE_ENVIRONMENT": "Development"
      }
    }
  }
}
```

La Api usa la misma estructura con `http://localhost:5102` (`src/RestApiJwt.Api/Properties/launchSettings.json`) [Compilado].

**Error típico:** guardar secretos reales en `appsettings.json`. En el ejemplo es aceptable solo porque la clave es de desarrollo; en producción ver [sección 11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción).

### 4.7 `Program.cs` y `WebApplication.CreateBuilder`

Una aplicación ASP.NET Core con Minimal Hosting tiene un archivo `Program.cs` sin clase `Program` explícita (*top-level statements*). Su estructura es siempre la misma: **crear el constructor, registrar servicios, construir la aplicación, definir el pipeline y los endpoints, ejecutar**. El siguiente ejemplo, tomado de la documentación oficial, muestra la forma mínima:

[Fragmento ilustrativo: ejemplo mínimo de la documentación oficial (Microsoft, 2026n), no forma parte del ejemplo compilado]

```csharp
var builder = WebApplication.CreateBuilder(args);

var app = builder.Build();

app.MapGet("/users/{userId}/books/{bookId}",
    (int userId, int bookId) => $"The user id is {userId} and book id is {bookId}");

app.Run();
```

| Paso | Qué es | Para qué |
|---|---|---|
| `WebApplication.CreateBuilder(args)` | Crea el *builder*, que ya trae configuración (`appsettings.json`, variables de entorno, argumentos), registro de eventos (*logging*) y el contenedor de servicios | Punto de partida |
| `builder.Services...` | *Contenedor de inyección de dependencias* (DI): registra clases que otras clases piden por su constructor | Registrar servicios y opciones |
| `builder.Build()` | Construye la aplicación (`app`) | Termina el registro de servicios |
| `app.Use...` y `app.Map...` | Define el *pipeline* de middleware (orden de procesamiento de cada petición) y los endpoints | Definir comportamiento |
| `app.Run()` | Arranca el servidor y bloquea hasta detenerlo | Ejecutar |

Que el `builder` ya incluya `appsettings.json`, logging y DI es una descripción de esta guía; el ejemplo lo respalda porque `Program.cs` del Auth lee `builder.Configuration` y registra servicios sin configurar nada más [Compilado]. El `Program.cs` real del Auth se explica línea por línea en [5.2](#52-programcs-del-servicio-de-autenticación).

**Error típico:** registrar un servicio **después** de `builder.Build()`; los servicios deben registrarse antes (criterio de esta guía; el contenedor se construye en `Build`).

### Puntos clave

- `global.json` fija el SDK; `Directory.Build.props` fija las propiedades comunes (`net10.0`, `Nullable`, `ImplicitUsings`); `Directory.Packages.props` fija las versiones de los paquetes.
- `dotnet new sln` en el SDK 10 genera `.slnx` por defecto (comprobado con la captura de ejecución).
- C# 14 es el lenguaje por defecto de `net10.0` (comprobado con `#error version`); no se fija `LangVersion`.
- El `nuget.config` con un único origen evita la advertencia `NU1507` bajo CPM (Microsoft, 2025).
- Todo `Program.cs` sigue el orden: builder, servicios, `Build`, pipeline y endpoints, `Run`.

## 5. El servicio de autenticación (RestApiJwt.Auth)

**Qué se aprende.** Cómo el Auth comprueba credenciales, emite un access token JWT firmado y un refresh token, renueva con rotación, revoca y valida un token presentado; y por qué cada pieza está escrita como está.

**Qué se necesita.** Haber leído la idea de JWT de la [sección 2](#2-autenticación-autorización-y-tokens) (se repite lo esencial aquí) y la estructura de la solución ([sección 4](#4-la-solución-y-los-proyectos-en-net-10)).

**Recordatorio de conceptos.** Un *JWT* (*JSON Web Token*) es un texto con tres partes separadas por puntos —cabecera, contenido (*payload*) y firma— que lleva *claims* (afirmaciones) como quién es el usuario y cuándo vence; la firma permite detectar manipulaciones. Está definido en RFC 7519 (IETF, 2015a). El contenido de un JWT firmado **no está cifrado**: cualquiera puede leerlo.

**Aviso de alcance.** La documentación oficial indica que no se debe crear un access token a partir de una solicitud de usuario y contraseña, que para crear access tokens deben usarse claves asimétricas y que, salvo para pruebas, conviene usar OpenID Connect o un flujo estándar de OAuth (Microsoft, 2026c). Este servicio es **didáctico**: muestra el mecanismo, no reemplaza a un proveedor de identidad. Ver [sección 11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción).

### 5.1 Qué expone: cuatro endpoints

Un *endpoint* es una dirección (verbo HTTP más ruta) que el servicio atiende.

| Verbo y ruta | Cuerpo de la petición | Respuesta correcta | Respuestas de error |
|---|---|---|---|
| `POST /auth/token` | `{ "username", "password" }` | 200 con el par de tokens | 400 (cuerpo incompleto), 401 (credenciales inválidas) |
| `POST /auth/refresh` | `{ "refreshToken" }` | 200 con un par **nuevo** | 400, 401 (refresh inválido, vencido o ya usado) |
| `POST /auth/revoke` | `{ "refreshToken" }` | 204 sin contenido | 400 |
| `POST /auth/validate` | `{ "accessToken" }` | 200 con `valid` verdadero o falso y el contenido | 400 |

Fuente: `src/RestApiJwt.Auth/Endpoints/AuthEndpoints.cs` (ver [5.8](#58-los-endpoints)) [Compilado].

Se usa `POST` en los cuatro porque las operaciones llevan datos sensibles en el cuerpo (contraseña, tokens) y no deben ir en la URL. (Criterio de esta guía.)

**Mapa de archivos del servicio**

| Archivo | Responsabilidad |
|---|---|
| `Program.cs` | Arranque, registro de servicios y pipeline |
| `Options/JwtOptions.cs` | Configuración del token |
| `Options/DemoUserOptions.cs` | Usuario de demostración |
| `Models/AuthModels.cs` | Cuerpos de petición y respuesta (DTO) |
| `Services/UserStore.cs` | Verifica usuario y contraseña |
| `Services/TokenService.cs` | Crea y valida access tokens |
| `Services/RefreshTokenStore.cs` | Guarda, rota y revoca refresh tokens |
| `Endpoints/AuthEndpoints.cs` | Los cuatro endpoints |

### 5.2 `Program.cs` del servicio de autenticación

`Program.cs` es el punto de arranque (ver [4.7](#47-programcs-y-webapplicationcreatebuilder)). Aquí se registran las opciones, los servicios y el manejo de errores, y se mapean los endpoints.

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Program.cs, l. 1–38]

```csharp
using RestApiJwt.Auth.Endpoints;
using RestApiJwt.Auth.Options;
using RestApiJwt.Auth.Services;

// ============================================================================================
// Servicio de autenticación (RestApiJwt.Auth): emite y valida tokens.
//
// Por qué Minimal API y no controllers: son solo 4 endpoints sin lógica compartida, y las Minimal APIs son
// el enfoque recomendado por la documentación de Microsoft para proyectos nuevos. El servicio Api, en cambio,
// usa un controller porque es lo que pide el ejemplo (una clase por recurso, estilo clásico de ABM).
//
// SOLO PARA APRENDIZAJE: sin HTTPS, usuarios en memoria y clave de firma en appsettings.json.
// En producción: HTTPS obligatorio, claves en un almacén de secretos y usuarios en un proveedor de identidad.
// ============================================================================================

var builder = WebApplication.CreateBuilder(args);

// Opciones tipadas con validación al arrancar: si falta la clave o es corta, el servicio NO inicia.
builder.Services.AddOptions<JwtOptions>()
    .Bind(builder.Configuration.GetSection(JwtOptions.SectionName))
    .ValidateDataAnnotations()
    .ValidateOnStart();
builder.Services.AddOptions<List<DemoUserOptions>>()
    .Bind(builder.Configuration.GetSection("DemoUsers"));

builder.Services.AddSingleton(TimeProvider.System);      // reloj inyectable (facilita las pruebas)
builder.Services.AddSingleton<UserStore>();
builder.Services.AddSingleton<RefreshTokenStore>();
builder.Services.AddSingleton<TokenService>();
builder.Services.AddProblemDetails();                     // errores en formato RFC 9457 (application/problem+json)

var app = builder.Build();

app.UseExceptionHandler();   // una excepción no controlada responde 500 con ProblemDetails, sin filtrar detalles
app.UseStatusCodePages();    // respuestas vacías (404, 405...) pasan a llevar ProblemDetails
app.MapAuthEndpoints();

app.Run();
```

Explicación por bloques:

- **Líneas 19–24, opciones.** `AddOptions<JwtOptions>().Bind(...)` enlaza la sección `Jwt` de `appsettings.json` con la clase `JwtOptions`. `ValidateDataAnnotations()` aplica los atributos de validación de la clase y `ValidateOnStart()` hace que la validación ocurra **al arrancar**, no en la primera petición; la documentación describe `ValidateOnStart` como la forma de validar opciones al iniciar la aplicación (Microsoft, 2026o). Resultado: si falta la clave o es corta, el servicio no inicia.
- **Línea 26, `TimeProvider.System`.** `TimeProvider` es la abstracción de reloj de .NET: pedir la hora a un objeto inyectado (en vez de a `DateTime.UtcNow`) permite sustituir el reloj en pruebas (criterio de esta guía).
- **Líneas 27–29, servicios como `AddSingleton`.** *Singleton* significa una única instancia durante toda la vida de la aplicación. Es necesario aquí porque `UserStore` y `RefreshTokenStore` guardan datos en memoria: con otra duración se perderían entre peticiones (criterio de esta guía).
- **Línea 30, `AddProblemDetails()`.** Activa respuestas de error con formato *Problem Details* (`application/problem+json`). La documentación indica que `AddProblemDetails` registra el servicio que genera esas respuestas y menciona RFC 9457 (Microsoft, 2026i).
- **Líneas 34–35, `UseExceptionHandler` y `UseStatusCodePages`.** Con `AddProblemDetails`, el primero convierte excepciones no controladas en una respuesta 500 con Problem Details y el segundo agrega cuerpo a respuestas de error vacías como el 404 (Microsoft, 2026i).
- **Línea 36, `MapAuthEndpoints()`.** Método de extensión propio que registra las cuatro rutas.
- **Comentario de cabecera.** La elección de Minimal API para el Auth: la documentación oficial recomienda Minimal APIs para proyectos nuevos (Microsoft, 2026n).

**Error típico:** olvidar `ValidateOnStart()`; la aplicación arranca con una configuración inválida y falla recién en la primera petición.

### 5.3 Las opciones tipadas: `JwtOptions`

El *patrón Options* sustituye la lectura de cadenas sueltas de `IConfiguration` por una clase tipada. `IOptions<T>` se registra como singleton y puede inyectarse en cualquier servicio (Microsoft, 2026o).

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Options/JwtOptions.cs, l. 1–28]

```csharp
using System.ComponentModel.DataAnnotations;

namespace RestApiJwt.Auth.Options;

/// <summary>
/// Opciones de emisión de tokens, leídas de la sección "Jwt" de appsettings.json.
/// Patrón "Options": una clase tipada en lugar de leer cadenas sueltas de IConfiguration.
/// El Issuer, el Audience y la SigningKey deben ser IDÉNTICOS en el servicio Api, que es quien valida.
/// </summary>
public sealed class JwtOptions
{
    public const string SectionName = "Jwt";

    /// <summary>Quién emite el token (claim "iss").</summary>
    [Required] public string Issuer { get; init; } = "";

    /// <summary>Para quién es el token (claim "aud"): el nombre lógico de la API destinataria.</summary>
    [Required] public string Audience { get; init; } = "";

    /// <summary>Clave simétrica HS256. HMAC-SHA256 exige al menos 256 bits = 32 bytes.</summary>
    [Required, MinLength(32)] public string SigningKey { get; init; } = "";

    /// <summary>Vida del access token. Corta a propósito (20 s) para ver la renovación en la demo; en la práctica, minutos.</summary>
    [Range(5, 3600)] public int AccessTokenSeconds { get; init; } = 20;

    /// <summary>Vida del refresh token. Mayor que la del access token.</summary>
    [Range(10, 86400)] public int RefreshTokenSeconds { get; init; } = 120;
}
```

| Propiedad | Qué significa | Por qué importa |
|---|---|---|
| `Issuer` | Quién emite el token (claim `iss`) | La Api exige este mismo valor |
| `Audience` | Destinatario (claim `aud`) | La Api exige este mismo valor |
| `SigningKey` | Clave simétrica | Con HS256 (HMAC con SHA-256) la misma clave firma y verifica; se exigen al menos 32 bytes (256 bits). `MinLength(32)` cuenta caracteres de la cadena; con caracteres ASCII equivale a 32 bytes |
| `AccessTokenSeconds` | Vida del access token | Corta a propósito: 20 s en la demo |
| `RefreshTokenSeconds` | Vida del refresh token | Mayor que la del access token |

Los atributos `[Required]`, `[MinLength]` y `[Range]` son *DataAnnotations*: marcas que declaran reglas de validación sobre la propiedad. Si `appsettings.json` trae `AccessTokenSeconds` fuera de 5–3600, el servicio no arranca [Compilado].

`public string SigningKey { get; init; }` usa `init`: la propiedad se asigna al construir el objeto (aquí, al enlazar la configuración) y luego es de solo lectura.

Los usuarios de demostración también se leen como opciones:

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Options/DemoUserOptions.cs, l. 1–13]

```csharp
namespace RestApiJwt.Auth.Options;

/// <summary>
/// Usuario de demostración leído de la sección "DemoUsers". En un sistema real los usuarios viven en una base
/// de datos o en un proveedor de identidad; aquí se simplifica a configuración.
/// Nunca se guarda la contraseña: solo su hash (ver PasswordHasher en UserStore).
/// </summary>
public sealed class DemoUserOptions
{
    public string Username { get; init; } = "";
    public string PasswordHash { get; init; } = "";
    public string[] Roles { get; init; } = [];
}
```

**Error típico:** poner una `SigningKey` corta. La validación al arrancar lo impide, que es precisamente su función.

### 5.4 Los modelos de petición y respuesta (DTO)

Un *DTO* (*Data Transfer Object*) es una clase simple que describe el cuerpo de una petición o respuesta. Un `record` es un tipo inmutable pensado para eso. Los cuerpos JSON se enlazan a estos tipos automáticamente.

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Models/AuthModels.cs, l. 1–35]

```csharp
using System.ComponentModel.DataAnnotations;
using System.Text.Json.Serialization;

namespace RestApiJwt.Auth.Models;

// Los "record" son tipos inmutables ideales para DTOs (objetos de transferencia de datos).

/// <summary>Cuerpo de POST /auth/token.</summary>
public sealed record LoginRequest([property: Required] string Username, [property: Required] string Password);

/// <summary>Cuerpo de POST /auth/refresh y POST /auth/revoke.</summary>
public sealed record RefreshRequest([property: Required] string RefreshToken);

/// <summary>Cuerpo de POST /auth/validate.</summary>
public sealed record ValidateRequest([property: Required] string AccessToken);

/// <summary>
/// Respuesta de emisión/renovación. Los nombres JSON salen en camelCase (valor por defecto de ASP.NET Core).
/// Forma inspirada en la respuesta de token de OAuth 2.0 (RFC 6749 §5.1), pero NO es un servidor OAuth completo.
/// </summary>
public sealed record TokenResponse(
    string AccessToken,
    string RefreshToken,
    string TokenType,
    int ExpiresIn,
    int RefreshExpiresIn);

/// <summary>Resultado de POST /auth/validate.</summary>
public sealed record ValidateResponse(
    bool Valid,
    string? Error,
    string? Subject,
    string[]? Roles,
    DateTimeOffset? ExpiresAt,
    [property: JsonPropertyName("claims")] Dictionary<string, string>? Claims);
```

- Los nombres JSON salen en `camelCase` (`accessToken`, `refreshToken`): es el valor por defecto de ASP.NET Core según el comentario del código, y la respuesta capturada lo confirma [Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 4–10].
- `[property: Required]` aplica el atributo a la **propiedad** generada por el `record`. Esto es lo que necesita la validación manual con `Validator.TryValidateObject` de este servicio (ver [5.8](#58-los-endpoints)). Hallazgo al ejecutar el ejemplo: en los controladores MVC de la Api, en cambio, los atributos de un `record` posicional deben ir sobre el **parámetro**; con `[property: ...]` MVC lanzó `InvalidOperationException` (500). Está documentado en el comentario de `ProductDtos.cs` y se explica en la [sección 7](#7-el-controlador-del-abm).
- `TokenResponse` tiene la forma de la respuesta de token de OAuth 2.0 (`accessToken`, `refreshToken`, `tokenType`, `expiresIn`), pero **no** es un servidor OAuth completo. El comentario del código la presenta como inspirada en RFC 6749 §5.1; esa sección no se contrastó con la fuente en esta tarea: No verificado.
- `ExpiresIn` está en segundos y le dice al cliente cuánto vive el access token; el cliente lo usa para renovar a tiempo (ver [sección 9](#9-el-cliente-de-consola-token-vencimiento-y-renovación)).

### 5.5 Emitir el access token: `TokenService`

Esta clase crea el JWT (`Issue`) y lo valida (`ValidateAsync`).

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Services/TokenService.cs, l. 1–85]

```csharp
using System.Text;
using Microsoft.Extensions.Options;
using Microsoft.IdentityModel.JsonWebTokens;
using Microsoft.IdentityModel.Tokens;
using RestApiJwt.Auth.Models;
using RestApiJwt.Auth.Options;

namespace RestApiJwt.Auth.Services;

/// <summary>Crea access tokens (JWT firmados) y emite el par access + refresh.</summary>
public sealed class TokenService(IOptions<JwtOptions> options, RefreshTokenStore refreshTokens, TimeProvider time)
{
    private readonly JwtOptions _jwt = options.Value;
    private readonly JsonWebTokenHandler _handler = new();

    /// <summary>La misma clave que usa la Api para verificar la firma.</summary>
    private SymmetricSecurityKey Key => new(Encoding.UTF8.GetBytes(_jwt.SigningKey));

    public TokenResponse Issue(AuthenticatedUser user)
    {
        var now = time.GetUtcNow();
        var expires = now.AddSeconds(_jwt.AccessTokenSeconds);

        var descriptor = new SecurityTokenDescriptor
        {
            Issuer = _jwt.Issuer,                 // claim iss
            Audience = _jwt.Audience,             // claim aud
            IssuedAt = now.UtcDateTime,           // claim iat
            NotBefore = now.UtcDateTime,          // claim nbf
            Expires = expires.UtcDateTime,        // claim exp
            // Cabecera "typ": at+jwt = access token JWT (RFC 9068). La Api exige este valor.
            TokenType = "at+jwt",
            Claims = new Dictionary<string, object>
            {
                ["sub"] = user.Username,                  // sujeto
                ["name"] = user.Username,
                ["role"] = user.Roles,                    // arreglo: un claim "role" por cada rol
                ["jti"] = Guid.NewGuid().ToString("N"),   // identificador único del token
            },
            // HS256 = HMAC con SHA-256: la misma clave firma y verifica (simétrica).
            SigningCredentials = new SigningCredentials(Key, SecurityAlgorithms.HmacSha256),
        };

        var accessToken = _handler.CreateToken(descriptor);
        var refreshToken = refreshTokens.Issue(user.Username, TimeSpan.FromSeconds(_jwt.RefreshTokenSeconds));

        return new TokenResponse(accessToken, refreshToken, "Bearer", _jwt.AccessTokenSeconds, _jwt.RefreshTokenSeconds);
    }

    /// <summary>Valida un access token con los mismos criterios que aplica la Api.</summary>
    public async Task<ValidateResponse> ValidateAsync(string accessToken)
    {
        var parameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidIssuer = _jwt.Issuer,
            ValidateAudience = true,
            ValidAudience = _jwt.Audience,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = Key,
            ValidTypes = ["at+jwt"],
            // Sin tolerancia de reloj, para que "valid:false" coincida con la hora real de vencimiento.
            ClockSkew = TimeSpan.Zero,
            // Solo HS256: evita aceptar un token firmado con otro algoritmo (p. ej. "none").
            ValidAlgorithms = [SecurityAlgorithms.HmacSha256],
        };

        var result = await _handler.ValidateTokenAsync(accessToken, parameters);
        if (!result.IsValid)
        {
            // Se informa el TIPO de falla (p. ej. SecurityTokenExpiredException), no detalles internos.
            return new ValidateResponse(false, result.Exception?.GetType().Name ?? "TokenInvalido", null, null, null, null);
        }

        var jwt = (JsonWebToken)result.SecurityToken;
        var roles = jwt.Claims.Where(c => c.Type == "role").Select(c => c.Value).ToArray();
        var claims = jwt.Claims
            .Where(c => c.Type != "role")
            .GroupBy(c => c.Type)
            .ToDictionary(g => g.Key, g => g.First().Value);

        return new ValidateResponse(true, null, jwt.Subject, roles, new DateTimeOffset(jwt.ValidTo, TimeSpan.Zero), claims);
    }
}
```

#### 5.5.1 Crear el token (`Issue`)

`JsonWebTokenHandler` (paquete `Microsoft.IdentityModel.JsonWebTokens`, que llega con `JwtBearer`) construye y firma el token a partir de un `SecurityTokenDescriptor`, que describe qué debe contener. El ejemplo compila y emite tokens con esta API [Compilado]; no se consultó una página de documentación de la clase.

Los claims que lleva el token emitido (decodificado de una ejecución real):

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 13–15]

```text
$ jwt decode
{"alg":"HS256","typ":"at+jwt"}
{"aud":"restapijwt-api","iss":"https://auth.ejemplo.local","exp":1795544480,"iat":1795544460,"nbf":1795544460,"sub":"ana","name":"ana","role":["Reader","Admin"],"jti":"6759f6e58c5f4a4a8884e5197f24e052"}
```

| Claim | Origen en el código | Significado |
|---|---|---|
| `iss` | `Issuer = _jwt.Issuer` | Quién emitió (RFC 7519 §4.1.1) |
| `aud` | `Audience = _jwt.Audience` | Para quién es (RFC 7519 §4.1.3) |
| `exp` | `Expires` | Instante de vencimiento; la regla es que el token no debe aceptarse a partir de ese momento (RFC 7519 §4.1.4) |
| `nbf` | `NotBefore` | No válido antes de este instante (§4.1.5) |
| `iat` | `IssuedAt` | Cuándo se emitió (§4.1.6) |
| `sub` | `["sub"] = user.Username` | El sujeto, es decir el usuario (§4.1.2) |
| `name` | `["name"]` | Nombre para mostrar (claim propio del ejemplo) |
| `role` | `["role"] = user.Roles` | Roles del usuario. Es un **arreglo**: ana lleva `["Reader","Admin"]` |
| `jti` | `Guid.NewGuid().ToString("N")` | Identificador único del token (§4.1.7) |

Las definiciones de `iss`, `sub`, `aud`, `exp`, `nbf`, `iat` y `jti` provienen de RFC 7519 §4.1 (IETF, 2015a). Las fechas `exp`, `iat` y `nbf` se expresan en segundos desde 1970 (formato visible en la captura: `"exp":1795544480`); esa convención de unidad no se contrastó con la RFC en esta tarea.

**La cabecera.** La captura muestra `{"alg":"HS256","typ":"at+jwt"}`. El código fija `TokenType = "at+jwt"`. RFC 9068 indica que el valor de `typ` usado DEBERÍA ser `at+jwt` para los access tokens JWT (IETF, 2021). La Api exige ese valor con `ValidTypes` (ver [sección 6](#6-el-servicio-rest-autenticación-jwt-bearer)); así no acepta cualquier otro JWT firmado con la misma clave (criterio de esta guía).

**La firma.** `SigningCredentials(Key, SecurityAlgorithms.HmacSha256)` firma con HS256: el emisor y el verificador usan la **misma** clave secreta. Quien conozca la clave puede fabricar tokens válidos; por eso la clave jamás debe publicarse y, en producción, se recomiendan claves asimétricas (Microsoft, 2026c).

**El tiempo.** `now` se obtiene de `TimeProvider`. `Expires` es `now` más `AccessTokenSeconds`. El valor de `ExpiresIn` devuelto al cliente es `AccessTokenSeconds`.

**Error típico:** olvidar que el JWT no está cifrado. No hay que poner en los claims información que no deba leerse (contraseñas, datos personales).

#### 5.5.2 Validar un token (`ValidateAsync`)

`TokenValidationParameters` es la lista de comprobaciones que se aplican al token:

| Parámetro | Comprobación |
|---|---|
| `ValidateIssuer` / `ValidIssuer` | El `iss` debe ser el esperado |
| `ValidateAudience` / `ValidAudience` | El `aud` debe ser el esperado |
| `ValidateLifetime` | El token no debe estar vencido ni usarse antes de `nbf` |
| `ValidateIssuerSigningKey` / `IssuerSigningKey` | La firma debe verificarse con esta clave |
| `ValidTypes` | La cabecera `typ` debe ser `at+jwt` |
| `ValidAlgorithms` | Solo `HS256`; evita aceptar otros algoritmos |
| `ClockSkew` = 0 | Sin tolerancia entre relojes; el vencimiento es exacto |

La documentación oficial lista qué debe validar una API: firma, emisor, audiencia y vencimiento, y devolver 401 si algo falla (Microsoft, 2026c). Aquí se comprueban los cuatro y, además, el tipo y el algoritmo.

Si el token no es válido, la respuesta lleva `valid: false` y el **tipo** de la excepción, sin detalles internos; si es válido, devuelve sujeto, roles, vencimiento y el resto de claims. En la captura, un token con la firma alterada produjo `SecurityTokenSignatureKeyNotFoundException` (ver [5.9](#59-ejecución-y-capturas)).

**Por qué la Api no usa este endpoint.** Cada servicio que conozca la clave puede validar por sí mismo; llamar al Auth en cada petición agregaría latencia y un punto único de falla (criterio de esta guía). El endpoint `/auth/validate` existe para inspeccionar tokens con fines didácticos.

### 5.6 El almacén de refresh tokens y la rotación

Un *refresh token* es un valor que solo sirve para pedir un access token nuevo. A diferencia del access token, aquí **no es un JWT**: es un valor aleatorio *opaco* (sin contenido legible), una llave sin información.

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Services/RefreshTokenStore.cs, l. 1–49]

```csharp
using System.Collections.Concurrent;
using System.Security.Cryptography;
using System.Text;

namespace RestApiJwt.Auth.Services;

/// <summary>
/// Almacén en memoria de refresh tokens. Se pierde al reiniciar el servicio (en producción: base de datos).
/// - El refresh token es un valor aleatorio opaco (no un JWT): no lleva información, solo es una llave.
/// - Se guarda su HASH SHA-256, no el valor: si se filtra el almacén, no sirven los tokens.
/// - ROTACIÓN: cada refresh token sirve UNA sola vez. Al usarlo se borra y se entrega uno nuevo.
/// </summary>
public sealed class RefreshTokenStore(TimeProvider time)
{
    private sealed record Entry(string Username, DateTimeOffset ExpiresAt);

    private readonly ConcurrentDictionary<string, Entry> _entries = new();

    /// <summary>Genera y guarda un refresh token nuevo para el usuario.</summary>
    public string Issue(string username, TimeSpan lifetime)
    {
        // 32 bytes aleatorios criptográficamente seguros, en base64url (apto para URLs y JSON).
        var token = Base64Url(RandomNumberGenerator.GetBytes(32));
        _entries[Hash(token)] = new Entry(username, time.GetUtcNow().Add(lifetime));
        return token;
    }

    /// <summary>
    /// Consume el token: lo borra SIEMPRE (aunque esté vencido) y devuelve el usuario si era válido.
    /// TryRemove es atómico: dos peticiones simultáneas con el mismo token no pueden ganar las dos.
    /// </summary>
    public string? Consume(string token)
    {
        if (!_entries.TryRemove(Hash(token), out var entry))
        {
            return null; // desconocido, ya usado o revocado
        }
        return entry.ExpiresAt > time.GetUtcNow() ? entry.Username : null;
    }

    /// <summary>Revoca (borra) el token. Es idempotente: revocar uno inexistente no es error.</summary>
    public void Revoke(string token) => _entries.TryRemove(Hash(token), out _);

    private static string Hash(string token) =>
        Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(token)));

    private static string Base64Url(byte[] bytes) =>
        Convert.ToBase64String(bytes).TrimEnd('=').Replace('+', '-').Replace('/', '_');
}
```

Decisiones, una por una:

- **Generación (`Issue`).** `RandomNumberGenerator.GetBytes(32)` entrega 32 bytes aleatorios criptográficamente seguros; se codifican en base64url (apto para URL y JSON). El tamaño y el uso de ese generador son decisión del ejemplo (criterio de esta guía).
- **Se guarda el hash, no el valor.** `Hash` calcula SHA-256. Si se filtra el almacén, los valores guardados no sirven como refresh tokens. Es un patrón defensivo del ejemplo (criterio de esta guía).
- **Rotación (`Consume`).** Un refresh token se usa **una sola vez**: al consumirlo se borra y el endpoint entrega uno nuevo. `TryRemove` de `ConcurrentDictionary` es una operación atómica, de modo que dos peticiones simultáneas con el mismo token no pueden tener éxito las dos (comentario del código; el ejemplo compiló y la reutilización de un refresh devuelve 401, ver [5.9](#59-ejecución-y-capturas)).
- **Borrado siempre.** `Consume` borra incluso si el token estaba vencido.
- **`Revoke`** borra sin error si el token no existe: es idempotente (repetirlo da el mismo resultado).
- **`TimeProvider`** decide si `ExpiresAt` ya pasó.

**Límites.** El diccionario vive en memoria: al reiniciar el Auth se pierden todos los refresh tokens y todos los clientes deben iniciar sesión de nuevo. Con más de una instancia del servicio no se compartiría. En producción ver [sección 11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción).

**Error típico:** guardar el refresh token en claro o permitir reutilizarlo; si se roba, el atacante tendría una sesión larga.

### 5.7 Los usuarios y la verificación de contraseñas

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Services/UserStore.cs, l. 1–42]

```csharp
using Microsoft.AspNetCore.Identity;
using Microsoft.Extensions.Options;
using RestApiJwt.Auth.Options;

namespace RestApiJwt.Auth.Services;

/// <summary>Usuario ya autenticado, con los datos que van al token.</summary>
public sealed record AuthenticatedUser(string Username, string[] Roles);

/// <summary>
/// Verifica credenciales contra los usuarios de demo.
/// Usa PasswordHasher&lt;T&gt; (PBKDF2 con sal, parte de Microsoft.Extensions.Identity.Core, que viene en el
/// framework compartido): se usa SOLO la clase de hash, sin ASP.NET Core Identity completo ni base de datos.
/// </summary>
public sealed class UserStore(IOptions<List<DemoUserOptions>> users)
{
    private readonly PasswordHasher<string> _hasher = new();
    private readonly List<DemoUserOptions> _users = users.Value;

    // Hash de relleno: si el usuario no existe se verifica igual contra este hash, para que el tiempo de
    // respuesta no revele si el nombre de usuario existe (enumeración de usuarios).
    private static readonly string DummyHash = new PasswordHasher<string>().HashPassword("x", "relleno");

    public AuthenticatedUser? Validate(string username, string password)
    {
        var user = _users.FirstOrDefault(u => string.Equals(u.Username, username, StringComparison.OrdinalIgnoreCase));
        var result = _hasher.VerifyHashedPassword(username, user?.PasswordHash ?? DummyHash, password);

        if (user is null || result == PasswordVerificationResult.Failed)
        {
            return null;
        }
        return new AuthenticatedUser(user.Username, user.Roles);
    }

    /// <summary>Busca un usuario por nombre (se usa al renovar: el refresh token apunta a un usuario).</summary>
    public AuthenticatedUser? Find(string username)
    {
        var user = _users.FirstOrDefault(u => string.Equals(u.Username, username, StringComparison.OrdinalIgnoreCase));
        return user is null ? null : new AuthenticatedUser(user.Username, user.Roles);
    }
}
```

- Las contraseñas **nunca** se guardan: solo su *hash*, que es el resultado de una función unidireccional (no se puede volver a la contraseña) calculada con sal aleatoria. `PasswordHasher<T>` pertenece a `Microsoft.Extensions.Identity.Core`, que viene en el framework compartido de ASP.NET Core; el ejemplo lo usa **sin** ASP.NET Core Identity completo [Compilado]. La descripción como PBKDF2 con sal sale del comentario del código y no se contrastó con documentación: No verificado.
- Los hashes de `ana` y `luis` se generaron con un programa temporal fuera del repositorio; la sal es aleatoria, por lo que cada ejecución produce un hash distinto para la misma clave y todos verifican [Capturado: Ejemplos/RestApiJwt/capturas/03-hashes-demo.txt, l. 1–5].
- **Contra la enumeración de usuarios.** Si el usuario no existe, igual se verifica contra un hash de relleno (`DummyHash`), para que el tiempo de respuesta no delate qué nombres existen. Es una medida de este ejemplo (criterio de esta guía).
- `AuthenticatedUser` es el dato que viaja al token: nombre y roles.
- `Find` busca por nombre y se usa al renovar: el refresh token apunta a un usuario.
- Los nombres de usuario no distinguen mayúsculas (`StringComparison.OrdinalIgnoreCase`).

**Error típico:** distinguir en la respuesta entre "usuario inexistente" y "contraseña incorrecta". Aquí ambos casos devuelven el mismo mensaje (ver [5.8](#58-los-endpoints)).

### 5.8 Los endpoints

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Auth/Endpoints/AuthEndpoints.cs, l. 1–76]

```csharp
using System.ComponentModel.DataAnnotations;
using RestApiJwt.Auth.Models;
using RestApiJwt.Auth.Services;

namespace RestApiJwt.Auth.Endpoints;

/// <summary>
/// Los cuatro endpoints del servicio de autenticación, agrupados bajo /auth con MapGroup.
/// </summary>
public static class AuthEndpoints
{
    public static IEndpointRouteBuilder MapAuthEndpoints(this IEndpointRouteBuilder app)
    {
        var group = app.MapGroup("/auth");

        // 1) Credenciales -> par de tokens.
        group.MapPost("/token", (LoginRequest request, UserStore users, TokenService tokens) =>
        {
            if (Validar(request) is { } problema) return problema;

            var user = users.Validate(request.Username, request.Password);
            // Mismo mensaje para "usuario inexistente" y "clave incorrecta": no se revela cuál falló.
            return user is null
                ? Results.Problem(title: "Credenciales inválidas.", statusCode: StatusCodes.Status401Unauthorized)
                : Results.Ok(tokens.Issue(user));
        });

        // 2) Refresh token -> par nuevo (el refresh usado queda invalidado: rotación).
        group.MapPost("/refresh", (RefreshRequest request, RefreshTokenStore store, UserStore users, TokenService tokens) =>
        {
            if (Validar(request) is { } problema) return problema;

            var username = store.Consume(request.RefreshToken);
            var user = username is null ? null : users.Find(username);
            return user is null
                ? Results.Problem(title: "Refresh token inválido, vencido o ya usado.", statusCode: StatusCodes.Status401Unauthorized)
                : Results.Ok(tokens.Issue(user));
        });

        // 3) Revocar (cerrar sesión): invalida el refresh token. El access token sigue vivo hasta su exp.
        group.MapPost("/revoke", (RefreshRequest request, RefreshTokenStore store) =>
        {
            if (Validar(request) is { } problema) return problema;
            store.Revoke(request.RefreshToken);
            return Results.NoContent();
        });

        // 4) Validar un access token presentado: informa si es válido y qué contiene.
        group.MapPost("/validate", async (ValidateRequest request, TokenService tokens) =>
        {
            if (Validar(request) is { } problema) return problema;
            return Results.Ok(await tokens.ValidateAsync(request.AccessToken));
        });

        return app;
    }

    /// <summary>
    /// Este ejemplo no activa la validación nativa de .NET 10 (AddValidation): valida a mano con
    /// System.ComponentModel.DataAnnotations para mostrar el mecanismo, y responde con ValidationProblem
    /// (400, application/problem+json).
    /// </summary>
    private static IResult? Validar<T>(T model) where T : notnull
    {
        var results = new List<ValidationResult>();
        if (Validator.TryValidateObject(model, new ValidationContext(model), results, validateAllProperties: true))
        {
            return null;
        }
        var errors = results
            .SelectMany(r => (r.MemberNames.Any() ? r.MemberNames : [""]).Select(m => (m, r.ErrorMessage ?? "Inválido.")))
            .GroupBy(x => x.m)
            .ToDictionary(g => g.Key, g => g.Select(x => x.Item2).ToArray());
        return Results.ValidationProblem(errors);
    }
}
```

- **`MapGroup("/auth")`** agrupa las cuatro rutas bajo un prefijo común.
- **Parámetros del manejador.** `(LoginRequest request, UserStore users, TokenService tokens)`: el primero se toma del cuerpo JSON; los otros dos los inyecta el contenedor de dependencias. ASP.NET Core distingue ambos por el tipo (criterio de esta guía; el ejemplo lo demuestra al compilar y ejecutarse).
- **`Validar`.** El ejemplo no activa la validación nativa de Minimal API de .NET 10 (`AddValidation`) y valida a mano con `Validator.TryValidateObject`; así se muestra el mecanismo. Devuelve `Results.ValidationProblem(...)`, es decir 400 con `application/problem+json` [Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 28–35].
- **`/token`.** Valida el cuerpo, verifica las credenciales y responde 200 con el par de tokens o 401 con `Results.Problem`. El mensaje es el mismo si falla el usuario o la clave.
- **`/refresh`.** Consume el refresh token; si era válido, busca al usuario y emite un par **nuevo**. El anterior ya no sirve (rotación).
- **`/revoke`.** Invalida el refresh token y responde 204. Comentario del código: el access token ya emitido sigue vivo hasta su `exp`, porque un JWT firmado no se puede "retirar" sin una lista de revocación (criterio de esta guía).
- **`/validate`.** Delega en `TokenService.ValidateAsync`.
- `Results.Ok`, `Results.Problem`, `Results.NoContent` y `Results.ValidationProblem` construyen la respuesta HTTP (200, error, 204, 400). Código observado en las capturas [Capturado].

**Error típico:** devolver 200 con un campo `error` en lugar de un código HTTP de error; los clientes y las herramientas esperan 401 o 400.

### 5.9 Ejecución y capturas

Para ver el Auth funcionando se levanta solo este proyecto en el puerto 5101 (ver [sección 10](#10-ejecutar-y-comprobar)):

[Fragmento ilustrativo: comando tomado de `README.md`]

```bash
dotnet run --project src/RestApiJwt.Auth      # http://localhost:5101
```

**Login correcto** (`/auth/token` con `ana`):

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 3–10]

```text
$ curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{"username":"ana","password":"Ana-solo-desarrollo-1"}'
{
  "accessToken": "eyJhbGciOiJIUzI1NiIsInR5cCI6ImF0K2p3dCJ9.eyJhdWQiOiJyZXN0YXBpand0LWFwaSIsImlzcyI6Imh0dHBzOi8vYXV0aC5lamVtcGxvLmxvY2FsIiwiZXhwIjoxNzk1NTQ0NDgwLCJpYXQiOjE3OTU1NDQ0NjAsIm5iZiI6MTc5NTU0NDQ2MCwic3ViIjoiYW5hIiwibmFtZSI6ImFuYSIsInJvbGUiOlsiUmVhZGVyIiwiQWRtaW4iXSwianRpIjoiNjc1OWY2ZTU4YzVmNGE0YTg4ODRlNTE5N2YyNGUwNTIifQ.Kq4nQo2mKpz3wi_-0bGrAR-oYfGQGEJ0HC7WQD7X_fI",
  "refreshToken": "y1Lp14TOaNC6gXzlPNR8mrBTJMpVwGa0raiPCnHaiMY",
  "tokenType": "Bearer",
  "expiresIn": 20,
  "refreshExpiresIn": 120
}
```

**Credenciales incorrectas** (401, con cuerpo `application/problem+json`):

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 18–25]

```text
$ curl -si -X POST http://localhost:5101/auth/token -d '{"username":"ana","password":"mala"}' -H 'Content-Type: application/json'
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Credenciales inválidas.","status":401,"traceId":"00-88f5689f94ade9df3d1a2d4259ffd0f9-6c0d8b73b968c41f-00"}
```

**Cuerpo incompleto** (400 con los errores por campo):

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 28–35]

```text
$ curl -si -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{}'
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Username":["The Username field is required."],"Password":["The Password field is required."]},"traceId":"00-e76dfbb635dc581666265e523779e4f5-5d67cb01a7aa7120-00"}
```

**Validar un token válido:**

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 38–58]

```text
$ curl -s -X POST http://localhost:5101/auth/validate -H 'Content-Type: application/json' -d '{"accessToken":"<TA>"}'
{
  "valid": true,
  "error": null,
  "subject": "ana",
  "roles": [
    "Reader",
    "Admin"
  ],
  "expiresAt": "2026-11-24T18:21:20+00:00",
  "claims": {
    "aud": "restapijwt-api",
    "iss": "https://auth.ejemplo.local",
    "exp": "1795544480",
    "iat": "1795544460",
    "nbf": "1795544460",
    "sub": "ana",
    "name": "ana",
    "jti": "6759f6e58c5f4a4a8884e5197f24e052"
  }
}
```

**Validar un token con la firma alterada:**

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 59–67]

```text
## /auth/validate con token manipulado (se altera la firma)
{
  "valid": false,
  "error": "SecurityTokenSignatureKeyNotFoundException",
  "subject": null,
  "roles": null,
  "expiresAt": null,
  "claims": null
}
```

**Renovar con rotación: el primer uso funciona y el reutilizado devuelve 401:**

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 148–164]

```text
## Refresh con rotacion: primer uso OK
$ curl -s -X POST http://localhost:5101/auth/refresh -d '{"refreshToken":"<RA>"}'
{
  "tokenType": "Bearer",
  "expiresIn": 20,
  "refreshExpiresIn": 120,
  "accessToken": "eyJhbGciOiJIUzI1NiIs...",
  "refreshToken": "J2BSY4rf..."
}
## Refresh REUTILIZADO (ya rotado) -> 401
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Refresh token inválido, vencido o ya usado.","status":401,"traceId":"00-b2e9faf31159cf9aa60f91fde8b5ee23-3887fb5e3968d3fe-00"}
```

Los tokens de las capturas ya están vencidos; no son reutilizables.

### Puntos clave

- El Auth expone cuatro `POST`: `/auth/token`, `/auth/refresh`, `/auth/revoke` y `/auth/validate`.
- El access token es un JWT firmado con HS256, con `typ` igual a `at+jwt`, y claims `sub`, `name`, `role`, `jti`, `iss`, `aud`, `exp`, `iat` y `nbf`.
- El refresh token es opaco, se guarda como hash SHA-256 y sirve una sola vez (rotación con `TryRemove` atómico).
- Las contraseñas se guardan como hash con `PasswordHasher<T>`; los errores de credenciales no revelan qué falló.
- Es un emisor didáctico: la documentación oficial desaconseja emitir tokens desde usuario y contraseña propios y recomienda claves asimétricas en producción.

## 6. El servicio REST: autenticación JWT Bearer

**Qué se aprende.** Cómo un servicio REST de ASP.NET Core 10 comprueba el token que llega en cada petición: qué se registra con `AddAuthentication` y `AddJwtBearer`, qué reglas fija `TokenValidationParameters`, en qué orden van los *middleware* `UseAuthentication` y `UseAuthorization`, cómo se protege una acción con `[Authorize]`, roles y políticas, y por qué el servicio responde 401 en un caso y 403 en otro.

**Qué se necesita.** Saber qué es un JWT y un token Bearer (se redefinen abajo en una línea; el detalle está en la [sección 2](#2-autenticación-autorización-y-tokens)), C# básico y el proyecto `src/RestApiJwt.Api` del ejemplo. Los fragmentos de esta sección salen de ese proyecto.

**Contenido de la sección**

- [6.1 Qué hace este servicio con un token](#61-qué-hace-este-servicio-con-un-token)
- [6.2 Registrar la autenticación: AddAuthentication y AddJwtBearer](#62-registrar-la-autenticación-addauthentication-y-addjwtbearer)
- [6.3 Qué se comprueba de cada token: TokenValidationParameters](#63-qué-se-comprueba-de-cada-token-tokenvalidationparameters)
- [6.4 Las opciones tipadas y los valores de configuración](#64-las-opciones-tipadas-y-los-valores-de-configuración)
- [6.5 El orden del pipeline: autenticar y después autorizar](#65-el-orden-del-pipeline-autenticar-y-después-autorizar)
- [6.6 Proteger acciones: [Authorize], roles y políticas](#66-proteger-acciones-authorize-roles-y-políticas)
- [6.7 Qué responde 401 y qué responde 403, y por qué](#67-qué-responde-401-y-qué-responde-403-y-por-qué)
- [6.8 Program.cs completo del servicio REST](#68-programcs-completo-del-servicio-rest)

### 6.1 Qué hace este servicio con un token

**Definiciones mínimas.**

- *Token Bearer*: cadena que el cliente envía en la cabecera `Authorization: Bearer <token>`; quien la presenta ("el portador") queda tratado como el titular. El esquema `Bearer` está definido en RFC 6750 (IETF, 2012a, sección 2.1).
- *JWT* (JSON Web Token): token con tres partes (cabecera, carga con *claims*, firma). Un *claim* es una afirmación sobre el usuario, por ejemplo `sub` (quién es) o `role` (qué rol tiene).
- *Autenticación*: determinar quién llama. *Autorización*: decidir qué puede hacer quien ya se identificó.

**Por qué existe este servicio separado del Auth.** El servicio REST (`RestApiJwt.Api`, puerto 5102) no conoce contraseñas ni emite tokens: solo **valida** los que emite `RestApiJwt.Auth` (puerto 5101). La documentación de Microsoft lo expresa así: la API concede o deniega acceso según el token presentado, y no redirige al usuario a un proveedor de identidad; obtener el token es responsabilidad de la aplicación cliente (Microsoft, 2026c).

**Qué comprueba el servicio.** Microsoft indica que una API debe validar por completo el token: firma, emisor (`iss`), audiencia (`aud`) y vencimiento (`exp`); si algo falla, responde 401 (Microsoft, 2026c). El ejemplo cumple las cuatro comprobaciones y añade dos más (algoritmo permitido y tipo de token), descritas en [6.3](#63-qué-se-comprueba-de-cada-token-tokenvalidationparameters).

```mermaid
flowchart TD
    A[Petición HTTP] --> B{¿Trae Authorization: Bearer?}
    B -- no --> C[Anónima: sin identidad]
    B -- sí --> D{¿Token válido?<br/>firma, iss, aud, exp, alg, typ}
    D -- no --> E[Anónima + desafío 401]
    D -- sí --> F[Usuario autenticado con sus claims]
    C --> G{¿La acción exige autorización?}
    F --> G
    G -- no --> H[Se ejecuta la acción]
    G -- sí, sin identidad --> I[401 Unauthorized + WWW-Authenticate: Bearer]
    G -- sí, con identidad sin permiso --> J[403 Forbidden]
    G -- sí, con identidad y permiso --> H
```

**Error típico del principiante.** Creer que "autenticarse" y "estar autorizado" son lo mismo. Un usuario puede tener un token perfectamente válido (autenticado) y aun así recibir 403 porque su rol no alcanza (no autorizado). Esa diferencia se comprobó por ejecución en [6.7](#67-qué-responde-401-y-qué-responde-403-y-por-qué).

### 6.2 Registrar la autenticación: AddAuthentication y AddJwtBearer

**Definición.** Un *esquema de autenticación* es un nombre que identifica cómo se autentica una petición, junto con el manejador (*handler*) que lo implementa. `AddAuthentication(esquema)` registra el sistema de autenticación y declara cuál es el esquema por defecto; `AddJwtBearer()` registra el manejador que lee la cabecera `Authorization: Bearer` y valida el JWT (paquete `Microsoft.AspNetCore.Authentication.JwtBearer`, Microsoft, 2026c).

**Por qué existe.** Sin un esquema registrado, ASP.NET Core no sabe cómo convertir una cabecera en un usuario. `JwtBearerDefaults.AuthenticationScheme` es la constante del nombre de esquema `Bearer`; la propia documentación de Microsoft comprueba ese nombre `"Bearer"` al registrar el esquema de seguridad en OpenAPI (Microsoft, 2026f).

**Ejemplo corto (forma mínima de Microsoft).** Con un proveedor de identidad externo, basta indicar su dirección (`Authority`) y la audiencia; el manejador descarga los metadatos y las claves de firma públicas:

[Fragmento ilustrativo: forma mínima citada de Microsoft (2026c); no forma parte del ejemplo ni se compiló aquí]

```csharp
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
.AddJwtBearer(jwtOptions =>
{
    jwtOptions.Authority = "https://{--your-authority--}";
    jwtOptions.Audience = "https://{--your-audience--}";
});
```

El ejemplo de esta guía **no usa** `Authority`: emite y valida con una clave simétrica compartida (HS256, ver [sección 2](#2-autenticación-autorización-y-tokens)), de modo que configura `TokenValidationParameters` a mano.

**Cómo queda en el ejemplo.** El registro tiene dos pasos: el esquema se declara vacío y las opciones se completan en una clase aparte para poder leer valores ya validados de la configuración.

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 24–31]

```csharp
// ---- Autenticación: "quién eres". Valida el JWT que llega en  Authorization: Bearer <token> ----
builder.Services
    .AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer();

// Las opciones de JwtBearer se completan aquí (y no dentro de AddJwtBearer) para poder leer JwtOptions
// ya enlazadas y validadas. IConfigureNamedOptions la usa el framework al construir el esquema.
builder.Services.AddSingleton<IConfigureOptions<JwtBearerOptions>, ConfigureJwtBearer>();
```

- La línea 26 declara `Bearer` como esquema por defecto; la 27 añade el manejador JWT sin opciones.
- La línea 31 registra `ConfigureJwtBearer`, una clase que implementa `IConfigureOptions<JwtBearerOptions>`. *Criterio de esta guía*: se eligió este mecanismo para que las opciones de JWT puedan depender de `IOptions<JwtOptions>` ya enlazadas y validadas al arrancar; no es obligatorio, y se puede escribir todo dentro del *lambda* de `AddJwtBearer` como en el fragmento de arriba.

**Error típico del principiante.** Llamar a `AddJwtBearer` y olvidar la configuración de la firma. Sin una forma de validar la firma (clave o `Authority`) el manejador no puede aceptar tokens. No se reprodujo este fallo en el ejemplo: **no verificado** qué mensaje exacto devuelve el servicio en ese caso.

### 6.3 Qué se comprueba de cada token: TokenValidationParameters

**Definición.** `TokenValidationParameters` es el objeto (biblioteca `Microsoft.IdentityModel.Tokens`) que enumera las reglas que debe cumplir un token: quién lo emitió, para quién es, si está vigente, con qué clave se firmó y con qué algoritmo. Se asigna a `JwtBearerOptions.TokenValidationParameters` (Microsoft, 2026c).

**Por qué existe.** Un JWT solo es de fiar si se comprueba. Cualquiera puede escribir un JSON con `"role":"Admin"`; lo que impide la falsificación es la firma, y lo que limita el daño de un token robado es su vencimiento. Microsoft pide validar firma, emisor, audiencia y vencimiento (Microsoft, 2026c).

**Ejemplo corto.** Qué regla corresponde a qué claim del token de ejemplo (decodificado de un token real emitido por el ejemplo):

| Regla en `TokenValidationParameters` | Qué comprueba | Claim o parte del JWT |
| --- | --- | --- |
| `ValidateIssuer` + `ValidIssuer` | quién emitió el token | `iss` |
| `ValidateAudience` + `ValidAudience` | para qué API es | `aud` |
| `ValidateLifetime` | que no esté vencido ni sea aún no válido | `exp`, `nbf` |
| `ValidateIssuerSigningKey` + `IssuerSigningKey` | que la firma corresponda a la clave | firma |
| `ValidAlgorithms` | algoritmo de firma aceptado | cabecera `alg` |
| `ValidTypes` | tipo de token aceptado | cabecera `typ` |
| `ClockSkew` | tolerancia entre relojes | se suma a `exp`/`nbf` |
| `NameClaimType`, `RoleClaimType` | qué claim es el nombre y cuál el rol | `name`, `role` |

**Código completo de la clase de configuración.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 68–101]

```csharp
/// <summary>Configura la validación del JWT con los valores de JwtOptions.</summary>
internal sealed class ConfigureJwtBearer(IOptions<JwtOptions> jwtOptions) : IConfigureNamedOptions<JwtBearerOptions>
{
    public void Configure(string? name, JwtBearerOptions options)
    {
        if (name != JwtBearerDefaults.AuthenticationScheme) return;

        var jwt = jwtOptions.Value;
        // Sin HTTPS en la demo; en producción se deja el valor por defecto (true).
        options.RequireHttpsMetadata = false;
        // Conserva los nombres de claim tal como vienen en el token ("role", "sub"), sin traducirlos.
        options.MapInboundClaims = false;

        // Cada parámetro se declara explícito para que quede visible QUÉ se comprueba. (La documentación de
        // Microsoft indica que los valores por defecto ya son seguros; aquí se escriben con fines didácticos.)
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidIssuer = jwt.Issuer,
            ValidateAudience = true,
            ValidAudience = jwt.Audience,
            ValidateLifetime = true,                        // rechaza tokens vencidos (exp) o aún no válidos (nbf)
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwt.SigningKey)),
            ValidAlgorithms = [SecurityAlgorithms.HmacSha256],
            ValidTypes = ["at+jwt"],                        // cabecera typ emitida por el Auth (RFC 9068)
            ClockSkew = TimeSpan.FromSeconds(jwt.ClockSkewSeconds),
            NameClaimType = "name",
            RoleClaimType = "role",                         // para que [Authorize(Roles)] y RequireRole lean "role"
        };
    }

    public void Configure(JwtBearerOptions options) => Configure(JwtBearerDefaults.AuthenticationScheme, options);
}
```

Puntos que merecen explicación:

1. **Valores por defecto y didáctica.** La documentación de Microsoft indica que definir los parámetros explícitamente no es obligatorio y que conviene usar los valores por defecto cuando sea posible (Microsoft, 2026c). El comentario de las líneas 81–82 reconoce que el ejemplo los escribe a propósito *con fines didácticos*, para que se vea qué se comprueba. *Criterio de esta guía*: en un servicio propio, escribirlos explícitos es aceptable porque deja la política a la vista, siempre que no se apague ninguna comprobación.
2. **`ValidAlgorithms = [HmacSha256]`.** Restringe el algoritmo aceptado a HS256. *Criterio de esta guía*: limitar los algoritmos evita aceptar tokens firmados con otro algoritmo del que se esperaba.
3. **`ValidTypes = ["at+jwt"]`.** La documentación XML de `Microsoft.IdentityModel.Tokens` indica que, si `ValidTypes` no se asigna, la cabecera `typ` no se valida y se aceptan todos los tipos; con valor asignado se exige coincidencia exacta, sensible a mayúsculas (documentación XML del paquete, versión 8.7.0 de la caché local; la versión resuelta por el ejemplo es 8.19.2, **no se comparó el texto en esa versión**). El valor `at+jwt` es el que emite el servicio Auth, siguiendo RFC 9068 (comentario del código; el RFC 9068 se leyó solo en las secciones 2.1, 2.2 y 4 (IETF, 2021); la relación de `at+jwt` con este código no se comparó línea a línea: **no verificado**).
4. **`ClockSkew`.** *Clock skew* es la tolerancia entre el reloj del emisor y el del validador. El valor por defecto de la biblioteca es de 300 segundos (5 minutos), según su documentación XML (versión 8.7.0), lo que alarga la vida efectiva de cada token. El ejemplo lo fija en 5 s desde configuración. Comprobado por ejecución: con token de 20 s y 5 s de tolerancia, la API respondió 401 a los 27 s [Capturado: Ejemplos/RestApiJwt/capturas/12-token-vencido.txt, l. 1–11]. **No verificado:** que una llamada entre los 20 s y los 25 s sea aceptada; no se capturó (ver [sección 2.7](#27-vencimiento-exp-margen-de-reloj-y-por-qué-vence)).
5. **`MapInboundClaims = false`.** La documentación XML de `JwtBearerOptions.MapInboundClaims` indica que el valor por defecto es `true` y que, con `true`, los tipos de claim se traducen mediante un mapa; "de lo contrario no se aplica ningún mapeo" (paquete `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.14, documentación XML local). Con `false`, el claim `role` llega con ese mismo nombre. Microsoft menciona `MapInboundClaims = false` en su ejemplo de validación explícita (Microsoft, 2026c).
6. **`RoleClaimType = "role"` y `NameClaimType = "name"`.** Indican a la identidad qué claim contiene los roles y el nombre. *Criterio de esta guía*: sin traducción de claims, hay que decirle a ASP.NET Core de dónde leer los roles, de lo contrario `RequireRole` no los encontraría. El efecto se comprobó por ejecución: `ana` (claim `role: ["Reader","Admin"]`) pudo crear productos y `luis` (`Reader`) recibió 403 (ver [6.7](#67-qué-responde-401-y-qué-responde-403-y-por-qué)).
7. **`RequireHttpsMetadata = false`.** La documentación XML indica que el valor por defecto es `true` y que solo debe desactivarse en desarrollo; se refiere a la dirección de metadatos o `Authority`. El ejemplo no usa `Authority` y corre en HTTP; ver [sección 11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción).

**Error típico del principiante.** Poner `ValidateAudience = false` o `ValidateIssuer = false` "para que funcione". Cualquier token firmado con la misma clave para *otro* servicio pasaría a ser aceptado. En el ejemplo se dejan las seis comprobaciones activas; qué ocurre exactamente al apagar cada una **no se probó**.

### 6.4 Las opciones tipadas y los valores de configuración

**Definición.** El *patrón de opciones* de .NET enlaza una sección del `appsettings.json` a una clase (`IOptions<T>`), con validación opcional al arrancar. Evita leer cadenas sueltas de `IConfiguration` por todo el código.

**Por qué existe.** Un error de configuración (por ejemplo, una clave de firma demasiado corta) debe detener el arranque, no aparecer como un 401 misterioso en la primera petición. Con `ValidateOnStart` el servicio falla al iniciar si las opciones no cumplen sus atributos.

**La clase de opciones.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Options/JwtOptions.cs, l. 1–23]

```csharp
using System.ComponentModel.DataAnnotations;

namespace RestApiJwt.Api.Options;

/// <summary>
/// Cómo validar los tokens que llegan. Debe coincidir con lo que usa el servicio Auth para emitirlos.
/// </summary>
public sealed class JwtOptions
{
    public const string SectionName = "Jwt";

    [Required] public string Issuer { get; init; } = "";
    [Required] public string Audience { get; init; } = "";

    /// <summary>La MISMA clave simétrica del Auth (HS256). SOLO DESARROLLO: en producción va en un almacén de secretos.</summary>
    [Required, MinLength(32)] public string SigningKey { get; init; } = "";

    /// <summary>
    /// Tolerancia entre relojes de servidores. El valor por defecto de la librería es 5 MINUTOS, que alarga
    /// la vida real de cada token; aquí se fija explícito y corto para que el vencimiento sea visible en la demo.
    /// </summary>
    [Range(0, 300)] public int ClockSkewSeconds { get; init; } = 5;
}
```

**Los valores.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/appsettings.json, l. 1–14]

```json
{
  "Logging": {
    "LogLevel": { "Default": "Information", "Microsoft.AspNetCore": "Warning" }
  },
  "AllowedHosts": "*",
  "Urls": "http://localhost:5102",

  "Jwt": {
    "Issuer": "https://auth.ejemplo.local",
    "Audience": "restapijwt-api",
    "SigningKey": "SOLO-DESARROLLO-clave-simetrica-de-ejemplo-minimo-32-bytes!",
    "ClockSkewSeconds": 5
  }
}
```

**Cómo se registran** (líneas 18–22 de `Program.cs`):

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 18–22]

```csharp
// ---- Opciones tipadas (validadas al arrancar) ----
builder.Services.AddOptions<JwtOptions>()
    .Bind(builder.Configuration.GetSection(JwtOptions.SectionName))
    .ValidateDataAnnotations()
    .ValidateOnStart();
```

- `Issuer` y `Audience` deben coincidir con los que usa el servicio Auth al emitir. La `SigningKey` debe ser **la misma** que usa el Auth (clave simétrica, HS256).
- La clave del ejemplo comienza con `SOLO-DESARROLLO`: es un valor público de demostración. *Criterio de esta guía*: en producción la clave no va en `appsettings.json` sino en un almacén de secretos (ver [sección 11](#11-qué-simplifica-el-ejemplo-y-qué-cambia-en-producción)).
- `MinLength(32)` exige al menos 32 caracteres. *Criterio de esta guía*: HS256 pide una clave de al menos 256 bits (32 bytes); la regla del ejemplo es una salvaguarda didáctica, no una validación de entropía. **No verificado** en fuente leída aquí el mínimo exacto que impone la biblioteca.

**Error típico del principiante.** Copiar la clave con una diferencia (un espacio, otra mayúscula) entre Auth y Api. El resultado es un 401 en todas las peticiones con el mismo token válido. En la captura de un token manipulado la API respondió `error="invalid_token", error_description="The signature key was not found"` (ver [6.7](#67-qué-responde-401-y-qué-responde-403-y-por-qué)); *Criterio de esta guía*: ante ese mensaje, comparar primero `SigningKey`, `Issuer` y `Audience` entre ambos servicios.

### 6.5 El orden del pipeline: autenticar y después autorizar

**Definición.** El *pipeline* es la cadena de *middleware* por la que pasa cada petición, en el orden en que se declaran en `Program.cs`. `UseAuthentication()` lee el token y construye el usuario (`HttpContext.User`); `UseAuthorization()` decide, con ese usuario, si la acción puede ejecutarse.

**Por qué importa el orden.** La autorización necesita una identidad ya construida; por eso `UseAuthentication` debe ir antes que `UseAuthorization`, y ambos antes de que se ejecute el endpoint. El comentario del ejemplo lo dice con las mismas palabras. **No se probó** qué sucede al invertir el orden ni si `WebApplication` agrega alguno de los dos automáticamente; no se afirma nada al respecto.

**Cómo queda en el ejemplo.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 45–54]

```csharp
var app = builder.Build();

app.UseExceptionHandler();   // excepción no controlada -> 500 ProblemDetails
app.UseStatusCodePages();    // 401/403/404 vacíos pasan a llevar ProblemDetails

// El ORDEN importa: primero autenticar (quién es), después autorizar (qué puede).
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();
```

- `UseExceptionHandler()` y `UseStatusCodePages()` van **antes** de autenticar. Con `AddProblemDetails()` (línea 40), el middleware de códigos de estado genera una respuesta *Problem Details* para respuestas de error sin cuerpo, y el de excepciones hace lo mismo con las excepciones no controladas (Microsoft, 2026i). Por eso el 401 y el 403, que el framework produce vacíos, llegan al cliente con cuerpo `application/problem+json` (captura en [6.7](#67-qué-responde-401-y-qué-responde-403-y-por-qué)).
- `MapControllers()` conecta los controladores como *endpoints*; autenticar y autorizar actúan sobre ellos.

**Error típico del principiante.** Poner `[Authorize]` en el controlador y no llamar `UseAuthentication()`/`UseAuthorization()`. *No verificado* en esta guía el síntoma exacto; la regla práctica es declarar ambos, en ese orden, como hace la plantilla y el ejemplo.

### 6.6 Proteger acciones: [Authorize], roles y políticas

**Definiciones.**

- `[Authorize]`: atributo que exige un usuario autenticado. Sin parámetros usa la *política por defecto*, que por defecto exige un usuario autenticado (Microsoft, 2026h).
- *Rol*: etiqueta que agrupa permisos (`Reader`, `Admin`). Llega como claim `role` en el token.
- *Política de autorización*: conjunto de *requisitos* con nombre (`ProductsWrite`) que se evalúan para decidir el acceso; se registra con `AddAuthorizationBuilder().AddPolicy(...)` y se aplica con `[Authorize(Policy = "...")]` (Microsoft, 2026h).
- `[AllowAnonymous]`: marca un endpoint como público; la autenticación puede ejecutarse igualmente y poblar `HttpContext.User` (Microsoft, 2026h).

**Por qué existen las políticas.** Escribir `[Authorize(Roles = "Admin")]` en muchos lugares dispersa una decisión de negocio. Con una política con nombre, la regla se declara una sola vez y las acciones solo citan el nombre. *Criterio de esta guía*: por eso el ejemplo concentra los nombres en una clase de constantes.

**Ejemplo corto de combinación de atributos.** Según la tabla de Microsoft, cuando una acción tiene varios atributos `[Authorize]`, las políticas, roles y esquemas se combinan y **todos los requisitos deben cumplirse**; el *fallback policy* no se usa (Microsoft, 2026h). El ejemplo aprovecha esto: el controlador entero lleva `[Authorize]` (lectura para cualquier autenticado) y las tres acciones de escritura añaden `[Authorize(Policy = Policies.ProductsWrite)]`. Que el resultado sea el esperado se comprobó por ejecución: `luis` (Reader) lee con 200 y recibe 403 al escribir; `ana` (Admin) lee y escribe.

**Código: las constantes.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Authorization.cs, l. 1–14]

```csharp
namespace RestApiJwt.Api;

/// <summary>Nombres de roles y de políticas en un solo lugar, para no repetir cadenas "mágicas".</summary>
public static class Roles
{
    public const string Reader = "Reader";
    public const string Admin = "Admin";
}

public static class Policies
{
    /// <summary>Alta, modificación y baja: exige el rol Admin.</summary>
    public const string ProductsWrite = "ProductsWrite";
}
```

**Código: el registro de la política.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 33–35]

```csharp
// ---- Autorización: "qué puedes hacer". Política de escritura = rol Admin ----
builder.Services.AddAuthorizationBuilder()
    .AddPolicy(Policies.ProductsWrite, policy => policy.RequireRole(Roles.Admin));
```

`RequireRole(Roles.Admin)` crea un requisito que se cumple si el usuario tiene el rol `Admin`. El ejemplo no define un *fallback policy*; por eso un endpoint sin atributos de autorización (por ejemplo, el documento OpenAPI) queda público. Microsoft indica que, sin `FallbackPolicy` configurado, la autorización no se exige a endpoints sin metadatos (Microsoft, 2026h). *Criterio de esta guía*: en una API donde casi todo es privado, un `FallbackPolicy` que exija usuario autenticado es una opción más segura por defecto; Microsoft la presenta como enfoque *secure-by-default* (Microsoft, 2026h). El ejemplo no la usa.

**Error típico del principiante.** Confundir `Roles` y `Policy`: `[Authorize(Roles = "Admin")]` construye una política con ese rol, y `[Authorize(Policy = "...")]` cita una política ya registrada; si el nombre no existe, la ejecución fallará. *No verificado* aquí el mensaje exacto.

### 6.7 Qué responde 401 y qué responde 403, y por qué

**Definiciones.**

- **401 Unauthorized**: el servidor no pudo establecer quién llama (no hay credencial o es inválida). RFC 9110 exige que la respuesta 401 incluya la cabecera `WWW-Authenticate` con al menos un desafío (cita en Microsoft, 2026c).
- **403 Forbidden**: el usuario está identificado pero no tiene permisos suficientes; es un asunto distinto de las credenciales inválidas (Microsoft, 2026c).
- **`WWW-Authenticate`**: cabecera de respuesta que indica el esquema esperado. Para Bearer, RFC 6750 exige el valor `Bearer` y define códigos de error como `invalid_token` ("el token está vencido, revocado, malformado o inválido por otras razones") (IETF, 2012a, sección 3).

**Tabla de decisión (verificada por ejecución).**

| Situación | Resultado | Cabecera relevante | Evidencia |
| --- | --- | --- | --- |
| Sin cabecera `Authorization` | 401 | `WWW-Authenticate: Bearer` | captura 11 |
| Token con firma alterada | 401 | `WWW-Authenticate: Bearer error="invalid_token", error_description="The signature key was not found"` | captura 11 |
| Token vencido (pasado el `ClockSkew`) | 401 | `... error="invalid_token", error_description="The token expired at '...'"` | captura 12 |
| Token válido, rol `Reader`, acción de escritura | 403 | (sin `WWW-Authenticate`) | captura 11 |
| Token válido, rol `Admin`, acción de escritura | 201 / 200 / 204 | n/a | captura 11 |

**Caso 1: sin token.**

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 69–78]

```text
## API sin token -> 401
$ curl -si http://localhost:5102/api/products
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked
WWW-Authenticate: Bearer

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-be5ed025458dc1df54ff3c82c52c1059-80067f7ea72e2a2f-00"}
```

La respuesta lleva `WWW-Authenticate: Bearer` (sin detalle, porque no se presentó ningún token) y cuerpo `application/problem+json` (el formato *Problem Details*, RFC 9457, ver [sección 7](#7-el-controlador-del-abm)).

**Caso 2: token vencido.** Con vida de 20 s y tolerancia de 5 s, se esperó 27 s:

[Capturado: Ejemplos/RestApiJwt/capturas/12-token-vencido.txt, l. 1–11]

```text
# 2026-11-24T15:21:00-03:00  SDK 10.0.403
$ (login) y llamada inmediata:
15:21:01 GET /api/products -> 200
Esperando 27 s (vida 20 s + ClockSkew 5 s de la Api)...
$ curl -si http://localhost:5102/api/products -H 'Authorization: Bearer <token vencido>'
15:21:28
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
WWW-Authenticate: Bearer error="invalid_token", error_description="The token expired at '11/24/2026 18:21:21'"

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-b6289a173afb98b0a7e1fde4c2b349f9-fe31b935ba7ff25b-00"}
```

**Caso 3: autenticado pero sin permiso (403).** El usuario `luis` (rol `Reader`) intenta crear un producto:

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 100–108]

```text
## luis (Reader) intenta crear -> 403
$ curl -si -X POST http://localhost:5102/api/products -H 'Authorization: Bearer <TL>' -H 'Content-Type: application/json' -d '{...}'
HTTP/1.1 403 Forbidden
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-4dc2713d236afe43b5aac7ce1013d30e-d25bb074b53ffa5c-00"}
```

Obsérvese que la respuesta 403 **no** incluye `WWW-Authenticate` en la captura, mientras que los 401 sí. *Criterio de esta guía*: el 401 invita al cliente a presentar (o renovar) un token; el 403 indica que renovar el token no cambia nada, porque el problema son los permisos.

**Por qué importa para el cliente.** El cliente de consola ([sección 9](#9-el-cliente-de-consola-token-vencimiento-y-renovación)) usa esa diferencia: ante un 401 intenta renovar el token y reintentar; ante un 403 no tiene sentido hacerlo.

**Error típico del principiante.** Devolver 401 para "no tienes permiso" o 403 para "token inválido". Microsoft también menciona que HTTP permite devolver 404 para recursos a los que no se debe ni revelar la existencia (Microsoft, 2026c); el ejemplo no lo usa.

### 6.8 Program.cs completo del servicio REST

El archivo completo, tal como se ejecutó en las capturas. Contiene la autenticación (líneas 24–31), la política (33–35), los controladores y el manejo de errores (37–40), OpenAPI y Scalar (42–43 y 56–64, tratados en la [sección 8](#8-documentar-la-api-openapi-nativo-y-scalar)), el pipeline (45–54) y la clase `ConfigureJwtBearer` (68–101).

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 1–101]

```csharp
using System.Text;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Extensions.Options;
using Microsoft.IdentityModel.Tokens;
using RestApiJwt.Api;
using RestApiJwt.Api.OpenApi;
using RestApiJwt.Api.Options;
using RestApiJwt.Api.Services;
using Scalar.AspNetCore;

// ============================================================================================
// Servicio REST (RestApiJwt.Api): ABM de productos protegido con JWT Bearer, documentado con Scalar.
// SOLO PARA APRENDIZAJE: sin HTTPS, datos en memoria, clave de firma en appsettings.json.
// ============================================================================================

var builder = WebApplication.CreateBuilder(args);

// ---- Opciones tipadas (validadas al arrancar) ----
builder.Services.AddOptions<JwtOptions>()
    .Bind(builder.Configuration.GetSection(JwtOptions.SectionName))
    .ValidateDataAnnotations()
    .ValidateOnStart();

// ---- Autenticación: "quién eres". Valida el JWT que llega en  Authorization: Bearer <token> ----
builder.Services
    .AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer();

// Las opciones de JwtBearer se completan aquí (y no dentro de AddJwtBearer) para poder leer JwtOptions
// ya enlazadas y validadas. IConfigureNamedOptions la usa el framework al construir el esquema.
builder.Services.AddSingleton<IConfigureOptions<JwtBearerOptions>, ConfigureJwtBearer>();

// ---- Autorización: "qué puedes hacer". Política de escritura = rol Admin ----
builder.Services.AddAuthorizationBuilder()
    .AddPolicy(Policies.ProductsWrite, policy => policy.RequireRole(Roles.Admin));

builder.Services.AddControllers();
builder.Services.AddRouting(options => options.LowercaseUrls = true); // la cabecera Location sale como /api/products/4
builder.Services.AddSingleton<IProductRepository, InMemoryProductRepository>();
builder.Services.AddProblemDetails(); // cuerpo application/problem+json (RFC 9457) en errores

// ---- OpenAPI nativo de .NET 10 + transformer que agrega el esquema Bearer ----
builder.Services.AddOpenApi(options => options.AddDocumentTransformer<BearerSecurityTransformer>());

var app = builder.Build();

app.UseExceptionHandler();   // excepción no controlada -> 500 ProblemDetails
app.UseStatusCodePages();    // 401/403/404 vacíos pasan a llevar ProblemDetails

// El ORDEN importa: primero autenticar (quién es), después autorizar (qué puede).
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();

// OpenAPI y Scalar solo en Development (como hace la plantilla). Documento: /openapi/v1.json
if (app.Environment.IsDevelopment())
{
    app.MapOpenApi().AllowAnonymous();
    // Interfaz Scalar en /scalar (ver evidencia para la ruta real). Preselecciona el esquema Bearer.
    app.MapScalarApiReference(options => options
        .WithTitle("RestApiJwt.Api")
        .AddPreferredSecuritySchemes(BearerSecurityTransformer.SchemeName));
}

app.Run();

/// <summary>Configura la validación del JWT con los valores de JwtOptions.</summary>
internal sealed class ConfigureJwtBearer(IOptions<JwtOptions> jwtOptions) : IConfigureNamedOptions<JwtBearerOptions>
{
    public void Configure(string? name, JwtBearerOptions options)
    {
        if (name != JwtBearerDefaults.AuthenticationScheme) return;

        var jwt = jwtOptions.Value;
        // Sin HTTPS en la demo; en producción se deja el valor por defecto (true).
        options.RequireHttpsMetadata = false;
        // Conserva los nombres de claim tal como vienen en el token ("role", "sub"), sin traducirlos.
        options.MapInboundClaims = false;

        // Cada parámetro se declara explícito para que quede visible QUÉ se comprueba. (La documentación de
        // Microsoft indica que los valores por defecto ya son seguros; aquí se escriben con fines didácticos.)
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidIssuer = jwt.Issuer,
            ValidateAudience = true,
            ValidAudience = jwt.Audience,
            ValidateLifetime = true,                        // rechaza tokens vencidos (exp) o aún no válidos (nbf)
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwt.SigningKey)),
            ValidAlgorithms = [SecurityAlgorithms.HmacSha256],
            ValidTypes = ["at+jwt"],                        // cabecera typ emitida por el Auth (RFC 9068)
            ClockSkew = TimeSpan.FromSeconds(jwt.ClockSkewSeconds),
            NameClaimType = "name",
            RoleClaimType = "role",                         // para que [Authorize(Roles)] y RequireRole lean "role"
        };
    }

    public void Configure(JwtBearerOptions options) => Configure(JwtBearerDefaults.AuthenticationScheme, options);
}
```

### Puntos clave

- El servicio REST solo **valida** tokens; no emite ni conoce contraseñas. Debe compartir con el Auth la clave, el emisor y la audiencia.
- `AddAuthentication` + `AddJwtBearer` registran el esquema `Bearer`; `TokenValidationParameters` fija qué se comprueba (firma, `iss`, `aud`, `exp`, algoritmo, tipo).
- `UseAuthentication()` va antes que `UseAuthorization()`; ambos antes de mapear los controladores.
- `[Authorize]` exige usuario autenticado; una política con nombre (`ProductsWrite`) concentra la regla "solo Admin" y se aplica a las acciones de escritura.
- 401 significa "no sé quién eres" (lleva `WWW-Authenticate`); 403 significa "sé quién eres y no puedes". Ambos se comprobaron por ejecución.
- Los valores del ejemplo (HTTP sin TLS, clave en `appsettings.json`) son solo de desarrollo.

---

## 7. El controlador del ABM

**Qué se aprende.** Cómo está construida, de arriba abajo, la clase `ProductsController`: qué hacen `ControllerBase`, `[ApiController]` y `[Route]`; cómo recibe sus dependencias; cómo cada verbo HTTP se asigna a una acción; cómo se declaran los DTO con validación; qué devuelve cada acción (`ActionResult<T>`, `ProblemDetails`, códigos 200/201/204/400/404) y para qué sirve el `CancellationToken`.

**Qué se necesita.** C# básico (clases, atributos, `async`/`await`), la noción de verbos HTTP y códigos de estado ([sección 1](#1-fundamentos-de-http-y-rest)) y el proyecto `src/RestApiJwt.Api`. Todo el código de esta sección es copia literal del ejemplo.

**Contenido de la sección**

- [7.1 Qué es un ABM y qué es un controlador](#71-qué-es-un-abm-y-qué-es-un-controlador)
- [7.2 La cabecera de la clase: ControllerBase, [ApiController], [Route] y [Authorize]](#72-la-cabecera-de-la-clase-controllerbase-apicontroller-route-y-authorize)
- [7.3 La inyección de dependencias y el repositorio](#73-la-inyección-de-dependencias-y-el-repositorio)
- [7.4 Los DTO y la validación automática](#74-los-dto-y-la-validación-automática)
- [7.5 Las cinco acciones, verbo por verbo](#75-las-cinco-acciones-verbo-por-verbo)
- [7.6 Qué devuelve cada acción: ActionResult, códigos y ProblemDetails](#76-qué-devuelve-cada-acción-actionresult-códigos-y-problemdetails)
- [7.7 CancellationToken](#77-cancellationtoken)
- [7.8 El controlador completo](#78-el-controlador-completo)

### 7.1 Qué es un ABM y qué es un controlador

**Definiciones.**

- **ABM** (alta, baja, modificación; en inglés CRUD): las operaciones básicas sobre un recurso. En el ejemplo el recurso es `products` y se suman el listado y la consulta por identificador, para un total de cinco operaciones.
- **Controlador** (*controller*): clase de ASP.NET Core cuyas **acciones** (métodos públicos) atienden peticiones HTTP. Según Microsoft, los controladores de una API web son clases que derivan de `ControllerBase`; se activan y destruyen por petición (Microsoft, 2026d).
- **Controladores frente a Minimal APIs**: ASP.NET Core permite crear APIs con controladores o con Minimal APIs (Microsoft, 2026d). El servicio Auth del ejemplo usa Minimal APIs (4 endpoints); el REST usa un controlador porque el requisito del ejemplo así lo pide. *Criterio de esta guía*: el controlador agrupa en una clase todo el ABM de un recurso, lo que facilita enseñarlo.

**Mapa del ABM a verbos HTTP (convención, ver [sección 1](#1-fundamentos-de-http-y-rest)).**

| Operación | Verbo y ruta | Éxito | Error posible | Quién puede (en el ejemplo) |
| --- | --- | --- | --- | --- |
| Listar | `GET /api/products` | 200 | 401 | cualquier autenticado |
| Consultar | `GET /api/products/{id}` | 200 | 401, 404 | cualquier autenticado |
| Alta | `POST /api/products` | 201 + `Location` | 400, 401, 403 | Admin |
| Modificar (reemplazo) | `PUT /api/products/{id}` | 200 | 400, 401, 403, 404 | Admin |
| Baja | `DELETE /api/products/{id}` | 204 | 401, 403, 404 | Admin |

La columna de códigos coincide con las respuestas que el documento OpenAPI declara para cada operación (captura 13, ver [sección 8](#8-documentar-la-api-openapi-nativo-y-scalar)).

**Ejemplo mínimo de controlador** (no es del ejemplo; sirve para ver la estructura mínima):

[Fragmento ilustrativo: estructura mínima de un controlador de API; no se compiló]

```csharp
[ApiController]
[Route("api/[controller]")]
public class HolaController : ControllerBase
{
    [HttpGet]
    public IActionResult Get() => Ok("hola");
}
```

**Error típico del principiante.** Poner la lógica de datos dentro del controlador. *Criterio de esta guía*: el controlador del ejemplo solo traduce entre HTTP y el repositorio (recibe, llama, devuelve el código adecuado); el almacenamiento está detrás de una interfaz.

### 7.2 La cabecera de la clase: ControllerBase, [ApiController], [Route] y [Authorize]

**Definiciones.**

- **`ControllerBase`**: clase base de los controladores de API. Microsoft indica que deben derivar normalmente de `ControllerBase` y no de `Controller`, porque `Controller` agrega soporte de vistas y sirve para páginas web, no para peticiones de API (Microsoft, 2026d).
- **`[ApiController]`**: atributo que activa comportamientos pensados para APIs. Microsoft enumera: exigencia de enrutamiento por atributos, respuestas HTTP 400 automáticas, inferencia del origen de los parámetros (*binding source*), inferencia de `multipart/form-data` y *Problem Details* para códigos de estado de error (Microsoft, 2026d).
- **`[Route("api/[controller]")]`**: define la ruta base por atributo. `[controller]` es un marcador que se reemplaza por el nombre de la clase sin el sufijo `Controller` (aquí, `products`). *Atributo de ruta obligatorio*: con `[ApiController]`, el enrutamiento por atributos es un requisito (Microsoft, 2026d).
- **`[Authorize]`**: exige un usuario autenticado en todas las acciones de la clase (ver [6.6](#66-proteger-acciones-authorize-roles-y-políticas)).
- **`[ProducesResponseType<T>(código)]`**: declara qué tipo y código puede devolver una acción. No cambia el comportamiento en ejecución: alimenta la documentación OpenAPI (ver [sección 8](#8-documentar-la-api-openapi-nativo-y-scalar)). Microsoft muestra la forma `[ProducesResponseType(StatusCodes.Status201Created)]` (Microsoft, 2026d); la forma genérica `[ProducesResponseType<T>(...)]` que usa el ejemplo **compiló y funcionó** (la lista de respuestas en la captura 13 lo confirma), pero no se leyó su descripción en una fuente oficial: **no verificado en documentación**.

**Por qué existe cada pieza.** `ControllerBase` ofrece los métodos auxiliares que producen respuestas (`Ok`, `NotFound`, `CreatedAtAction`, `NoContent`; Microsoft, 2026d). `[ApiController]` evita escribir a mano repeticiones: Microsoft señala que, gracias a la respuesta 400 automática, ya no es necesario el `if (!ModelState.IsValid)` en cada acción (Microsoft, 2026d).

**Cómo queda en el ejemplo.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs, l. 8–24]

```csharp
/// <summary>
/// ABM (alta, baja, modificación) más listado y consulta del recurso "products".
///
/// Conceptos que muestra esta clase:
/// - [ApiController]: activa comportamientos pensados para APIs (validación automática con 400, binding del
///   cuerpo desde JSON, respuestas de error como ProblemDetails).
/// - ControllerBase: clase base SIN soporte de vistas (a diferencia de Controller, que es para MVC con HTML).
/// - [Route("api/[controller]")]: [controller] se reemplaza por el nombre de la clase sin el sufijo
///   "Controller", o sea "api/products".
/// - [Authorize]: sin un token válido, toda acción responde 401. Se aplica a la clase entera.
/// - Constructor primario (C# 12): recibe el repositorio por inyección de dependencias.
/// </summary>
[ApiController]
[Route("api/[controller]")]
[Authorize] // lectura: cualquier usuario autenticado
[ProducesResponseType<ProblemDetails>(StatusCodes.Status401Unauthorized)] // documentado en OpenAPI para todas las acciones
public class ProductsController(IProductRepository repository) : ControllerBase
```

- La línea 23 aplica `[ProducesResponseType<ProblemDetails>(401)]` a toda la clase, de modo que las cinco operaciones documentan el 401 sin repetirlo.
- La línea 24 usa un **constructor primario** (C# 12): los parámetros de la clase (`IProductRepository repository`) son visibles en todos los métodos. Microsoft señala que sus ejemplos usan constructores primarios, disponibles desde C# 12 (.NET 8) (Microsoft, 2026h). C# 14 es el valor por defecto de `net10.0` (ver [sección 4](#4-la-solución-y-los-proyectos-en-net-10)).

**Error típico del principiante.** Heredar de `Controller` "por costumbre" desde ejemplos de MVC con vistas. Funciona, pero arrastra soporte de vistas que una API no necesita (Microsoft, 2026d). Otro error: olvidar `[ApiController]` y preguntarse por qué un cuerpo inválido no devuelve 400 automáticamente; el comportamiento descrito arriba depende de ese atributo.

### 7.3 La inyección de dependencias y el repositorio

**Definiciones.**

- **Inyección de dependencias** (*dependency injection*, DI): el controlador no crea los objetos que necesita; los declara en el constructor y el contenedor de ASP.NET Core se los entrega.
- **Repositorio**: objeto que encapsula el acceso a los datos. El controlador depende de la interfaz `IProductRepository`, no de la clase concreta.
- **Singleton**: un único objeto compartido durante la vida del proceso. Se registra con `AddSingleton`.

**Por qué existe.** Separar HTTP de datos permite cambiar el almacenamiento (hoy, memoria; mañana, una base de datos) sin tocar el controlador, y probar el controlador con un repositorio falso. *Criterio de esta guía*.

**El contrato.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Services/IProductRepository.cs, l. 1–13]

```csharp
using RestApiJwt.Api.Models;

namespace RestApiJwt.Api.Services;

/// <summary>Contrato de acceso a datos. El controller depende de esta interfaz, no de la implementación.</summary>
public interface IProductRepository
{
    Task<IReadOnlyList<Product>> GetAllAsync(CancellationToken ct);
    Task<Product?> GetAsync(int id, CancellationToken ct);
    Task<Product> AddAsync(ProductRequest data, CancellationToken ct);
    Task<Product?> UpdateAsync(int id, ProductRequest data, CancellationToken ct);
    Task<bool> DeleteAsync(int id, CancellationToken ct);
}
```

**La implementación en memoria.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Services/InMemoryProductRepository.cs, l. 1–50]

```csharp
using System.Collections.Concurrent;
using RestApiJwt.Api.Models;

namespace RestApiJwt.Api.Services;

/// <summary>
/// Repositorio en memoria, seguro para varios hilos (ASP.NET Core atiende peticiones en paralelo).
/// Se registra como Singleton: los datos viven mientras viva el proceso. Sin base de datos, a propósito.
/// </summary>
public sealed class InMemoryProductRepository : IProductRepository
{
    private readonly ConcurrentDictionary<int, Product> _items = new();
    private int _lastId;

    public InMemoryProductRepository()
    {
        // Datos iniciales para que el listado no arranque vacío.
        Add(new ProductRequest("Teclado mecánico", "Layout español", 59.90m, 25));
        Add(new ProductRequest("Monitor 27\"", null, 249.00m, 8));
    }

    public Task<IReadOnlyList<Product>> GetAllAsync(CancellationToken ct) =>
        Task.FromResult<IReadOnlyList<Product>>(_items.Values.OrderBy(p => p.Id).ToList());

    public Task<Product?> GetAsync(int id, CancellationToken ct) =>
        Task.FromResult(_items.GetValueOrDefault(id));

    public Task<Product> AddAsync(ProductRequest data, CancellationToken ct) =>
        Task.FromResult(Add(data));

    public Task<Product?> UpdateAsync(int id, ProductRequest data, CancellationToken ct)
    {
        var updated = new Product(id, data.Name, data.Description, data.Price, data.Stock);
        // TryGetValue + TryUpdate: solo reemplaza si el producto sigue existiendo.
        var ok = _items.TryGetValue(id, out var current) && _items.TryUpdate(id, updated, current);
        return Task.FromResult(ok ? updated : null);
    }

    public Task<bool> DeleteAsync(int id, CancellationToken ct) =>
        Task.FromResult(_items.TryRemove(id, out _));

    private Product Add(ProductRequest data)
    {
        // Interlocked.Increment entrega un Id distinto a cada llamada, aunque sean simultáneas.
        var id = Interlocked.Increment(ref _lastId);
        var product = new Product(id, data.Name, data.Description, data.Price, data.Stock);
        _items[id] = product;
        return product;
    }
}
```

**El registro** (línea 39 de `Program.cs`):

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 37–40]

```csharp
builder.Services.AddControllers();
builder.Services.AddRouting(options => options.LowercaseUrls = true); // la cabecera Location sale como /api/products/4
builder.Services.AddSingleton<IProductRepository, InMemoryProductRepository>();
builder.Services.AddProblemDetails(); // cuerpo application/problem+json (RFC 9457) en errores
```

- La implementación usa `ConcurrentDictionary` porque ASP.NET Core atiende peticiones en paralelo y el repositorio es un singleton compartido (comentario del código; el almacén no es persistente).
- Los datos se pierden al reiniciar el proceso. Es intencional: el ejemplo es de aprendizaje.

**Error típico del principiante.** Registrar como singleton un servicio que guarda estado por petición. Aquí el estado es compartido a propósito y está protegido contra el acceso concurrente.

### 7.4 Los DTO y la validación automática

**Definiciones.**

- **DTO** (*Data Transfer Object*): clase o `record` que define la forma de los datos que viajan por HTTP. `ProductRequest` es lo que el cliente envía; `ProductResponse` es lo que el servidor devuelve.
- **Entidad**: la representación interna (`Product`). El ejemplo no la expone directamente.
- **`record`**: tipo de C# pensado para datos inmutables, con sintaxis posicional (`record R(int A, string B)`).
- **DataAnnotations**: atributos como `[Required]`, `[StringLength]`, `[Range]` que expresan reglas de validación sobre los datos.

**Por qué existe separar DTO y entidad.** Lo que se publica es un contrato con los clientes; la entidad puede cambiar sin romperlo. *Criterio de esta guía*.

**La entidad interna.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Models/Product.cs, l. 1–4]

```csharp
namespace RestApiJwt.Api.Models;

/// <summary>Entidad interna del recurso. No se expone directamente: la API publica ProductResponse.</summary>
public sealed record Product(int Id, string Name, string? Description, decimal Price, int Stock);
```

**Los DTO.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Models/ProductDtos.cs, l. 1–21]

```csharp
using System.ComponentModel.DataAnnotations;

namespace RestApiJwt.Api.Models;

/// <summary>
/// Datos de entrada para crear (POST) o reemplazar (PUT) un producto. Las reglas son atributos de DataAnnotations:
/// con [ApiController], si no se cumplen, el framework responde 400 solo, sin escribir un "if" en el controller.
/// Los atributos van directamente sobre los parámetros del record (SIN "property:"): MVC lanza InvalidOperationException
/// si encuentra validación sobre la propiedad de un record posicional (comprobado al ejecutar este ejemplo).
/// </summary>
public sealed record ProductRequest(
    [Required, StringLength(80, MinimumLength = 2)] string Name,
    [StringLength(300)] string? Description,
    [Range(0.01, 1_000_000)] decimal Price,
    [Range(0, 100_000)] int Stock);

/// <summary>Datos de salida: lo que el cliente ve.</summary>
public sealed record ProductResponse(int Id, string Name, string? Description, decimal Price, int Stock)
{
    public static ProductResponse From(Product p) => new(p.Id, p.Name, p.Description, p.Price, p.Stock);
}
```

**Validación automática.** Con `[ApiController]`, si el cuerpo no cumple las reglas, el framework responde 400 sin que la acción llegue a ejecutarse; el tipo de respuesta por defecto es `ValidationProblemDetails` (Microsoft, 2026d). Comprobado por ejecución con un cuerpo inválido (nombre demasiado corto, precio fuera de rango, stock negativo):

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 121–128]

```text
## ana crea con datos invalidos -> codigo real que genera el framework
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Name":["The field Name must be a string with a minimum length of 2 and a maximum length of 80."],"Price":["The field Price must be between 0,01 and 1000000."],"Stock":["The field Stock must be between 0 and 100000."]},"traceId":"00-37e569f8ae54ddfbda60d4a2d0859f6a-2d79bff4239a2351-00"}
```

- **Se obtuvo 400, no 422.** Es lo que genera el framework (captura 11); *Criterio de esta guía*: no conviene "corregirlo" a 422 sin una razón de contrato.
- **Hallazgo real al ejecutar (comentario de las líneas 8–9).** En un `record` posicional, los atributos de validación deben ir **sobre el parámetro**, no con `[property: ...]`; con `property:` MVC lanzó `InvalidOperationException` (respuesta 500) al ejecutar el ejemplo durante su construcción. Se registra como observación de esa ejecución; **no se reprodujo de nuevo** y no hay captura. En el servicio Auth sí se usa `[property:]`, porque allí la validación se hace manualmente con `Validator.TryValidateObject`.

**Error típico del principiante.** Exponer la entidad directamente y luego no poder cambiarla; o confiar en la validación del lado del cliente y no validar en el servidor. El servidor valida siempre.

### 7.5 Las cinco acciones, verbo por verbo

**Definición de los atributos de verbo.** `[HttpGet]`, `[HttpPost]`, `[HttpPut]`, `[HttpDelete]` asocian un método con un verbo HTTP y, opcionalmente, con un fragmento de ruta (`"{id:int}"`). `{id}` es un *parámetro de ruta*; `:int` es una *restricción* que limita el valor a un entero. **No verificado** en fuente leída aquí qué responde el servicio ante un `id` no numérico: no se capturó.

**Cómo se enlazan los parámetros.** Con `[ApiController]`, el framework infiere de dónde sale cada parámetro. Microsoft describe las reglas (Microsoft, 2026d):

| Parámetro | Origen inferido | En el ejemplo |
| --- | --- | --- |
| nombre que coincide con la plantilla de ruta | ruta (`[FromRoute]`) | `int id` |
| tipo complejo que no está en DI | cuerpo (`[FromBody]`) | `ProductRequest request` |
| `CancellationToken` y otros tipos especiales | excluidos de la inferencia de `[FromBody]` | `CancellationToken ct` |
| cualquier otro | cadena de consulta (`[FromQuery]`) | (ninguno) |

Una acción con más de un parámetro enlazado desde el cuerpo provoca una excepción (Microsoft, 2026d); por eso cada acción tiene a lo sumo un DTO de entrada.

**1. Listar (GET).**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs, l. 26–33]

```csharp
    /// <summary>Lista todos los productos. GET /api/products</summary>
    [HttpGet]
    [ProducesResponseType<IEnumerable<ProductResponse>>(StatusCodes.Status200OK)]
    public async Task<ActionResult<IEnumerable<ProductResponse>>> GetAll(CancellationToken ct)
    {
        var products = await repository.GetAllAsync(ct);
        return Ok(products.Select(ProductResponse.From));
    }
```

Transforma las entidades a DTO con `ProductResponse.From` antes de devolverlas; `Ok(...)` produce el 200.

**2. Consultar (GET por id).**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs, l. 35–44]

```csharp
    /// <summary>Consulta un producto. GET /api/products/{id}</summary>
    // Name = ... da un nombre a la ruta para que CreatedAtAction pueda construir la cabecera Location.
    [HttpGet("{id:int}", Name = nameof(GetById))]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status200OK)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<ActionResult<ProductResponse>> GetById(int id, CancellationToken ct)
    {
        var product = await repository.GetAsync(id, ct);
        return product is null ? NotFound() : ProductResponse.From(product);
    }
```

Si el producto no existe devuelve `NotFound()` (404); si existe, devuelve el DTO. La expresión mezcla ambos resultados y compiló como `ActionResult<ProductResponse>` (ver [7.6](#76-qué-devuelve-cada-acción-actionresult-códigos-y-problemdetails)). El comentario del código afirma que `Name = nameof(GetById)` es necesario para que `CreatedAtAction` construya `Location`; **esa afirmación no se verificó** (no se probó la acción sin `Name`), por lo que esta guía solo registra que el ejemplo funciona con ese `Name`, como muestra la cabecera `Location` capturada.

**3. Alta (POST).**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs, l. 46–57]

```csharp
    /// <summary>Alta. POST /api/products. Responde 201 Created con la cabecera Location.</summary>
    [HttpPost]
    [Authorize(Policy = Policies.ProductsWrite)] // escritura: exige rol Admin (si no, 403)
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status201Created)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
    public async Task<ActionResult<ProductResponse>> Create(ProductRequest request, CancellationToken ct)
    {
        var created = await repository.AddAsync(request, ct);
        var body = ProductResponse.From(created);
        return CreatedAtAction(nameof(GetById), new { id = body.Id }, body);
    }
```

- Exige la política `ProductsWrite` (rol Admin); sin ella, 403.
- `CreatedAtAction(nameof(GetById), new { id = body.Id }, body)` produce **201 Created** con la cabecera `Location` apuntando a la acción que consulta el recurso nuevo. Microsoft documenta que `CreatedAtAction` devuelve el código 201 (Microsoft, 2026d). Captura:

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 110–119]

```text
## ana (Admin) crea -> 201 con Location
HTTP/1.1 201 Created
Content-Type: application/json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Location: http://localhost:5102/api/products/4
Transfer-Encoding: chunked

{"id":4,"name":"Cable HDMI","description":"2 m","price":3.5,"stock":10}

```

- `Location` sale en minúsculas (`/api/products/4`) gracias a `AddRouting(options => options.LowercaseUrls = true)` (línea 38 de `Program.cs`).

**4. Modificar (PUT).**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs, l. 59–70]

```csharp
    /// <summary>Modificación completa (reemplazo). PUT /api/products/{id}</summary>
    [HttpPut("{id:int}")]
    [Authorize(Policy = Policies.ProductsWrite)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status200OK)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<ActionResult<ProductResponse>> Update(int id, ProductRequest request, CancellationToken ct)
    {
        var updated = await repository.UpdateAsync(id, request, ct);
        return updated is null ? NotFound() : ProductResponse.From(updated);
    }
```

`PUT` **reemplaza** el recurso completo con el cuerpo recibido (ver idempotencia en la [sección 1](#1-fundamentos-de-http-y-rest)). Si el producto no existe devuelve 404; si existe, devuelve el producto actualizado con 200.

**5. Baja (DELETE).**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs, l. 72–82]

```csharp
    /// <summary>Baja. DELETE /api/products/{id}. Responde 204 No Content (sin cuerpo).</summary>
    [HttpDelete("{id:int}")]
    [Authorize(Policy = Policies.ProductsWrite)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType(StatusCodes.Status204NoContent)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<IActionResult> Delete(int id, CancellationToken ct)
    {
        var deleted = await repository.DeleteAsync(id, ct);
        return deleted ? NoContent() : NotFound();
    }
```

Devuelve **204 No Content** (sin cuerpo) si borró y 404 si no existía. Comprobado por ejecución: el primer `DELETE` respondió 204 y el repetido, 404:

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 139–146]

```text
## PUT y DELETE
{"id":4,"name":"Cable HDMI 2.1","description":"3 m","price":4.9,"stock":8}
PUT status=200
HTTP/1.1 204 No Content
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel

DELETE repetido status=404
```

**Error típico del principiante.** Esperar que `DELETE` sea "idempotente" y devuelva siempre 204. En este ejemplo el segundo `DELETE` del mismo id responde 404; es una decisión de diseño del ejemplo, evidenciada en la captura. *Criterio de esta guía*: ambos diseños son defendibles, lo importante es documentar el elegido.

### 7.6 Qué devuelve cada acción: ActionResult, códigos y ProblemDetails

**Definiciones.**

- **`IActionResult`**: tipo de retorno que permite devolver "cualquier resultado HTTP" (`NoContent()`, `NotFound()`).
- **`ActionResult<T>`**: permite devolver *o bien* un `T` (que se serializa como 200) *o bien* un resultado de acción como `NotFound()`. Compilado y comprobado: `return product is null ? NotFound() : ProductResponse.From(product);` (línea 43 del controlador) devuelve 404 o 200 según el caso (capturas 11). El ejemplo también muestra `ActionResult<T>` con `Ok(...)` y `CreatedAtAction(...)`. Microsoft usa `ActionResult<Pet>` en su ejemplo de `Create` (Microsoft, 2026d).
- **ProblemDetails**: formato JSON estándar para describir errores de una API (`application/problem+json`), definido en RFC 9457 (la documentación de Microsoft enlaza RFC 9457 y también menciona RFC 7807). ASP.NET Core lo genera con `AddProblemDetails()`; para los controladores, MVC transforma un resultado de error (código 400 o superior) en un `ProblemDetails`, comportamiento activo por defecto (Microsoft, 2026i).
- **`ValidationProblemDetails`**: variante que añade el diccionario `errors` con los mensajes por campo, devuelta por la validación automática (Microsoft, 2026d).

**Por qué existe.** Un cliente necesita una forma uniforme de leer errores sin adivinar el formato. *Criterio de esta guía*: por eso los errores 401/403/404/500 del ejemplo comparten la misma forma (`type`, `title`, `status`, `traceId`).

**Ejemplo: un 404 con ProblemDetails (capturado).**

[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 130–137]

```text
## GET inexistente -> 404
HTTP/1.1 404 Not Found
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-fcd7d73d1a00887baff7c731d4ff7da6-c474b69d4f30446b-00"}
```

**Error típico del principiante.** Devolver `200` con un mensaje de error en el cuerpo, o devolver siempre `BadRequest()` ignorando el resto de códigos. *Criterio de esta guía*: el código de estado ya dice qué pasó; el cuerpo explica el detalle.

### 7.7 CancellationToken

**Definición.** `CancellationToken` es un objeto que avisa a una operación asíncrona que debe cancelarse, por ejemplo cuando el cliente cierra la conexión. Es el patrón estándar de .NET para cancelar trabajo cooperativamente.

**Cómo aparece en el ejemplo.** Cada acción recibe `CancellationToken ct` y lo pasa al repositorio (`repository.GetAllAsync(ct)`, etc.). El framework no intenta inferirlo como cuerpo: Microsoft lo cita entre los tipos especiales ignorados por la inferencia de `[FromBody]` (Microsoft, 2026d). **No verificado** en fuente leída aquí a qué evento exacto de la petición queda ligado.

**Honestidad sobre el ejemplo.** El repositorio en memoria **no usa** el token (los métodos de `InMemoryProductRepository` lo reciben y no lo consultan; ver [7.3](#73-la-inyección-de-dependencias-y-el-repositorio)). Se deja en la firma para que, al cambiar a una base de datos, el token ya viaje de punta a punta. *Criterio de esta guía*.

**Error típico del principiante.** Declarar el parámetro y no pasarlo a las llamadas internas: la cancelación existe en la firma pero no tiene efecto.

### 7.8 El controlador completo

La clase completa, tal como se compiló y ejecutó:

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Controllers/ProductsController.cs, l. 1–83]

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using RestApiJwt.Api.Models;
using RestApiJwt.Api.Services;

namespace RestApiJwt.Api.Controllers;

/// <summary>
/// ABM (alta, baja, modificación) más listado y consulta del recurso "products".
///
/// Conceptos que muestra esta clase:
/// - [ApiController]: activa comportamientos pensados para APIs (validación automática con 400, binding del
///   cuerpo desde JSON, respuestas de error como ProblemDetails).
/// - ControllerBase: clase base SIN soporte de vistas (a diferencia de Controller, que es para MVC con HTML).
/// - [Route("api/[controller]")]: [controller] se reemplaza por el nombre de la clase sin el sufijo
///   "Controller", o sea "api/products".
/// - [Authorize]: sin un token válido, toda acción responde 401. Se aplica a la clase entera.
/// - Constructor primario (C# 12): recibe el repositorio por inyección de dependencias.
/// </summary>
[ApiController]
[Route("api/[controller]")]
[Authorize] // lectura: cualquier usuario autenticado
[ProducesResponseType<ProblemDetails>(StatusCodes.Status401Unauthorized)] // documentado en OpenAPI para todas las acciones
public class ProductsController(IProductRepository repository) : ControllerBase
{
    /// <summary>Lista todos los productos. GET /api/products</summary>
    [HttpGet]
    [ProducesResponseType<IEnumerable<ProductResponse>>(StatusCodes.Status200OK)]
    public async Task<ActionResult<IEnumerable<ProductResponse>>> GetAll(CancellationToken ct)
    {
        var products = await repository.GetAllAsync(ct);
        return Ok(products.Select(ProductResponse.From));
    }

    /// <summary>Consulta un producto. GET /api/products/{id}</summary>
    // Name = ... da un nombre a la ruta para que CreatedAtAction pueda construir la cabecera Location.
    [HttpGet("{id:int}", Name = nameof(GetById))]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status200OK)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<ActionResult<ProductResponse>> GetById(int id, CancellationToken ct)
    {
        var product = await repository.GetAsync(id, ct);
        return product is null ? NotFound() : ProductResponse.From(product);
    }

    /// <summary>Alta. POST /api/products. Responde 201 Created con la cabecera Location.</summary>
    [HttpPost]
    [Authorize(Policy = Policies.ProductsWrite)] // escritura: exige rol Admin (si no, 403)
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status201Created)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
    public async Task<ActionResult<ProductResponse>> Create(ProductRequest request, CancellationToken ct)
    {
        var created = await repository.AddAsync(request, ct);
        var body = ProductResponse.From(created);
        return CreatedAtAction(nameof(GetById), new { id = body.Id }, body);
    }

    /// <summary>Modificación completa (reemplazo). PUT /api/products/{id}</summary>
    [HttpPut("{id:int}")]
    [Authorize(Policy = Policies.ProductsWrite)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status200OK)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<ActionResult<ProductResponse>> Update(int id, ProductRequest request, CancellationToken ct)
    {
        var updated = await repository.UpdateAsync(id, request, ct);
        return updated is null ? NotFound() : ProductResponse.From(updated);
    }

    /// <summary>Baja. DELETE /api/products/{id}. Responde 204 No Content (sin cuerpo).</summary>
    [HttpDelete("{id:int}")]
    [Authorize(Policy = Policies.ProductsWrite)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType(StatusCodes.Status204NoContent)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<IActionResult> Delete(int id, CancellationToken ct)
    {
        var deleted = await repository.DeleteAsync(id, ct);
        return deleted ? NoContent() : NotFound();
    }
}
```

### Puntos clave

- Un controlador de API deriva de `ControllerBase` y lleva `[ApiController]` y una ruta por atributo (`[Route("api/[controller]")]`).
- `[ApiController]` valida el cuerpo y responde 400 con `ValidationProblemDetails` sin código adicional; el ejemplo lo comprobó (400, no 422).
- Cada verbo se asigna a una acción: GET lista/consulta, POST crea (201 + `Location`), PUT reemplaza (200), DELETE borra (204); lo inexistente devuelve 404.
- `[Authorize]` en la clase da lectura a todo usuario autenticado; la política `ProductsWrite` restringe las tres acciones de escritura a Admin.
- Los DTO (`ProductRequest`, `ProductResponse`) separan el contrato público de la entidad interna; los atributos de validación van sobre los parámetros del `record`.
- El controlador solo traduce entre HTTP y el repositorio, que se inyecta por constructor.

---

## 8. Documentar la API: OpenAPI nativo y Scalar

**Qué se aprende.** Qué es OpenAPI y para qué sirve, cómo genera .NET 10 el documento con `Microsoft.AspNetCore.OpenApi` (`AddOpenApi`, `MapOpenApi`), cómo se agrega el esquema Bearer con un *transformer*, cómo Scalar muestra ese documento como una interfaz web y cómo probar la API con un token desde ella.

**Qué se necesita.** El servicio REST de la [sección 6](#6-el-servicio-rest-autenticación-jwt-bearer) y el controlador de la [sección 7](#7-el-controlador-del-abm) funcionando, y un token obtenido del servicio Auth ([sección 5](#5-el-servicio-de-autenticación-restapijwtauth)).

**Contenido de la sección**

- [8.1 Qué es OpenAPI y por qué documentar así](#81-qué-es-openapi-y-por-qué-documentar-así)
- [8.2 El OpenAPI nativo de .NET 10: AddOpenApi y MapOpenApi](#82-el-openapi-nativo-de-net-10-addopenapi-y-mapopenapi)
- [8.3 El transformer del esquema Bearer](#83-el-transformer-del-esquema-bearer)
- [8.4 Qué contiene el documento generado](#84-qué-contiene-el-documento-generado)
- [8.5 Scalar: la interfaz sobre el documento](#85-scalar-la-interfaz-sobre-el-documento)
- [8.6 Cómo probar con un token desde Scalar](#86-cómo-probar-con-un-token-desde-scalar)
- [8.7 Qué cambió respecto de .NET 8 y 9](#87-qué-cambió-respecto-de-net-8-y-9)

### 8.1 Qué es OpenAPI y por qué documentar así

**Definiciones.**

- **OpenAPI**: estándar independiente del lenguaje para describir APIs HTTP en un documento (JSON o YAML). Describe rutas, operaciones, parámetros, cuerpos y respuestas. Microsoft lo define como "un estándar agnóstico del lenguaje de programación para documentar APIs HTTP" y lo organiza en tres aspectos: generar la información de los *endpoints*, reunirla en el formato del esquema OpenAPI y exponerla como interfaz visual o archivo serializado (Microsoft, 2026e).
- **Operación**: combinación de ruta y verbo (por ejemplo `GET /api/products/{id}`). El documento OpenAPI agrupa las operaciones por ruta (Microsoft, 2026e).
- **Esquema de seguridad** (*security scheme*): sección del documento que declara cómo se autentica la API (aquí, HTTP Bearer con JWT).
- **Scalar**: interfaz web de código abierto que lee un documento OpenAPI y lo presenta como referencia navegable, con un cliente integrado para probar las llamadas. El paquete `Scalar.AspNetCore` la integra en ASP.NET Core (Scalar, 2026).

**Por qué existe.** Un documento legible por máquinas permite generar documentación, clientes y pruebas sin leer el código. *Criterio de esta guía*: documentar la API desde el mismo código evita que la documentación y la implementación se separen.

**Error típico del principiante.** Escribir la documentación a mano en un archivo aparte y olvidarse de actualizarla. Aquí se genera a partir de los atributos del controlador.

### 8.2 El OpenAPI nativo de .NET 10: AddOpenApi y MapOpenApi

**Definición.** ASP.NET Core ofrece soporte propio para generar documentos OpenAPI en aplicaciones con controladores y con Minimal APIs, mediante el paquete `Microsoft.AspNetCore.OpenApi` (Microsoft, 2026e). Dos llamadas bastan (Microsoft, 2026e):

- `AddOpenApi` registra en el contenedor de DI los servicios de generación.
- `MapOpenApi` agrega un *endpoint* que sirve el documento serializado en JSON. Microsoft indica que esa ruta se restringe al entorno `Development` en la plantilla para reducir el riesgo de exponer información sensible.

**Ruta por defecto.** `MapOpenApi` expone el documento en `/openapi/{documentName}.json` (Microsoft, 2026g); el documento por defecto se llama `v1`, de modo que la ruta del ejemplo es `/openapi/v1.json` (capturado: HTTP 200, `application/json`).

**Por qué no Swashbuckle.** *Criterio de esta guía*: la plantilla de ASP.NET Core 10 genera el proyecto con `Microsoft.AspNetCore.OpenApi` (la plantilla `webapi` del SDK 10.0.403 referenciaba la versión 10.0.14, ver capturas 01); por eso la guía enseña el paquete nativo. No se verificó el estado de Swashbuckle ni se compara.

**Cómo queda en el ejemplo** (registro y mapeo):

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 42–43]

```csharp
// ---- OpenAPI nativo de .NET 10 + transformer que agrega el esquema Bearer ----
builder.Services.AddOpenApi(options => options.AddDocumentTransformer<BearerSecurityTransformer>());
```

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Program.cs, l. 56–64]

```csharp
// OpenAPI y Scalar solo en Development (como hace la plantilla). Documento: /openapi/v1.json
if (app.Environment.IsDevelopment())
{
    app.MapOpenApi().AllowAnonymous();
    // Interfaz Scalar en /scalar (ver evidencia para la ruta real). Preselecciona el esquema Bearer.
    app.MapScalarApiReference(options => options
        .WithTitle("RestApiJwt.Api")
        .AddPreferredSecuritySchemes(BearerSecurityTransformer.SchemeName));
}
```

- `AddOpenApi(options => options.AddDocumentTransformer<BearerSecurityTransformer>())` registra el generador y el *transformer* de [8.3](#83-el-transformer-del-esquema-bearer).
- El bloque `if (app.Environment.IsDevelopment())` limita OpenAPI y Scalar al desarrollo, como hace la plantilla (Microsoft, 2026e).
- `MapOpenApi().AllowAnonymous()`: *Criterio de esta guía*: marca el endpoint como público de forma explícita, por si más adelante se agrega un `FallbackPolicy` que exija autenticación ([6.6](#66-proteger-acciones-authorize-roles-y-políticas)). Hoy no cambia el resultado, porque el ejemplo no tiene `FallbackPolicy`.
- `MapScalarApiReference` se explica en [8.5](#85-scalar-la-interfaz-sobre-el-documento).

**Error típico del principiante.** Desplegar a producción con OpenAPI y Scalar abiertos sin querer. En el ejemplo quedan solo en `Development`; en `launchSettings.json` el perfil `http` fija `ASPNETCORE_ENVIRONMENT=Development`. Fuera de ese entorno, *Criterio de esta guía*, no se exponen; **no se probó** arrancar el servicio en `Production`.

### 8.3 El transformer del esquema Bearer

**Definiciones.**

- **Transformer**: extensión que modifica el documento OpenAPI durante su generación. Microsoft distingue tres tipos: de *documento* (acceso a todo el documento), de *operación* (cada combinación ruta+verbo) y de *esquema* (cada esquema de datos) (Microsoft, 2026f).
- **`IOpenApiDocumentTransformer`**: interfaz del transformer de documento; se registra con `AddDocumentTransformer<T>()` sobre `OpenApiOptions` (Microsoft, 2026f). Los transformers de documento se ejecutan al final, cuando ya están todas las operaciones y esquemas (Microsoft, 2026f).

**Por qué hace falta.** El generador describe rutas y modelos, pero no sabe, por sí solo, que la API exige un token Bearer. Sin el esquema de seguridad en el documento, Scalar no mostraría dónde pegar el token. Microsoft presenta el mismo patrón: un transformer que agrega un esquema `Bearer` de tipo `Http` y `Scheme = "bearer"` (Microsoft, 2026f).

**Código completo.**

[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/OpenApi/BearerSecurityTransformer.cs, l. 1–36]

```csharp
using Microsoft.AspNetCore.OpenApi;
using Microsoft.OpenApi;

namespace RestApiJwt.Api.OpenApi;

/// <summary>
/// Agrega al documento OpenAPI el esquema de seguridad "Bearer" (HTTP, JWT) y lo declara como requisito global.
/// Gracias a eso Scalar muestra el campo para pegar el token y lo envía en la cabecera Authorization.
/// Tipos de Microsoft.OpenApi 2.x (los de .NET 10): los esquemas se referencian con OpenApiSecuritySchemeReference.
/// </summary>
internal sealed class BearerSecurityTransformer : IOpenApiDocumentTransformer
{
    public const string SchemeName = "Bearer";

    public Task TransformAsync(OpenApiDocument document, OpenApiDocumentTransformerContext context, CancellationToken ct)
    {
        document.Components ??= new OpenApiComponents();
        document.Components.SecuritySchemes ??= new Dictionary<string, IOpenApiSecurityScheme>();
        document.Components.SecuritySchemes[SchemeName] = new OpenApiSecurityScheme
        {
            Type = SecuritySchemeType.Http,
            Scheme = "bearer",       // en minúsculas, como lo registra IANA
            BearerFormat = "JWT",    // solo informativo
            Description = "Pegar el access token emitido por RestApiJwt.Auth (sin el prefijo 'Bearer ').",
        };

        // Requisito de seguridad global: todas las operaciones aparecen protegidas con Bearer.
        document.Security ??= [];
        document.Security.Add(new OpenApiSecurityRequirement
        {
            [new OpenApiSecuritySchemeReference(SchemeName, document)] = [],
        });

        return Task.CompletedTask;
    }
}
```

Qué hace, línea por línea:

1. **Líneas 17–25.** Crea (si no existen) los `Components` del documento y registra bajo el nombre `Bearer` un `OpenApiSecurityScheme` de tipo HTTP, esquema `bearer`, formato informativo `JWT`. Microsoft usa la misma combinación (`Type = Http`, `Scheme = "bearer"`) en su ejemplo (Microsoft, 2026f). El comentario del código indica que `bearer` va en minúsculas "como lo registra IANA"; **esa referencia a IANA no se verificó**.
2. **Líneas 27–32.** Agrega un requisito de seguridad **global** que referencia el esquema con `OpenApiSecuritySchemeReference`. Microsoft muestra esta referencia en su ejemplo, aplicada a cada operación (Microsoft, 2026f); el ejemplo la aplica al documento entero (`document.Security`). *Criterio de esta guía*: el requisito global es más corto; con él todas las operaciones aparecen protegidas, incluso las que son anónimas, y si hubiera endpoints públicos habría que excluirlos. Microsoft propone, para ese caso, un transformer de *operación* que omita las acciones con `[AllowAnonymous]` (Microsoft, 2026f); el ejemplo no lo necesita porque todas sus acciones son protegidas.

**Error típico del principiante.** Copiar un transformer de una guía de .NET 8 o 9 (con `OpenApiSecurityScheme { Reference = new OpenApiReference ... }` y `using Microsoft.OpenApi.Models`) y obtener errores de compilación en .NET 10 (ver [8.7](#87-qué-cambió-respecto-de-net-8-y-9)).

### 8.4 Qué contiene el documento generado

**Definición.** El documento OpenAPI de .NET 10 es la serialización de la descripción de la API. Desde .NET 10, la versión por defecto de los documentos generados es 3.1 (Microsoft, 2026j).

**Ejemplo (capturado).** Extractos del `GET /openapi/v1.json` del ejemplo (generados con `jq`):

[Capturado: Ejemplos/RestApiJwt/capturas/13-openapi-scalar.txt, l. 1–31]

```text
# 2026-11-24T15:21:49-03:00  SDK 10.0.403
$ curl -s http://localhost:5102/openapi/v1.json | jq (extractos)
{
  "openapi": "3.1.1",
  "info": {
    "title": "RestApiJwt.Api | v1",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "http://localhost:5102/"
    }
  ],
  "paths": [
    "/api/products",
    "/api/products/{id}"
  ],
  "components_securitySchemes": {
    "Bearer": {
      "type": "http",
      "description": "Pegar el access token emitido por RestApiJwt.Auth (sin el prefijo 'Bearer ').",
      "scheme": "bearer",
      "bearerFormat": "JWT"
    }
  },
  "security": [
    {
      "Bearer": []
    }
  ]
}
```

Se observa:

- `openapi: 3.1.1`, coherente con lo que indica Microsoft para .NET 10.
- `paths` con las dos rutas del controlador.
- `components.securitySchemes.Bearer` con tipo `http`, esquema `bearer` y formato `JWT`: es lo que agregó el transformer.
- `security: [{ "Bearer": [] }]`: el requisito global.

**Respuestas declaradas por operación.** Los atributos `[ProducesResponseType]` del controlador ([7.2](#72-la-cabecera-de-la-clase-controllerbase-apicontroller-route-y-authorize)) alimentan esta lista. Microsoft indica que los tipos de respuesta se pueden declarar con el atributo `ProducesResponseType` (Microsoft, 2026g).

[Capturado: Ejemplos/RestApiJwt/capturas/13-openapi-scalar.txt, l. 33–38]

```text
$ respuestas declaradas por operacion
["/api/products","get",["200","401"]]
["/api/products","post",["201","400","401","403"]]
["/api/products/{id}","get",["200","401","404"]]
["/api/products/{id}","put",["200","400","401","403","404"]]
["/api/products/{id}","delete",["204","401","403","404"]]
```

Coinciden con la tabla de [7.1](#71-qué-es-un-abm-y-qué-es-un-controlador). El 401 y el 403 aparecen porque se declaran explícitamente; sin los atributos, el generador no los deduce (comportamiento descrito por Microsoft para `Produces`/`ProducesResponseType`; **no se probó** quitarlos).

**Error típico del principiante.** Creer que el documento "sabe" qué respuestas devuelve el código. Solo conoce lo que los atributos y los tipos de retorno declaran.

### 8.5 Scalar: la interfaz sobre el documento

**Definición.** `MapScalarApiReference` es el método de extensión del paquete `Scalar.AspNetCore` que agrega el endpoint de la interfaz. Se instala con `dotnet add package Scalar.AspNetCore` y se importa con `using Scalar.AspNetCore;` (Scalar, 2026). Scalar lee el documento que expone `MapOpenApi`; según su documentación, el uso típico es llamar a `AddOpenApi()` y, dentro de un bloque `Development`, a `MapOpenApi()` seguido de `MapScalarApiReference()` (Scalar, 2026).

**Por qué existe.** El JSON de OpenAPI es para máquinas; Scalar lo muestra como página navegable con un cliente HTTP integrado, para que un desarrollador pruebe la API sin escribir `curl`.

**Rutas (documentación XML del paquete 2.18.0 y capturas).**

- `MapScalarApiReference()` usa el prefijo por defecto `"/scalar"`; la ruta `/scalar` redirige a `/scalar/`, y se puede indicar el nombre del documento como parámetro de ruta (por ejemplo `/scalar/v1`) (documentación XML del paquete `Scalar.AspNetCore` 2.18.0).
- Capturado por ejecución:

[Capturado: Ejemplos/RestApiJwt/capturas/13-openapi-scalar.txt, l. 40–44]

```text
$ curl http://localhost:5102/scalar  /scalar/v1  /scalar/scalar.js  /openapi/v1.json
scalar -> 302  redirect=http://localhost:5102/scalar/
scalar/v1 -> 200 text/html redirect=
scalar/scalar.js -> 200 text/javascript redirect=
openapi/v1.json -> 200 application/json;charset=utf-8 redirect=
```

- En el ejemplo, la URL de trabajo es `http://localhost:5102/scalar/v1`. Los recursos (`scalar.js`) se sirven desde el propio paquete: la captura muestra `scalar/scalar.js -> 200`.

**Opciones usadas en el ejemplo.**

- `WithTitle("RestApiJwt.Api")`: título de la página (documentación XML del paquete 2.18.0 lista el método `WithTitle`; la captura muestra el título de la página).
- `AddPreferredSecuritySchemes("Bearer")`: según la documentación XML, "controla uno o más esquemas de seguridad preferidos para la autenticación". En el ejemplo se le pasa el nombre del esquema que registró el transformer (`BearerSecurityTransformer.SchemeName`). La inicialización observada contiene `"authentication":{"preferredSecurityScheme":["Bearer"]}` (captura 13).

**Verificación visual.** En un Chrome real la página `/scalar/v1` cargó con título "RestApiJwt.Api", listó las cinco operaciones (GET/POST `/api/products`, GET/PUT/DELETE `/api/products/{id}`), mostró la sección "Authentication: Required" con el campo "Bearer Token", y descargó `GET /openapi/v1.json` con 200 (capturas 13 y `14-scalar.png`):

[Capturado: Ejemplos/RestApiJwt/capturas/13-openapi-scalar.txt, l. 51–56]

```text
# Comprobacion en navegador real (Chrome, via herramienta de automatizacion) de http://localhost:5102/scalar/v1
- La pagina cargo (titulo "RestApiJwt.Api"); la unica peticion fetch fue GET /openapi/v1.json [200].
- Menu: GET/POST /api/products, GET/PUT/DELETE /api/products/{id}.
- Seccion "Authentication: Required" con la descripcion del esquema y el campo "Bearer Token" (donde se pega el JWT);
  el ejemplo curl generado por Scalar usa "Authorization: Bearer YOUR_SECRET_TOKEN".
- Captura de pantalla: capturas/14-scalar.png
```

**Advertencia de Scalar sobre producción.** La documentación de Scalar indica que sus ejemplos activan la interfaz solo en `Development` y que las credenciales de autenticación *prefijadas* son visibles en el navegador y "nunca" deben usarse en producción (Scalar, 2026). El ejemplo no prefija ningún token.

**Error típico del principiante.** Abrir `/scalar` y ver una página en blanco porque se llamó a `MapScalarApiReference` sin `MapOpenApi` (no hay documento que leer) o porque el entorno no es `Development`. Las dos condiciones se deducen del diseño descrito arriba; **no se reprodujo** el síntoma.

### 8.6 Cómo probar con un token desde Scalar

**Procedimiento.** Con los dos servicios en marcha (Auth en 5101, Api en 5102; comandos en la [sección 10](#10-ejecutar-y-comprobar)):

1. Obtener un token del Auth. Comando de la captura 11 (usuario de demostración, solo desarrollo):

   [Fragmento ilustrativo: comando tomado de la captura 11, con la contraseña de demostración del ejemplo]

   ```bash
   curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{"username":"ana","password":"Ana-solo-desarrollo-1"}'
   ```

2. Copiar el valor de `accessToken` (solo el token).
3. Abrir `http://localhost:5102/scalar/v1`, entrar en la sección de autenticación y pegar el token en el campo **Bearer Token**. La descripción del esquema en el ejemplo dice "Pegar el access token emitido por RestApiJwt.Auth (sin el prefijo 'Bearer ')".
4. Ejecutar una operación (`GET /api/products`). Scalar envía `Authorization: Bearer <token>`; el ejemplo `curl` que genera usa `Authorization: Bearer YOUR_SECRET_TOKEN` (captura 13).

**Tiempo.** Con los valores de demostración, el access token vive 20 segundos (más 5 s de tolerancia): pasado ese tiempo, la API responde 401 (ver [6.7](#67-qué-responde-401-y-qué-responde-403-y-por-qué)). Hay que pedir otro token y volver a pegarlo. *Criterio de esta guía*: la vida corta es deliberada para mostrar el vencimiento; en un servicio real sería mayor.

**Qué se esperaría ver:** con `ana` (Admin), las cinco operaciones; con `luis` (Reader), las lecturas con 200 y las escrituras con 403 (comprobado con `curl`, captura 11). **No se ejecutó** el cliente integrado de Scalar con cada rol: lo que se verificó en navegador fue la presencia del campo Bearer Token y la carga del documento.

**Error típico del principiante.** Pegar el token con el prefijo `Bearer ` incluido; el ejemplo indica pegar el token sin el prefijo (descripción del esquema en `BearerSecurityTransformer.cs` l. 24), y el `curl` que genera Scalar muestra `Bearer ...` (captura 13). **No verificado:** que el campo de Scalar anteponga el prefijo por sí mismo; no se probó con un token real. Y olvidar que el token venció: el síntoma es un 401 con `error="invalid_token"`.

### 8.7 Qué cambió respecto de .NET 8 y 9

Solo se listan cambios con fuente.

| Tema | .NET 9 (y anteriores) | .NET 10 | Fuente |
| --- | --- | --- | --- |
| Versión de OpenAPI por defecto | no verificada | 3.1 | Microsoft (2026j) |
| Biblioteca subyacente | versión mayor anterior (no verificado cuál) | Microsoft.OpenApi 2.0 (GA) | Microsoft (2026j) |
| Espacio de nombres de los tipos | `Microsoft.OpenApi.Models` | `Microsoft.OpenApi` | ejemplos de Microsoft (2026f) para cada moniker; compilado en el ejemplo |
| Referencia a un esquema de seguridad | `new OpenApiSecurityScheme { Reference = new OpenApiReference { Id = "Bearer", Type = ReferenceType.SecurityScheme } }` | `new OpenApiSecuritySchemeReference("Bearer", document)` | Microsoft (2026f) |
| Diccionario de esquemas de seguridad | `Dictionary<string, OpenApiSecurityScheme>` | `Dictionary<string, IOpenApiSecurityScheme>` | Microsoft (2026f) |
| Nulabilidad en el esquema | `nullable: true` | se evalúa `JsonSchemaType.Null` en `OpenApiSchema.Type` | Microsoft (2026j) |
| `OpenApiAny` | existía | eliminado a favor de `JsonNode` | Microsoft (2026j) |

Microsoft advierte que los cambios incompatibles pueden afectar a las aplicaciones con transformers de documento, operación o esquema, incluso cuando se configura la versión 3.0 (Microsoft, 2026j). El ejemplo compiló con `Microsoft.OpenApi` 2.12.2, la versión que resolvió NuGet.

**Lo que no se verificó:** la lista de cambios de .NET 10 se limita a lo leído en las páginas citadas; no se revisó el historial completo de `Microsoft.OpenApi`.

### Puntos clave

- OpenAPI es el contrato legible por máquinas de la API; en .NET 10 se genera con el paquete nativo `Microsoft.AspNetCore.OpenApi`: `AddOpenApi()` y `MapOpenApi()` (ruta `/openapi/v1.json`).
- Los atributos `[ProducesResponseType]` del controlador son los que declaran las respuestas (200, 201, 204, 400, 401, 403, 404) en el documento.
- Un *document transformer* agrega el esquema `Bearer` (HTTP, `bearer`, JWT) y el requisito de seguridad global; así Scalar ofrece el campo para pegar el token.
- Scalar (`Scalar.AspNetCore` 2.18.0) se mapea con `MapScalarApiReference`; la página de trabajo del ejemplo es `/scalar/v1`.
- OpenAPI y Scalar se exponen solo en `Development`; no deben quedar abiertos en producción.
- .NET 10 usa OpenAPI 3.1 y Microsoft.OpenApi 2.x: los transformers de ejemplos antiguos requieren ajustes.

## 9. El cliente de consola: token, vencimiento y renovación

**Qué se aprende.** Cómo un programa cliente obtiene un token, lo adjunta a cada petición, detecta que está por vencer (o que ya venció) y lo renueva sin que el resto del programa se entere. Se explican `IHttpClientFactory`, `DelegatingHandler`, un almacén de tokens con exclusión mutua, el margen de seguridad, la renovación proactiva y la reactiva, y la vuelta al inicio de sesión cuando el refresh token ya no sirve.

**Qué se necesita.** Conocer C# básico (`async`/`await`, clases, inyección de dependencias a nivel de constructor) y haber leído, o aceptar como hecho, que el servicio de autenticación entrega un par *access token* / *refresh token* (definidos en 9.1; el detalle del servicio está en la [sección 5](#5-el-servicio-de-autenticación-restapijwtauth) y el de los tokens en la [sección 2](#2-autenticación-autorización-y-tokens)).

### 9.1 El problema: un token que caduca

Un **access token** es la credencial de corta vida que el cliente presenta en cada petición a la API, en la cabecera `Authorization: Bearer <token>`. Un **refresh token** es una segunda credencial, de vida más larga y de un solo uso en este ejemplo, que sirve únicamente para pedir un access token nuevo sin volver a enviar usuario y clave. El instante en que el access token deja de valer es su **vencimiento** (claim `exp`).

Los tokens existen con vencimiento corto por una razón de seguridad: si se filtra un access token, el daño queda acotado en el tiempo. El RFC 9700 describe que los refresh tokens permiten emitir access tokens de vida corta, lo que limita el impacto de una fuga de access token (IETF, 2025, sección 4.14). La consecuencia práctica es que **todo cliente debe saber qué hacer cuando el token caduca**. Este ejemplo resuelve cuatro situaciones:

| Situación | Cómo se detecta | Qué hace el cliente | Nombre |
|---|---|---|---|
| No hay token todavía | El almacén está vacío | Inicia sesión con usuario y clave | Login inicial |
| El token está por vencer | La hora local alcanza `vencimiento - margen` | Pide uno nuevo con el refresh token **antes** de enviar la petición | Renovación **proactiva** |
| La API rechazó el token | Respuesta HTTP 401 | Pide uno nuevo y **reintenta una sola vez** la petición | Renovación **reactiva** |
| El refresh token fue rechazado o venció | El Auth responde 401 a `/auth/refresh`, o la hora local superó su vencimiento | Vuelve a iniciar sesión con usuario y clave | Re-login |

*Error típico del principiante:* pedir un token nuevo en cada llamada (carga innecesaria al servicio de autenticación) o, al revés, guardar el primer token y no volver a mirarlo hasta que la API responda 401 sin saber qué hacer.

### 9.2 Las piezas del cliente

El cliente es un proyecto de consola (`RestApiJwt.Client`) con seis archivos fuente. Cada uno tiene una única responsabilidad:

| Archivo | Responsabilidad |
|---|---|
| `ClientOptions.cs` | Configuración tipada: URLs, credenciales de demostración y margen de seguridad |
| `Auth/TokenModels.cs` | Los registros (`record`) que viajan hacia y desde el Auth, y `TokenSet`, los tokens vigentes con sus instantes de vencimiento |
| `Auth/TokenProvider.cs` | **Almacén y política**: guarda los tokens y decide cuándo pedir, renovar o iniciar sesión |
| `Auth/BearerTokenHandler.cs` | **Eslabón** de la cadena de `HttpClient`: agrega la cabecera y reintenta tras un 401 |
| `Api/ProductsApiClient.cs` | Cliente tipado del ABM; no sabe nada de tokens |
| `Program.cs` | Registro de servicios y guion de demostración |

Todo el cliente se apoya en `Microsoft.Extensions.Hosting` y `Microsoft.Extensions.Http`, que son los dos paquetes que declara su proyecto:

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/RestApiJwt.Client.csproj, l. 1–17]*

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="Microsoft.Extensions.Hosting" />
    <PackageReference Include="Microsoft.Extensions.Http" />
  </ItemGroup>

  <ItemGroup>
    <!-- appsettings.json debe copiarse junto al ejecutable. -->
    <Content Include="appsettings.json" CopyToOutputDirectory="PreserveNewest" />
  </ItemGroup>

</Project>
```

Las versiones no aparecen en el `.csproj` porque se fijan de forma central (ver [sección 4](#4-la-solución-y-los-proyectos-en-net-10)); el Anexo B las lista.

### 9.3 Configuración y modelos

La configuración se lee de la sección `Client` de `appsettings.json` y se enlaza a una clase de opciones. `IOptions<T>` es la forma estándar de .NET de recibir configuración tipada por inyección de dependencias.

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/ClientOptions.cs, l. 1–20]*

```csharp
namespace RestApiJwt.Client;

/// <summary>Configuración del cliente (sección "Client" de appsettings.json).</summary>
public sealed class ClientOptions
{
    public const string SectionName = "Client";

    public string AuthBaseUrl { get; init; } = "";
    public string ApiBaseUrl { get; init; } = "";

    /// <summary>Credenciales de DEMO (solo desarrollo). Una app real las pide al usuario o las toma de un almacén seguro.</summary>
    public string Username { get; init; } = "";
    public string Password { get; init; } = "";

    /// <summary>
    /// Margen de seguridad: el token se considera vencido este número de segundos ANTES de su vencimiento real,
    /// para no enviar una petición con un token que caducará en vuelo.
    /// </summary>
    public int ExpirySkewSeconds { get; init; } = 5;
}
```

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/appsettings.json, l. 1–16]*

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "System.Net.Http.HttpClient": "Warning",
      "Microsoft.Extensions.Http": "Warning"
    }
  },
  "Client": {
    "AuthBaseUrl": "http://localhost:5101",
    "ApiBaseUrl": "http://localhost:5102",
    "Username": "ana",
    "Password": "Ana-solo-desarrollo-1",
    "ExpirySkewSeconds": 5
  }
}
```

**Aviso (solo desarrollo).** El usuario y la clave de `appsettings.json` son datos de demostración del ejemplo. Una aplicación real pide las credenciales al usuario o las toma de un almacén seguro; la propia clase lo indica en el comentario de `Username` y `Password`.

Los modelos son registros inmutables. `TokenResponse` refleja el JSON que devuelve el Auth; `TokenSet` es lo que el cliente conserva, con los vencimientos ya convertidos a un instante absoluto en UTC:

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/Auth/TokenModels.cs, l. 1–10]*

```csharp
namespace RestApiJwt.Client.Auth;

// Copias de los DTOs del servicio Auth. En un proyecto real podrían compartirse o generarse desde OpenAPI;
// aquí se duplican para que los tres proyectos sean independientes.
public sealed record LoginRequest(string Username, string Password);
public sealed record RefreshRequest(string RefreshToken);
public sealed record TokenResponse(string AccessToken, string RefreshToken, string TokenType, int ExpiresIn, int RefreshExpiresIn);

/// <summary>Tokens vigentes en el cliente, con el instante (UTC) en que vencen.</summary>
public sealed record TokenSet(string AccessToken, string RefreshToken, DateTimeOffset AccessExpiresAt, DateTimeOffset RefreshExpiresAt);
```

El Auth entrega los vencimientos como **segundos relativos** (`expiresIn`, `refreshExpiresIn`; ver el JSON de ejemplo en la [sección 10](#103-obtener-un-token)). El cliente suma esos segundos a su propio reloj. Así no depende de que su reloj y el del servidor coincidan: el comentario del código lo señala en `ToSet` (`TokenProvider.cs`, l. 148–150).

*Error típico:* leer el claim `exp` del JWT en el cliente para decidir cuándo renovar. Funciona, pero acopla al cliente con el formato interno del token, que para el cliente debería ser opaco (**Criterio de esta guía**).

### 9.4 Registro con `IHttpClientFactory`

`HttpClient` es la clase de .NET para enviar peticiones HTTP. **`IHttpClientFactory`** es una fábrica que crea instancias de `HttpClient`, administra el ciclo de vida de los manejadores subyacentes y permite definir **clientes con nombre** (se piden por una cadena) y **clientes tipados** (una clase que recibe un `HttpClient` en su constructor). Según la documentación de Microsoft, la fábrica ofrece, entre otras cosas, un lugar central para nombrar y configurar clientes lógicos, el concepto de *middleware* saliente mediante *delegating handlers* y la administración del caché y la vida de los `HttpClientHandler` (Microsoft, 2026p). Esa misma página indica que cada llamada a `CreateClient` devuelve una instancia nueva de `HttpClient` y que los clientes creados por la fábrica están pensados para ser de vida corta (Microsoft, 2026p).

El ejemplo registra dos clientes:

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/Program.cs, l. 14–33]*

```csharp
// ContentRootPath = carpeta del ejecutable: así appsettings.json se encuentra aunque se lance desde otra carpeta.
var builder = Host.CreateApplicationBuilder(new HostApplicationBuilderSettings { Args = args, ContentRootPath = AppContext.BaseDirectory });

builder.Logging.AddSimpleConsole(o => { o.SingleLine = true; o.TimestampFormat = "HH:mm:ss "; });

builder.Services.Configure<ClientOptions>(builder.Configuration.GetSection(ClientOptions.SectionName));

builder.Services.AddSingleton(TimeProvider.System);
builder.Services.AddSingleton<TokenProvider>();
builder.Services.AddTransient<BearerTokenHandler>();

// HttpClientFactory: crea y recicla HttpClient correctamente (no se hace "new HttpClient()" por llamada).
// Cliente 1, "auth": habla con el Auth; SIN handler de Bearer (si lo tuviera, pedir un token requeriría un token).
builder.Services.AddHttpClient(TokenProvider.AuthClientName, (sp, http) =>
    http.BaseAddress = new Uri(sp.GetRequiredService<IOptions<ClientOptions>>().Value.AuthBaseUrl));

// Cliente 2, tipado: habla con la Api; CON el handler que agrega el token y reintenta tras un 401.
builder.Services.AddHttpClient<ProductsApiClient>((sp, http) =>
        http.BaseAddress = new Uri(sp.GetRequiredService<IOptions<ClientOptions>>().Value.ApiBaseUrl))
    .AddHttpMessageHandler<BearerTokenHandler>();
```

Qué hace cada pieza y por qué:

- **`AddSingleton(TimeProvider.System)`** (l. 21). `TimeProvider` es una abstracción de la hora actual; `TimeProvider.System` es la implementación real. Con ella el código es predecible y comprobable en pruebas, porque en una prueba se puede sustituir por un reloj controlado (Microsoft, 2026q). La documentación menciona el paquete `Microsoft.Extensions.TimeProvider.Testing` con `FakeTimeProvider` para ese fin; este ejemplo **no** incluye pruebas automáticas ni usa ese paquete.
- **`AddSingleton<TokenProvider>()`** (l. 22). Los tokens deben ser **uno solo para toda la aplicación**, por eso el almacén es *singleton* (una instancia compartida).
- **`AddTransient<BearerTokenHandler>()`** (l. 23). Un `DelegatingHandler` se registra como transitorio (una instancia nueva cada vez que se arma una cadena). La documentación de Microsoft pide registrar como transitorio el `DelegatingHandler` que envuelve la lógica sensible al ámbito de DI (Microsoft, 2026p); en este ejemplo el handler no tiene estado propio, y registrarlo transitorio es **Criterio de esta guía**.
- **Cliente con nombre `"auth"`** (l. 27–28). Habla con el servicio de autenticación y **no** lleva el handler de Bearer: si lo llevara, pedir un token exigiría tener un token (ver comentario en l. 26).
- **Cliente tipado `ProductsApiClient`** (l. 31–33). Habla con la API y **sí** lleva el handler, agregado con `AddHttpMessageHandler`, que la documentación describe como la forma de añadir un manejador de mensajes adicional a un cliente (Microsoft, 2026p).

**Por qué el almacén usa un cliente con nombre y no un cliente tipado.** La documentación de Microsoft advierte que los clientes tipados son transitorios y que capturarlos en un servicio *singleton* puede impedir que reaccionen a cambios de DNS; como alternativa recomienda inyectar `IHttpClientFactory` en el singleton y recrear los `HttpClient` cuando haga falta (Microsoft, 2026p). `TokenProvider` es singleton y por eso pide un cliente nuevo con `httpFactory.CreateClient(AuthClientName)` en cada operación (ver `TokenProvider.cs`, l. 97, 125 y 136, en 9.5).

*Error típico:* escribir `new HttpClient()` en cada método (la documentación indica que el ciclo de vida de los clientes de la fábrica es distinto del de los creados a mano y que hay que elegir una de las dos estrategias; Microsoft, 2026p) o registrar el handler de Bearer también en el cliente que pide el token.

### 9.5 El almacén de tokens: `TokenProvider`

`TokenProvider` es el cerebro del cliente. Su **regla de oro**, escrita en el propio código, es que *una sola operación de token se ejecuta a la vez*. Si diez peticiones descubren simultáneamente que el token venció, una renueva y las otras nueve esperan y reutilizan el resultado. Para lograrlo usa un `SemaphoreSlim(1, 1)`: un semáforo que admite un único paso a la vez y que, a diferencia de `lock`, se puede esperar con `await`.

La clase completa:

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/Auth/TokenProvider.cs, l. 1–155]*

```csharp
using System.Net;
using System.Net.Http.Json;
using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Options;

namespace RestApiJwt.Client.Auth;

/// <summary>
/// Guarda los tokens y decide cuándo pedir, renovar o volver a pedir credenciales. Es un Singleton.
///
/// Regla de oro: UNA SOLA operación de token a la vez. Si diez peticiones descubren a la vez que el token
/// venció, solo una renueva y las otras nueve esperan y reutilizan el resultado (SemaphoreSlim).
/// Esto importa de verdad con refresh tokens rotados: usar el mismo refresh dos veces haría fallar a la segunda.
///
/// Orden de recuperación:  access vigente  ->  refresh token  ->  login con usuario y clave.
/// </summary>
public sealed class TokenProvider(
    IHttpClientFactory httpFactory,
    IOptions<ClientOptions> options,
    TimeProvider time,
    ILogger<TokenProvider> log)
{
    /// <summary>Nombre del HttpClient SIN el handler de Bearer (el que habla con el Auth).</summary>
    public const string AuthClientName = "auth";

    private readonly ClientOptions _options = options.Value;
    private readonly SemaphoreSlim _gate = new(1, 1);
    private TokenSet? _tokens;

    private TimeSpan Skew => TimeSpan.FromSeconds(_options.ExpirySkewSeconds);

    /// <summary>Devuelve un access token utilizable ahora (lo renueva de forma proactiva si está por vencer).</summary>
    public async Task<string> GetAccessTokenAsync(CancellationToken ct)
    {
        await _gate.WaitAsync(ct);
        try
        {
            if (_tokens is null)
            {
                log.LogInformation("Sin token: se solicita uno nuevo con usuario y clave.");
                _tokens = await LoginAsync(ct);
            }
            else if (time.GetUtcNow() >= _tokens.AccessExpiresAt - Skew)
            {
                log.LogInformation("El access token vence en menos de {Skew} s (o ya venció): se renueva de forma PROACTIVA.", _options.ExpirySkewSeconds);
                _tokens = await RenewAsync(_tokens, ct);
            }
            return _tokens.AccessToken;
        }
        finally
        {
            _gate.Release();
        }
    }

    /// <summary>
    /// Se llama cuando la API respondió 401 con el token "rejectedToken". Renueva y devuelve el nuevo access token.
    /// Si otra petición ya renovó mientras tanto (el token actual es distinto del rechazado), solo lo reutiliza.
    /// </summary>
    public async Task<string> RenewAfterUnauthorizedAsync(string rejectedToken, CancellationToken ct)
    {
        await _gate.WaitAsync(ct);
        try
        {
            if (_tokens is not null && _tokens.AccessToken != rejectedToken)
            {
                log.LogInformation("Otra petición ya renovó el token: se reutiliza.");
                return _tokens.AccessToken;
            }
            log.LogWarning("La API respondió 401: se renueva el token.");
            _tokens = await RenewAsync(_tokens, ct);
            return _tokens.AccessToken;
        }
        finally
        {
            _gate.Release();
        }
    }

    // ---------------------------------------------------------------- ayudas SOLO PARA LA DEMO ----------

    /// <summary>Demo: reemplaza el access token por uno inválido, sin tocar su vencimiento local, para provocar un 401.</summary>
    public async Task CorruptAccessTokenForDemoAsync(CancellationToken ct)
    {
        await _gate.WaitAsync(ct);
        try { _tokens = _tokens is null ? null : _tokens with { AccessToken = "token.invalido.demo" }; }
        finally { _gate.Release(); }
    }

    /// <summary>Demo: revoca en el Auth el refresh token vigente (el cliente lo sigue teniendo, pero ya no sirve).</summary>
    public async Task RevokeRefreshTokenOnServerForDemoAsync(CancellationToken ct)
    {
        await _gate.WaitAsync(ct);
        try
        {
            if (_tokens is null) return;
            var http = httpFactory.CreateClient(AuthClientName);
            using var response = await http.PostAsJsonAsync("auth/revoke", new RefreshRequest(_tokens.RefreshToken), ct);
            response.EnsureSuccessStatusCode();
            log.LogInformation("Demo: refresh token revocado en el servidor ({Status}).", (int)response.StatusCode);
        }
        finally { _gate.Release(); }
    }

    // ---------------------------------------------------------------- operaciones contra el Auth ----------

    /// <summary>Intenta renovar con el refresh token; si falla (vencido, revocado, ya usado), hace login completo.</summary>
    private async Task<TokenSet> RenewAsync(TokenSet? current, CancellationToken ct)
    {
        if (current is not null && time.GetUtcNow() < current.RefreshExpiresAt)
        {
            var renewed = await TryRefreshAsync(current.RefreshToken, ct);
            if (renewed is not null) return renewed;
            log.LogWarning("El refresh token fue rechazado: se vuelve a iniciar sesión con usuario y clave.");
        }
        else
        {
            log.LogWarning("El refresh token venció (o no existe): se vuelve a iniciar sesión con usuario y clave.");
        }
        return await LoginAsync(ct);
    }

    private async Task<TokenSet?> TryRefreshAsync(string refreshToken, CancellationToken ct)
    {
        var http = httpFactory.CreateClient(AuthClientName);
        using var response = await http.PostAsJsonAsync("auth/refresh", new RefreshRequest(refreshToken), ct);
        if (response.StatusCode == HttpStatusCode.Unauthorized) return null; // rechazado: se pasa a login
        response.EnsureSuccessStatusCode();                                   // otro error (red, 5xx): se propaga
        var tokens = await ReadAsync(response, ct);
        log.LogInformation("Token RENOVADO con refresh token (vence en {Seconds} s).", tokens.ExpiresIn);
        return ToSet(tokens);
    }

    private async Task<TokenSet> LoginAsync(CancellationToken ct)
    {
        var http = httpFactory.CreateClient(AuthClientName);
        using var response = await http.PostAsJsonAsync("auth/token", new LoginRequest(_options.Username, _options.Password), ct);
        response.EnsureSuccessStatusCode(); // 401 aquí = credenciales mal configuradas: no hay nada más que intentar
        var tokens = await ReadAsync(response, ct);
        log.LogInformation("Login correcto: token OBTENIDO (vence en {Seconds} s).", tokens.ExpiresIn);
        return ToSet(tokens);
    }

    private static async Task<TokenResponse> ReadAsync(HttpResponseMessage response, CancellationToken ct) =>
        await response.Content.ReadFromJsonAsync<TokenResponse>(ct)
        ?? throw new InvalidOperationException("El Auth devolvió un cuerpo vacío.");

    // El vencimiento se calcula con el reloj LOCAL: now + expiresIn (la respuesta trae segundos relativos,
    // lo que evita depender de que el reloj del cliente y el del servidor coincidan).
    private TokenSet ToSet(TokenResponse t)
    {
        var now = time.GetUtcNow();
        return new TokenSet(t.AccessToken, t.RefreshToken, now.AddSeconds(t.ExpiresIn), now.AddSeconds(t.RefreshExpiresIn));
    }
}
```

Lectura guiada, por líneas del archivo:

| Líneas | Qué hace |
|---|---|
| 17–21 | **Constructor primario**: la clase recibe por inyección la fábrica de `HttpClient`, las opciones, el reloj y un `ILogger` |
| 26–28 | Estado: las opciones, el semáforo `_gate` y los tokens actuales (`null` hasta el primer login) |
| 30 | `Skew`: el margen de seguridad como `TimeSpan` (ver 9.6) |
| 33–54 | `GetAccessTokenAsync`: si no hay tokens, hace login; si faltan menos de `Skew` para el vencimiento, renueva (**proactiva**); en cualquier caso devuelve un access token utilizable |
| 60–78 | `RenewAfterUnauthorizedAsync`: se invoca tras un 401 (**reactiva**); si otra petición ya renovó, reutiliza ese resultado |
| 83–103 | Ayudas **solo para la demostración**: corromper el access token y revocar el refresh en el servidor. No pertenecen a un cliente real |
| 108–121 | `RenewAsync`: intenta el refresh token y, si falla o venció, hace login completo |
| 123–132 | `TryRefreshAsync`: un 401 del Auth devuelve `null` (se pasa a login); cualquier otro error se propaga |
| 134–142 | `LoginAsync`: un 401 aquí significa credenciales mal configuradas, no hay nada más que intentar |
| 148–154 | `ToSet`: convierte segundos relativos en instantes absolutos con el reloj local |

Tres detalles que merecen explicación:

1. **El truco de la línea 65.** Cuando varias peticiones reciben 401 con el mismo token rechazado, la primera que entra al semáforo renueva. Las siguientes, al entrar, comparan el token actual con el que ellas presentaron (`_tokens.AccessToken != rejectedToken`); si es distinto, ya fue renovado y lo reutilizan sin pedir otro.
2. **Por qué la exclusión mutua importa con rotación.** El Auth de este ejemplo entrega un refresh token nuevo en cada renovación e invalida el anterior (rotación; ver [sección 5](#5-el-servicio-de-autenticación-restapijwtauth) y la captura de la [sección 10](#109-rotación-del-refresh-token)). Usar dos veces el mismo refresh haría fallar a la segunda llamada; el comentario de la clase (l. 11–13) lo dice. El RFC 9700 describe esa rotación: se emite un refresh token nuevo en cada respuesta de refresco y se invalida el anterior (IETF, 2025, sección 4.14.2).
3. **Cuántos intentos.** Si el login falla, `GetAccessTokenAsync` deja `_tokens` sin modificar y propaga la excepción (`EnsureSuccessStatusCode`, l. 138); no hay reintentos automáticos ni espera creciente. Añadirlos sería una mejora (**Criterio de esta guía**).

**No verificado.** El ejemplo no incluye una prueba con varias peticiones simultáneas: la garantía de "una sola renovación a la vez" se deduce de la lectura del código (el semáforo envuelve cada acceso a `_tokens`), pero no se midió.

### 9.6 Margen de seguridad y reloj

Un **margen de seguridad** (en inglés, *skew*) es un intervalo que se resta del vencimiento real para considerar el token como vencido un poco antes. Su razón de ser está en el comentario de `ClientOptions`: no enviar una petición con un token que caducará *en vuelo* (mientras viaja hacia la API). Con access token de 20 s y margen de 5 s, el cliente trata el token como vencido a partir del segundo 15; la demostración espera 16 s para provocarlo (ver 9.9).

No debe confundirse con el `ClockSkew` **de la API** (5 s en este ejemplo; [sección 6](#6-el-servicio-rest-autenticación-jwt-bearer)), que es la tolerancia con que el servidor acepta tokens ya vencidos. Son dos márgenes independientes que actúan en sentidos opuestos: el del cliente renueva antes, el del servidor acepta un poco después.

| Margen | Dónde vive | Efecto |
|---|---|---|
| `ExpirySkewSeconds` (cliente) | `appsettings.json` del cliente | El cliente renueva `N` segundos **antes** del vencimiento |
| `ClockSkewSeconds` (API) | `appsettings.json` de la API | La API acepta el token hasta `N` segundos **después** del vencimiento |

La captura de la [sección 10](#107-token-vencido-401-con-invalid_token) muestra el segundo caso: con vida de 20 s y 5 s de tolerancia, la API rechazó el token tras 27 s de espera.

El cálculo del tiempo usa `TimeProvider` (l. 43 y 152 de `TokenProvider.cs`) y no `DateTime.UtcNow`, para poder controlarlo en pruebas (Microsoft, 2026q).

*Error típico:* margen de cero (el token vence mientras la petición está en camino) o margen mayor que la vida del token (el cliente renovaría en cada llamada).

### 9.7 El handler: agregar el token y reintentar

Un **`DelegatingHandler`** es un eslabón en la cadena de manejadores de un `HttpClient`: ve cada petición antes de que salga y cada respuesta al volver, y puede modificarla, reenviarla o cortarla. `BearerTokenHandler` agrega la cabecera `Authorization: Bearer ...` y, si la API responde 401, renueva el token y **reintenta una única vez**:

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/Auth/BearerTokenHandler.cs, l. 1–51]*

```csharp
using System.Net;
using System.Net.Http.Headers;

namespace RestApiJwt.Client.Auth;

/// <summary>
/// DelegatingHandler: un "eslabón" en la cadena de HttpClient que ve cada petición antes de salir y cada respuesta
/// al volver. Este agrega  Authorization: Bearer ...  y, si la API responde 401, renueva el token y REINTENTA
/// UNA sola vez. Si el segundo intento también devuelve 401, esa respuesta se entrega tal cual (no hay bucle).
/// </summary>
public sealed class BearerTokenHandler(TokenProvider tokens) : DelegatingHandler
{
    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
    {
        // Un HttpRequestMessage solo puede enviarse una vez; y un cuerpo se lee una vez. Se guarda el cuerpo
        // en memoria para poder reenviarlo en el reintento.
        if (request.Content is not null)
        {
            await request.Content.LoadIntoBufferAsync(ct);
        }

        var token = await tokens.GetAccessTokenAsync(ct);   // renueva de forma proactiva si está por vencer
        var response = await base.SendAsync(WithBearer(request, token), ct);

        if (response.StatusCode != HttpStatusCode.Unauthorized)
        {
            return response;
        }

        response.Dispose(); // se descarta la respuesta 401; se hará un único reintento
        var newToken = await tokens.RenewAfterUnauthorizedAsync(token, ct);
        return await base.SendAsync(WithBearer(Clone(request), newToken), ct);
    }

    private static HttpRequestMessage WithBearer(HttpRequestMessage request, string token)
    {
        request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
        return request;
    }

    /// <summary>Copia la petición (método, URL, cabeceras y cuerpo ya almacenado en memoria).</summary>
    private static HttpRequestMessage Clone(HttpRequestMessage original)
    {
        var clone = new HttpRequestMessage(original.Method, original.RequestUri) { Content = original.Content, Version = original.Version };
        foreach (var header in original.Headers)
        {
            clone.Headers.TryAddWithoutValidation(header.Key, header.Value);
        }
        return clone;
    }
}
```

Puntos de lectura:

- **Líneas 17–20.** Un `HttpRequestMessage` solo se puede enviar una vez, y su cuerpo es una secuencia que se lee una vez. `LoadIntoBufferAsync` copia el cuerpo a memoria para poder reenviarlo en el reintento. Eso permite repetir un `PUT` con cuerpo.
- **Línea 22.** Obtiene el token ya renovado de forma proactiva si hacía falta.
- **Líneas 25–28.** Si la respuesta no es 401 (incluidos 403, 404, 400 y 5xx), se devuelve tal cual. Un **403** (el usuario está autenticado pero no tiene permiso) **no** se reintenta: renovar el token no cambia los roles.
- **Líneas 30–32.** Se descarta la respuesta 401, se renueva y se reenvía una copia de la petición. Si el segundo intento también devuelve 401, esa respuesta llega al llamador: no hay bucle.
- **Líneas 42–50.** `Clone` copia método, URL, versión, cabeceras y el cuerpo ya almacenado. No copia otras propiedades de la petición original; para este ejemplo (peticiones simples a una API JSON) basta, y copiar más sería necesario en otros usos (**Criterio de esta guía**).

**Evidencia de que el reenvío de una misma petición falla.** Se ejecutó un programa de prueba, fuera del repositorio, que envía dos veces el mismo `HttpRequestMessage` con un `HttpClient`:

*[Capturado: Ejemplos/RestApiJwt/capturas/15-reenvio-peticion.txt, l. 3–4]*

```text
$ dotnet run
InvalidOperationException: The request message was already sent. Cannot send the same request message multiple times.
```

De ahí que `Clone` sea imprescindible y no una precaución opcional.

```mermaid
sequenceDiagram
    participant P as Programa
    participant H as BearerTokenHandler
    participant T as TokenProvider
    participant Au as Auth (5101)
    participant Ap as Api (5102)
    P->>H: PUT /api/products/1
    H->>T: GetAccessTokenAsync
    T-->>H: access token (puede estar vencido o corrupto)
    H->>Ap: PUT con Bearer
    Ap-->>H: 401
    H->>T: RenewAfterUnauthorizedAsync(token rechazado)
    T->>Au: POST /auth/refresh
    Au-->>T: 200, par nuevo (o 401: se hace login)
    T-->>H: access token nuevo
    H->>Ap: PUT copia, con Bearer nuevo
    Ap-->>H: 200
    H-->>P: respuesta
```

*Error típico:* reintentar en bucle hasta que funcione (un token válido pero sin permiso daría 401/403 indefinidamente) o no almacenar el cuerpo antes del primer envío.

### 9.8 Cliente tipado y guion de demostración

`ProductsApiClient` encapsula las cinco operaciones del ABM. No menciona tokens: el handler los resuelve por debajo.

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/Api/ProductsApiClient.cs, l. 1–40]*

```csharp
using System.Net.Http.Json;

namespace RestApiJwt.Client.Api;

// Copias de los DTOs de la API de productos.
public sealed record ProductRequest(string Name, string? Description, decimal Price, int Stock);
public sealed record ProductResponse(int Id, string Name, string? Description, decimal Price, int Stock);

/// <summary>
/// Cliente tipado de la API de productos. No sabe nada de tokens: el BearerTokenHandler lo resuelve por debajo.
/// Los métodos devuelven el HttpResponseMessage cuando el llamador necesita ver el código de estado (403, 404...).
/// </summary>
public sealed class ProductsApiClient(HttpClient http)
{
    public async Task<List<ProductResponse>> ListAsync(CancellationToken ct) =>
        await http.GetFromJsonAsync<List<ProductResponse>>("api/products", ct) ?? [];

    public async Task<ProductResponse?> GetAsync(int id, CancellationToken ct) =>
        await http.GetFromJsonAsync<ProductResponse>($"api/products/{id}", ct);

    public async Task<ProductResponse> CreateAsync(ProductRequest data, CancellationToken ct)
    {
        using var response = await http.PostAsJsonAsync("api/products", data, ct);
        response.EnsureSuccessStatusCode();
        return (await response.Content.ReadFromJsonAsync<ProductResponse>(ct))!;
    }

    public async Task<ProductResponse> UpdateAsync(int id, ProductRequest data, CancellationToken ct)
    {
        using var response = await http.PutAsJsonAsync($"api/products/{id}", data, ct);
        response.EnsureSuccessStatusCode();
        return (await response.Content.ReadFromJsonAsync<ProductResponse>(ct))!;
    }

    public async Task DeleteAsync(int id, CancellationToken ct)
    {
        using var response = await http.DeleteAsync($"api/products/{id}", ct);
        response.EnsureSuccessStatusCode();
    }
}
```

Los métodos usan `GetFromJsonAsync`, `PostAsJsonAsync`, `PutAsJsonAsync` y `DeleteAsync`, que serializan y deserializan JSON; `EnsureSuccessStatusCode` lanza `HttpRequestException` si la respuesta no es de la familia 2xx (Microsoft, 2026p muestra ese mismo uso).

El guion de demostración, `Program.cs` completo, recorre los cinco casos:

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Client/Program.cs, l. 1–89]*

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Options;
using RestApiJwt.Client;
using RestApiJwt.Client.Api;
using RestApiJwt.Client.Auth;

// ============================================================================================
// Cliente de consola (RestApiJwt.Client): pide token al Auth y consume la Api, renovando solo.
// Antes de ejecutarlo deben estar corriendo el Auth (puerto 5101) y la Api (puerto 5102).
// ============================================================================================

// ContentRootPath = carpeta del ejecutable: así appsettings.json se encuentra aunque se lance desde otra carpeta.
var builder = Host.CreateApplicationBuilder(new HostApplicationBuilderSettings { Args = args, ContentRootPath = AppContext.BaseDirectory });

builder.Logging.AddSimpleConsole(o => { o.SingleLine = true; o.TimestampFormat = "HH:mm:ss "; });

builder.Services.Configure<ClientOptions>(builder.Configuration.GetSection(ClientOptions.SectionName));

builder.Services.AddSingleton(TimeProvider.System);
builder.Services.AddSingleton<TokenProvider>();
builder.Services.AddTransient<BearerTokenHandler>();

// HttpClientFactory: crea y recicla HttpClient correctamente (no se hace "new HttpClient()" por llamada).
// Cliente 1, "auth": habla con el Auth; SIN handler de Bearer (si lo tuviera, pedir un token requeriría un token).
builder.Services.AddHttpClient(TokenProvider.AuthClientName, (sp, http) =>
    http.BaseAddress = new Uri(sp.GetRequiredService<IOptions<ClientOptions>>().Value.AuthBaseUrl));

// Cliente 2, tipado: habla con la Api; CON el handler que agrega el token y reintenta tras un 401.
builder.Services.AddHttpClient<ProductsApiClient>((sp, http) =>
        http.BaseAddress = new Uri(sp.GetRequiredService<IOptions<ClientOptions>>().Value.ApiBaseUrl))
    .AddHttpMessageHandler<BearerTokenHandler>();

using var host = builder.Build();
var log = host.Services.GetRequiredService<ILogger<Program>>();
var products = host.Services.GetRequiredService<ProductsApiClient>();
var tokens = host.Services.GetRequiredService<TokenProvider>();
var opts = host.Services.GetRequiredService<IOptions<ClientOptions>>().Value;
using var cts = new CancellationTokenSource();
Console.CancelKeyPress += (_, e) => { e.Cancel = true; cts.Cancel(); };
var ct = cts.Token;

// Los títulos de paso salen por el mismo logger que el resto, para que el orden en pantalla sea el real.
void Paso(string titulo) => log.LogInformation("=== {Titulo} ===", titulo);

try
{
    Paso("1. Primera llamada: no hay token, el cliente inicia sesión solo");
    var list = await products.ListAsync(ct);
    log.LogInformation("Listado: {Count} productos -> {Names}", list.Count, string.Join(", ", list.Select(p => p.Name)));

    Paso("2. Alta, consulta, modificación y baja (ABM)");
    var created = await products.CreateAsync(new ProductRequest("Mouse inalámbrico", "2,4 GHz", 19.50m, 40), ct);
    log.LogInformation("Creado: Id={Id} {Name} ${Price}", created.Id, created.Name, created.Price);
    var read = await products.GetAsync(created.Id, ct);
    log.LogInformation("Consultado: {Name}, stock {Stock}", read!.Name, read.Stock);
    var updated = await products.UpdateAsync(created.Id, new ProductRequest("Mouse inalámbrico", "2,4 GHz", 17.90m, 35), ct);
    log.LogInformation("Modificado: precio ahora ${Price}, stock {Stock}", updated.Price, updated.Stock);
    await products.DeleteAsync(created.Id, ct);
    log.LogInformation("Borrado el producto {Id}", created.Id);

    Paso("3. Esperar a que el access token esté por vencer: la renovación es automática y previa");
    // El access token dura 20 s y el margen es 5 s: a los ~16 s el cliente lo considera vencido.
    var wait = TimeSpan.FromSeconds(16);
    log.LogInformation("Esperando {Seconds} s sin hacer llamadas...", wait.TotalSeconds);
    await Task.Delay(wait, ct);
    list = await products.ListAsync(ct);
    log.LogInformation("Listado tras la espera: {Count} productos (la llamada funcionó sin errores visibles)", list.Count);

    Paso("4. Provocar un 401: token inválido -> el cliente renueva y reintenta UNA vez (en un PUT con cuerpo)");
    await tokens.CorruptAccessTokenForDemoAsync(ct);
    var after401 = await products.UpdateAsync(1, new ProductRequest("Teclado mecánico", "Layout español", 61.00m, 25), ct);
    log.LogInformation("PUT correcto tras el reintento: precio {Price}", after401.Price);

    Paso("5. Refresh token revocado + 401: el cliente vuelve a iniciar sesión con usuario y clave");
    await tokens.RevokeRefreshTokenOnServerForDemoAsync(ct);
    await tokens.CorruptAccessTokenForDemoAsync(ct);
    list = await products.ListAsync(ct);
    log.LogInformation("Listado correcto tras re-login: {Count} productos", list.Count);

    Paso("Fin de la demostración");
}
catch (HttpRequestException ex)
{
    log.LogError("Falló una llamada HTTP: {Message}. ¿Están corriendo el Auth ({Auth}) y la Api ({Api})?", ex.Message, opts.AuthBaseUrl, opts.ApiBaseUrl);
    return 1;
}
return 0;
```

Dos observaciones sobre este archivo:

- **Línea 15.** `ContentRootPath = AppContext.BaseDirectory` hace que `appsettings.json` se encuentre aunque el programa se lance desde otra carpeta.
- **Líneas 40–42.** Un `CancellationTokenSource` ligado a Ctrl+C se pasa a todas las llamadas, de modo que una cancelación interrumpe las peticiones en curso.

### 9.9 Los cinco casos, ejecutados

La demostración se ejecutó contra los dos servicios levantados localmente. La salida completa está en la [sección 10](#1011-el-cliente-de-consola-completo); este cuadro la relaciona con el código:

| Paso | Qué ocurre | Registro en la captura | Mecanismo |
|---|---|---|---|
| 1 | No hay token: la primera llamada inicia sesión | `10-cliente-demo.txt`, l. 4–5 | Login inicial (`GetAccessTokenAsync`, l. 38–42) |
| 2 | Alta, consulta, modificación y baja con el mismo token | l. 8–11 | El handler reutiliza el token vigente |
| 3 | Espera de 16 s; la llamada siguiente renueva antes de enviar | l. 14–16 | Renovación proactiva (l. 43–47) |
| 4 | Token corrupto: la API responde 401, se renueva y se reintenta un `PUT` con cuerpo | l. 18–20 | Renovación reactiva y reenvío con copia |
| 5 | Refresh revocado y token corrupto: el refresh es rechazado y se vuelve a iniciar sesión | l. 22–27 | Re-login (`RenewAsync`, l. 114–120) |

### 9.10 Qué cambiaría en un cliente real

- **Dónde guardar los tokens.** Este ejemplo los mantiene solo en memoria del proceso; al cerrar el programa se pierden y se vuelve a iniciar sesión. Una aplicación de escritorio o móvil necesitaría un almacén seguro del sistema operativo (**Criterio de esta guía**; este ejemplo no lo evalúa).
- **Credenciales.** Las de demostración están en `appsettings.json`; en un cliente real se piden al usuario o se obtienen de un almacén seguro (comentario de `ClientOptions`).
- **Reintentos de red y resiliencia.** El ejemplo solo reintenta tras un 401. La documentación de Microsoft menciona métodos de extensión para *middleware* de resiliencia basado en Polly sobre los *delegating handlers* (Microsoft, 2026p); el ejemplo **no** los usa ni los evaluó.
- **Servicios caídos.** Si el Auth o la API no están en marcha, el cliente captura `HttpRequestException`, muestra un mensaje que nombra las URLs y devuelve el código de salida 1 (`Program.cs`, l. 84–88). **No verificado:** esa rama no se ejecutó en esta guía.

### Puntos clave

- El cliente tiene **un almacén singleton** (`TokenProvider`) y **un eslabón** (`BearerTokenHandler`): el resto del programa solo llama a un cliente tipado y nunca ve un token.
- La renovación es **proactiva** (antes de enviar, con un margen) y **reactiva** (tras un 401, con un único reintento).
- Una **sola operación de token a la vez** (`SemaphoreSlim`) evita usar dos veces un refresh token rotado.
- El orden de recuperación es: access vigente, refresh token, usuario y clave.
- Para reenviar una petición hay que **copiarla**: un `HttpRequestMessage` no se puede enviar dos veces (captura de 9.7).
- El cliente con nombre sin handler habla con el Auth; el tipado con handler habla con la API.



## 10. Ejecutar y comprobar

**Qué se aprende.** Cómo compilar y levantar los tres proyectos, y cómo comprobar con `curl` cada escenario relevante: sin token, token manipulado, token vencido, falta de permiso (403), rotación del refresh token y el ABM completo. Cada salida es una captura real del ejemplo.

**Qué se necesita.** El SDK de .NET 10 indicado en `global.json`, `curl`, `jq`, un intérprete `bash` y los puertos 5101 y 5102 libres. Los paquetes se restauran desde NuGet (requiere conexión a internet en la primera compilación). Si no se conoce el significado de algún código de estado o cabecera, se explican en la [sección 1](#1-fundamentos-de-http-y-rest) y en la [sección 6](#6-el-servicio-rest-autenticación-jwt-bearer).

### 10.1 Entorno comprobado

**Prerrequisitos.**

| Requisito | Detalle |
|---|---|
| SDK de .NET | `global.json` fija la versión `10.0.403` con `rollForward` igual a `latestPatch`: usa el parche más reciente instalado de la misma banda (mayor, menor y banda de funciones) con parche igual o mayor al indicado, y si no existe, falla (Microsoft, 2026k). Se usó el SDK 10.0.403. **No verificado:** el mensaje exacto de error con un SDK 10.x de otra banda; no se probó. |
| Internet | El primer `dotnet build` ejecuta `restore` y descarga los paquetes desde nuget.org. |
| `curl`, `jq`, `bash` | Los comandos de esta sección usan `curl` para las llamadas, `jq` para extraer campos de las respuestas JSON y sintaxis de `bash` (variables, comillas simples). Se ejecutaron en Linux. |
| Windows / macOS | **No verificado:** no se ejecutó. En PowerShell y `cmd` las comillas simples de los comandos `curl` no funcionan igual (en PowerShell, `curl` puede ser además un alias de otro comando); *Criterio de esta guía*: usar Git Bash o WSL, o adaptar el entrecomillado. |

**Sobre las capturas.** Las capturas de esta sección son copia de archivos reales, con tres particularidades: los tokens aparecen recortados con `...` o reemplazados por marcadores (`<TA>`, `<TL>`, `<RA>`; ver [10.2](#102-levantar-los-servicios)); las líneas que empiezan con `##` son comentarios del autor de la captura, no salida del servidor; y los datos (precios, ids) dependen del orden de ejecución porque el almacén de productos es **en memoria** (se reinicia al reiniciar la API).

El SDK usado y su configuración quedaron registrados al construir el ejemplo:

*[Capturado: Ejemplos/RestApiJwt/capturas/00-entorno.txt, l. 1–6]*

```text
# fecha: 2026-11-24T15:13:13-03:00
$ dotnet --info (resumen)
SDK DE .NET:
 Version:           10.0.403
 Commit:            5a2162bea6
 Workload version:  10.0.400-manifests.a00bebb6
```

`global.json` fija la versión del SDK (ver [sección 4](#4-la-solución-y-los-proyectos-en-net-10)). La compilación de la solución se hizo con `dotnet build RestApiJwt.slnx --no-incremental` y terminó sin advertencias ni errores (se omiten las líneas intermedias de la captura porque contienen rutas del equipo donde se ejecutó):

*[Capturado: Ejemplos/RestApiJwt/capturas/02-compilacion.txt, l. 1–4]*

```text
# 2026-11-24T15:20:26-03:00 SDK 10.0.403
$ dotnet build RestApiJwt.slnx --no-incremental
  Determinando los proyectos que se van a restaurar...
  Todos los proyectos están actualizados para la restauración.
```

*[Capturado: Ejemplos/RestApiJwt/capturas/02-compilacion.txt, l. 9–13]*

```text
Compilación correcta.
    0 Advertencia(s)
    0 Errores

Tiempo transcurrido 00:00:02.30
```

### 10.2 Levantar los servicios

Antes de arrancar, comprobar que los puertos están libres. Este comando lista los sockets en escucha; si no devuelve filas para esos puertos, están libres:

```bash
ss -ltn | grep -E ':(5101|5102)\b'
```

*[Fragmento ilustrativo: comprobación de puertos con `ss`, herramienta estándar de Linux; en Windows el equivalente es `netstat -ano`, que no se ejecutó en esta guía]*

El README del ejemplo indica el orden de arranque, uno por terminal:

*[Documentación del ejemplo: Ejemplos/RestApiJwt/README.md, l. 18–25]*

```bash
dotnet build RestApiJwt.slnx

# Tres terminales, en este orden:
dotnet run --project src/RestApiJwt.Auth      # http://localhost:5101
dotnet run --project src/RestApiJwt.Api       # http://localhost:5102
dotnet run --project src/RestApiJwt.Client    # demostración de punta a punta (dura unos 20 s)
```

**Visual Studio.** La solución es `RestApiJwt.slnx`. **No verificado:** apertura y ejecución en Visual Studio; solo se probaron los comandos `dotnet`. Pasos esperables (*Criterio de esta guía*, sin probar): abrir `RestApiJwt.slnx` con *Archivo > Abrir > Proyecto o solución* (requiere una versión de Visual Studio que admita `.slnx`); en el Explorador de soluciones, clic derecho sobre la solución, *Configurar proyectos de inicio*, *Varios proyectos de inicio*, y poner *Iniciar* en Auth y Api; el Client conviene dejarlo en *Ninguno* y ejecutarlo después, con Auth y Api ya arriba.

**Variables de shell en los comandos.** Los marcadores `<TA>`, `<TL>` y `<RA>` de las capturas representan variables de shell: `TA` (access token de `ana`), `TL` (access token de `luis`) y `RA` (refresh token de `ana`). La sección 10.3 muestra cómo cargarlas.

Cada servicio fija su URL en `appsettings.json` (`Urls`) y en `launchSettings.json` (por ejemplo, la API en `http://localhost:5102`, con `ASPNETCORE_ENVIRONMENT` en `Development`); esa variable de entorno es la que activa OpenAPI y Scalar ([sección 8](#8-documentar-la-api-openapi-nativo-y-scalar)).

Para detener un servicio, lo correcto es terminar solo el proceso que se lanzó (Ctrl+C en su terminal, o `kill <PID>` con el PID de ese proceso). *[Fragmento ilustrativo: práctica general; no use `pkill dotnet`, que mataría también procesos ajenos.]*

### 10.3 Obtener un token

El Auth recibe usuario y clave y devuelve un par de tokens. Los usuarios de demostración son `ana` (roles Reader y Admin) y `luis` (solo Reader), con las claves que declara el README del ejemplo, solo para desarrollo.

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 3–10]*

```text
$ curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{"username":"ana","password":"Ana-solo-desarrollo-1"}'
{
  "accessToken": "eyJhbGciOiJIUzI1NiIsInR5cCI6ImF0K2p3dCJ9.eyJhdWQiOiJyZXN0YXBpand0LWFwaSIsImlzcyI6Imh0dHBzOi8vYXV0aC5lamVtcGxvLmxvY2FsIiwiZXhwIjoxNzk1NTQ0NDgwLCJpYXQiOjE3OTU1NDQ0NjAsIm5iZiI6MTc5NTU0NDQ2MCwic3ViIjoiYW5hIiwibmFtZSI6ImFuYSIsInJvbGUiOlsiUmVhZGVyIiwiQWRtaW4iXSwianRpIjoiNjc1OWY2ZTU4YzVmNGE0YTg4ODRlNTE5N2YyNGUwNTIifQ.Kq4nQo2mKpz3wi_-0bGrAR-oYfGQGEJ0HC7WQD7X_fI",
  "refreshToken": "y1Lp14TOaNC6gXzlPNR8mrBTJMpVwGa0raiPCnHaiMY",
  "tokenType": "Bearer",
  "expiresIn": 20,
  "refreshExpiresIn": 120
}
```

Para guardar los tokens en variables de shell (necesarias para los comandos siguientes), `jq -r .campo` extrae un campo del JSON. *[Fragmento ilustrativo: comandos ejecutados en la revisión de esta guía contra los servicios en marcha]*

```bash
TA=$(curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{"username":"ana","password":"Ana-solo-desarrollo-1"}' | jq -r .accessToken)
TL=$(curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{"username":"luis","password":"Luis-solo-desarrollo-1"}' | jq -r .accessToken)
RA=$(curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{"username":"ana","password":"Ana-solo-desarrollo-1"}' | jq -r .refreshToken)
```

Los access tokens duran 20 s en la demostración: si pasa más tiempo, repetir estos comandos. Sin `jq`, el token se puede copiar a mano de la respuesta y asignarlo con `TA='eyJ...'`.

Campos de la respuesta: `accessToken` (el JWT), `refreshToken` (valor opaco), `tokenType` (`Bearer`), `expiresIn` (segundos de vida del access token) y `refreshExpiresIn` (segundos de vida del refresh).

Un JWT es legible por cualquiera que lo tenga: las dos primeras partes (separadas por puntos) son JSON codificado en Base64URL. La captura registra la cabecera y el cuerpo ya decodificados (la herramienta `jwt decode` que figura en la captura no está especificada y no se usa aquí). Un comando reproducible decodifica las dos primeras partes con herramientas estándar; `base64 -d` puede avisar de relleno faltante, porque Base64URL omite el `=` (ver también la [sección 2.3](#23-qué-es-un-jwt)):

*[Fragmento ilustrativo: decodificación manual de las partes 1 y 2; ejecutado en la revisión]*

```bash
echo "$TA" | cut -d. -f1,2 | tr . '\n' | while read p; do echo "$p" | tr '_-' '/+' | base64 -d 2>/dev/null; echo; done
```

La captura del resultado:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 12–15]*

```text
## Cabecera y cuerpo del JWT de ana (decodificados; el token es legible por cualquiera)
$ jwt decode
{"alg":"HS256","typ":"at+jwt"}
{"aud":"restapijwt-api","iss":"https://auth.ejemplo.local","exp":1795544480,"iat":1795544460,"nbf":1795544460,"sub":"ana","name":"ana","role":["Reader","Admin"],"jti":"6759f6e58c5f4a4a8884e5197f24e052"}
```

Se observa `typ` igual a `at+jwt`, `alg` igual a `HS256` y los claims `iss`, `aud`, `exp`, `iat`, `nbf`, `sub`, `name`, `role` y `jti`. **La firma impide modificar el token, no leerlo**: nunca debe ponerse información secreta en el cuerpo.

Con credenciales incorrectas y con cuerpo incompleto, el Auth responde 401 y 400 respectivamente, ambos como `application/problem+json`:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 17–35]*

```text
## Credenciales incorrectas
$ curl -si -X POST http://localhost:5101/auth/token -d '{"username":"ana","password":"mala"}' -H 'Content-Type: application/json'
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Credenciales inválidas.","status":401,"traceId":"00-88f5689f94ade9df3d1a2d4259ffd0f9-6c0d8b73b968c41f-00"}

## Cuerpo incompleto -> 400
$ curl -si -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' -d '{}'
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Username":["The Username field is required."],"Password":["The Password field is required."]},"traceId":"00-e76dfbb635dc581666265e523779e4f5-5d67cb01a7aa7120-00"}
```

Nótese que el 401 no revela si falló el usuario o la clave (comentario de `AuthEndpoints.cs`, l. 22).

### 10.4 Llamar a la API sin token: 401

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 70–78]*

```text
$ curl -si http://localhost:5102/api/products
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked
WWW-Authenticate: Bearer

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-be5ed025458dc1df54ff3c82c52c1059-80067f7ea72e2a2f-00"}
```

Un **401 Unauthorized** significa "no se pudo establecer quién es el solicitante". La cabecera `WWW-Authenticate: Bearer` indica el esquema que la API espera. Aquí la cabecera aparece solo con `Bearer`, sin atributo `error`: es el comportamiento capturado. **No verificado:** la regla exacta del RFC 6750 para la ausencia de credenciales no estaba en el extracto leído.

### 10.5 Llamar con un token válido: 200

El almacén de productos es en memoria: con la API recién iniciada, el producto 1 tiene precio 59.90. La captura siguiente muestra 61.00 porque se tomó después de la demostración del cliente, que modifica ese precio; precios e ids pueden diferir según el orden de ejecución. Para repetir un escenario desde cero, reiniciar la API.

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 80–87]*

```text
$ curl -si http://localhost:5102/api/products -H 'Authorization: Bearer <TA>'
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

[{"id":1,"name":"Teclado mecánico","description":"Layout español","price":61.00,"stock":25},{"id":2,"name":"Monitor 27\"","description":null,"price":249.00,"stock":8}]
```

### 10.6 Token manipulado: 401

Si se altera la firma, la API lo rechaza. La captura muestra además qué responde la validación del servicio Auth (`/auth/validate`) ante el mismo caso:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 90–97]*

```text
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked
WWW-Authenticate: Bearer error="invalid_token", error_description="The signature key was not found"

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-e2aa8d486e3ed1a972f84cf742c0a932-04d2ff67e954f4b1-00"}
```

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 59–67]*

```text
## /auth/validate con token manipulado (se altera la firma)
{
  "valid": false,
  "error": "SecurityTokenSignatureKeyNotFoundException",
  "subject": null,
  "roles": null,
  "expiresAt": null,
  "claims": null
}
```

La API informa `invalid_token` y la causa en `error_description`. El RFC 6750 define `invalid_token` para tokens vencidos, revocados, mal formados o inválidos por otras razones, con respuesta 401 (IETF, 2012a, sección 3.1).

### 10.7 Token vencido: 401 con `invalid_token`

Se pidió un token de 20 s, se verificó que servía, y se esperó 27 s (20 s de vida más los 5 s de `ClockSkew` de la API):

*[Capturado: Ejemplos/RestApiJwt/capturas/12-token-vencido.txt, l. 1–14]*

```text
# 2026-11-24T15:21:00-03:00  SDK 10.0.403
$ (login) y llamada inmediata:
15:21:01 GET /api/products -> 200
Esperando 27 s (vida 20 s + ClockSkew 5 s de la Api)...
$ curl -si http://localhost:5102/api/products -H 'Authorization: Bearer <token vencido>'
15:21:28
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
WWW-Authenticate: Bearer error="invalid_token", error_description="The token expired at '11/24/2026 18:21:21'"

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-b6289a173afb98b0a7e1fde4c2b349f9-fe31b935ba7ff25b-00"}

$ POST /auth/validate con el token vencido
{"valid":false,"error":"SecurityTokenExpiredException","subject":null,"roles":null,"expiresAt":null,"claims":null}
```

El mensaje `The token expired at ...` indica la hora de vencimiento en UTC. La validación de `/auth/validate` devuelve `valid: false` con el tipo de excepción `SecurityTokenExpiredException`.

### 10.8 Permisos: 403, 201, 400, 404, PUT y DELETE

Un **403 Forbidden** significa "se sabe quién es, pero no tiene permiso". En el ejemplo, `luis` (rol Reader) puede leer pero no escribir; `ana` (rol Admin) puede todo:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 98–118]*

```text
## luis (Reader) lee -> 200
GET status=200
## luis (Reader) intenta crear -> 403
$ curl -si -X POST http://localhost:5102/api/products -H 'Authorization: Bearer <TL>' -H 'Content-Type: application/json' -d '{...}'
HTTP/1.1 403 Forbidden
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-4dc2713d236afe43b5aac7ce1013d30e-d25bb074b53ffa5c-00"}

## ana (Admin) crea -> 201 con Location
HTTP/1.1 201 Created
Content-Type: application/json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Location: http://localhost:5102/api/products/4
Transfer-Encoding: chunked

{"id":4,"name":"Cable HDMI","description":"2 m","price":3.5,"stock":10}
```

En la captura, el cuerpo `{...}` del alta es el JSON completo de abajo. Comandos completos ejecutados en la revisión (el `id` nuevo depende de lo creado antes; se extrae con `jq`):

*[Fragmento ilustrativo: comandos ejecutados en la revisión; resultados 403, 201, 200, 204 y 404]*

```bash
curl -si -X POST http://localhost:5102/api/products -H "Authorization: Bearer $TL" -H 'Content-Type: application/json' -d '{"name":"Cable HDMI","description":"2 m","price":3.5,"stock":10}'
ID=$(curl -s -X POST http://localhost:5102/api/products -H "Authorization: Bearer $TA" -H 'Content-Type: application/json' -d '{"name":"Cable HDMI","description":"2 m","price":3.5,"stock":10}' | jq -r .id)
curl -s -X PUT http://localhost:5102/api/products/$ID -H "Authorization: Bearer $TA" -H 'Content-Type: application/json' -d '{"name":"Cable HDMI 2.1","description":"3 m","price":4.9,"stock":8}'
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5102/api/products/$ID -H "Authorization: Bearer $TA"
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5102/api/products/$ID -H "Authorization: Bearer $TA"
```

El alta correcta devuelve **201 Created** con la cabecera `Location` que apunta al recurso nuevo. Con datos inválidos, el framework responde **400** (no 422) con `ValidationProblemDetails`:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 121–128]*

```text
## ana crea con datos invalidos -> codigo real que genera el framework
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Name":["The field Name must be a string with a minimum length of 2 and a maximum length of 80."],"Price":["The field Price must be between 0,01 and 1000000."],"Stock":["The field Stock must be between 0 and 100000."]},"traceId":"00-37e569f8ae54ddfbda60d4a2d0859f6a-2d79bff4239a2351-00"}
```

La captura registra el 400 de la validación de DataAnnotations: el framework responde 400 y no 422. Un recurso inexistente responde 404, y las operaciones de modificación y baja:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 130–146]*

```text
## GET inexistente -> 404
HTTP/1.1 404 Not Found
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.5","title":"Not Found","status":404,"traceId":"00-fcd7d73d1a00887baff7c731d4ff7da6-c474b69d4f30446b-00"}

## PUT y DELETE
{"id":4,"name":"Cable HDMI 2.1","description":"3 m","price":4.9,"stock":8}
PUT status=200
HTTP/1.1 204 No Content
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel

DELETE repetido status=404
```

Se observa que un segundo `DELETE` del mismo recurso devuelve 404. Es decir, **DELETE repetido no devuelve el mismo código** que el primero (204 y luego 404), aunque el estado final del servidor sea idéntico; la idempotencia se refiere al estado del servidor, no al código de respuesta (ver [sección 1](#1-fundamentos-de-http-y-rest)).

### 10.9 Rotación del refresh token

Un refresh token sirve una sola vez. Al usarlo se obtiene un par nuevo; si se vuelve a presentar el viejo, el Auth responde 401. (En la captura, los valores del par nuevo figuran abreviados con `...` y el comando aparece con `<RA>`.) Comandos completos, ejecutados en la revisión (el primero devuelve un par nuevo; el segundo, con el mismo refresh ya usado, responde 401):

*[Fragmento ilustrativo: comandos ejecutados en la revisión]*

```bash
curl -s -X POST http://localhost:5101/auth/refresh -H 'Content-Type: application/json' -d "{\"refreshToken\":\"$RA\"}"
curl -si -X POST http://localhost:5101/auth/refresh -H 'Content-Type: application/json' -d "{\"refreshToken\":\"$RA\"}"
```

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 148–164]*

```text
## Refresh con rotacion: primer uso OK
$ curl -s -X POST http://localhost:5101/auth/refresh -d '{"refreshToken":"<RA>"}'
{
  "tokenType": "Bearer",
  "expiresIn": 20,
  "refreshExpiresIn": 120,
  "accessToken": "eyJhbGciOiJIUzI1NiIs...",
  "refreshToken": "J2BSY4rf..."
}
## Refresh REUTILIZADO (ya rotado) -> 401
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Refresh token inválido, vencido o ya usado.","status":401,"traceId":"00-b2e9faf31159cf9aa60f91fde8b5ee23-3887fb5e3968d3fe-00"}
```

### 10.10 Validar un token en el servicio Auth

`POST /auth/validate` recibe un token y responde si es válido y qué contiene. Con un token válido:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 37–58]*

```text
## /auth/validate con token valido
$ curl -s -X POST http://localhost:5101/auth/validate -H 'Content-Type: application/json' -d '{"accessToken":"<TA>"}'
{
  "valid": true,
  "error": null,
  "subject": "ana",
  "roles": [
    "Reader",
    "Admin"
  ],
  "expiresAt": "2026-11-24T18:21:20+00:00",
  "claims": {
    "aud": "restapijwt-api",
    "iss": "https://auth.ejemplo.local",
    "exp": "1795544480",
    "iat": "1795544460",
    "nbf": "1795544460",
    "sub": "ana",
    "name": "ana",
    "jti": "6759f6e58c5f4a4a8884e5197f24e052"
  }
}
```

Este endpoint existe con fines didácticos: la API **no** lo consulta para autorizar. Valida el JWT localmente, con la misma clave y los mismos parámetros ([sección 6](#6-el-servicio-rest-autenticación-jwt-bearer)). En la captura, el listado de `claims` no incluye el claim `role` porque el servicio lo presenta aparte en el campo `roles` (**No verificado** el motivo exacto: la salida lo muestra, el código de `ValidateAsync` no se analizó para esta sección).

### 10.11 El cliente de consola, completo

Con el Auth y la API en marcha, `dotnet run --project src/RestApiJwt.Client` ejecuta el guion explicado en la [sección 9](#9-el-cliente-de-consola-token-vencimiento-y-renovación). Dura unos 20 s por la espera del paso 3:

*[Capturado: Ejemplos/RestApiJwt/capturas/10-cliente-demo.txt, l. 1–28]*

```text
# 2026-11-24T15:20:41-03:00 SDK 10.0.403
$ dotnet run --no-build --project src/RestApiJwt.Client
15:20:42 info: Program[0] === 1. Primera llamada: no hay token, el cliente inicia sesión solo ===
15:20:42 info: RestApiJwt.Client.Auth.TokenProvider[0] Sin token: se solicita uno nuevo con usuario y clave.
15:20:43 info: RestApiJwt.Client.Auth.TokenProvider[0] Login correcto: token OBTENIDO (vence en 20 s).
15:20:43 info: Program[0] Listado: 2 productos -> Teclado mecánico, Monitor 27"
15:20:43 info: Program[0] === 2. Alta, consulta, modificación y baja (ABM) ===
15:20:43 info: Program[0] Creado: Id=3 Mouse inalámbrico $19.50
15:20:43 info: Program[0] Consultado: Mouse inalámbrico, stock 40
15:20:43 info: Program[0] Modificado: precio ahora $17.90, stock 35
15:20:43 info: Program[0] Borrado el producto 3
15:20:43 info: Program[0] === 3. Esperar a que el access token esté por vencer: la renovación es automática y previa ===
15:20:43 info: Program[0] Esperando 16 s sin hacer llamadas...
15:20:59 info: RestApiJwt.Client.Auth.TokenProvider[0] El access token vence en menos de 5 s (o ya venció): se renueva de forma PROACTIVA.
15:20:59 info: RestApiJwt.Client.Auth.TokenProvider[0] Token RENOVADO con refresh token (vence en 20 s).
15:20:59 info: Program[0] Listado tras la espera: 2 productos (la llamada funcionó sin errores visibles)
15:20:59 info: Program[0] === 4. Provocar un 401: token inválido -> el cliente renueva y reintenta UNA vez (en un PUT con cuerpo) ===
15:20:59 warn: RestApiJwt.Client.Auth.TokenProvider[0] La API respondió 401: se renueva el token.
15:20:59 info: RestApiJwt.Client.Auth.TokenProvider[0] Token RENOVADO con refresh token (vence en 20 s).
15:20:59 info: Program[0] PUT correcto tras el reintento: precio 61.00
15:20:59 info: Program[0] === 5. Refresh token revocado + 401: el cliente vuelve a iniciar sesión con usuario y clave ===
15:20:59 info: RestApiJwt.Client.Auth.TokenProvider[0] Demo: refresh token revocado en el servidor (204).
15:20:59 warn: RestApiJwt.Client.Auth.TokenProvider[0] La API respondió 401: se renueva el token.
15:20:59 warn: RestApiJwt.Client.Auth.TokenProvider[0] El refresh token fue rechazado: se vuelve a iniciar sesión con usuario y clave.
15:20:59 info: RestApiJwt.Client.Auth.TokenProvider[0] Login correcto: token OBTENIDO (vence en 20 s).
15:20:59 info: Program[0] Listado correcto tras re-login: 2 productos
15:20:59 info: Program[0] === Fin de la demostración ===
exit=0
```

### 10.12 OpenAPI y Scalar

El documento OpenAPI y la interfaz Scalar solo se sirven en el entorno Development. La captura registra el esquema Bearer, las respuestas declaradas por operación y las rutas probadas:

*[Capturado: Ejemplos/RestApiJwt/capturas/13-openapi-scalar.txt, l. 18–44]*

```text
  "components_securitySchemes": {
    "Bearer": {
      "type": "http",
      "description": "Pegar el access token emitido por RestApiJwt.Auth (sin el prefijo 'Bearer ').",
      "scheme": "bearer",
      "bearerFormat": "JWT"
    }
  },
  "security": [
    {
      "Bearer": []
    }
  ]
}

$ respuestas declaradas por operacion
["/api/products","get",["200","401"]]
["/api/products","post",["201","400","401","403"]]
["/api/products/{id}","get",["200","401","404"]]
["/api/products/{id}","put",["200","400","401","403","404"]]
["/api/products/{id}","delete",["204","401","403","404"]]

$ curl http://localhost:5102/scalar  /scalar/v1  /scalar/scalar.js  /openapi/v1.json
scalar -> 302  redirect=http://localhost:5102/scalar/
scalar/v1 -> 200 text/html redirect=
scalar/scalar.js -> 200 text/javascript redirect=
openapi/v1.json -> 200 application/json;charset=utf-8 redirect=
```

La ruta real de la interfaz es `/scalar/v1`; `/scalar` redirige (302) a `/scalar/`. Una captura de pantalla de la interfaz, tomada en un navegador real, está en [`Ejemplos/RestApiJwt/capturas/14-scalar.png`](Ejemplos/RestApiJwt/capturas/14-scalar.png); allí se ve la sección "Authentication: Required" y el campo "Bearer Token", donde se pega el `accessToken`. La [sección 8](#8-documentar-la-api-openapi-nativo-y-scalar) lo explica.

### 10.13 Al terminar

Detener los tres procesos (Ctrl+C) y comprobar de nuevo con `ss` que los puertos 5101 y 5102 quedaron libres.

### Puntos clave

- Los escenarios se comprueban con `curl -si` (el parámetro `-i` muestra el código y las cabeceras, que es donde está la información de diagnóstico).
- **401** = no autenticado (sin token, firmado mal, vencido); **403** = autenticado sin permiso; **400** = datos de entrada inválidos; **404** = recurso inexistente.
- Un token vencido se rechaza con `WWW-Authenticate: Bearer error="invalid_token"` y el instante de vencimiento en la descripción.
- Hay que esperar la vida del token **más** el `ClockSkew` de la API (27 s en la demo) para ver el 401 por vencimiento.
- El refresh token rotado no puede reutilizarse: el segundo uso da 401.
- Los puertos 5101 y 5102 deben comprobarse libres antes y después.

## 11. Qué simplifica el ejemplo y qué cambia en producción

**Qué se aprende.** Qué atajos se tomaron deliberadamente en el ejemplo para que sea legible y qué debe cambiar antes de usar estos patrones en un sistema real. Cada punto indica si lo respalda una fuente o si es **Criterio de esta guía**.

**Qué se necesita.** Haber leído los conceptos de tokens ([sección 2](#2-autenticación-autorización-y-tokens)) y del ejemplo ([sección 3](#3-arquitectura-del-ejemplo-tres-servicios)). Esta sección no agrega código nuevo: describe diferencias.

**Advertencia.** El ejemplo es **solo para aprendizaje** (así lo declara su README). No debe desplegarse tal cual.

### 11.1 Resumen de simplificaciones

| Aspecto | En el ejemplo | En producción | Respaldo |
|---|---|---|---|
| Transporte | HTTP sin cifrar (`http://localhost`) | Solo HTTPS | RFC 6750 §5.3; Microsoft, 2026s |
| Clave de firma | Cadena fija en `appsettings.json`, rotulada `SOLO-DESARROLLO` | Secreto fuera del código y del repositorio | Microsoft, 2026r |
| Algoritmo | HS256 (clave simétrica compartida entre Auth y API) | Clave asimétrica, con la API leyendo solo la clave pública | Criterio de esta guía; RFC 7517 para el formato de publicación |
| Refresh tokens | En memoria del Auth, se pierden al reiniciar | Almacén persistente, con rotación y detección de reutilización | RFC 9700 §4.14.2 |
| Usuarios | Dos usuarios en configuración | Proveedor de identidad o base de datos | Criterio de esta guía |
| Revocación del access token | No existe: vive hasta su `exp` | Vida corta, y lista de revocación o *introspección* si hace falta | Criterio de esta guía |
| Límites de uso | Ninguno (ni de intentos de login) | Limitación de tasa y bloqueo de intentos | Microsoft, 2026t |
| Vidas de tokens | Access 20 s, refresh 120 s (para ver la demo) | Valores acordes al riesgo (típicamente minutos y días) | Criterio de esta guía |
| Datos | Repositorio de productos en memoria | Base de datos | Criterio de esta guía |
| OpenAPI y Scalar | Solo en Development | Decidir explícitamente si se exponen | Criterio de esta guía |

### 11.2 HTTPS

**Definición.** HTTPS es HTTP sobre TLS: cifra el tráfico entre cliente y servidor. **Por qué importa:** un Bearer token es como una llave; quien lo captura puede usarlo. El RFC 6750 exige que los clientes usen siempre TLS (https) o seguridad de transporte equivalente al hacer peticiones con bearer tokens, y señala que no hacerlo expone el token a numerosos ataques (IETF, 2012a, sección 5.3).

**Qué hace el ejemplo.** Opera en HTTP porque corre solo en `localhost`; la API desactiva la exigencia de HTTPS para metadatos con `options.RequireHttpsMetadata = false` (`RestApiJwt.Api/Program.cs`, l. 77), y el propio comentario del código dice que en producción se deja el valor por defecto. Las opciones de `JwtBearer` documentan que esa propiedad vale `true` por defecto y que debe desactivarse solo en entornos de desarrollo (documentación XML de `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.14, instalada localmente).

**Qué cambia.** Microsoft indica que los proyectos de Web API deben no escuchar en HTTP o cerrar la conexión con 400 sin atender la petición, y señala que la redirección de HTTP a HTTPS falla en la solicitud previa de CORS (`ERR_INVALID_REDIRECT`) y que las APIs pueden rechazar HTTP en lugar de redirigir con `UseHttpsRedirection` (Microsoft, 2026s). **No verificado:** el ejemplo no se ejecutó con HTTPS (no se evaluó el certificado de desarrollo).

*Error típico:* dejar `RequireHttpsMetadata = false` "porque así funcionaba en desarrollo".

### 11.3 Secretos

**Definición.** Un secreto es un dato cuya filtración compromete el sistema: aquí, la clave con la que se firman los tokens. Quien la conozca puede **fabricar tokens válidos**.

Microsoft indica que nunca deben almacenarse contraseñas ni otros datos sensibles en el código fuente ni en archivos de configuración, que los secretos de producción no deben usarse en desarrollo o pruebas, y que deben obtenerse por un medio controlado como Azure Key Vault (Microsoft, 2026r). La misma fuente advierte que el *Secret Manager* (`dotnet user-secrets`) **no cifra** los secretos y es solo para desarrollo, y que las variables de entorno suelen guardarse en texto plano (Microsoft, 2026r). Para sustituir un valor jerárquico por variable de entorno se usa el doble guion bajo en lugar de los dos puntos, porque Bash no admite `:` (Microsoft, 2026r), por ejemplo `Jwt__SigningKey`.

**Qué hace el ejemplo.** La clave está en `appsettings.json` de Auth y de Api, con el prefijo `SOLO-DESARROLLO`. Además, ambas opciones se validan al arrancar (`ValidateOnStart`): si falta la clave o es corta, el servicio no inicia (comentario de `Auth/Program.cs`, l. 18).

**Qué cambia.** La clave se saca del repositorio y de los archivos desplegados. Una clave HMAC debe ser aleatoria y con suficiente entropía; el RFC 8725 prohíbe usar contraseñas memorizables directamente como clave de un algoritmo como HS256 (IETF, 2020, sección 3.5). El extracto leído no fija una longitud mínima en bits; el ejemplo exige al menos 32 bytes (`Auth/Options/JwtOptions.cs`, l. 20–21: `[MinLength(32)]`, con el comentario "HMAC-SHA256 exige al menos 256 bits = 32 bytes"; esa cifra la declara el ejemplo y esta guía no la verificó en una fuente externa).

### 11.4 Claves simétricas frente a asimétricas

**Definición.** Con **HS256** (HMAC con SHA-256) la misma clave **firma y verifica**: Auth y API comparten el secreto. Con un algoritmo **asimétrico** (por ejemplo, RS256, firma RSA) el emisor firma con una clave privada y los demás verifican con una clave pública que puede divulgarse.

**Por qué importa (Criterio de esta guía).** Con HS256, cada servicio que valida tokens posee también la capacidad de fabricarlos. Con claves asimétricas, la API solo necesita la clave pública y una filtración en la API no permite emitir tokens.

**JWKS.** Un *JWK Set* es un objeto JSON que representa un conjunto de claves JWK, con un miembro `keys` que es un arreglo de claves (IETF, 2015d, sección 5). El parámetro `kid` (identificador de clave) sirve para elegir una clave concreta, por ejemplo durante una rotación (IETF, 2015d, sección 4.5). Las opciones de `JwtBearer` incluyen `Authority`, `MetadataAddress` (punto de descubrimiento de metadatos) y `RefreshOnIssuerKeyNotFound`, que según su documentación XML intenta recargar los metadatos tras una `SecurityTokenSignatureKeyNotFoundException` y permite recuperarse ante un cambio de clave de firma; está habilitada por defecto (documentación XML de `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.14). **No verificado:** el ejemplo no configura `Authority` ni publica un JWKS; no se probó esa variante.

### 11.5 Refresh tokens: almacenamiento, rotación y reutilización

El ejemplo guarda el **hash SHA-256** del refresh token (no el valor) y lo consume con `TryRemove`, una operación atómica sobre `ConcurrentDictionary` (`RefreshTokenStore.cs`, l. 34 y comentarios), de modo que dos peticiones simultáneas con el mismo token no pueden ganar las dos. Almacenar el hash y no el valor es **Criterio de esta guía**: si se filtra el almacén, los valores guardados no sirven como tokens.

El RFC 9700 (sección 4.14.2) establece que los refresh tokens de clientes públicos deben estar restringidos al remitente o usar rotación; con rotación se emite un refresh token nuevo en cada respuesta de refresco y se invalida el anterior, y si se detecta el uso de un token ya invalidado el servidor revoca el token activo, porque no puede saber cuál de las dos partes es la legítima. Añade que los servidores pueden revocar refresh tokens automáticamente ante eventos de seguridad (cambio de contraseña, cierre de sesión) y que deberían expirar por inactividad (IETF, 2025, sección 4.14.2).

**Qué hace y qué no hace el ejemplo.** Implementa la rotación (reutilizar un refresh da 401; captura de la [sección 10](#109-rotación-del-refresh-token)). **No** implementa la revocación en cascada al detectar reutilización, ni persistencia, ni expiración por inactividad: son mejoras de producción. En particular, `POST /auth/revoke` invalida solo el refresh token; el access token ya emitido sigue siendo válido hasta su `exp` (comentario de `AuthEndpoints.cs`, l. 40).

### 11.6 Revocar un access token

Un JWT firmado es **autosuficiente**: la API lo valida sin consultar al Auth. La contrapartida es que **no se puede "anular" antes de su vencimiento** sin añadir un mecanismo extra. Las opciones habituales son vidas muy cortas (lo que hace el ejemplo, en exceso: 20 s para la demostración), una lista de tokens revocados consultada en cada petición o la consulta al emisor en cada petición (*introspección*). Todo esto es **Criterio de esta guía**; el ejemplo solo ofrece `/auth/validate`, que no usa la API.

### 11.7 Límites de uso y contraseñas

**Limitación de tasa.** *ASP.NET Core* incluye un *middleware* de limitación de tasa (`Microsoft.AspNetCore.RateLimiting`) que ofrece los algoritmos de ventana fija, ventana deslizante, cubeta de tokens (*token bucket*) y concurrencia (Microsoft, 2026t). Ese middleware mantiene sus contadores en memoria de cada instancia, por lo que con varias instancias cada una aplica sus propios límites y el límite efectivo es el configurado multiplicado por el número de instancias; para un límite único hay que aplicarlo en una capa compartida, como un API gateway (Microsoft, 2026t). La misma página advierte que, si las particiones se crean a partir de datos del usuario (por ejemplo, la IP), la aplicación puede quedar expuesta a ataques de denegación de servicio (Microsoft, 2026t). El ejemplo **no** lo configura: el endpoint `/auth/token` admite intentos ilimitados (el README lo declara).

**Contraseñas.** El ejemplo no guarda claves en claro: usa `PasswordHasher<string>` del framework compartido (`Microsoft.Extensions.Identity.Core`), con hashes de sal aleatoria (capturas/03-hashes-demo.txt, l. 5), y compara contra un hash de relleno si el usuario no existe (`Auth/Services/UserStore.cs`, l. 20–27). En producción, las cuentas viven en un proveedor de identidad o una base de datos.

### 11.8 Validación del token en la API: lo que ya hace el ejemplo y por qué importa

Aunque el ejemplo es simplificado, la validación de la API sigue prácticas del RFC 8725: restringir los algoritmos aceptados (`ValidAlgorithms = [HS256]`; IETF, 2020, sección 3.1), comprobar emisor y audiencia (secciones 3.8 y 3.9) y exigir un tipo explícito en la cabecera (`ValidTypes = ["at+jwt"]`; sección 3.11 recomienda tipado explícito para usos nuevos de JWT). El comentario de `Api/Program.cs` (l. 81–82) dice que, según la documentación de Microsoft, los valores por defecto ya son seguros, y que el ejemplo los escribe de forma explícita solo con fin didáctico. Esta guía no verificó esa afirmación sobre los valores por defecto.

### 11.9 Qué no cubre esta guía

HTTPS de desarrollo, CORS, *scopes* y OAuth 2.0 completo (flujos de autorización con terceros), OpenID Connect, observabilidad y auditoría, despliegue y contenedores, pruebas automáticas, versionado de la API. **No verificado:** ninguno de ellos se probó.

### Puntos clave

- El ejemplo es **solo para aprendizaje**: HTTP, clave simétrica en un archivo, usuarios y refresh tokens en memoria, sin límites de uso.
- En producción: **HTTPS siempre**, secretos fuera del código, preferir **claves asimétricas** y publicar la clave pública (JWKS), y almacén persistente de refresh tokens con rotación.
- Un access token no se puede revocar antes de su `exp` sin mecanismo adicional; por eso se emite con vida corta.
- Limitar la tasa de peticiones, sobre todo en el inicio de sesión; el *middleware* de ASP.NET Core cuenta por instancia.
- Los refresh tokens se guardan como hash y se consumen de forma atómica (ya así en el ejemplo).
- Todo lo rotulado "Criterio de esta guía" es una recomendación razonada, no un requisito de una fuente.

## 12. Problemas frecuentes y cómo diagnosticarlos

**Qué se aprende.** Un catálogo de síntomas, causas y comprobaciones, **limitado a lo que se reprodujo al construir el ejemplo o a lo que la documentación oficial describe**. Cada entrada indica su evidencia; si no se pudo reproducir, se dice.

**Qué se necesita.** `curl -si` para ver código y cabeceras, y los registros (logs) de los tres procesos. Primera regla de diagnóstico: **mirar el código de estado y la cabecera `WWW-Authenticate`** antes de tocar el código.

### 12.1 Tabla de diagnóstico rápido

| Síntoma | Causa probable | Dónde se comprobó |
|---|---|---|
| 401 con `WWW-Authenticate: Bearer` (sin más) | No se envió la cabecera `Authorization` | 12.2 |
| 401 con `error="invalid_token"` y "expired" | El token venció (y pasó el `ClockSkew`) | 12.3 |
| 401 con `invalid_token` y "signature key was not found" | Firma alterada o token firmado con otra clave | 12.4 |
| 403 | El usuario está autenticado pero no tiene el rol | 12.5 |
| 400 con `errors` | Validación de DataAnnotations fallida | 12.6 |
| 500 al validar un `record` | Atributos con `[property: ...]` en un `record` posicional | 12.7 |
| `InvalidOperationException: The request message was already sent` | Se reenvió el mismo `HttpRequestMessage` | 12.8 |
| 401 al renovar con refresh | Refresh reutilizado, revocado o vencido | 12.9 |
| 404 en `/scalar` o redirección inesperada | Ruta equivocada, o entorno distinto de Development | 12.10 |
| `NU1507` al restaurar | Gestión central de paquetes con varios orígenes de NuGet | 12.11 |
| Variable de entorno no se aplica | Separador `:` en lugar de `__` | 12.12 |

### 12.2 401 sin más: falta el token

**Síntoma.** La API responde 401 y `WWW-Authenticate: Bearer`, sin atributo `error`.
**Causa.** La petición no lleva `Authorization: Bearer <token>`.
**Comprobación.** Reproducido:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 70–78]*

```text
$ curl -si http://localhost:5102/api/products
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked
WWW-Authenticate: Bearer

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-be5ed025458dc1df54ff3c82c52c1059-80067f7ea72e2a2f-00"}
```

**Solución.** Agregar la cabecera. *Error típico:* escribir `Authorization: <token>` sin la palabra `Bearer`, o poner comillas dentro del valor. **No verificado:** esas dos variantes no se reprodujeron en esta guía.

### 12.3 401 por token vencido

**Síntoma.** `WWW-Authenticate: Bearer error="invalid_token", error_description="The token expired at '...'"`.
**Causa.** Se superó `exp` más la tolerancia `ClockSkew` de la API.
**Comprobación.** Reproducido:

*[Capturado: Ejemplos/RestApiJwt/capturas/12-token-vencido.txt, l. 7–9]*

```text
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
WWW-Authenticate: Bearer error="invalid_token", error_description="The token expired at '11/24/2026 18:21:21'"
```

**Solución.** Renovar con el refresh token o iniciar sesión de nuevo (el cliente de la [sección 9](#9-el-cliente-de-consola-token-vencimiento-y-renovación) lo hace solo). Si se prueba a mano, esperar la vida del token más el `ClockSkew`. El RFC 6750 define este caso: `invalid_token` para tokens vencidos, revocados o mal formados, con respuesta 401, y el cliente puede pedir un token nuevo y reintentar (IETF, 2012a, sección 3.1).

### 12.4 401 con "The signature key was not found"

**Síntoma.** `error="invalid_token", error_description="The signature key was not found"`.
**Causa.** La firma no corresponde a la clave configurada en la API: token manipulado, o emitido con otra clave (por ejemplo, claves distintas entre Auth y API).
**Comprobación.** Reproducido con un token cuya firma se alteró:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 90–97]*

```text
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked
WWW-Authenticate: Bearer error="invalid_token", error_description="The signature key was not found"

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-e2aa8d486e3ed1a972f84cf742c0a932-04d2ff67e954f4b1-00"}
```

**Aviso.** El texto sugiere "falta la clave" aunque la causa fue una firma alterada. Para descartar una configuración errónea, comprobar que `Jwt:SigningKey`, `Jwt:Issuer` y `Jwt:Audience` coinciden en `appsettings.json` del Auth y de la API. Que haya que mantener esos valores idénticos es consecuencia de usar HS256 (ver [sección 11](#114-claves-simétricas-frente-a-asimétricas)).

### 12.5 403 en lugar de 200

**Síntoma.** El usuario puede leer pero al escribir recibe 403.
**Causa.** La política `ProductsWrite` exige el rol `Admin`; `luis` solo tiene `Reader`.
**Comprobación.** Reproducido (ver [10.8](#108-permisos-403-201-400-404-put-y-delete)):

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 102–108]*

```text
HTTP/1.1 403 Forbidden
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-4dc2713d236afe43b5aac7ce1013d30e-d25bb074b53ffa5c-00"}
```

**Solución.** Usar un usuario con el rol necesario, o cambiar la política ([sección 6](#6-el-servicio-rest-autenticación-jwt-bearer)). Para que `RequireRole` encuentre el rol, la API conserva el nombre de claim del token (`MapInboundClaims = false`) y declara `RoleClaimType = "role"` (`Api/Program.cs`, l. 79 y 96). Las opciones de `JwtBearer` documentan que `MapInboundClaims` vale `true` por defecto, y que con `true` se traducen los tipos de claim (documentación XML de `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.14). **No verificado:** qué ocurre exactamente si se deja el valor por defecto con este token; el ejemplo siempre usó la configuración mostrada.

### 12.6 400 en lugar de 422 en validaciones

**Síntoma.** Datos inválidos devuelven 400 y un cuerpo `ValidationProblemDetails`, no 422.
**Causa.** Con `[ApiController]`, el framework responde automáticamente 400 cuando el modelo no cumple los atributos de DataAnnotations.
**Comprobación.** Reproducido (ver [10.8](#108-permisos-403-201-400-404-put-y-delete)):

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 121–128]*

```text
## ana crea con datos invalidos -> codigo real que genera el framework
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json; charset=utf-8
Date: Tue, 24 Nov 2026 18:21:00 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"Name":["The field Name must be a string with a minimum length of 2 and a maximum length of 80."],"Price":["The field Price must be between 0,01 and 1000000."],"Stock":["The field Stock must be between 0 and 100000."]},"traceId":"00-37e569f8ae54ddfbda60d4a2d0859f6a-2d79bff4239a2351-00"}
```

Se observa que el mensaje usa coma decimal (`0,01`): refleja la cultura del equipo donde se ejecutó. **No verificado** cómo se determina esa cultura en el servidor; es un detalle del entorno de captura.

### 12.7 500 con atributos de validación en un `record`

**Síntoma.** Una petición a un endpoint con un `record` posicional produce una excepción `InvalidOperationException` y respuesta 500.
**Causa.** En un `record` posicional los atributos de validación deben ir **sobre el parámetro**, no con el destino `[property: ...]`. Así se observó al ejecutar el ejemplo durante su construcción (MVC lanzó la excepción; no hay captura) y quedó anotado en el comentario de `ProductDtos.cs`:

*[Compilado: Ejemplos/RestApiJwt/src/RestApiJwt.Api/Models/ProductDtos.cs, l. 5–15]*

```csharp
/// <summary>
/// Datos de entrada para crear (POST) o reemplazar (PUT) un producto. Las reglas son atributos de DataAnnotations:
/// con [ApiController], si no se cumplen, el framework responde 400 solo, sin escribir un "if" en el controller.
/// Los atributos van directamente sobre los parámetros del record (SIN "property:"): MVC lanza InvalidOperationException
/// si encuentra validación sobre la propiedad de un record posicional (comprobado al ejecutar este ejemplo).
/// </summary>
public sealed record ProductRequest(
    [Required, StringLength(80, MinimumLength = 2)] string Name,
    [StringLength(300)] string? Description,
    [Range(0.01, 1_000_000)] decimal Price,
    [Range(0, 100_000)] int Stock);
```

**Evidencia.** El comentario del código documenta el hallazgo; **no hay captura** del error (el código corregido es el que se ejecutó en las demás capturas). En el servicio Auth, en cambio, se usa `[property: ...]` porque allí la validación es manual, con `Validator.TryValidateObject` (`AuthEndpoints.cs`, l. 58–66).

### 12.8 `The request message was already sent`

**Síntoma y causa.** Al reintentar una petición con la misma instancia de `HttpRequestMessage`.
**Comprobación.** Reproducido (captura de la [sección 9.7](#97-el-handler-agregar-el-token-y-reintentar)):

*[Capturado: Ejemplos/RestApiJwt/capturas/15-reenvio-peticion.txt, l. 3–4]*

```text
$ dotnet run
InvalidOperationException: The request message was already sent. Cannot send the same request message multiple times.
```

**Solución.** Construir una petición nueva a partir de la original (método, URL, cabeceras y cuerpo guardado en memoria), como hace `Clone` en `BearerTokenHandler`.

### 12.9 401 al renovar con el refresh token

**Síntoma.** `POST /auth/refresh` responde 401 con el título "Refresh token inválido, vencido o ya usado."
**Causa.** El refresh token ya se usó (rotación), fue revocado o venció.
**Comprobación.** Reproducido:

*[Capturado: Ejemplos/RestApiJwt/capturas/11-curl-flujos.txt, l. 157–164]*

```text
## Refresh REUTILIZADO (ya rotado) -> 401
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json
Date: Tue, 24 Nov 2026 18:20:59 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Refresh token inválido, vencido o ya usado.","status":401,"traceId":"00-b2e9faf31159cf9aa60f91fde8b5ee23-3887fb5e3968d3fe-00"}
```

**Solución.** Iniciar sesión de nuevo. El cliente de la [sección 9](#9-el-cliente-de-consola-token-vencimiento-y-renovación) lo hace solo (captura de la [sección 10.11](#1011-el-cliente-de-consola-completo), paso 5). *Error típico:* dos procesos o hilos que usan el mismo refresh a la vez; el primero lo consume y el segundo recibe 401, lo que el semáforo de `TokenProvider` evita dentro de un proceso.

### 12.10 Scalar no aparece

**Síntoma.** `/scalar` responde con una redirección o 404.
**Causas y comprobaciones.**
- `/scalar` redirige (302) a `/scalar/`; la ruta que responde 200 es `/scalar/v1` (captura de la [sección 10.12](#1012-openapi-y-scalar)).
- OpenAPI y Scalar solo se mapean si `app.Environment.IsDevelopment()` (`Api/Program.cs`, l. 56–64). Sin `ASPNETCORE_ENVIRONMENT=Development` no existen. `launchSettings.json` lo fija con `dotnet run` y el perfil `http`; con otro mecanismo de arranque, la variable debe definirse a mano.

### 12.11 `NU1507` al restaurar

**Síntoma.** Con la gestión central de paquetes (`Directory.Packages.props`) y `TreatWarningsAsErrors`, la restauración falló con el error `NU1507` en una máquina con **dos orígenes de paquetes** configurados.
**Solución aplicada.** Un `nuget.config` con un único origen (nuget.org) en la raíz del ejemplo.
**Evidencia.** Se observó al construir el ejemplo; **no hay captura** y no se reprodujo en esta guía. **No verificado:** el texto exacto del mensaje y la documentación oficial del código `NU1507`.

### 12.12 Variables de entorno con `:`

**Síntoma.** Una clave jerárquica de configuración (`Jwt:SigningKey`) no se aplica desde una variable de entorno en Linux.
**Causa documentada.** El separador `:` no funciona con claves jerárquicas de variables de entorno en todas las plataformas (Bash no lo admite); el doble guion bajo funciona en todas y se reemplaza automáticamente por `:` (Microsoft, 2026r). Ejemplo: `Jwt__SigningKey`. **No verificado:** no se probó este mecanismo con los servicios del ejemplo.

### 12.13 El cliente avisa "¿Están corriendo el Auth y la Api?"

**Síntoma.** El cliente termina con el mensaje de error de `Program.cs`, l. 86, y código de salida 1.
**Causa.** Los servicios no están levantados, o los puertos o URLs de `appsettings.json` (`AuthBaseUrl`, `ApiBaseUrl`) no coinciden. **No verificado:** esa rama no se ejecutó.

### Puntos clave

- Diagnosticar por **código de estado + `WWW-Authenticate`**: sin atributo `error` = falta token; `invalid_token` = token inválido (vencido o firma).
- **401** se arregla con un token válido; **403** con un usuario o rol distinto.
- Las claves y los parámetros de validación (`Issuer`, `Audience`, `SigningKey`) deben coincidir entre Auth y API.
- En un `record` posicional, los atributos de validación van sobre el parámetro, sin `property:`.
- Una petición HTTP no se reenvía: se copia.
- Toda entrada de esta sección dice si fue reproducida, documentada o no verificada.

## Anexo A. Glosario

Definiciones breves; cada sección de la guía vuelve a definir sus términos donde los usa.

| Término | Definición breve |
|---|---|
| **401 / 403** | 401 Unauthorized: la petición no trae una identidad válida; 403 Forbidden: la identidad es válida pero no tiene permiso. |
| **ABM** | Alta, baja y modificación: las operaciones básicas sobre un recurso (en inglés, CRUD). |
| **Access token** | Credencial de corta vida que el cliente presenta a la API en `Authorization: Bearer`. |
| **API REST** | Interfaz que expone recursos mediante URL y verbos HTTP, con representaciones (aquí, JSON). |
| **Audiencia (`aud`)** | Claim que indica a qué servicio va destinado el token; la API debe rechazar los que no la nombran. |
| **Autenticación** | Establecer **quién** es el solicitante. |
| **Autorización** | Decidir **qué puede hacer** un solicitante ya identificado. |
| **Base64URL** | Variante de Base64 apta para URL; codifica las partes de un JWT. Codificar no es cifrar. |
| **Bearer** | Esquema de autenticación en el que quien "porta" (*bearer*) el token puede usarlo; no se exige otra prueba. |
| **CancellationToken** | Objeto que permite avisar a una operación en curso que debe cancelarse (por ejemplo, si el cliente cierra la conexión). |
| **Claim** | Afirmación dentro de un token: par nombre-valor (por ejemplo `sub`, `role`). |
| **Claim registrado** | Claim con nombre definido por el estándar JWT (`iss`, `sub`, `aud`, `exp`, `nbf`, `iat`, `jti`). |
| **ClockSkew** | Tolerancia de diferencia de reloj con que la API acepta tokens ya vencidos. |
| **Controlador (controller)** | Clase que agrupa los endpoints de un recurso en ASP.NET Core. |
| **CPM** | *Central Package Management*: versiones de paquetes fijadas en un único archivo (`Directory.Packages.props`). |
| **Código de estado** | Número de tres cifras con el que el servidor resume el resultado de una petición (200, 201, 400, 401, 403, 404...). |
| **DelegatingHandler** | Eslabón de la cadena de `HttpClient` que ve peticiones y respuestas. |
| **DI (inyección de dependencias)** | Técnica por la que una clase declara lo que necesita (en el constructor) y el contenedor se lo entrega. |
| **DTO** | *Data Transfer Object*: tipo que representa los datos que entran o salen de la API. |
| **Emisor (`iss`)** | Claim con la identidad del servicio que emitió el token. |
| **Endpoint** | Combinación de ruta y verbo que atiende una operación. |
| **Esquema de autenticación** | Nombre con que se registra un mecanismo de autenticación en ASP.NET Core (aquí, `Bearer`). |
| **Expiración (`exp`)** | Claim con el instante en que el token deja de ser válido. |
| **FallbackPolicy** | Política de autorización que se aplica a los endpoints que no declaran ninguna; el ejemplo no define una. |
| **HS256** | Firma HMAC con SHA-256: clave simétrica compartida. |
| **HTTPS** | HTTP sobre TLS: tráfico cifrado. |
| **Idempotencia** | Propiedad de una operación cuyo efecto sobre el servidor es el mismo si se repite. |
| **IHttpClientFactory** | Fábrica de `HttpClient` con ciclo de vida administrado y clientes con nombre o tipados. |
| **JWKS** | *JSON Web Key Set*: conjunto de claves públicas publicado en JSON. |
| **JWS** | *JSON Web Signature*: estructura firmada que usan los JWT firmados; en forma compacta son tres partes separadas por puntos. |
| **JWT** | *JSON Web Token*: token con cabecera, cuerpo (claims) y firma, cada parte en Base64URL. |
| **`MapInboundClaims`** | Opción de `JwtBearerOptions` que, con `true` (valor por defecto), traduce los nombres de claim entrantes mediante un mapa; el ejemplo la fija en `false`. |
| **Middleware / pipeline** | Cadena ordenada de componentes por los que pasa cada petición HTTP en ASP.NET Core; el orden importa. |
| **Minimal API** | Estilo de ASP.NET Core que declara endpoints con funciones en lugar de clases. |
| **NumericDate** | Instante expresado como segundos desde 1970-01-01 UTC; es el formato de `exp`, `nbf` e `iat`. |
| **OpenAPI** | Especificación que describe una API REST en un documento (JSON o YAML). |
| **Patrón Options** | Forma de leer la configuración como clases tipadas inyectadas (`IOptions<T>`). |
| **Política de autorización** | Conjunto de requisitos con nombre (por ejemplo, tener el rol `Admin`) que se exige a un endpoint. |
| **ProblemDetails** | Formato estándar de cuerpo de error (`application/problem+json`). |
| **`record`** | Tipo de C# pensado para datos, con igualdad por valores; el ejemplo lo usa para los DTO. |
| **Recurso** | Cosa que la API expone y que se identifica con una URL (por ejemplo, un producto). |
| **Refresh token** | Credencial opaca que sirve para pedir un access token nuevo; aquí de un solo uso. |
| **Renovación proactiva** | Renovar el token antes de enviar la petición porque está por vencer. |
| **Renovación reactiva** | Renovar tras recibir un 401 y reintentar. |
| **Rol** | Claim que agrupa permisos (`Admin`, `Reader`); se usa con `[Authorize(Roles = ...)]` o con políticas. |
| **Rotación** | Emitir un refresh token nuevo en cada uso e invalidar el anterior. |
| **Scalar** | Interfaz web para explorar y probar una API a partir de su documento OpenAPI. |
| **Secreto** | Dato cuya filtración compromete el sistema (por ejemplo, la clave de firma). |
| **SemaphoreSlim** | Primitiva de sincronización que admite `await`; limita la concurrencia. |
| **TimeProvider** | Abstracción de la hora actual, sustituible en pruebas. |
| **TLS** | Protocolo de cifrado de transporte usado por HTTPS. |
| **Token** | Cadena que representa una credencial o un permiso. |
| **`TokenValidationParameters`** | Objeto que define qué comprueba la API de cada token: firma, emisor, audiencia, vencimiento, tipo. |
| **Transformer (OpenAPI)** | Código que modifica el documento OpenAPI mientras se genera; el ejemplo lo usa para declarar el esquema Bearer. |
| **Verbo HTTP** | Método de la petición (GET, POST, PUT, DELETE...) que indica la acción pedida sobre el recurso. |
| **WWW-Authenticate** | Cabecera de respuesta que indica el esquema de autenticación esperado y, si aplica, el error. |

## Anexo B. Versiones y entorno validado

Todo lo de este anexo salió de archivos del ejemplo o de capturas; lo que no se pudo comprobar se rotula.

| Elemento | Valor | Origen |
|---|---|---|
| SDK de .NET | 10.0.403 | `global.json` (`rollForward: latestPatch`) y `capturas/00-entorno.txt` |
| Runtime | `Microsoft.NETCore.App` y `Microsoft.AspNetCore.App` 10.0.14 | `dotnet --list-runtimes` en el equipo donde se validó el ejemplo (también figura 8.0.33) |
| Marco de destino | `net10.0` | `Directory.Build.props` |
| Lenguaje | C# 14 (valor por defecto de `net10.0`; no se fija `LangVersion`) | comentario de `Directory.Build.props`; Microsoft, 2026m indica que la versión por defecto sigue al `TargetFramework` |
| Sistema operativo de las pruebas | Debian 12, `linux-x64` | `capturas/00-entorno.txt` |
| Solución | `RestApiJwt.slnx` (formato por defecto de `dotnet new sln` en este SDK) | `capturas/00-entorno.txt`, l. 58–62 |

Paquetes con versión fija (gestión central):

*[Compilado: Ejemplos/RestApiJwt/Directory.Packages.props, l. 1–28]*

```xml
<Project>
  <!--
    Central Package Management (CPM): las versiones de TODOS los paquetes se declaran aquí, con número fijo
    (sin comodines). Los .csproj solo escriben <PackageReference Include="..." /> sin Version.
  -->
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Microsoft.AspNetCore.Authentication.JwtBearer" Version="10.0.14" />
    <PackageVersion Include="Microsoft.AspNetCore.OpenApi" Version="10.0.14" />
    <PackageVersion Include="Scalar.AspNetCore" Version="2.18.0" />
    <PackageVersion Include="Microsoft.Extensions.Hosting" Version="10.0.14" />
    <PackageVersion Include="Microsoft.Extensions.Http" Version="10.0.14" />
  </ItemGroup>
  <!--
    Parche de seguridad (2026-12-15): JwtBearer 10.0.14 trae Microsoft.Bcl.Cryptography 10.0.2, con una
    vulnerabilidad alta (GHSA-jhxf-6qff-p2jg); NuGet la informa como NU1903 y aquí los avisos son error.
    Con el pinning transitivo de CPM, la versión de abajo reemplaza a la transitiva sin tocar los .csproj.
    Se quita cuando JwtBearer pida la 10.0.16 o una mayor.
  -->
  <PropertyGroup>
    <CentralPackageTransitivePinningEnabled>true</CentralPackageTransitivePinningEnabled>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Microsoft.Bcl.Cryptography" Version="10.0.16" />
  </ItemGroup>
</Project>
```

| Paquete | Versión | Proyecto |
|---|---|---|
| `Microsoft.AspNetCore.Authentication.JwtBearer` | 10.0.14 | Api y Auth |
| `Microsoft.AspNetCore.OpenApi` | 10.0.14 | Api |
| `Scalar.AspNetCore` | 2.18.0 | Api |
| `Microsoft.Extensions.Hosting` | 10.0.14 | Client |
| `Microsoft.Extensions.Http` | 10.0.14 | Client |

La asignación de paquetes a proyectos sale de las líneas `PackageReference` de cada `.csproj` (`RestApiJwt.Api.csproj` l. 4–6, `RestApiJwt.Auth.csproj` l. 5 y `RestApiJwt.Client.csproj` l. 8–9); los proyectos se describen en la [sección 4](#4-la-solución-y-los-proyectos-en-net-10). Dependencia transitiva verificada: `Microsoft.OpenApi` 2.12.2. Evidencia: el `.nuspec` de `Microsoft.AspNetCore.OpenApi` 10.0.14 declara la dependencia `Microsoft.OpenApi` `[2.12.2, 3.0.0)`, y `obj/project.assets.json` de una compilación limpia (`dotnet build`, 0 advertencias y 0 errores) resuelve `Microsoft.OpenApi/2.12.2` (comprobado en la revisión de esta guía). **No verificado:** el resto de las dependencias transitivas.

Servicios del ejemplo: Auth en `http://localhost:5101`, Api en `http://localhost:5102`. Valores de demostración: access token de 20 s, refresh token de 120 s, `ClockSkew` de la API de 5 s y margen de renovación del cliente de 5 s (README del ejemplo y `appsettings.json`).

## Anexo C. Referencias

Todas las fuentes se leyeron con la herramienta de acceso web el 2026-11-24, salvo las marcadas como locales. Las fechas de Microsoft son el `ms.date` de cada página; en los RFC, el año es el de publicación (comprobado en el encabezado del documento). Las páginas de Microsoft Learn se pidieron con `view=aspnetcore-10.0`; el texto servido correspondía a la versión por defecto (11.0), con bloques por rango de versiones, y solo se usó contenido dentro de rangos que incluyen 10.0. Cuando de una fuente se leyó solo una parte, se indica en la entrada y lo no leído se considera **no verificado**.

### C.1 Estándares (IETF)

- **IETF, 2012a.** RFC 6750, *The OAuth 2.0 Authorization Framework: Bearer Token Usage*. Secciones 1.2, 2.1, 3, 3.1 y 5.3. La sección 3 se leyó en la forma resumida que devolvió la herramienta. <https://www.rfc-editor.org/rfc/rfc6750>
- **IETF, 2012b.** RFC 6749, *The OAuth 2.0 Authorization Framework*. Secciones 1.4 y 1.5; la sección 6 no se leyó. <https://www.rfc-editor.org/rfc/rfc6749>
- **IETF, 2015a.** RFC 7519, *JSON Web Token (JWT)*. Definición, estructura y secciones 2, 4.1 y 4.1.4. <https://www.rfc-editor.org/rfc/rfc7519>
- **IETF, 2015b.** RFC 7515, *JSON Web Signature (JWS)*. Definición y sección 3.1 (los primeros 100000 caracteres); las consideraciones de seguridad no se leyeron. <https://www.rfc-editor.org/rfc/rfc7515>
- **IETF, 2015c.** RFC 7518, *JSON Web Algorithms (JWA)*. Secciones 3.1 y 3.2. <https://www.rfc-editor.org/rfc/rfc7518>
- **IETF, 2015d.** RFC 7517, *JSON Web Key (JWK)*. Secciones 4.5 y 5. <https://www.rfc-editor.org/rfc/rfc7517>
- **IETF, 2020.** RFC 8725, *JSON Web Token Best Current Practices*. Secciones 3.1, 3.5, 3.8, 3.9 y 3.11. <https://www.rfc-editor.org/rfc/rfc8725>
- **IETF, 2021.** RFC 9068, *JSON Web Token (JWT) Profile for OAuth 2.0 Access Tokens*. Secciones 2.1, 2.2 y 4. <https://www.rfc-editor.org/rfc/rfc9068>
- **IETF, 2022.** RFC 9110, *HTTP Semantics*. Secciones 9.2.1, 9.2.2, 9.3.3 a 9.3.5, 15.3 y la introducción de 15.5; las secciones 15.5.1, 15.5.2, 15.5.4 y 15.5.5 no se pudieron leer (la página llegó truncada). <https://www.rfc-editor.org/rfc/rfc9110>
- **IETF, 2025.** RFC 9700, *Best Current Practice for OAuth 2.0 Security*. Secciones 2.2.2 y 4.14 (4.14.2). <https://www.rfc-editor.org/rfc/rfc9700>

### C.2 Documentación de Microsoft

- **Microsoft, 2026a.** *Overview of ASP.NET Core Authentication* (`ms.date` 2026-10-27). <https://learn.microsoft.com/en-us/aspnet/core/security/authentication/?view=aspnetcore-10.0>
- **Microsoft, 2026b.** *Introduction to authorization in ASP.NET Core* (`ms.date` 2026-09-18). <https://learn.microsoft.com/en-us/aspnet/core/security/authorization/introduction?view=aspnetcore-10.0>
- **Microsoft, 2026c.** *Configure JWT bearer authentication in ASP.NET Core* (`ms.date` 2026-11-18). <https://learn.microsoft.com/en-us/aspnet/core/security/authentication/configure-jwt-bearer-authentication?view=aspnetcore-10.0>
- **Microsoft, 2026d.** *Create web APIs with ASP.NET Core* (`ms.date` 2026-05-06). <https://learn.microsoft.com/en-us/aspnet/core/web-api/?view=aspnetcore-10.0>
- **Microsoft, 2026e.** *Overview of OpenAPI support in ASP.NET Core API apps* (`ms.date` 2026-08-28). <https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/overview?view=aspnetcore-10.0>
- **Microsoft, 2026f.** *Customize OpenAPI documents* (`ms.date` 2026-10-21). <https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/customize-openapi?view=aspnetcore-10.0>
- **Microsoft, 2026g.** *Generate OpenAPI documents* (`ms.date` 2026-10-16). Solo se leyeron las líneas sobre `/openapi/{documentName}.json` y `ProducesResponseType`. <https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/aspnetcore-openapi?view=aspnetcore-10.0>
- **Microsoft, 2026h.** *Policy-based authorization in ASP.NET Core* (`ms.date` 2026-09-18). <https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0>
- **Microsoft, 2026i.** *Handle errors in ASP.NET Core APIs* (`ms.date` 2026-11-19). <https://learn.microsoft.com/en-us/aspnet/core/fundamentals/error-handling-api?view=aspnetcore-10.0>
- **Microsoft, 2026j.** *What's new in ASP.NET Core 10.0* (notas de la versión; fecha de la página no registrada; se leyeron los primeros 100000 de 117937 caracteres). <https://learn.microsoft.com/en-us/aspnet/core/release-notes/aspnetcore-10.0?view=aspnetcore-10.0>
- **Microsoft, 2026k.** *global.json overview* (`ms.date` 2026-03-05). <https://learn.microsoft.com/en-us/dotnet/core/tools/global-json>
- **Microsoft, 2026l.** *Customize your build by folder* (MSBuild; `ms.date` 2026-02-23). <https://learn.microsoft.com/en-us/visualstudio/msbuild/customize-by-directory>
- **Microsoft, 2026m.** *Configure language version* (referencia de C#; `ms.date` 2026-01-16). <https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version>
- **Microsoft, 2026n.** *APIs overview* (`ms.date` 2026-05-04; la dirección de Minimal APIs redirige a esta página). <https://learn.microsoft.com/en-us/aspnet/core/fundamentals/minimal-apis/overview?view=aspnetcore-10.0>
- **Microsoft, 2026o.** *Options pattern in ASP.NET Core* (`ms.date` 2026-09-21). <https://learn.microsoft.com/en-us/aspnet/core/fundamentals/configuration/options?view=aspnetcore-10.0>
- **Microsoft, 2026p.** *Use the IHttpClientFactory* (.NET; `ms.date` 2026-08-06). <https://learn.microsoft.com/en-us/dotnet/core/extensions/httpclient-factory>
- **Microsoft, 2026q.** *What is the TimeProvider class* (.NET; `ms.date` 2026-01-16). <https://learn.microsoft.com/en-us/dotnet/standard/datetime/timeprovider-overview>
- **Microsoft, 2026r.** *Safe storage of app secrets in development in ASP.NET Core* (`ms.date` 2026-05-13). <https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets?view=aspnetcore-10.0>
- **Microsoft, 2026s.** *Enforce HTTPS in ASP.NET Core* (fecha no registrada; se leyeron los primeros 100000 caracteres). <https://learn.microsoft.com/en-us/aspnet/core/security/enforcing-ssl?view=aspnetcore-10.0>
- **Microsoft, 2026t.** *Rate limiting middleware in ASP.NET Core* (`ms.date` 2026-10-27). <https://learn.microsoft.com/en-us/aspnet/core/performance/rate-limit?view=aspnetcore-10.0>
- **Microsoft, 2025.** *Central Package Management* (NuGet; `ms.date` 2025-08-22). <https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management>

### C.3 Otras fuentes

- **Scalar, 2026.** *Scalar API Reference for ASP.NET Core: integración* (autor corporativo; fecha de la página no registrada). <https://scalar.com/products/api-references/integrations/aspnetcore/integration>
- **Documentación XML local de paquetes** (caché `~/.nuget/packages` del equipo de validación): `Scalar.AspNetCore` 2.18.0, `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.14 y `Microsoft.IdentityModel.Tokens` 8.7.0. La versión de `Microsoft.IdentityModel.Tokens` que resolvió el ejemplo es 8.19.2 (según el `deps.json` de la comprobación); su texto no se comparó con el de 8.7.0.
- **Ejemplo `RestApiJwt` y sus capturas.** `Ejemplos/RestApiJwt/` (código fuente y `capturas/`): es la evidencia de los fragmentos rotulados como compilados o capturados.
- No se pudo leer la integración de Scalar en `github.com/scalar/scalar` (404 o redirección) ni la página de Scalar sobre autenticación; por eso la sección [8](#8-documentar-la-api-openapi-nativo-y-scalar) se apoya en la página de integración citada y en la documentación XML local.

### C.4 Avisos de seguridad

- **GitHub, 2026.** Aviso GHSA-jhxf-6qff-p2jg, vulnerabilidad de gravedad alta en `Microsoft.Bcl.Cryptography` 10.0.2. <https://github.com/advisories/GHSA-jhxf-6qff-p2jg>. **No leído con la herramienta de acceso web:** el identificador y la gravedad salen del aviso `NU1903` que emitió NuGet al compilar el 2026-12-15; la fecha de publicación (2026-12-10), de la entrada del 2026-12-14 del `CHANGELOG.md` de este repositorio.

## Anexo D. Lista de verificación para un servicio REST con JWT

Marcar cada punto antes de dar por terminado un servicio. Los puntos con respaldo de fuente lo indican; el resto es **Criterio de esta guía**.

**Transporte y secretos**
- [ ] El servicio solo atiende HTTPS (RFC 6750 §5.3; Microsoft, 2026s).
- [ ] `RequireHttpsMetadata` está en su valor por defecto (`true`).
- [ ] La clave de firma no está en el repositorio ni en archivos de configuración desplegados (Microsoft, 2026r).
- [ ] La clave HMAC es aleatoria y no una contraseña memorizable (RFC 8725 §3.5); mejor, claves asimétricas con JWKS.

**Emisión de tokens**
- [ ] El access token tiene vida corta y lleva `iss`, `aud`, `sub`, `exp`, `iat` y `jti`.
- [ ] La cabecera declara el tipo (`typ`) y la API lo exige (RFC 8725 §3.11).
- [ ] No se guarda información secreta en los claims (un JWT es legible).
- [ ] El refresh token es opaco, aleatorio, se guarda como hash, se consume de forma atómica y rota en cada uso (RFC 9700 §4.14.2).
- [ ] Se decide qué ocurre ante la reutilización de un refresh token (revocar la cadena; RFC 9700 §4.14.2).
- [ ] Las contraseñas se almacenan con un algoritmo de hash con sal.
- [ ] El mensaje de error de inicio de sesión no distingue "usuario inexistente" de "clave incorrecta".

**Validación en la API**
- [ ] Se validan emisor, audiencia, firma y vencimiento (RFC 8725 §3.8 y §3.9).
- [ ] Se restringen los algoritmos aceptados (RFC 8725 §3.1).
- [ ] `UseAuthentication` va antes que `UseAuthorization`.
- [ ] Los endpoints sensibles tienen `[Authorize]` o una política; los públicos están marcados de forma explícita.
- [ ] Se distinguen 401 (no autenticado) y 403 (sin permiso).
- [ ] Los errores se devuelven como `application/problem+json`.
- [ ] La entrada se valida (DataAnnotations u otro mecanismo) y los DTO no exponen entidades internas.

**Cliente**
- [ ] Una sola renovación a la vez (exclusión mutua).
- [ ] Margen de seguridad antes del vencimiento.
- [ ] Reintento único tras un 401 con copia de la petición.
- [ ] Re-login cuando el refresh token es rechazado.
- [ ] Credenciales y tokens en un almacén seguro, no en texto plano.
- [ ] El `HttpClient` se obtiene por `IHttpClientFactory` y el handler no se registra en el cliente que pide el token.

**Operación**
- [ ] Limitación de tasa y control de intentos de inicio de sesión (Microsoft, 2026t).
- [ ] Registros que no incluyen tokens ni claves.
- [ ] Documentación OpenAPI expuesta solo donde corresponde.
- [ ] Rotación planificada de las claves de firma.
