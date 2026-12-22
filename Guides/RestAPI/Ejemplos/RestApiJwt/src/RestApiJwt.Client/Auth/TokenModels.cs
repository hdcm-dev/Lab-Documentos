namespace RestApiJwt.Client.Auth;

// Copias de los DTOs del servicio Auth. En un proyecto real podrían compartirse o generarse desde OpenAPI;
// aquí se duplican para que los tres proyectos sean independientes.
public sealed record LoginRequest(string Username, string Password);
public sealed record RefreshRequest(string RefreshToken);
public sealed record TokenResponse(string AccessToken, string RefreshToken, string TokenType, int ExpiresIn, int RefreshExpiresIn);

/// <summary>Tokens vigentes en el cliente, con el instante (UTC) en que vencen.</summary>
public sealed record TokenSet(string AccessToken, string RefreshToken, DateTimeOffset AccessExpiresAt, DateTimeOffset RefreshExpiresAt);
