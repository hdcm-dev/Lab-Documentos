// Comprobación de la sección 9: con el access token a punto de vencer, diez pedidos simultáneos
// a TokenProvider.GetAccessTokenAsync tienen que producir UNA sola renovación (SemaphoreSlim).
// Uso, desde la raíz del ejemplo y con el Auth en marcha:
//   dotnet run --project tools/RestApiJwt.Concurrencia -- src/RestApiJwt.Client/appsettings.json
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Options;
using RestApiJwt.Client;
using RestApiJwt.Client.Auth;

var builder = Host.CreateApplicationBuilder();
builder.Configuration.AddJsonFile(Path.GetFullPath(args[0]), optional: false);
builder.Services.Configure<ClientOptions>(builder.Configuration.GetSection(ClientOptions.SectionName));
builder.Services.AddSingleton(TimeProvider.System);
builder.Services.AddSingleton<TokenProvider>();
var contador = new ContadorDePedidos();
builder.Services.AddHttpClient(TokenProvider.AuthClientName, (sp, http) =>
        http.BaseAddress = new Uri(sp.GetRequiredService<IOptions<ClientOptions>>().Value.AuthBaseUrl))
    .AddHttpMessageHandler(() => contador);
using var host = builder.Build();
var tokens = host.Services.GetRequiredService<TokenProvider>();

var primero = await tokens.GetAccessTokenAsync(CancellationToken.None);
Console.WriteLine($"Login: {contador.Logins} pedido(s) a /auth/token.");

const int Espera = 16;   // vida de 20 s menos el margen de 5 s: el próximo pedido renueva de forma proactiva
Console.WriteLine($"Esperando {Espera} s para que el token quede dentro del margen de vencimiento...");
await Task.Delay(TimeSpan.FromSeconds(Espera));

var pedidos = Enumerable.Range(0, 10).Select(_ => Task.Run(() => tokens.GetAccessTokenAsync(CancellationToken.None)));
var resultados = await Task.WhenAll(pedidos);

Console.WriteLine($"Pedidos simultáneos: {resultados.Length}.");
Console.WriteLine($"Renovaciones: {contador.Renovaciones} pedido(s) a /auth/refresh.");
Console.WriteLine($"Tokens distintos entre los {resultados.Length} resultados: {resultados.Distinct().Count()}.");
Console.WriteLine($"El token nuevo es distinto del primero: {(resultados[0] != primero ? "sí" : "no")}.");
return contador.Renovaciones == 1 && resultados.Distinct().Count() == 1 ? 0 : 1;

/// <summary>Cuenta los pedidos al servicio de autenticación según la ruta.</summary>
internal sealed class ContadorDePedidos : DelegatingHandler
{
    private int _logins, _renovaciones;
    public int Logins => _logins;
    public int Renovaciones => _renovaciones;

    protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
    {
        var ruta = request.RequestUri?.AbsolutePath ?? "";
        if (ruta.EndsWith("/auth/token", StringComparison.Ordinal)) Interlocked.Increment(ref _logins);
        if (ruta.EndsWith("/auth/refresh", StringComparison.Ordinal)) Interlocked.Increment(ref _renovaciones);
        return base.SendAsync(request, ct);
    }
}
