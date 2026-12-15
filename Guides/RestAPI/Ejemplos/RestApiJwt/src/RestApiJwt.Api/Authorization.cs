namespace RestApiJwt.Api;

/// <summary>Nombres de roles y de políticas en un solo lugar, para no repetir cadenas "mágicas".</summary>
public static class Roles
{
    public const string Reader = "Reader";
    public const string Admin = "Admin";
}

public static class Policies
{
    /// <summary>Alta, modificación y baja: exige el rol Admin.</summary>
    public const string ProductsWrite = "ProductsWrite";
}
