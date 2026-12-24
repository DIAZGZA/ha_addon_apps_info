# App-Inventar — for Home Assistant

<p align="center">
  <img src="https://raw.githubusercontent.com/DIAZGZA/ha_addon_apps_info/main/apps_info/logo.png" alt="App-Inventar" width="420">
</p>

Ein Add-on für **Home Assistant OS**, das **alle installierten Add-ons** auf einem Bildschirm anzeigt, mit:

- 🏷️ **Name** und **Slug**
- 🔢 **Installierte Version**
- 📅 **Datum der letzten Aktualisierung** (vom Panel erkannt)
- ⬆️ **Ob eine neue Version** verfügbar ist (und welche)
- 🔄 **„Aktualisieren“-Schaltfläche** für Add-ons mit einer neuen Version
- 🟢 **Status** (gestartet / gestoppt)

Sortierbare Tabelle (Add-ons mit Update zuerst), Filter nach Name/Slug und Zähler der ausstehenden Updates.

[![Add repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha_addon_apps_info)

> 🌐 **Sprachen:** [Español](../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português](README.pt.md)

## Installation

1. Auf die Schaltfläche oben klicken, oder unter **Einstellungen → Add-ons → Store → ⋮ → Repositories** hinzufügen:
   `https://github.com/DIAZGZA/ha_addon_apps_info`
2. **App-Inventar** installieren und starten.
3. Über das Seitenpanel **Inventario Apps** öffnen.

## Optionen

| Option | Typ | Standard | Beschreibung |
|---|---|---|---|
| `scan_interval_min` | int (5–1440) | `30` | Wie oft (Minuten) im Hintergrund nach Versionen gesucht wird. |
| `show_stopped` | bool | `true` | Auch gestoppte Add-ons anzeigen. |

## Zum „Datum der letzten Aktualisierung“

Der Home Assistant Supervisor stellt **kein** Aktualisierungsdatum pro Add-on bereit. Dieses Panel berechnet es selbst: Es speichert in `/data` die gesehene Version jedes Add-ons und notiert das Datum, **wenn sie sich ändert**.

- Beim **ersten Mal** wird das Datum mit **„(base)“** markiert (Beginn der Überwachung), nicht das echte Datum der letzten Aktualisierung.
- Danach wird das Datum bei jedem Update **real**.

## Datenschutz & Berechtigungen

Es nutzt den Supervisor-Zugriff (`hassio_api` + `hassio_role: manager`), um Add-ons **aufzulisten** und, wenn du in einer Zeile **„Aktualisieren“** drückst, um **dieses Add-on** auf die neueste Version zu aktualisieren. Es startet oder stoppt Add-ons nicht von selbst und sendet keine Daten.

---

Erstellt von **DIAZGZA** · *for Home Assistant*
