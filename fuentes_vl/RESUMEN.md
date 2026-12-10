# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-10 12:22

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.294 | 2026-12-08 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.29 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.294 | 2026-12-08 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.932 | 2026-12-08 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.93 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 219.586 | 2026-12-08 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 219.59 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 219.586 | 2026-12-08 | 2 | 0 | OK |
| fondo | horos-value-internacional | gestora | 219.59 | 2026-12-08 | 2 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.2908 | 2026-12-08 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.29 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.2908 | 2026-12-08 | 2 | 0 | OK |
| fondo | numantia | Yahoo | 30.8435 | 2026-12-07 | 3 | 0 | OK |
| fondo | numantia | FT | 30.84 | 2026-12-07 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.8435 | 2026-12-07 | 3 | 0 | OK |
| fondo | numantia | gestora | 30.84 | 2026-12-07 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 32.31 | 2026-12-08 | 2 | 1 | OK |
| fondo | polar-capital | FT | 32.56 | 2026-12-09 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 32.31 | 2026-12-08 | 2 | 1 | OK |
| fondo | pictet-china | Yahoo | 121.72 | 2026-12-08 | 2 | 0 | OK |
| fondo | pictet-china | FT | 121.72 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 120.44 | 2026-12-07 | 3 | 1 | OK |
| fondo | pictet-china | Renta 4 | 121.72 | 2026-12-08 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 297.336 | 2026-12-04 | 4 | 0 | OK |
| fondo | cobas-seleccion | FT | 297.34 | 2026-12-04 | 4 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 297.336 | 2026-12-04 | 4 | 0 | OK |
| fondo | cobas-seleccion | gestora | 297.336 | 2026-12-04 | 4 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.7676 | 2026-12-07 | 3 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.076 | 2026-12-04 | 4 | 1 | OK |
| indice | msci-world-nr-usd | Yahoo | 15178.8 | 2026-12-10 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 515.43 | 2026-12-10 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 714.27 | 2026-12-10 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 714.2 | 2026-12-10 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 454.74 | 2026-12-10 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 455.5 | 2026-12-10 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4587.26 | 2026-12-10 | 0 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- **cobas-seleccion**: incluso la fuente más al día va 4 días hábiles atrasada.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 3 días hábiles atrasada.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 504 | 100% | 1.8 | 0.0 | 498 |
| fondo | Renta 4 | 63 | 65% | 2.7 | 1.1 | 6 |
| fondo | Yahoo | 504 | 100% | 2.0 | 0.2 | 423 |
| fondo | gestora | 189 | 77% | 2.6 | 0.4 | 118 |
| fondo | quefondos | 441 | 100% | 2.6 | 0.8 | 210 |
| indice | Yahoo | 441 | 100% | 0.2 | 0.0 | 441 |
| plan | Yahoo | 63 | 100% | 2.1 | 0.1 | 58 |
| plan | quefondos | 63 | 100% | 3.0 | 1.0 | 19 |
