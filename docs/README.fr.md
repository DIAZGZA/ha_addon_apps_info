# Inventaire des Apps — for Home Assistant

<p align="center">
  <img src="https://raw.githubusercontent.com/DIAZGZA/ha_addon_apps_info/main/apps_info/logo.png" alt="Inventaire des Apps" width="420">
</p>

Un module complémentaire (add-on) pour **Home Assistant OS** qui affiche **tous les add-ons installés** sur un seul écran avec :

- 🏷️ **Nom** et **slug**
- 🔢 **Version installée**
- 📅 **Date de la dernière mise à jour** (détectée par le panneau)
- ⬆️ **Si une nouvelle version** est disponible (et laquelle)
- 🔄 **Bouton « Mettre à jour »** pour les add-ons ayant une nouvelle version
- 🟢 **État** (démarré / arrêté)

Tableau triable (les add-ons avec mise à jour en premier), filtre par nom/slug et compteur des mises à jour en attente.

[![Add repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha_addon_apps_info)

> 🌐 **Langues :** [Español](../README.md) · [English](README.en.md) · [Italiano](README.it.md) · [Deutsch](README.de.md) · [Português](README.pt.md)

## Installation

1. Cliquez sur le bouton ci-dessus, ou allez dans **Paramètres → Modules → Boutique → ⋮ → Dépôts** et ajoutez :
   `https://github.com/DIAZGZA/ha_addon_apps_info`
2. Installez **Inventaire des Apps** et démarrez-le.
3. Ouvrez-le depuis le panneau latéral **Inventaire Apps**.

## Options

| Option | Type | Défaut | Description |
|---|---|---|---|
| `scan_interval_min` | int (5–1440) | `30` | Fréquence (minutes) de vérification des versions en arrière-plan. |
| `show_stopped` | bool | `true` | Afficher aussi les add-ons arrêtés. |

## À propos de la « date de dernière mise à jour »

Le Superviseur de Home Assistant **n'expose pas** de date de mise à jour par add-on. Ce panneau la calcule lui-même : il enregistre dans `/data` la version vue de chaque add-on et, **quand elle change**, note la date.

- La **première fois** qu'il voit un add-on, la date porte la mention **« (base) »** (début de la surveillance), pas la vraie date de la dernière mise à jour.
- Ensuite, à chaque mise à jour, la date devient **réelle**.

## Confidentialité et autorisations

Il utilise l'accès au Superviseur (`hassio_api` + `hassio_role: manager`) pour **lister** les add-ons et, quand vous appuyez sur **« Mettre à jour »** sur une ligne, pour **mettre à jour cet add-on** vers sa dernière version. Il ne démarre ni n'arrête les add-ons de lui-même, et n'envoie aucune donnée.

---

Réalisé par **DIAZGZA** · *for Home Assistant*
