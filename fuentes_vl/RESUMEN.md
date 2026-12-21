# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-21 17:50

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.285 | 2026-12-17 | 2 | 1 | OK |
| fondo | ishares-developed-world | FT | 12.47 | 2026-12-18 | 1 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 11.979 | 2026-12-16 | 3 | 2 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.814 | 2026-12-17 | 2 | 1 | OK |
| fondo | ishares-emerging-markets | FT | 12.9 | 2026-12-18 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 216.496 | 2026-12-17 | 2 | 1 | OK |
| fondo | horos-value-internacional | FT | 219.37 | 2026-12-18 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 215.609 | 2026-12-16 | 3 | 2 | OK |
| fondo | horos-value-internacional | gestora | 216.5 | 2026-12-17 | 2 | 1 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.26147 | 2026-12-17 | 2 | 1 | OK |
| fondo | myinvestor-value | FT | 1.27 | 2026-12-18 | 1 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.25241 | 2026-12-16 | 3 | 2 | OK |
| fondo | numantia | Yahoo | 30.3365 | 2026-12-16 | 3 | 1 | OK |
| fondo | numantia | FT | 30.77 | 2026-12-17 | 2 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.2764 | 2026-12-15 | 4 | 2 | OK |
| fondo | numantia | gestora | 30.77 | 2026-12-17 | 2 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 35.48 | 2026-12-17 | 2 | 1 | OK |
| fondo | polar-capital | FT | 35.91 | 2026-12-18 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.48 | 2026-12-17 | 2 | 1 | OK |
| fondo | pictet-china | Yahoo | 122.11 | 2026-12-17 | 2 | 1 | OK |
| fondo | pictet-china | FT | 122.8 | 2026-12-18 | 1 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 122.45 | 2026-12-16 | 3 | 2 | OK |
| fondo | pictet-china | Renta 4 | 122.11 | 2026-12-17 | 2 | 1 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 292.353 | 2026-12-17 | 2 | 1 | OK |
| fondo | cobas-seleccion | FT | 292.35 | 2026-12-17 | 2 | 1 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 290.699 | 2026-12-16 | 3 | 2 | OK |
| fondo | cobas-seleccion | gestora | 295.505 | 2026-12-18 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.2287 | 2026-12-16 | 3 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.2287 | 2026-12-16 | 3 | 0 | OK |
| indice | msci-world-nr-usd | Yahoo | 15204.3 | 2026-12-21 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 524.42 | 2026-12-21 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 724.49 | 2026-12-21 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 724.51 | 2026-12-21 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 450.02 | 2026-12-21 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 464.7 | 2026-12-21 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4773.82 | 2026-12-21 | 0 | 0 | OK |

## Avisos

- ishares-developed-world: quefondos va 2 días hábiles por detrás de la mejor fuente.
- horos-value-internacional: quefondos va 2 días hábiles por detrás de la mejor fuente.
- myinvestor-value: quefondos va 2 días hábiles por detrás de la mejor fuente.
- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 3 días hábiles atrasada.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 576 | 100% | 1.8 | 0.0 | 568 |
| fondo | Renta 4 | 72 | 100% | 2.0 | 0.5 | 39 |
| fondo | Yahoo | 576 | 100% | 1.9 | 0.1 | 500 |
| fondo | gestora | 216 | 100% | 2.2 | 0.2 | 185 |
| fondo | quefondos | 504 | 100% | 2.8 | 1.0 | 166 |
| indice | Yahoo | 504 | 100% | 0.3 | 0.0 | 504 |
| plan | Yahoo | 72 | 100% | 2.2 | 0.0 | 72 |
| plan | quefondos | 72 | 100% | 3.0 | 0.9 | 37 |
