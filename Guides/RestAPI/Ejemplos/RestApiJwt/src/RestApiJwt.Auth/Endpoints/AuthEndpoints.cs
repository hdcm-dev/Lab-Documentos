using System.ComponentModel.DataAnnotations;
using RestApiJwt.Auth.Models;
using RestApiJwt.Auth.Services;

namespace RestApiJwt.Auth.Endpoints;

/// <summary>
/// Los cuatro endpoints del servicio de autenticación, agrupados bajo /auth con MapGroup.
/// </summary>
public static class AuthEndpoints
{
    public static IEndpointRouteBuilder MapAuthEndpoints(this IEndpointRouteBuilder app)
    {
        var group = app.MapGroup("/auth");

        // 1) Credenciales -> par de tokens.
        group.MapPost("/token", (LoginRequest request, UserStore users, TokenService tokens) =>
        {
            if (Validar(request) is { } problema) return problema;

            var user = users.Validate(request.Username, request.Password);
            // Mismo mensaje para "usuario inexistente" y "clave incorrecta": no se revela cuál falló.
            return user is null
                ? Results.Problem(title: "Credenciales inválidas.", statusCode: StatusCodes.Status401Unauthorized)
                : Results.Ok(tokens.Issue(user));
        });

        // 2) Refresh token -> par nuevo (el refresh usado queda invalidado: rotación).
        group.MapPost("/refresh", (RefreshRequest request, RefreshTokenStore store, UserStore users, TokenService tokens) =>
        {
            if (Validar(request) is { } problema) return problema;

            var username = store.Consume(request.RefreshToken);
            var user = username is null ? null : users.Find(username);
            return user is null
                ? Results.Problem(title: "Refresh token inválido, vencido o ya usado.", statusCode: StatusCodes.Status401Unauthorized)
                : Results.Ok(tokens.Issue(user));
        });

        // 3) Revocar (cerrar sesión): invalida el refresh token. El access token sigue vivo hasta su exp.
        group.MapPost("/revoke", (RefreshRequest request, RefreshTokenStore store) =>
        {
            if (Validar(request) is { } problema) return problema;
            store.Revoke(request.RefreshToken);
            return Results.NoContent();
        });

        // 4) Validar un access token presentado: informa si es válido y qué contiene.
        group.MapPost("/validate", async (ValidateRequest request, TokenService tokens) =>
        {
            if (Validar(request) is { } problema) return problema;
            return Results.Ok(await tokens.ValidateAsync(request.AccessToken));
        });

        return app;
    }

    /// <summary>
    /// Este ejemplo no activa la validación nativa de .NET 10 (AddValidation): valida a mano con
    /// System.ComponentModel.DataAnnotations para mostrar el mecanismo, y responde con ValidationProblem
    /// (400, application/problem+json).
    /// </summary>
    private static IResult? Validar<T>(T model) where T : notnull
    {
        var results = new List<ValidationResult>();
        if (Validator.TryValidateObject(model, new ValidationContext(model), results, validateAllProperties: true))
        {
            return null;
        }
        var errors = results
            .SelectMany(r => (r.MemberNames.Any() ? r.MemberNames : [""]).Select(m => (m, r.ErrorMessage ?? "Inválido.")))
            .GroupBy(x => x.m)
            .ToDictionary(g => g.Key, g => g.Select(x => x.Item2).ToArray());
        return Results.ValidationProblem(errors);
    }
}
