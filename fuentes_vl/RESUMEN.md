# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-01 10:33

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.21 | 2026-11-27 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.21 | 2026-11-27 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.21 | 2026-11-27 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.695 | 2026-11-27 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.7 | 2026-11-27 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 217.947 | 2026-11-27 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 217.95 | 2026-11-27 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 214.5 | 2026-11-26 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora |  | — |  |  | HTTP 500 |
| fondo | myinvestor-value | Yahoo | 1.31099 | 2026-11-27 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.31 | 2026-11-27 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.31099 | 2026-11-27 | 2 | 0 | OK |
| fondo | numantia | Yahoo | 30.0687 | 2026-11-25 | 4 | 0 | OK |
| fondo | numantia | FT | 30.07 | 2026-11-25 | 4 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.0687 | 2026-11-25 | 4 | 0 | OK |
| fondo | numantia | gestora |  | — |  |  | HTTP 500 |
| fondo | polar-capital | Yahoo | 31.28 | 2026-11-27 | 2 | 0 | OK |
| fondo | polar-capital | FT | 31.28 | 2026-11-27 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 31.28 | 2026-11-27 | 2 | 0 | OK |
| fondo | pictet-china | Yahoo | 121.87 | 2026-11-27 | 2 | 0 | OK |
| fondo | pictet-china | FT | 121.87 | 2026-11-27 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 117.66 | 2026-11-26 | 3 | 1 | OK |
| fondo | pictet-china | Renta 4 |  | — |  |  | HTTP 500 |
| fondo | cobas-seleccion | Yahoo | 295.589 | 2026-11-27 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 295.59 | 2026-11-27 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 295.589 | 2026-11-27 | 2 | 0 | OK |
| fondo | cobas-seleccion | gestora | 295.589 | 2026-11-27 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.4519 | 2026-11-26 | 3 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.4519 | 2026-11-26 | 3 | 0 | OK |
| indice | msci-world-nr-usd | Yahoo | 15288.9 | 2026-12-01 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 518.17 | 2026-12-01 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 731.02 | 2026-12-01 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 731.07 | 2026-12-01 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 450.48 | 2026-12-01 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 459.53 | 2026-12-01 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4690.3 | 2026-12-01 | 0 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 4 días hábiles atrasada.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 3 días hábiles atrasada.
- horos-value-internacional: gestora lleva 25 capturas seguidas sin dato (fuente caída o formato cambiado).
- numantia: gestora lleva 25 capturas seguidas sin dato (fuente caída o formato cambiado).
- pictet-china: Renta 4 lleva 25 capturas seguidas sin dato (fuente caída o formato cambiado).

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 304 | 100% | 1.6 | 0.0 | 304 |
| fondo | Renta 4 | 38 | 34% | 2.0 | 0.5 | 6 |
| fondo | Yahoo | 304 | 100% | 1.8 | 0.2 | 231 |
| fondo | gestora | 114 | 56% | 1.7 | 0.2 | 54 |
| fondo | quefondos | 266 | 100% | 2.4 | 0.7 | 101 |
| indice | Yahoo | 266 | 100% | 0.3 | 0.0 | 266 |
| plan | Yahoo | 38 | 100% | 1.7 | 0.0 | 38 |
| plan | quefondos | 38 | 100% | 2.4 | 0.7 | 21 |
