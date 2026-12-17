# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-18 00:50

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 11.979 | 2026-12-16 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 11.98 | 2026-12-16 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 11.847 | 2026-12-15 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.626 | 2026-12-16 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.63 | 2026-12-16 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 215.609 | 2026-12-16 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 215.61 | 2026-12-16 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 216.482 | 2026-12-15 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 215.61 | 2026-12-16 | 2 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.25241 | 2026-12-16 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.25 | 2026-12-16 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.27939 | 2026-12-15 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 30.2764 | 2026-12-15 | 3 | 0 | OK |
| fondo | numantia | FT | 30.28 | 2026-12-15 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.6416 | 2026-12-14 | 4 | 1 | OK |
| fondo | numantia | gestora | 30.28 | 2026-12-15 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 33.61 | 2026-12-16 | 2 | 0 | OK |
| fondo | polar-capital | FT | 33.61 | 2026-12-16 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 32.09 | 2026-12-15 | 3 | 1 | OK |
| fondo | pictet-china | Yahoo | 122.45 | 2026-12-16 | 2 | 0 | OK |
| fondo | pictet-china | FT | 122.45 | 2026-12-16 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 123.34 | 2026-12-14 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 122.45 | 2026-12-16 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 290.699 | 2026-12-16 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 290.7 | 2026-12-16 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 291.879 | 2026-12-15 | 3 | 1 | OK |
| fondo | cobas-seleccion | gestora | 290.699 | 2026-12-16 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.2335 | 2026-12-15 | 3 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.5398 | 2026-12-14 | 4 | 1 | OK |
| indice | msci-world-nr-usd | Yahoo | 14941.3 | 2026-12-17 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 513.55 | 2026-12-17 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 708.25 | 2026-12-17 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 708.25 | 2026-12-17 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 442.82 | 2026-12-17 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 457.46 | 2026-12-17 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4662.89 | 2026-12-17 | 1 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 3 días hábiles atrasada.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 544 | 100% | 1.8 | 0.0 | 537 |
| fondo | Renta 4 | 68 | 100% | 2.3 | 0.7 | 24 |
| fondo | Yahoo | 544 | 100% | 1.9 | 0.1 | 472 |
| fondo | gestora | 204 | 100% | 2.4 | 0.3 | 165 |
| fondo | quefondos | 476 | 100% | 2.7 | 0.9 | 208 |
| indice | Yahoo | 476 | 100% | 0.2 | 0.0 | 476 |
| plan | Yahoo | 68 | 100% | 2.0 | 0.0 | 68 |
| plan | quefondos | 68 | 100% | 3.1 | 1.1 | 22 |
