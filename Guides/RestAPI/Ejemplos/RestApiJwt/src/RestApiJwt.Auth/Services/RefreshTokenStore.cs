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
