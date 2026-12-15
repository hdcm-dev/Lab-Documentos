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
