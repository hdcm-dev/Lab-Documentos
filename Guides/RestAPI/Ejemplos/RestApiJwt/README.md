# RestApiJwt: ejemplo de API REST con JWT Bearer (.NET 10)

Ejemplo didáctico, **solo para aprendizaje**, de una API REST protegida con JWT Bearer. Acompaña a la guía para desarrolladores de `Guides/RestAPI`. Una solución de Visual Studio (`RestApiJwt.slnx`) con tres proyectos:

| Proyecto | Qué hace | Puerto |
|---|---|---|
| `src/RestApiJwt.Auth` | Emite tokens (`POST /auth/token`), renueva con rotación (`/auth/refresh`), revoca (`/auth/revoke`) y valida un token presentado (`/auth/validate`). Minimal API. | 5101 |
| `src/RestApiJwt.Api` | ABM de productos (`/api/products`) en un controller (clase `ProductsController`). Valida los JWT del Auth. Documentación con OpenAPI nativo + Scalar. | 5102 |
| `src/RestApiJwt.Client` | Consola: pide token, consume la API, renueva antes del vencimiento, reacciona a 401 (reintento único) y vuelve a iniciar sesión si el refresh falla. | n/a |

Aparte de la solución, `tools/RestApiJwt.Concurrencia` comprueba que diez pedidos simultáneos con el token por vencer producen una sola renovación (captura `17-concurrencia.txt`):

```bash
dotnet run --project tools/RestApiJwt.Concurrencia -- src/RestApiJwt.Client/appsettings.json   # con el Auth en marcha
```

## Requisitos

SDK de .NET 10 (`global.json` fija 10.0.403 con `rollForward: latestPatch`). El formato de solución es `.slnx`, el que genera `dotnet new sln` en el SDK 10 (ver `capturas/00-entorno.txt`). Los paquetes (versiones fijas, Central Package Management en `Directory.Packages.props`) se restauran desde nuget.org.

## Compilar y ejecutar

```bash
dotnet build RestApiJwt.slnx

# Tres terminales, en este orden:
dotnet run --project src/RestApiJwt.Auth      # http://localhost:5101
dotnet run --project src/RestApiJwt.Api       # http://localhost:5102
dotnet run --project src/RestApiJwt.Client    # demostración de punta a punta (dura unos 20 s)
```

Scalar: <http://localhost:5102/scalar/v1> (solo en entorno Development, que fija `launchSettings.json`). Documento OpenAPI: <http://localhost:5102/openapi/v1.json>. En Scalar, pegar un `accessToken` en el campo "Bearer Token".

Obtener un token a mano:

```bash
curl -s -X POST http://localhost:5101/auth/token -H 'Content-Type: application/json' \
  -d '{"username":"ana","password":"Ana-solo-desarrollo-1"}'
```

## Usuarios de demo (solo desarrollo)

| Usuario | Contraseña | Roles | Puede |
|---|---|---|---|
| `ana` | `Ana-solo-desarrollo-1` | Reader, Admin | Leer y escribir |
| `luis` | `Luis-solo-desarrollo-1` | Reader | Solo leer (escribir da 403) |

## Valores pensados para ver la demo (no para producción)

Access token de 20 s (`Jwt:AccessTokenSeconds`), refresh token de 120 s, `ClockSkew` de la API de 5 s, margen de renovación del cliente de 5 s.

## Advertencia

**Solo para aprendizaje.** Sin HTTPS (en producción es obligatorio), usuarios y refresh tokens en memoria, clave de firma simétrica en `appsettings.json` (en producción va en un almacén de secretos), sin límite de intentos de login. La carpeta `capturas/` contiene las salidas reales de la compilación y de las pruebas.
