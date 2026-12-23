# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-23 04:26

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.531 | 2026-12-21 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.53 | 2026-12-21 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.471 | 2026-12-18 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 13.098 | 2026-12-21 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 13.1 | 2026-12-21 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 221.819 | 2026-12-21 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 221.82 | 2026-12-21 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 219.374 | 2026-12-18 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 219.37 | 2026-12-18 | 3 | 1 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.28655 | 2026-12-21 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.29 | 2026-12-21 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.27091 | 2026-12-18 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 31.2152 | 2026-12-18 | 3 | 0 | OK |
| fondo | numantia | FT | 31.22 | 2026-12-18 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.7678 | 2026-12-17 | 4 | 1 | OK |
| fondo | numantia | gestora | 31.22 | 2026-12-18 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 36 | 2026-12-21 | 2 | 0 | OK |
| fondo | polar-capital | FT | 36 | 2026-12-21 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.91 | 2026-12-18 | 3 | 1 | OK |
| fondo | pictet-china | Yahoo | 123.88 | 2026-12-21 | 2 | 0 | OK |
| fondo | pictet-china | FT | 123.88 | 2026-12-21 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 122.11 | 2026-12-17 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 123.88 | 2026-12-21 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 298.247 | 2026-12-21 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 298.25 | 2026-12-21 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 295.505 | 2026-12-18 | 3 | 1 | OK |
| fondo | cobas-seleccion | gestora | 298.247 | 2026-12-21 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.1815 | 2026-12-21 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.7852 | 2026-12-17 | 4 | 2 | OK |
| indice | msci-world-nr-usd | Yahoo | 15205.7 | 2026-12-22 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 523.69 | 2026-12-22 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 709.99 | 2026-12-22 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 710.26 | 2026-12-22 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 452.58 | 2026-12-22 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 471.53 | 2026-12-22 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4701.37 | 2026-12-22 | 1 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: quefondos va 2 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 576 | 100% | 1.7 | 0.0 | 571 |
| fondo | Renta 4 | 72 | 100% | 1.9 | 0.4 | 44 |
| fondo | Yahoo | 576 | 100% | 1.9 | 0.2 | 459 |
| fondo | gestora | 216 | 100% | 2.1 | 0.1 | 186 |
| fondo | quefondos | 504 | 100% | 2.8 | 1.1 | 141 |
| indice | Yahoo | 504 | 100% | 0.3 | 0.0 | 504 |
| plan | Yahoo | 72 | 100% | 2.3 | 0.0 | 70 |
| plan | quefondos | 72 | 100% | 3.0 | 0.8 | 43 |
