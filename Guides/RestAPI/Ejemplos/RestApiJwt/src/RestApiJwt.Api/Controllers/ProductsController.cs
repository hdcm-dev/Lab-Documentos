using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using RestApiJwt.Api.Models;
using RestApiJwt.Api.Services;

namespace RestApiJwt.Api.Controllers;

/// <summary>
/// ABM (alta, baja, modificación) más listado y consulta del recurso "products".
///
/// Conceptos que muestra esta clase:
/// - [ApiController]: activa comportamientos pensados para APIs (validación automática con 400, binding del
///   cuerpo desde JSON, respuestas de error como ProblemDetails).
/// - ControllerBase: clase base SIN soporte de vistas (a diferencia de Controller, que es para MVC con HTML).
/// - [Route("api/[controller]")]: [controller] se reemplaza por el nombre de la clase sin el sufijo
///   "Controller", o sea "api/products".
/// - [Authorize]: sin un token válido, toda acción responde 401. Se aplica a la clase entera.
/// - Constructor primario (C# 12): recibe el repositorio por inyección de dependencias.
/// </summary>
[ApiController]
[Route("api/[controller]")]
[Authorize] // lectura: cualquier usuario autenticado
[ProducesResponseType<ProblemDetails>(StatusCodes.Status401Unauthorized)] // documentado en OpenAPI para todas las acciones
public class ProductsController(IProductRepository repository) : ControllerBase
{
    /// <summary>Lista todos los productos. GET /api/products</summary>
    [HttpGet]
    [ProducesResponseType<IEnumerable<ProductResponse>>(StatusCodes.Status200OK)]
    public async Task<ActionResult<IEnumerable<ProductResponse>>> GetAll(CancellationToken ct)
    {
        var products = await repository.GetAllAsync(ct);
        return Ok(products.Select(ProductResponse.From));
    }

    /// <summary>Consulta un producto. GET /api/products/{id}</summary>
    // Name = ... da un nombre a la ruta para que CreatedAtAction pueda construir la cabecera Location.
    [HttpGet("{id:int}", Name = nameof(GetById))]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status200OK)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<ActionResult<ProductResponse>> GetById(int id, CancellationToken ct)
    {
        var product = await repository.GetAsync(id, ct);
        return product is null ? NotFound() : ProductResponse.From(product);
    }

    /// <summary>Alta. POST /api/products. Responde 201 Created con la cabecera Location.</summary>
    [HttpPost]
    [Authorize(Policy = Policies.ProductsWrite)] // escritura: exige rol Admin (si no, 403)
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status201Created)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
    public async Task<ActionResult<ProductResponse>> Create(ProductRequest request, CancellationToken ct)
    {
        var created = await repository.AddAsync(request, ct);
        var body = ProductResponse.From(created);
        return CreatedAtAction(nameof(GetById), new { id = body.Id }, body);
    }

    /// <summary>Modificación completa (reemplazo). PUT /api/products/{id}</summary>
    [HttpPut("{id:int}")]
    [Authorize(Policy = Policies.ProductsWrite)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType<ProductResponse>(StatusCodes.Status200OK)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<ActionResult<ProductResponse>> Update(int id, ProductRequest request, CancellationToken ct)
    {
        var updated = await repository.UpdateAsync(id, request, ct);
        return updated is null ? NotFound() : ProductResponse.From(updated);
    }

    /// <summary>Baja. DELETE /api/products/{id}. Responde 204 No Content (sin cuerpo).</summary>
    [HttpDelete("{id:int}")]
    [Authorize(Policy = Policies.ProductsWrite)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status403Forbidden)]
    [ProducesResponseType(StatusCodes.Status204NoContent)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound)]
    public async Task<IActionResult> Delete(int id, CancellationToken ct)
    {
        var deleted = await repository.DeleteAsync(id, ct);
        return deleted ? NoContent() : NotFound();
    }
}
