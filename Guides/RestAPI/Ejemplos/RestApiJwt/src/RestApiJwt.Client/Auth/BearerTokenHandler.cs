using System.Net;
using System.Net.Http.Headers;

namespace RestApiJwt.Client.Auth;

/// <summary>
/// DelegatingHandler: un "eslabón" en la cadena de HttpClient que ve cada petición antes de salir y cada respuesta
/// al volver. Este agrega  Authorization: Bearer ...  y, si la API responde 401, renueva el token y REINTENTA
/// UNA sola vez. Si el segundo intento también devuelve 401, esa respuesta se entrega tal cual (no hay bucle).
/// </summary>
public sealed class BearerTokenHandler(TokenProvider tokens) : DelegatingHandler
{
    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
    {
        // Un HttpRequestMessage solo puede enviarse una vez; y un cuerpo se lee una vez. Se guarda el cuerpo
        // en memoria para poder reenviarlo en el reintento.
        if (request.Content is not null)
        {
            await request.Content.LoadIntoBufferAsync(ct);
        }

        var token = await tokens.GetAccessTokenAsync(ct);   // renueva de forma proactiva si está por vencer
        var response = await base.SendAsync(WithBearer(request, token), ct);

        if (response.StatusCode != HttpStatusCode.Unauthorized)
        {
            return response;
        }

        response.Dispose(); // se descarta la respuesta 401; se hará un único reintento
        var newToken = await tokens.RenewAfterUnauthorizedAsync(token, ct);
        return await base.SendAsync(WithBearer(Clone(request), newToken), ct);
    }

    private static HttpRequestMessage WithBearer(HttpRequestMessage request, string token)
    {
        request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
        return request;
    }

    /// <summary>Copia la petición (método, URL, cabeceras y cuerpo ya almacenado en memoria).</summary>
    private static HttpRequestMessage Clone(HttpRequestMessage original)
    {
        var clone = new HttpRequestMessage(original.Method, original.RequestUri) { Content = original.Content, Version = original.Version };
        foreach (var header in original.Headers)
        {
            clone.Headers.TryAddWithoutValidation(header.Key, header.Value);
        }
        return clone;
    }
}
