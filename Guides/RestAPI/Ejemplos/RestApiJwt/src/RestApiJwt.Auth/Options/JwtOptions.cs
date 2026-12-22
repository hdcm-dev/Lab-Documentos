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
