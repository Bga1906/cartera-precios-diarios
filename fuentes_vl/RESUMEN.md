# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-03 16:07

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.448 | 2026-12-01 | 2 | 1 | OK |
| fondo | ishares-developed-world | FT | 12.49 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.448 | 2026-12-01 | 2 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 13.248 | 2026-12-01 | 2 | 1 | OK |
| fondo | ishares-emerging-markets | FT | 13.24 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 217.926 | 2026-11-30 | 3 | 0 | OK |
| fondo | horos-value-internacional | FT | 217.93 | 2026-11-30 | 3 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 217.926 | 2026-11-30 | 3 | 0 | OK |
| fondo | horos-value-internacional | gestora | 217.93 | 2026-11-30 | 3 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.29871 | 2026-12-01 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.3 | 2026-12-01 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.29871 | 2026-12-01 | 2 | 0 | OK |
| fondo | numantia | Yahoo | 31.0456 | 2026-11-30 | 3 | 0 | OK |
| fondo | numantia | FT | 31.05 | 2026-11-30 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.4101 | 2026-11-26 | 5 | 2 | OK |
| fondo | numantia | gestora | 31.05 | 2026-11-30 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 34.1 | 2026-12-01 | 2 | 1 | OK |
| fondo | polar-capital | FT | 33.84 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 34.1 | 2026-12-01 | 2 | 1 | OK |
| fondo | pictet-china | Yahoo | 123.17 | 2026-12-01 | 2 | 1 | OK |
| fondo | pictet-china | FT | 122.53 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 124.1 | 2026-11-30 | 3 | 2 | OK |
| fondo | pictet-china | Renta 4 | 123.17 | 2026-12-01 | 2 | 1 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 298.094 | 2026-12-01 | 2 | 1 | OK |
| fondo | cobas-seleccion | FT | 298.09 | 2026-12-01 | 2 | 1 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 298.094 | 2026-12-01 | 2 | 1 | OK |
| fondo | cobas-seleccion | gestora | 298.29 | 2026-12-02 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.1698 | 2026-12-01 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.9607 | 2026-11-30 | 3 | 1 | OK |
| indice | msci-world-nr-usd | Yahoo | 15377.6 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 525.79 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 741.45 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 741.5 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 457.1 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 457.81 | 2026-12-03 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4727.4 | 2026-12-03 | 0 | 0 | OK |

## Avisos

- **horos-value-internacional**: incluso la fuente más al día va 3 días hábiles atrasada.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 344 | 100% | 1.7 | 0.0 | 343 |
| fondo | Renta 4 | 43 | 37% | 2.9 | 1.3 | 4 |
| fondo | Yahoo | 344 | 100% | 1.9 | 0.2 | 267 |
| fondo | gestora | 129 | 58% | 2.1 | 0.3 | 63 |
| fondo | quefondos | 301 | 100% | 2.4 | 0.7 | 135 |
| indice | Yahoo | 301 | 100% | 0.3 | 0.0 | 301 |
| plan | Yahoo | 43 | 100% | 2.0 | 0.1 | 38 |
| plan | quefondos | 43 | 100% | 2.4 | 0.5 | 28 |
