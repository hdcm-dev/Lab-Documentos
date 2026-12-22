using System.Net.Http.Json;

namespace RestApiJwt.Client.Api;

// Copias de los DTOs de la API de productos.
public sealed record ProductRequest(string Name, string? Description, decimal Price, int Stock);
public sealed record ProductResponse(int Id, string Name, string? Description, decimal Price, int Stock);

/// <summary>
/// Cliente tipado de la API de productos. No sabe nada de tokens: el BearerTokenHandler lo resuelve por debajo.
/// Los métodos devuelven el HttpResponseMessage cuando el llamador necesita ver el código de estado (403, 404...).
/// </summary>
public sealed class ProductsApiClient(HttpClient http)
{
    public async Task<List<ProductResponse>> ListAsync(CancellationToken ct) =>
        await http.GetFromJsonAsync<List<ProductResponse>>("api/products", ct) ?? [];

    public async Task<ProductResponse?> GetAsync(int id, CancellationToken ct) =>
        await http.GetFromJsonAsync<ProductResponse>($"api/products/{id}", ct);

    public async Task<ProductResponse> CreateAsync(ProductRequest data, CancellationToken ct)
    {
        using var response = await http.PostAsJsonAsync("api/products", data, ct);
        response.EnsureSuccessStatusCode();
        return (await response.Content.ReadFromJsonAsync<ProductResponse>(ct))!;
    }

    public async Task<ProductResponse> UpdateAsync(int id, ProductRequest data, CancellationToken ct)
    {
        using var response = await http.PutAsJsonAsync($"api/products/{id}", data, ct);
        response.EnsureSuccessStatusCode();
        return (await response.Content.ReadFromJsonAsync<ProductResponse>(ct))!;
    }

    public async Task DeleteAsync(int id, CancellationToken ct)
    {
        using var response = await http.DeleteAsync($"api/products/{id}", ct);
        response.EnsureSuccessStatusCode();
    }
}
