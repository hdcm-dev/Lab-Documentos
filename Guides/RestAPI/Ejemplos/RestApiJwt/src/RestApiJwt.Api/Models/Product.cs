namespace RestApiJwt.Api.Models;

/// <summary>Entidad interna del recurso. No se expone directamente: la API publica ProductResponse.</summary>
public sealed record Product(int Id, string Name, string? Description, decimal Price, int Stock);
