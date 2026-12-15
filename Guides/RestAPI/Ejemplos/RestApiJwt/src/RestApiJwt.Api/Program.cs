using System.Text;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Extensions.Options;
using Microsoft.IdentityModel.Tokens;
using RestApiJwt.Api;
using RestApiJwt.Api.OpenApi;
using RestApiJwt.Api.Options;
using RestApiJwt.Api.Services;
using Scalar.AspNetCore;

// ============================================================================================
// Servicio REST (RestApiJwt.Api): ABM de productos protegido con JWT Bearer, documentado con Scalar.
// SOLO PARA APRENDIZAJE: sin HTTPS, datos en memoria, clave de firma en appsettings.json.
// ============================================================================================

var builder = WebApplication.CreateBuilder(args);

// ---- Opciones tipadas (validadas al arrancar) ----
builder.Services.AddOptions<JwtOptions>()
    .Bind(builder.Configuration.GetSection(JwtOptions.SectionName))
    .ValidateDataAnnotations()
    .ValidateOnStart();

// ---- Autenticación: "quién eres". Valida el JWT que llega en  Authorization: Bearer <token> ----
builder.Services
    .AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer();

// Las opciones de JwtBearer se completan aquí (y no dentro de AddJwtBearer) para poder leer JwtOptions
// ya enlazadas y validadas. IConfigureNamedOptions la usa el framework al construir el esquema.
builder.Services.AddSingleton<IConfigureOptions<JwtBearerOptions>, ConfigureJwtBearer>();

// ---- Autorización: "qué puedes hacer". Política de escritura = rol Admin ----
builder.Services.AddAuthorizationBuilder()
    .AddPolicy(Policies.ProductsWrite, policy => policy.RequireRole(Roles.Admin));

builder.Services.AddControllers();
builder.Services.AddRouting(options => options.LowercaseUrls = true); // la cabecera Location sale como /api/products/4
builder.Services.AddSingleton<IProductRepository, InMemoryProductRepository>();
builder.Services.AddProblemDetails(); // cuerpo application/problem+json (RFC 9457) en errores

// ---- OpenAPI nativo de .NET 10 + transformer que agrega el esquema Bearer ----
builder.Services.AddOpenApi(options => options.AddDocumentTransformer<BearerSecurityTransformer>());

var app = builder.Build();

app.UseExceptionHandler();   // excepción no controlada -> 500 ProblemDetails
app.UseStatusCodePages();    // 401/403/404 vacíos pasan a llevar ProblemDetails

// El ORDEN importa: primero autenticar (quién es), después autorizar (qué puede).
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();

// OpenAPI y Scalar solo en Development (como hace la plantilla). Documento: /openapi/v1.json
if (app.Environment.IsDevelopment())
{
    app.MapOpenApi().AllowAnonymous();
    // Interfaz Scalar en /scalar (ver evidencia para la ruta real). Preselecciona el esquema Bearer.
    app.MapScalarApiReference(options => options
        .WithTitle("RestApiJwt.Api")
        .AddPreferredSecuritySchemes(BearerSecurityTransformer.SchemeName));
}

app.Run();

/// <summary>Configura la validación del JWT con los valores de JwtOptions.</summary>
internal sealed class ConfigureJwtBearer(IOptions<JwtOptions> jwtOptions) : IConfigureNamedOptions<JwtBearerOptions>
{
    public void Configure(string? name, JwtBearerOptions options)
    {
        if (name != JwtBearerDefaults.AuthenticationScheme) return;

        var jwt = jwtOptions.Value;
        // Sin HTTPS en la demo; en producción se deja el valor por defecto (true).
        options.RequireHttpsMetadata = false;
        // Conserva los nombres de claim tal como vienen en el token ("role", "sub"), sin traducirlos.
        options.MapInboundClaims = false;

        // Cada parámetro se declara explícito para que quede visible QUÉ se comprueba. (La documentación de
        // Microsoft indica que los valores por defecto ya son seguros; aquí se escriben con fines didácticos.)
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidIssuer = jwt.Issuer,
            ValidateAudience = true,
            ValidAudience = jwt.Audience,
            ValidateLifetime = true,                        // rechaza tokens vencidos (exp) o aún no válidos (nbf)
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwt.SigningKey)),
            ValidAlgorithms = [SecurityAlgorithms.HmacSha256],
            ValidTypes = ["at+jwt"],                        // cabecera typ emitida por el Auth (RFC 9068)
            ClockSkew = TimeSpan.FromSeconds(jwt.ClockSkewSeconds),
            NameClaimType = "name",
            RoleClaimType = "role",                         // para que [Authorize(Roles)] y RequireRole lean "role"
        };
    }

    public void Configure(JwtBearerOptions options) => Configure(JwtBearerDefaults.AuthenticationScheme, options);
}
