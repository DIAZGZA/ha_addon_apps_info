# Inventario delle App — for Home Assistant

<p align="center">
  <img src="https://raw.githubusercontent.com/DIAZGZA/ha_addon_apps_info/main/apps_info/logo.png" alt="Inventario delle App" width="420">
</p>

Un add-on per **Home Assistant OS** che mostra **tutti gli add-on installati** in un'unica schermata con:

- 🏷️ **Nome** e **slug**
- 🔢 **Versione installata**
- 📅 **Data dell'ultimo aggiornamento** (rilevata dal pannello)
- ⬆️ **Se è disponibile una nuova versione** (e quale)
- 🔄 **Pulsante «Aggiorna»** per gli add-on che hanno una nuova versione
- 🟢 **Stato** (in esecuzione / fermo)

Tabella ordinabile (prima gli add-on con aggiornamento), filtro per nome/slug e conteggio degli aggiornamenti in sospeso.

[![Add repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha_addon_apps_info)

> 🌐 **Lingue:** [Español](../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md)

## Installazione

1. Premi il pulsante sopra, oppure vai su **Impostazioni → Add-on → Store → ⋮ → Repository** e aggiungi:
   `https://github.com/DIAZGZA/ha_addon_apps_info`
2. Installa **Inventario delle App** e avvialo.
3. Aprilo dal pannello laterale **Inventario Apps**.

## Opzioni

| Opzione | Tipo | Predefinito | Descrizione |
|---|---|---|---|
| `scan_interval_min` | int (5–1440) | `30` | Ogni quanti minuti controlla le versioni in background. |
| `show_stopped` | bool | `true` | Mostra anche gli add-on fermi. |

## Sulla «data dell'ultimo aggiornamento»

Il Supervisor di Home Assistant **non espone** una data di aggiornamento per add-on. Questo pannello la calcola da sé: salva in `/data` la versione vista di ogni add-on e, **quando cambia**, annota la data.

- La **prima volta** che vede un add-on, la data è contrassegnata con **«(base)»** (da quando ha iniziato a monitorarlo), non la data reale dell'ultimo aggiornamento.
- Da lì in poi, a ogni aggiornamento la data diventa **reale**.

## Privacy e permessi

Usa l'accesso al Supervisor (`hassio_api` + `hassio_role: manager`) per **elencare** gli add-on e, quando premi **«Aggiorna»** su una riga, per **aggiornare quell'add-on** all'ultima versione. Non avvia né ferma add-on da solo e non invia dati.

---

Realizzato da **DIAZGZA** · *for Home Assistant*
