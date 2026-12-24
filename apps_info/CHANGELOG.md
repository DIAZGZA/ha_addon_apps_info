# Changelog

## 1.1.0 - 2026-12-24

### Añadido
- **Botón «Actualizar»** en cada add-on que tenga una versión nueva: lo actualiza a la última
  versión desde el propio panel (vía Supervisor). Pide confirmación.

### Cambiado
- El botón superior pasa a llamarse **«Refrescar»** (recarga los datos), para no confundirlo
  con el nuevo botón de actualizar.
- `run.sh` usa `bashio::app.version` (antes `bashio::addon.version`, ya deprecado).

## 1.0.0 - 2026-12-24

### Añadido
- Primera versión. Panel (ingress) con **todas las Apps (add-ons) instaladas**: nombre, slug,
  versión instalada, fecha de última actualización detectada, si hay versión nueva y estado.
- Tabla **ordenable** (updates primero) y **filtro** por nombre/slug; recuento de actualizaciones.
- Auto-registro de la **fecha de actualización** en `/data` (el Supervisor no la expone): se marca
  «(base)» en la primera observación y pasa a ser real cuando cambia la versión.
- Escaneo en **segundo plano** cada `scan_interval_min` minutos; opción `show_stopped`.
- README/DOCS en español + inglés, francés, italiano, alemán y portugués; botón de instalación.
