using RestApiJwt.Api.Models;

namespace RestApiJwt.Api.Services;

/// <summary>Contrato de acceso a datos. El controller depende de esta interfaz, no de la implementación.</summary>
public interface IProductRepository
{
    Task<IReadOnlyList<Product>> GetAllAsync(CancellationToken ct);
    Task<Product?> GetAsync(int id, CancellationToken ct);
    Task<Product> AddAsync(ProductRequest data, CancellationToken ct);
    Task<Product?> UpdateAsync(int id, ProductRequest data, CancellationToken ct);
    Task<bool> DeleteAsync(int id, CancellationToken ct);
}
