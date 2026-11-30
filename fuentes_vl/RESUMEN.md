# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-11-30 03:10

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 11.982 | 2026-11-25 | 3 | 0 | OK |
| fondo | ishares-developed-world | FT | 11.98 | 2026-11-25 | 3 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 11.982 | 2026-11-25 | 3 | 0 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.399 | 2026-11-26 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.4 | 2026-11-26 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 214.5 | 2026-11-26 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 214.5 | 2026-11-26 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 214.5 | 2026-11-26 | 2 | 0 | OK |
| fondo | horos-value-internacional | gestora |  | — |  |  | HTTP 500 |
| fondo | myinvestor-value | Yahoo | 1.30067 | 2026-11-26 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.3 | 2026-11-26 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.30067 | 2026-11-26 | 2 | 0 | OK |
| fondo | numantia | Yahoo | 30.0687 | 2026-11-25 | 3 | 0 | OK |
| fondo | numantia | FT | 30.07 | 2026-11-25 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.0687 | 2026-11-25 | 3 | 0 | OK |
| fondo | numantia | gestora |  | — |  |  | HTTP 500 |
| fondo | polar-capital | Yahoo | 29.98 | 2026-11-25 | 3 | 0 | OK |
| fondo | polar-capital | FT | 29.98 | 2026-11-25 | 3 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 29.98 | 2026-11-25 | 3 | 0 | OK |
| fondo | pictet-china | Yahoo | 117.66 | 2026-11-26 | 2 | 0 | OK |
| fondo | pictet-china | FT | 117.66 | 2026-11-26 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 116.64 | 2026-11-25 | 3 | 1 | OK |
| fondo | pictet-china | Renta 4 |  | — |  |  | HTTP 500 |
| fondo | cobas-seleccion | Yahoo | 293.423 | 2026-11-26 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 293.42 | 2026-11-26 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 293.423 | 2026-11-26 | 2 | 0 | OK |
| fondo | cobas-seleccion | gestora | 293.423 | 2026-11-26 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.4519 | 2026-11-26 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.4519 | 2026-11-26 | 2 | 0 | OK |
| indice | msci-world-nr-usd | Yahoo | 15174.4 | 2026-11-29 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 511.34 | 2026-11-29 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 701.69 | 2026-11-29 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 701.69 | 2026-11-29 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 447.99 | 2026-11-29 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 456.39 | 2026-11-29 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4590.02 | 2026-11-29 | 1 | 0 | OK |

## Avisos

- **ishares-developed-world**: incluso la fuente más al día va 3 días hábiles atrasada.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- **polar-capital**: incluso la fuente más al día va 3 días hábiles atrasada.
- horos-value-internacional: gestora lleva 20 capturas seguidas sin dato (fuente caída o formato cambiado).
- numantia: gestora lleva 20 capturas seguidas sin dato (fuente caída o formato cambiado).
- pictet-china: Renta 4 lleva 20 capturas seguidas sin dato (fuente caída o formato cambiado).

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 280 | 100% | 1.5 | 0.0 | 280 |
| fondo | Renta 4 | 35 | 43% | 2.0 | 0.5 | 7 |
| fondo | Yahoo | 280 | 100% | 1.8 | 0.3 | 200 |
| fondo | gestora | 105 | 62% | 1.8 | 0.2 | 53 |
| fondo | quefondos | 245 | 100% | 2.3 | 0.7 | 87 |
| indice | Yahoo | 245 | 100% | 0.3 | 0.0 | 245 |
| plan | Yahoo | 35 | 100% | 1.8 | 0.1 | 33 |
| plan | quefondos | 35 | 100% | 2.5 | 0.7 | 18 |
