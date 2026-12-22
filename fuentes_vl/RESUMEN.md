# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-22 03:22

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.285 | 2026-12-17 | 3 | 1 | OK |
| fondo | ishares-developed-world | FT | 12.47 | 2026-12-18 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 11.979 | 2026-12-16 | 4 | 2 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.814 | 2026-12-17 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | FT | 12.9 | 2026-12-18 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 216.496 | 2026-12-17 | 3 | 1 | OK |
| fondo | horos-value-internacional | FT | 219.37 | 2026-12-18 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 215.609 | 2026-12-16 | 4 | 2 | OK |
| fondo | horos-value-internacional | gestora | 219.37 | 2026-12-18 | 2 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.26147 | 2026-12-17 | 3 | 1 | OK |
| fondo | myinvestor-value | FT | 1.27 | 2026-12-18 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.25241 | 2026-12-16 | 4 | 2 | OK |
| fondo | numantia | Yahoo | 30.3365 | 2026-12-16 | 4 | 1 | OK |
| fondo | numantia | FT | 30.77 | 2026-12-17 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.2764 | 2026-12-15 | 5 | 2 | OK |
| fondo | numantia | gestora | 30.77 | 2026-12-17 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 35.48 | 2026-12-17 | 3 | 1 | OK |
| fondo | polar-capital | FT | 35.91 | 2026-12-18 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.48 | 2026-12-17 | 3 | 1 | OK |
| fondo | pictet-china | Yahoo | 122.11 | 2026-12-17 | 3 | 1 | OK |
| fondo | pictet-china | FT | 122.8 | 2026-12-18 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 122.45 | 2026-12-16 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 122.8 | 2026-12-18 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 292.353 | 2026-12-17 | 3 | 1 | OK |
| fondo | cobas-seleccion | FT | 295.51 | 2026-12-18 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 290.699 | 2026-12-16 | 4 | 2 | OK |
| fondo | cobas-seleccion | gestora | 295.505 | 2026-12-18 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.2287 | 2026-12-16 | 4 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.2287 | 2026-12-16 | 4 | 0 | OK |
| indice | msci-world-nr-usd | Yahoo | 15246.7 | 2026-12-21 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 525.67 | 2026-12-21 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 719.74 | 2026-12-21 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 719.65 | 2026-12-21 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 450.13 | 2026-12-21 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 465.92 | 2026-12-21 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4788.62 | 2026-12-21 | 1 | 0 | OK |

## Avisos

- ishares-developed-world: quefondos va 2 días hábiles por detrás de la mejor fuente.
- horos-value-internacional: quefondos va 2 días hábiles por detrás de la mejor fuente.
- myinvestor-value: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 4 días hábiles atrasada.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 560 | 100% | 1.7 | 0.0 | 557 |
| fondo | Renta 4 | 70 | 100% | 2.0 | 0.4 | 39 |
| fondo | Yahoo | 560 | 100% | 1.9 | 0.2 | 468 |
| fondo | gestora | 210 | 100% | 2.2 | 0.1 | 181 |
| fondo | quefondos | 490 | 100% | 2.8 | 1.1 | 146 |
| indice | Yahoo | 490 | 100% | 0.2 | 0.0 | 490 |
| plan | Yahoo | 70 | 100% | 2.2 | 0.0 | 70 |
| plan | quefondos | 70 | 100% | 3.0 | 0.8 | 39 |
