using Microsoft.AspNetCore.OpenApi;
using Microsoft.OpenApi;

namespace RestApiJwt.Api.OpenApi;

/// <summary>
/// Agrega al documento OpenAPI el esquema de seguridad "Bearer" (HTTP, JWT) y lo declara como requisito global.
/// Gracias a eso Scalar muestra el campo para pegar el token y lo envía en la cabecera Authorization.
/// Tipos de Microsoft.OpenApi 2.x (los de .NET 10): los esquemas se referencian con OpenApiSecuritySchemeReference.
/// </summary>
internal sealed class BearerSecurityTransformer : IOpenApiDocumentTransformer
{
    public const string SchemeName = "Bearer";

    public Task TransformAsync(OpenApiDocument document, OpenApiDocumentTransformerContext context, CancellationToken ct)
    {
        document.Components ??= new OpenApiComponents();
        document.Components.SecuritySchemes ??= new Dictionary<string, IOpenApiSecurityScheme>();
        document.Components.SecuritySchemes[SchemeName] = new OpenApiSecurityScheme
        {
            Type = SecuritySchemeType.Http,
            Scheme = "bearer",       // en minúsculas, como lo registra IANA
            BearerFormat = "JWT",    // solo informativo
            Description = "Pegar el access token emitido por RestApiJwt.Auth (sin el prefijo 'Bearer ').",
        };

        // Requisito de seguridad global: todas las operaciones aparecen protegidas con Bearer.
        document.Security ??= [];
        document.Security.Add(new OpenApiSecurityRequirement
        {
            [new OpenApiSecuritySchemeReference(SchemeName, document)] = [],
        });

        return Task.CompletedTask;
    }
}
