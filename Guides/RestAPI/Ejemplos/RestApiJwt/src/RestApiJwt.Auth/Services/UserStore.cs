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
