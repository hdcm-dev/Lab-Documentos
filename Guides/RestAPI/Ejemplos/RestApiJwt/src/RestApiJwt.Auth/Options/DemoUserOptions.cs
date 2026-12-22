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
