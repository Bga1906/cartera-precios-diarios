# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-08 03:14

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.391 | 2026-12-04 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.39 | 2026-12-04 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.552 | 2026-12-03 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 13.078 | 2026-12-04 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 13.08 | 2026-12-04 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 219.011 | 2026-12-03 | 3 | 0 | OK |
| fondo | horos-value-internacional | FT | 219.01 | 2026-12-03 | 3 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 219.011 | 2026-12-03 | 3 | 0 | OK |
| fondo | horos-value-internacional | gestora | 219.01 | 2026-12-03 | 3 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.30914 | 2026-12-04 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.31 | 2026-12-04 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.30803 | 2026-12-03 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 31.4631 | 2026-12-03 | 3 | 0 | OK |
| fondo | numantia | FT | 31.46 | 2026-12-03 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.3899 | 2026-12-02 | 4 | 1 | OK |
| fondo | numantia | gestora | 31.46 | 2026-12-03 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 33.47 | 2026-12-04 | 2 | 0 | OK |
| fondo | polar-capital | FT | 33.47 | 2026-12-04 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 34.86 | 2026-12-03 | 3 | 1 | OK |
| fondo | pictet-china | Yahoo | 119.99 | 2026-12-04 | 2 | 0 | OK |
| fondo | pictet-china | FT | 119.99 | 2026-12-04 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 122.53 | 2026-12-02 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 122.13 | 2026-12-03 | 3 | 1 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 297.382 | 2026-12-03 | 3 | 0 | OK |
| fondo | cobas-seleccion | FT | 297.38 | 2026-12-03 | 3 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 297.382 | 2026-12-03 | 3 | 0 | OK |
| fondo | cobas-seleccion | gestora | 297.382 | 2026-12-03 | 3 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.076 | 2026-12-04 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.2233 | 2026-12-02 | 4 | 2 | OK |
| indice | msci-world-nr-usd | Yahoo | 15123.4 | 2026-12-07 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 514.06 | 2026-12-07 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 714.67 | 2026-12-07 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 714.86 | 2026-12-07 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 455.97 | 2026-12-07 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 454.95 | 2026-12-07 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4539.37 | 2026-12-07 | 1 | 0 | OK |

## Avisos

- **horos-value-internacional**: incluso la fuente más al día va 3 días hábiles atrasada.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **cobas-seleccion**: incluso la fuente más al día va 3 días hábiles atrasada.
- plan-myinvestor-indexado-global: quefondos va 2 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 432 | 100% | 1.7 | 0.0 | 426 |
| fondo | Renta 4 | 54 | 52% | 2.8 | 1.3 | 2 |
| fondo | Yahoo | 432 | 100% | 1.9 | 0.2 | 343 |
| fondo | gestora | 162 | 68% | 2.4 | 0.5 | 90 |
| fondo | quefondos | 378 | 100% | 2.3 | 0.6 | 188 |
| indice | Yahoo | 378 | 100% | 0.2 | 0.0 | 378 |
| plan | Yahoo | 54 | 100% | 2.0 | 0.1 | 49 |
| plan | quefondos | 54 | 100% | 2.6 | 0.7 | 22 |
