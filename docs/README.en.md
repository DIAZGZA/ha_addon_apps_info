# Apps Inventory — for Home Assistant

<p align="center">
  <img src="https://raw.githubusercontent.com/DIAZGZA/ha_addon_apps_info/main/apps_info/logo.png" alt="Apps Inventory" width="420">
</p>

A **Home Assistant OS** add-on that shows **every installed add-on** on a single screen with:

- 🏷️ **Name** and **slug**
- 🔢 **Installed version**
- 📅 **Date of the last update** (detected by the panel)
- ⬆️ **Whether a newer version** is available (and which one)
- 🔄 **"Update" button** to upgrade add-ons that have a new version
- 🟢 **State** (running / stopped)

Sortable table (add-ons with an update first), name/slug filter and a counter of how many add-ons have a pending update.

[![Add repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha_addon_apps_info)

> 🌐 **Languages:** [Español](../README.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Deutsch](README.de.md) · [Português](README.pt.md)

## Installation

1. Click the button above, or go to **Settings → Add-ons → Store → ⋮ → Repositories** and add:
   `https://github.com/DIAZGZA/ha_addon_apps_info`
2. Install **Apps Inventory** and start it.
3. Open it from the **Apps Inventory** side panel.

## Options

| Option | Type | Default | Description |
|---|---|---|---|
| `scan_interval_min` | int (5–1440) | `30` | How often (minutes) it checks versions in the background to detect updates. |
| `show_stopped` | bool | `true` | Also show stopped add-ons. |

## About the "last update date"

The Home Assistant Supervisor does **not** expose a per-add-on update date. This panel computes it itself: it stores the version it sees for each add-on in `/data` and, **when it changes**, records the date. Therefore:

- The **first time** it sees an add-on, the date is shown tagged **"(base)"** (when it started watching it), not the real date of its last update.
- From then on, every time an add-on updates, the date becomes the **real** one.

Leave it installed and over time all dates will be exact.

## Privacy & permissions

It uses Supervisor access (`hassio_api` + `hassio_role: manager`) to **list** add-ons and, when you press **"Update"** on a row, to **update that add-on** to its latest version. It does not start or stop add-ons on its own, and sends no data anywhere.

---

Made by **DIAZGZA** · *for Home Assistant*
