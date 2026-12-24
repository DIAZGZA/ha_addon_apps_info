# Inventario de Apps — for Home Assistant

<p align="center">
  <img src="https://raw.githubusercontent.com/DIAZGZA/ha_addon_apps_info/main/apps_info/logo.png" alt="Inventario de Apps" width="420">
</p>

Add-on (App) de **Home Assistant OS** que muestra en una sola pantalla **todas las Apps (add-ons) instaladas** con:

- 🏷️ **Nombre** y **slug**
- 🔢 **Versión instalada**
- 📅 **Fecha de la última actualización** (detectada por el panel)
- ⬆️ **Si hay una versión nueva** disponible (y cuál)
- 🔄 **Botón «Actualizar»** para subir a la última versión los add-ons que lo tengan
- 🟢 **Estado** (en marcha / parado)

Tabla ordenable (pone arriba los que tienen actualización), filtro por nombre/slug y recuento de cuántos add-ons tienen una actualización pendiente.

[![Add repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha_addon_apps_info)

> 🌐 **Idiomas:** [English](docs/README.en.md) · [Français](docs/README.fr.md) · [Italiano](docs/README.it.md) · [Deutsch](docs/README.de.md) · [Português](docs/README.pt.md)

## Instalación

1. Pulsa el botón de arriba, o ve a **Ajustes → Complementos → Tienda → ⋮ → Repositorios** y añade:
   `https://github.com/DIAZGZA/ha_addon_apps_info`
2. Instala **Inventario de Apps** y arráncalo.
3. Ábrelo en el panel lateral **Inventario Apps**.

## Opciones

| Opción | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `scan_interval_min` | int (5–1440) | `30` | Cada cuántos minutos revisa las versiones en segundo plano para detectar actualizaciones. |
| `show_stopped` | bool | `true` | Mostrar también los add-ons parados. |

## Sobre la «fecha de última actualización»

El Supervisor de Home Assistant **no expone** una fecha de actualización por add-on. Este panel la calcula él mismo: guarda en `/data` la versión que ve de cada add-on y, **cuando detecta que cambia**, anota la fecha. Por eso:

- En la **primera vez** que ve un add-on, muestra la fecha con la etiqueta **«(base)»** (el momento en que empezó a vigilarlo), no la fecha real de su última actualización.
- A partir de ahí, cada vez que un add-on se actualiza, la fecha pasa a ser la **real** del cambio.

Déjalo instalado y con el tiempo todas las fechas serán exactas.

## Privacidad y permisos

Usa el acceso al Supervisor (`hassio_api` + `hassio_role: manager`) para **leer** la lista de add-ons y, cuando pulsas **«Actualizar»** en una fila, para **actualizar ese add-on** a su última versión. No arranca ni para add-ons por su cuenta, y **no envía datos** a ningún sitio.

---

Hecho por **DIAZGZA** · *for Home Assistant*
