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
