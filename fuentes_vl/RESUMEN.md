# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-24 02:59

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.512 | 2026-12-22 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.51 | 2026-12-22 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.531 | 2026-12-21 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.897 | 2026-12-22 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.9 | 2026-12-22 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 223.869 | 2026-12-22 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 223.87 | 2026-12-22 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 221.819 | 2026-12-21 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 223.87 | 2026-12-22 | 2 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.2946 | 2026-12-22 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.29 | 2026-12-22 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.28655 | 2026-12-21 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 31.3983 | 2026-12-21 | 3 | 0 | OK |
| fondo | numantia | FT | 31.4 | 2026-12-21 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.2152 | 2026-12-18 | 4 | 1 | OK |
| fondo | numantia | gestora | 31.4 | 2026-12-21 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 34.83 | 2026-12-22 | 2 | 0 | OK |
| fondo | polar-capital | FT | 34.83 | 2026-12-22 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 36 | 2026-12-21 | 3 | 1 | OK |
| fondo | pictet-china | Yahoo | 123.37 | 2026-12-22 | 2 | 0 | OK |
| fondo | pictet-china | FT | 123.37 | 2026-12-22 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 122.8 | 2026-12-18 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 123.37 | 2026-12-22 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 301.103 | 2026-12-22 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 301.1 | 2026-12-22 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 298.247 | 2026-12-21 | 3 | 1 | OK |
| fondo | cobas-seleccion | gestora | 301.103 | 2026-12-22 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.107 | 2026-12-22 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.1153 | 2026-12-18 | 4 | 2 | OK |
| indice | msci-world-nr-usd | Yahoo | 15334.1 | 2026-12-23 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 528.12 | 2026-12-23 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 716.18 | 2026-12-23 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 716.14 | 2026-12-23 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 457.18 | 2026-12-23 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 468.72 | 2026-12-23 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4732.35 | 2026-12-23 | 1 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: quefondos va 2 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 568 | 100% | 1.7 | 0.0 | 561 |
| fondo | Renta 4 | 71 | 100% | 1.9 | 0.4 | 45 |
| fondo | Yahoo | 568 | 100% | 1.9 | 0.3 | 437 |
| fondo | gestora | 213 | 100% | 2.1 | 0.1 | 185 |
| fondo | quefondos | 497 | 100% | 2.7 | 1.0 | 138 |
| indice | Yahoo | 497 | 100% | 0.3 | 0.0 | 497 |
| plan | Yahoo | 71 | 100% | 2.3 | 0.0 | 69 |
| plan | quefondos | 71 | 100% | 2.9 | 0.7 | 43 |
