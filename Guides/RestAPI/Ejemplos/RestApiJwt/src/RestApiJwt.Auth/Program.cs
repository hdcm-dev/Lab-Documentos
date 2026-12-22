using RestApiJwt.Auth.Endpoints;
using RestApiJwt.Auth.Options;
using RestApiJwt.Auth.Services;

// ============================================================================================
// Servicio de autenticación (RestApiJwt.Auth): emite y valida tokens.
//
// Por qué Minimal API y no controllers: son solo 4 endpoints sin lógica compartida, y las Minimal APIs son
// el enfoque recomendado por la documentación de Microsoft para proyectos nuevos. El servicio Api, en cambio,
// usa un controller porque es lo que pide el ejemplo (una clase por recurso, estilo clásico de ABM).
//
// SOLO PARA APRENDIZAJE: sin HTTPS, usuarios en memoria y clave de firma en appsettings.json.
// En producción: HTTPS obligatorio, claves en un almacén de secretos y usuarios en un proveedor de identidad.
// ============================================================================================

var builder = WebApplication.CreateBuilder(args);

// Opciones tipadas con validación al arrancar: si falta la clave o es corta, el servicio NO inicia.
builder.Services.AddOptions<JwtOptions>()
    .Bind(builder.Configuration.GetSection(JwtOptions.SectionName))
    .ValidateDataAnnotations()
    .ValidateOnStart();
builder.Services.AddOptions<List<DemoUserOptions>>()
    .Bind(builder.Configuration.GetSection("DemoUsers"));

builder.Services.AddSingleton(TimeProvider.System);      // reloj inyectable (facilita las pruebas)
builder.Services.AddSingleton<UserStore>();
builder.Services.AddSingleton<RefreshTokenStore>();
builder.Services.AddSingleton<TokenService>();
builder.Services.AddProblemDetails();                     // errores en formato RFC 9457 (application/problem+json)

var app = builder.Build();

app.UseExceptionHandler();   // una excepción no controlada responde 500 con ProblemDetails, sin filtrar detalles
app.UseStatusCodePages();    // respuestas vacías (404, 405...) pasan a llevar ProblemDetails
app.MapAuthEndpoints();

app.Run();
