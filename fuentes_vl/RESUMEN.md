# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-11 01:05

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.289 | 2026-12-09 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.29 | 2026-12-09 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.294 | 2026-12-08 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.856 | 2026-12-09 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.86 | 2026-12-09 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 220.125 | 2026-12-09 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 220.13 | 2026-12-09 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 219.586 | 2026-12-08 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 219.59 | 2026-12-08 | 3 | 1 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.30319 | 2026-12-09 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.3 | 2026-12-09 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.2908 | 2026-12-08 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 30.8487 | 2026-12-08 | 3 | 0 | OK |
| fondo | numantia | FT | 30.85 | 2026-12-08 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.8435 | 2026-12-07 | 4 | 1 | OK |
| fondo | numantia | gestora | 30.85 | 2026-12-08 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 32.56 | 2026-12-09 | 2 | 0 | OK |
| fondo | polar-capital | FT | 32.56 | 2026-12-09 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 32.31 | 2026-12-08 | 3 | 1 | OK |
| fondo | pictet-china | Yahoo | 121.02 | 2026-12-09 | 2 | 0 | OK |
| fondo | pictet-china | FT | 121.02 | 2026-12-09 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 120.44 | 2026-12-07 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 121.02 | 2026-12-09 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 297.198 | 2026-12-09 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 297.2 | 2026-12-09 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 297.336 | 2026-12-04 | 5 | 3 | OK |
| fondo | cobas-seleccion | gestora | 297.198 | 2026-12-09 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.7676 | 2026-12-07 | 4 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.076 | 2026-12-04 | 5 | 1 | OK |
| indice | msci-world-nr-usd | Yahoo | 14777.7 | 2026-12-10 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 507.24 | 2026-12-10 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 710.95 | 2026-12-10 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 711.07 | 2026-12-10 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 450.93 | 2026-12-10 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 458.68 | 2026-12-10 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4456.06 | 2026-12-10 | 1 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 3 días hábiles por detrás de la mejor fuente.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 4 días hábiles atrasada.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 496 | 100% | 1.8 | 0.0 | 490 |
| fondo | Renta 4 | 62 | 68% | 2.7 | 1.1 | 7 |
| fondo | Yahoo | 496 | 100% | 2.0 | 0.2 | 423 |
| fondo | gestora | 186 | 78% | 2.6 | 0.5 | 118 |
| fondo | quefondos | 434 | 100% | 2.6 | 0.8 | 210 |
| indice | Yahoo | 434 | 100% | 0.2 | 0.0 | 434 |
| plan | Yahoo | 62 | 100% | 2.1 | 0.1 | 57 |
| plan | quefondos | 62 | 100% | 3.0 | 1.0 | 19 |
