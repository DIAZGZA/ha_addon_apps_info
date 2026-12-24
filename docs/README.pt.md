# Inventário de Apps — for Home Assistant

<p align="center">
  <img src="https://raw.githubusercontent.com/DIAZGZA/ha_addon_apps_info/main/apps_info/logo.png" alt="Inventário de Apps" width="420">
</p>

Um add-on para **Home Assistant OS** que mostra **todos os add-ons instalados** num único ecrã com:

- 🏷️ **Nome** e **slug**
- 🔢 **Versão instalada**
- 📅 **Data da última atualização** (detetada pelo painel)
- ⬆️ **Se existe uma nova versão** disponível (e qual)
- 🔄 **Botão «Atualizar»** para os add-ons que tenham uma nova versão
- 🟢 **Estado** (em execução / parado)

Tabela ordenável (add-ons com atualização primeiro), filtro por nome/slug e contagem das atualizações pendentes.

[![Add repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha_addon_apps_info)

> 🌐 **Idiomas:** [Español](../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

## Instalação

1. Clica no botão acima, ou vai a **Definições → Add-ons → Loja → ⋮ → Repositórios** e adiciona:
   `https://github.com/DIAZGZA/ha_addon_apps_info`
2. Instala o **Inventário de Apps** e inicia-o.
3. Abre-o no painel lateral **Inventario Apps**.

## Opções

| Opção | Tipo | Predefinição | Descrição |
|---|---|---|---|
| `scan_interval_min` | int (5–1440) | `30` | De quantos em quantos minutos verifica as versões em segundo plano. |
| `show_stopped` | bool | `true` | Mostrar também os add-ons parados. |

## Sobre a «data da última atualização»

O Supervisor do Home Assistant **não expõe** uma data de atualização por add-on. Este painel calcula-a sozinho: guarda em `/data` a versão que vê de cada add-on e, **quando muda**, regista a data.

- Na **primeira vez** que vê um add-on, a data aparece com a etiqueta **«(base)»** (quando começou a vigiá-lo), não a data real da última atualização.
- A partir daí, em cada atualização a data passa a ser **real**.

## Privacidade e permissões

Usa o acesso ao Supervisor (`hassio_api` + `hassio_role: manager`) para **listar** os add-ons e, quando carregas em **«Atualizar»** numa linha, para **atualizar esse add-on** para a versão mais recente. Não inicia nem para add-ons por si, e não envia dados.

---

Feito por **DIAZGZA** · *for Home Assistant*
