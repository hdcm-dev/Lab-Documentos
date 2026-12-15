using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Options;
using RestApiJwt.Client;
using RestApiJwt.Client.Api;
using RestApiJwt.Client.Auth;

// ============================================================================================
// Cliente de consola (RestApiJwt.Client): pide token al Auth y consume la Api, renovando solo.
// Antes de ejecutarlo deben estar corriendo el Auth (puerto 5101) y la Api (puerto 5102).
// ============================================================================================

// ContentRootPath = carpeta del ejecutable: así appsettings.json se encuentra aunque se lance desde otra carpeta.
var builder = Host.CreateApplicationBuilder(new HostApplicationBuilderSettings { Args = args, ContentRootPath = AppContext.BaseDirectory });

builder.Logging.AddSimpleConsole(o => { o.SingleLine = true; o.TimestampFormat = "HH:mm:ss "; });

builder.Services.Configure<ClientOptions>(builder.Configuration.GetSection(ClientOptions.SectionName));

builder.Services.AddSingleton(TimeProvider.System);
builder.Services.AddSingleton<TokenProvider>();
builder.Services.AddTransient<BearerTokenHandler>();

// HttpClientFactory: crea y recicla HttpClient correctamente (no se hace "new HttpClient()" por llamada).
// Cliente 1, "auth": habla con el Auth; SIN handler de Bearer (si lo tuviera, pedir un token requeriría un token).
builder.Services.AddHttpClient(TokenProvider.AuthClientName, (sp, http) =>
    http.BaseAddress = new Uri(sp.GetRequiredService<IOptions<ClientOptions>>().Value.AuthBaseUrl));

// Cliente 2, tipado: habla con la Api; CON el handler que agrega el token y reintenta tras un 401.
builder.Services.AddHttpClient<ProductsApiClient>((sp, http) =>
        http.BaseAddress = new Uri(sp.GetRequiredService<IOptions<ClientOptions>>().Value.ApiBaseUrl))
    .AddHttpMessageHandler<BearerTokenHandler>();

using var host = builder.Build();
var log = host.Services.GetRequiredService<ILogger<Program>>();
var products = host.Services.GetRequiredService<ProductsApiClient>();
var tokens = host.Services.GetRequiredService<TokenProvider>();
var opts = host.Services.GetRequiredService<IOptions<ClientOptions>>().Value;
using var cts = new CancellationTokenSource();
Console.CancelKeyPress += (_, e) => { e.Cancel = true; cts.Cancel(); };
var ct = cts.Token;

// Los títulos de paso salen por el mismo logger que el resto, para que el orden en pantalla sea el real.
void Paso(string titulo) => log.LogInformation("=== {Titulo} ===", titulo);

try
{
    Paso("1. Primera llamada: no hay token, el cliente inicia sesión solo");
    var list = await products.ListAsync(ct);
    log.LogInformation("Listado: {Count} productos -> {Names}", list.Count, string.Join(", ", list.Select(p => p.Name)));

    Paso("2. Alta, consulta, modificación y baja (ABM)");
    var created = await products.CreateAsync(new ProductRequest("Mouse inalámbrico", "2,4 GHz", 19.50m, 40), ct);
    log.LogInformation("Creado: Id={Id} {Name} ${Price}", created.Id, created.Name, created.Price);
    var read = await products.GetAsync(created.Id, ct);
    log.LogInformation("Consultado: {Name}, stock {Stock}", read!.Name, read.Stock);
    var updated = await products.UpdateAsync(created.Id, new ProductRequest("Mouse inalámbrico", "2,4 GHz", 17.90m, 35), ct);
    log.LogInformation("Modificado: precio ahora ${Price}, stock {Stock}", updated.Price, updated.Stock);
    await products.DeleteAsync(created.Id, ct);
    log.LogInformation("Borrado el producto {Id}", created.Id);

    Paso("3. Esperar a que el access token esté por vencer: la renovación es automática y previa");
    // El access token dura 20 s y el margen es 5 s: a los ~16 s el cliente lo considera vencido.
    var wait = TimeSpan.FromSeconds(16);
    log.LogInformation("Esperando {Seconds} s sin hacer llamadas...", wait.TotalSeconds);
    await Task.Delay(wait, ct);
    list = await products.ListAsync(ct);
    log.LogInformation("Listado tras la espera: {Count} productos (la llamada funcionó sin errores visibles)", list.Count);

    Paso("4. Provocar un 401: token inválido -> el cliente renueva y reintenta UNA vez (en un PUT con cuerpo)");
    await tokens.CorruptAccessTokenForDemoAsync(ct);
    var after401 = await products.UpdateAsync(1, new ProductRequest("Teclado mecánico", "Layout español", 61.00m, 25), ct);
    log.LogInformation("PUT correcto tras el reintento: precio {Price}", after401.Price);

    Paso("5. Refresh token revocado + 401: el cliente vuelve a iniciar sesión con usuario y clave");
    await tokens.RevokeRefreshTokenOnServerForDemoAsync(ct);
    await tokens.CorruptAccessTokenForDemoAsync(ct);
    list = await products.ListAsync(ct);
    log.LogInformation("Listado correcto tras re-login: {Count} productos", list.Count);

    Paso("Fin de la demostración");
}
catch (HttpRequestException ex)
{
    log.LogError("Falló una llamada HTTP: {Message}. ¿Están corriendo el Auth ({Auth}) y la Api ({Api})?", ex.Message, opts.AuthBaseUrl, opts.ApiBaseUrl);
    return 1;
}
return 0;


