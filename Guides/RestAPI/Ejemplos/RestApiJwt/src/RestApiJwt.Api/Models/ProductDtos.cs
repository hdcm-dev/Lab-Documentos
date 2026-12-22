using System.ComponentModel.DataAnnotations;

namespace RestApiJwt.Api.Models;

/// <summary>
/// Datos de entrada para crear (POST) o reemplazar (PUT) un producto. Las reglas son atributos de DataAnnotations:
/// con [ApiController], si no se cumplen, el framework responde 400 solo, sin escribir un "if" en el controller.
/// Los atributos van directamente sobre los parámetros del record (SIN "property:"): MVC lanza InvalidOperationException
/// si encuentra validación sobre la propiedad de un record posicional (comprobado al ejecutar este ejemplo).
/// </summary>
public sealed record ProductRequest(
    [Required, StringLength(80, MinimumLength = 2)] string Name,
    [StringLength(300)] string? Description,
    [Range(0.01, 1_000_000)] decimal Price,
    [Range(0, 100_000)] int Stock);

/// <summary>Datos de salida: lo que el cliente ve.</summary>
public sealed record ProductResponse(int Id, string Name, string? Description, decimal Price, int Stock)
{
    public static ProductResponse From(Product p) => new(p.Id, p.Name, p.Description, p.Price, p.Stock);
}
