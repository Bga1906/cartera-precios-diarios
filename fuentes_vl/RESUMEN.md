# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-11-30 21:12

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.21 | 2026-11-27 | 1 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.21 | 2026-11-27 | 1 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 11.982 | 2026-11-25 | 3 | 2 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.695 | 2026-11-27 | 1 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.7 | 2026-11-27 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 217.947 | 2026-11-27 | 1 | 0 | OK |
| fondo | horos-value-internacional | FT | 217.95 | 2026-11-27 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 214.5 | 2026-11-26 | 2 | 1 | OK |
| fondo | horos-value-internacional | gestora |  | — |  |  | HTTP 500 |
| fondo | myinvestor-value | Yahoo | 1.31099 | 2026-11-27 | 1 | 0 | OK |
| fondo | myinvestor-value | FT | 1.31 | 2026-11-27 | 1 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.30067 | 2026-11-26 | 2 | 1 | OK |
| fondo | numantia | Yahoo | 30.0687 | 2026-11-25 | 3 | 0 | OK |
| fondo | numantia | FT | 30.07 | 2026-11-25 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.0687 | 2026-11-25 | 3 | 0 | OK |
| fondo | numantia | gestora |  | — |  |  | HTTP 500 |
| fondo | polar-capital | Yahoo | 31.28 | 2026-11-27 | 1 | 0 | OK |
| fondo | polar-capital | FT | 31.28 | 2026-11-27 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 29.98 | 2026-11-25 | 3 | 2 | OK |
| fondo | pictet-china | Yahoo | 117.66 | 2026-11-26 | 2 | 1 | OK |
| fondo | pictet-china | FT | 121.87 | 2026-11-27 | 1 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 116.64 | 2026-11-25 | 3 | 2 | OK |
| fondo | pictet-china | Renta 4 |  | — |  |  | HTTP 500 |
| fondo | cobas-seleccion | Yahoo | 295.589 | 2026-11-27 | 1 | 0 | OK |
| fondo | cobas-seleccion | FT | 295.59 | 2026-11-27 | 1 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 293.423 | 2026-11-26 | 2 | 1 | OK |
| fondo | cobas-seleccion | gestora | 295.589 | 2026-11-27 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.4519 | 2026-11-26 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.4519 | 2026-11-26 | 2 | 0 | OK |
| indice | msci-world-nr-usd | Yahoo | 15259.8 | 2026-11-30 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 518.42 | 2026-11-30 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 731.15 | 2026-11-30 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 731.15 | 2026-11-30 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 448.15 | 2026-11-30 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 464.21 | 2026-11-30 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4683.49 | 2026-11-30 | 0 | 0 | OK |

## Avisos

- ishares-developed-world: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- polar-capital: quefondos va 2 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- horos-value-internacional: gestora lleva 23 capturas seguidas sin dato (fuente caída o formato cambiado).
- numantia: gestora lleva 23 capturas seguidas sin dato (fuente caída o formato cambiado).
- pictet-china: Renta 4 lleva 23 capturas seguidas sin dato (fuente caída o formato cambiado).

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 304 | 100% | 1.6 | 0.0 | 304 |
| fondo | Renta 4 | 38 | 39% | 2.0 | 0.5 | 7 |
| fondo | Yahoo | 304 | 100% | 1.8 | 0.3 | 223 |
| fondo | gestora | 114 | 60% | 1.8 | 0.2 | 56 |
| fondo | quefondos | 266 | 100% | 2.3 | 0.7 | 100 |
| indice | Yahoo | 266 | 100% | 0.3 | 0.0 | 266 |
| plan | Yahoo | 38 | 100% | 1.8 | 0.1 | 36 |
| plan | quefondos | 38 | 100% | 2.4 | 0.7 | 21 |
