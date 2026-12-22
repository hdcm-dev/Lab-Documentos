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
