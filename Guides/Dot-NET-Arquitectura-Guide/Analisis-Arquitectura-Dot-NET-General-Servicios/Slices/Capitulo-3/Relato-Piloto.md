# Relato de la presentación del capítulo 3 · piloto

Es un guion para quien estudia solo. Acompaña las láminas 26 a 30 de la [presentación del capítulo 3](Presentacion-Capitulo-3.md), el tramo del paso de diseño DI3, el traslado: cómo lo que escribiste en el análisis termina en clases, métodos y pruebas. Se lee lámina por lámina, debajo de cada captura, y leído de corrido cuenta el tramo entero. Cuando una lámina pasa del análisis al código, el relato trae un ejemplo mínimo: a la izquierda, lo que dice la carpeta del análisis; a la derecha, el código que le corresponde. El hilo del ejemplo es uno solo en todo el recorrido: la historia H1, cargar un cliente nuevo, con sus criterios y sus reglas. Todo sale del [documento](../../Analisis-Arquitectura-Dot-NET-General.md); lo que es opinión del relato lleva la marca **Op.** Como en el documento, el ejercicio es hipotético.

**Estado:** piloto, en revisión del PO, 30/12/2026.

**Antes de empezar: las palabras y las piezas que vuelven en cada lámina.** Las láminas anteriores del capítulo las presentan; acá van en una línea cada una, para que el tramo se pueda leer solo.
- **Clean Architecture:** el código ordenado en capas, con las dependencias hacia adentro (§3.1). En la solución `Distribuidora.sln` son proyectos: **Domain**, la entidad `Cliente` y sus reglas; **Application**, los casos de uso, como `CargarCliente`; **Infrastructure**, la base de datos, con Entity Framework Core.
- **El núcleo** es Domain más Application. Un **puerto** es su borde, escrito en su idioma: el de salida es lo que necesita de afuera, una interfaz como `IClienteRepositorio`, y alguien de afuera la cumple (§3.1).
- **El host** es la aplicación que recibe el pedido desde afuera: la API REST o la web en Blazor (§3.7). Arma el comando y llama al caso de uso.
- **ASR** es un requisito que pesa en la arquitectura (§1.6), y **ADR**, la hoja que deja escrita una decisión de arquitectura (§3.3).
- **H1** es la historia «cargar un cliente nuevo»; **CU-01**, la misma escrita como caso de uso. Sus criterios: **E1**, se carga un cliente con un DNI nuevo; **E2**, un DNI repetido se rechaza; **E3**, un DNI con letras se rechaza; **E4**, un nombre vacío se rechaza (§1.4).
- Las seis reglas (§1.5): **R1**, el DNI tiene 7 u 8 dígitos; **R2**, el nombre es obligatorio; **R3**, no puede haber dos clientes con el mismo DNI; **R4**, la baja es lógica; **R5**, un cliente dado de baja no se puede modificar; **R6**, sólo una persona de administración autorizada carga, modifica o da de baja. R1 a R3 aparecen en H1; R4 es de la baja (H3) y R5, de la modificación (H2).

### Lámina 26 · Trasladar es asignar responsabilidades

![Trasladar es asignar responsabilidades](capturas/26-s60.png)

**Relato.** En la lámina 25 viste el traslado como un paso del flujo: la carpeta del análisis entra y sale repartida en clases y pruebas. Acá ese paso se abre como un mapa. A la izquierda, las seis cosas que puede tener tu carpeta; a la derecha, la solución Distribuidora.sln. Cada flecha dice adónde va cada cosa de la carpeta; las láminas siguientes bajan al método. Mirá las dos primeras: la historia y el caso de uso llegan a la misma caja. Son los dos caminos de entrada, el ágil y el del Proceso Unificado, con «un solo destino: las capas de Clean». Mirá después la regla: es la única flecha que se abre en dos. R1, R2, R4 y R5 van a la entidad Cliente; R3, al caso de uso, por un puerto. Y una flecha no termina en una clase: la del ASR termina en una decisión escrita, un ADR. La razón de las demás está en la definición del paso: trasladar es «asignar cada responsabilidad del análisis a la clase que tiene la información para cumplirla». Cliente tiene los datos para cuatro de esas reglas; para R3 hay que mirar a los demás clientes. La lámina siguiente pone a H1 sobre la mesa, pieza por pieza.

**Del análisis al código.** El camino del Proceso Unificado: el caso de uso CU-01, que es H1 escrita como caso de uso, termina siendo una clase.

<table>
<tr>
<th>El caso de uso</th>
<th>El código</th>
</tr>
<tr>
<td>

```text
CU-01 Cargar un cliente nuevo
Actor principal: una persona de administración
Objetivo: registrar un cliente para que pueda pedir por internet
Precondición: la persona de administración entró al sistema con su usuario

Escenario principal
  1. La persona de administración ingresa DNI, nombre, teléfono y email.
  2. El sistema valida los datos (R1, R2).
  3. El sistema verifica que el DNI no esté registrado (R3).
  4. El sistema registra al cliente como activo.
  5. El sistema confirma la carga.
(sin las extensiones)
```

</td>
<td>

```csharp
// CU-01 Cargar un cliente nuevo
public sealed class CargarCliente(IClienteRepositorio repo)
{
    public async Task<int> EjecutarAsync(CargarClienteComando cmd, CancellationToken ct = default)
    {
        // …
        await repo.AgregarAsync(cliente, ct);   // paso 4
        return cliente.Id;                      // paso 5: el host arma la confirmación
    }
}
```

</td>
</tr>
</table>

El nombre del caso de uso queda en el comentario y, abreviado, en el nombre de la clase, `CargarCliente`; los pasos 2 a 5 pasan al cuerpo de `EjecutarAsync`, en el mismo orden, y los comentarios los numeran; el paso 1 lo hace el formulario o el endpoint del host, que arma el comando. Los pasos 2 y 3, las reglas, son los que abre la lámina 29; el actor y el «para que pueda pedir por internet» del objetivo no tienen línea en la clase, y la lámina 28 cuenta por qué.

### Lámina 27 · Cada pieza de lo que escribiste tiene un destino

![Cada pieza de lo que escribiste tiene un destino](capturas/27-s35.png)

**Relato.** El mapa hablaba en general: historia, regla, criterio. Esta lámina baja a un caso concreto y toma H1 pieza por pieza. Es la tabla de traslado del documento, ordenada por destino: a la izquierda, lo que escribiste; a la derecha, el proyecto donde termina, con un color por proyecto que se repite en las láminas que siguen. Es la misma tabla que después queda, historia por historia, en la ficha de traslado, que se llena antes de programar. Fijate en dos cosas. Los criterios E1 a E4 van todos a Pruebas: cada uno es una prueba automática que, en el paso siguiente, se escribe antes que el código que la cumple. Y la última, «…para que pueda pedir por internet», va a «En ningún lado del código». No es un olvido: es el valor, que justifica la historia y su lugar en el *backlog*. La tabla también sirve al revés, para revisar un código que ya existe: «Buscá una prueba por cada criterio de aceptación: si no está, el criterio no llegó al código.» La lámina siguiente parte la oración de H1 para ver cómo llega cada parte a su clase.

**Del análisis al código.** Una fila de la tabla, la de E2, hecha prueba.

<table>
<tr>
<th>El criterio</th>
<th>El código</th>
</tr>
<tr>
<td>

```text
E2
Dado      ya existe un cliente con DNI 30111222
Cuando    administración intenta cargar otro
          con ese DNI
Entonces  se rechaza con
          «El DNI ya está registrado.»
```

</td>
<td>

```csharp
public class CargarClienteTests
{
    [Fact]   // E2 → R3
    public async Task Dni_repetido_se_rechaza()
    {
        var carga = new CargarCliente(new RepositorioEnMemoria());   // falso: guarda en una lista
        await carga.EjecutarAsync(new("30111222", "Ana", null, null));

        await Assert.ThrowsAsync<ReglaDeNegocioException>(() =>
            carga.EjecutarAsync(new("30111222", "Otra", null, null)));
    }
}
```

</td>
</tr>
</table>

El Dado es la primera carga, la de Ana con el DNI 30111222; el Cuando, la segunda carga con el mismo DNI; el Entonces, la excepción que la prueba espera. El comentario `// E2 → R3` deja el camino de vuelta a la carpeta, y el mensaje del Entonces lo arma el caso de uso: el documento avisa que esta prueba no lo compara, y que «se le podría agregar».

### Lámina 28 · La acción y los datos van al código; el para qué, no

![La acción y los datos van al código; el para qué, no](capturas/28-s61.png)

**Relato.** Ahora la historia H1 entera, partida como una oración. Cada parte cumple un papel distinto, y por eso termina en un lugar distinto. La acción, «quiero cargar un cliente nuevo», le da el nombre al caso de uso: `CargarCliente`, una clase de Application con su método `EjecutarAsync`. Los datos, el DNI, el nombre, el teléfono y el email, aparecen dos veces: como campos de `CargarClienteComando`, el comando que el host arma y le pasa al caso de uso, y como propiedades de la entidad `Cliente`, que son lo que hay que guardar. El «para que pueda pedir por internet» no tiene clase: es el valor, el que justifica la historia y su lugar en el *backlog*. Y a la primera parte, «Como persona de administración,», la tabla no le da un destino propio: quién puede cargar lo dice la regla R6, y R6 va al host. En la captura, lo amarillo de la acción y de los datos se repite, con el mismo nombre, en el código. Queda lo que la oración no dice, las reglas, y a qué clase va cada una: de eso trata la lámina siguiente.

**Del análisis al código.** El camino ágil: la historia, sin pasar por un caso de uso escrito, llega a la misma clase que CU-01.

<table>
<tr>
<th>La historia</th>
<th>El código</th>
</tr>
<tr>
<td>

```text
H1. Cargar un cliente nuevo.

Como persona de administración,
quiero cargar un cliente nuevo
con su DNI, nombre, teléfono y email,
para que pueda pedir por internet.
```

</td>
<td>

```csharp
public sealed record CargarClienteComando(string Dni, string Nombre, string? Telefono, string? Email);
// …
// CU-01 Cargar un cliente nuevo
public sealed class CargarCliente(IClienteRepositorio repo)
{
    public async Task<int> EjecutarAsync(CargarClienteComando cmd, CancellationToken ct = default)
    {
        // …
        var cliente = new Cliente(cmd.Dni, cmd.Nombre, cmd.Telefono, cmd.Email);
        // …
    }
}
```

</td>
</tr>
</table>

La acción es la clase `CargarCliente` con su método `EjecutarAsync`, y los cuatro datos de la historia son los cuatro campos del comando, con los mismos nombres, que siguen hasta el constructor de `Cliente`. «Como persona de administración,» y «para que pueda pedir por internet» no tienen línea acá: el primero va al host, con R6, y el segundo al orden del *backlog*.

### Lámina 29 · La regla va a la clase que tiene la información para cumplirla

![La regla va a la clase que tiene la información para cumplirla](capturas/29-s67.png)

**Relato.** Las reglas no están en la oración de la historia, y el documento las pone entre lo que puede salir mal: «una regla que no se sabe dónde va». Esta lámina las ordena con una sola pregunta, la que se hace el equipo al diseñar: «¿qué clase tiene la información para cumplir esta regla?». Si la clase puede cumplirla con sus propios datos, va en ella: `Cliente` conoce su DNI y su nombre, así que verifica R1 y R2 sin ayuda. Es *Information Expert*, uno de los principios GRASP de Larman (el documento da este reparto como opinión, a partir de la tabla de traslado y de GRASP). Si hace falta mirar a otros objetos, como en R3, que compara con todos los clientes, va en quien los coordina, el caso de uso, que pregunta a través de un puerto. La autorización, R6, podría ir en el caso de uso, pero acá va en el host. Queda una duda que el documento contesta en §1.5: si R3 se verifica en el caso de uso, ¿deja de ser de toda la empresa? No: «Sigue siendo del negocio»; lo que cambia es cómo se la verifica en el código. La lámina siguiente muestra dónde quedó cada una de las seis reglas.

**Del análisis al código.** Las dos primeras ramas del árbol, dentro del mismo método.

<table>
<tr>
<th>La regla</th>
<th>El código</th>
</tr>
<tr>
<td>

```text
R1  El DNI tiene 7 u 8 dígitos
    (regla de ejemplo)
R2  El nombre es obligatorio
R3  No puede haber dos clientes
    con el mismo DNI
```

</td>
<td>

```csharp
// Paso 2: R1 y R2 las valida la entidad al construirse
var cliente = new Cliente(cmd.Dni, cmd.Nombre, cmd.Telefono, cmd.Email);

// Paso 3: R3 necesita mirar a los demás clientes, así que la verifica el caso de uso
if (await repo.ExisteDniAsync(cliente.Dni, ct))
    throw new ReglaDeNegocioException("El DNI ya está registrado.");
```

</td>
</tr>
</table>

En el paso 2, `CargarCliente` no valida nada por su cuenta: construye el `Cliente`, y la entidad verifica R1 y R2 con sus propios datos, en su constructor. En el paso 3 sí trabaja el caso de uso, porque un cliente, solo, no sabe qué DNI tienen los demás: le pregunta al puerto `IClienteRepositorio`.

### Lámina 30 · Así quedan las seis reglas en el código

![Así quedan las seis reglas en el código](capturas/30-s63.png)

**Relato.** Acá, la pregunta de la lámina anterior se aplica a las seis reglas: a la izquierda, la regla; a la derecha, la línea de código donde vive. Cuatro quedan en `Cliente`, porque las cumple con sus propios datos: R1 y R2, en las validaciones del constructor; R5, en la verificación al principio de `Modificar`, y R4, en `DarDeBaja`, que no borra al cliente: lo deja inactivo. R3 está en dos lugares, y a propósito: el caso de uso la verifica por el puerto, y la base la refuerza con un índice único, por si llegan dos cargas al mismo tiempo. R6, la autorización, queda en el host, porque así la resuelve ASP.NET Core. Fijate en lo que no aparece (**Op.**): ninguna regla está escrita dos veces en el núcleo. Es lo contrario de un caso dudoso que muestra el documento: un `ClienteService` con un método por historia, donde «la regla R2 vive en la carga y en la modificación, dos veces». Falta una flecha del mapa de la lámina 26, la del glosario, que le da nombre a la entidad: la lámina siguiente muestra que las clases se llaman con las palabras del negocio.

**Del análisis al código.** Tres reglas que la entidad cumple sola, en los dos métodos que no son de la carga.

<table>
<tr>
<th>La regla</th>
<th>El código</th>
</tr>
<tr>
<td>

```text
R2  El nombre es obligatorio
R4  La baja es lógica: el cliente
    queda inactivo, no se borra
R5  Un cliente dado de baja
    no se puede modificar
```

</td>
<td>

```csharp
public void Modificar(string nombre, string? telefono, string? email)
{
    if (!Activo)                                                       // R5
        throw new ReglaDeNegocioException("Un cliente dado de baja no se puede modificar.");
    Nombre = ValidarNombre(nombre);                                    // R2
    Telefono = telefono;
    Email = email;
}

public void DarDeBaja() => Activo = false;                             // R4: baja lógica
```

</td>
</tr>
</table>

R5 es la primera línea de `Modificar`: con el cliente dado de baja, no se sigue. R4 es `DarDeBaja`, que sólo apaga `Activo`. Y R2 vuelve a aparecer, pero no copiada: `Modificar` llama al mismo `ValidarNombre` que usa el constructor. La tabla de traslado de H1 reparte también R4 y R5, aunque la lista de reglas pone R4 en la baja (H3) y R5 en la modificación (H2): las tres historias trabajan sobre la misma entidad.

### Cómo se armó

**De dónde sale cada lámina.**

- **Lámina 26 (AR-S60).** §3.5: «De qué se trata», «En una línea» y el concepto de los dos caminos con un solo destino. El ejemplo: CU-01 de §1.4 («La bifurcación: el mismo requisito como caso de uso») y la clase `CargarCliente` de §3.6, recortada con `// …`.
- **Lámina 27 (AR-S35).** §3.5: la tabla «Análisis: el camino ágil, con H1» y «Cómo reconocerlo en tu entorno»; la ficha de traslado, de la «Formalización» de §3.5. El criterio E2, de la tabla de criterios de §1.4. La prueba `Dni_repetido_se_rechaza` y la aclaración sobre el mensaje, de §3.6 («Análisis: E2 como prueba» y el bloque «Pruebas»); la traza `// E2 → R3`, de «El recorrido del código», al principio del capítulo 3.
- **Lámina 28 (AR-S61).** La historia H1, de §1.4. Su reparto, de la tabla de traslado de §3.5; que los datos de `Cliente` «hay que guardarlos», de la *entity class* de §3.5; que el host arma el comando, de §3.7. El código, de §3.6, recortado con `// …`.
- **Lámina 29 (AR-S67).** §3.5: «Qué puede salir mal», la regla práctica (que el documento marca como Opinión, a partir de la tabla y de GRASP), las preguntas de juicio y «En el campo». La pregunta «¿deja de ser de toda la empresa?», de §1.5. Las reglas R1 a R3, de la tabla de §1.5; el código, del método `EjecutarAsync` de `CargarCliente` (§3.6).
- **Lámina 30 (AR-S63).** Las reglas, de la tabla de §1.5 (con su columna «Aparece en»); dónde vive cada una, de la tabla de traslado y la regla práctica de §3.5; «la regla R2 vive en la carga y en la modificación, dos veces», del caso dudoso de §3.5. El código, de la entidad `Cliente` de §3.6; R6 en el host, de §3.7.

**Qué quedó como opinión.** Ningún relato agrega requisitos ni reglas, y el código es textual del documento: sólo se recortó con `// …`, sin miembros ni comentarios nuevos, y el caso de uso CU-01 va sin sus extensiones; los textos de la izquierda (la historia, el criterio y las reglas) son textuales, reacomodados en renglones. Son del relato, y no del documento: el orden de lectura y los puentes entre láminas; dos observaciones sobre la captura y el código de la lámina 26 (que la regla es la única flecha del mapa que se abre en dos, y que el nombre de la clase es el del caso de uso, abreviado); la lectura de que ninguna regla está escrita dos veces en el núcleo, marcada **Op.** en la lámina 30, y el reparto de los ejemplos: un ejemplo de la izquierda distinto por lámina (CU-01, E2, H1, R1 a R3, y R2, R4 y R5); el código de `CargarCliente` se repite, recortado, y R2 vuelve en la lámina 30 para mostrar que no está copiada (**Op.**). Las definiciones de *Antes de empezar* son del documento, resumidas en una línea.
