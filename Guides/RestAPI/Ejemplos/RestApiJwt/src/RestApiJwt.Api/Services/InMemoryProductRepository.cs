using System.Collections.Concurrent;
using RestApiJwt.Api.Models;

namespace RestApiJwt.Api.Services;

/// <summary>
/// Repositorio en memoria, seguro para varios hilos (ASP.NET Core atiende peticiones en paralelo).
/// Se registra como Singleton: los datos viven mientras viva el proceso. Sin base de datos, a propósito.
/// </summary>
public sealed class InMemoryProductRepository : IProductRepository
{
    private readonly ConcurrentDictionary<int, Product> _items = new();
    private int _lastId;

    public InMemoryProductRepository()
    {
        // Datos iniciales para que el listado no arranque vacío.
        Add(new ProductRequest("Teclado mecánico", "Layout español", 59.90m, 25));
        Add(new ProductRequest("Monitor 27\"", null, 249.00m, 8));
    }

    public Task<IReadOnlyList<Product>> GetAllAsync(CancellationToken ct) =>
        Task.FromResult<IReadOnlyList<Product>>(_items.Values.OrderBy(p => p.Id).ToList());

    public Task<Product?> GetAsync(int id, CancellationToken ct) =>
        Task.FromResult(_items.GetValueOrDefault(id));

    public Task<Product> AddAsync(ProductRequest data, CancellationToken ct) =>
        Task.FromResult(Add(data));

    public Task<Product?> UpdateAsync(int id, ProductRequest data, CancellationToken ct)
    {
        var updated = new Product(id, data.Name, data.Description, data.Price, data.Stock);
        // TryGetValue + TryUpdate: solo reemplaza si el producto sigue existiendo.
        var ok = _items.TryGetValue(id, out var current) && _items.TryUpdate(id, updated, current);
        return Task.FromResult(ok ? updated : null);
    }

    public Task<bool> DeleteAsync(int id, CancellationToken ct) =>
        Task.FromResult(_items.TryRemove(id, out _));

    private Product Add(ProductRequest data)
    {
        // Interlocked.Increment entrega un Id distinto a cada llamada, aunque sean simultáneas.
        var id = Interlocked.Increment(ref _lastId);
        var product = new Product(id, data.Name, data.Description, data.Price, data.Stock);
        _items[id] = product;
        return product;
    }
}
