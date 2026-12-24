#!/usr/bin/with-contenv bashio
# ==============================================================================
# Inventario de Apps — arranque (lee opciones y lanza el servidor web de ingress)
# ==============================================================================
set -e

export SCAN_INTERVAL_MIN="$(bashio::config 'scan_interval_min')"
export SHOW_STOPPED="$(bashio::config 'show_stopped')"
export ADDON_VERSION="$(bashio::app.version 2>/dev/null || bashio::addon.version 2>/dev/null || echo '')"
export WEB_PORT=8099

bashio::log.info "Iniciando Inventario de Apps (escaneo cada ${SCAN_INTERVAL_MIN} min)..."
exec python3 /app.py
