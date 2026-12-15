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
