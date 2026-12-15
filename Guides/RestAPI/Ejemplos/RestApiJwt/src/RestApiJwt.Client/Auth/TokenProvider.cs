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
