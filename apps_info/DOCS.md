# Inventario de Apps

<p align="center">
  <img src="https://raw.githubusercontent.com/DIAZGZA/ha_addon_apps_info/main/apps_info/logo.png" alt="Inventario de Apps" width="360">
</p>

Panel (ingress) que muestra **todas las Apps (add-ons) instaladas** en Home Assistant OS, con su **nombre**, **slug**, **versión instalada**, **fecha de la última actualización detectada**, **si hay una versión nueva** y su **estado**.

## Uso

1. Instala y arranca el add-on.
2. Abre el panel lateral **Inventario Apps** (o el botón *ABRIR INTERFAZ WEB*).
3. Verás la tabla con todos los add-ons. Arriba, los que tienen **actualización pendiente**.

En la tabla puedes:

- **Filtrar** por nombre o slug con el buscador.
- **Ordenar** pulsando en cualquier cabecera (Nombre, Slug, Versión, Última actualización, Nueva versión, Estado).
- **Refrescar** los datos con el botón de arriba (también se recarga solo cada 2 min; y en segundo plano según `scan_interval_min`).
- **Actualizar un add-on**: en los que tengan versión nueva aparece un botón **«Actualizar»** en la columna *Nueva versión*. Al pulsarlo (y confirmar), el add-on se actualiza a la última versión (descarga o compila la imagen; puede tardar un rato) y la tabla se refresca sola.

## Opciones

| Opción | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `scan_interval_min` | int (5–1440) | `30` | Minutos entre revisiones en segundo plano (para detectar cambios de versión aunque no tengas el panel abierto). |
| `show_stopped` | bool | `true` | Mostrar también los add-ons parados. Ponlo en `false` para ver solo los que están en marcha. |

## ¿De dónde salen los datos?

- **Nombre, slug, versión, versión disponible y estado**: directos del **Supervisor** (`GET /addons`), siempre exactos.
- **Fecha de última actualización**: el Supervisor **no** la ofrece, así que el panel la **deduce**. Guarda en `/data/state.json` la versión que ve de cada add-on; cuando esa versión cambia, apunta la fecha y hora.
  - La **primera** vez que ve un add-on, marca la fecha como **«(base)»** = desde cuándo empezó a vigilarlo (no es la fecha real de su última actualización).
  - A partir de ahí, las fechas son **reales**. Cuanto más tiempo lo tengas instalado, más exacto será.

## Permisos

Declara `hassio_api: true` y `hassio_role: manager`, necesarios para **listar** todos los add-ons del sistema. El add-on los usa **solo en lectura**: nunca instala, actualiza, arranca ni para nada.

## Solución de problemas

- **«No hay SUPERVISOR_TOKEN…»**: asegúrate de ejecutarlo como add-on de Home Assistant (no fuera). Reinstálalo si cambiaste permisos.
- **Fechas con «(base)»**: es normal al principio; se vuelven reales cuando cada add-on se actualice tras instalar este panel.
- **No aparece un add-on parado**: pon `show_stopped: true`.
