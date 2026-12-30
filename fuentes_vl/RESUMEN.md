# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-30 20:40

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.641 | 2026-12-23 | 5 | 4 | OK |
| fondo | ishares-developed-world | FT | 12.7 | 2026-12-29 | 1 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.641 | 2026-12-23 | 5 | 4 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.873 | 2026-12-23 | 5 | 0 | OK |
| fondo | ishares-emerging-markets | FT |  | — |  |  | TimeoutError: The read operation timed out |
| fondo | horos-value-internacional | Yahoo | 225.457 | 2026-12-28 | 2 | 1 | OK |
| fondo | horos-value-internacional | FT | 226.48 | 2026-12-29 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 225.457 | 2026-12-28 | 2 | 1 | OK |
| fondo | horos-value-internacional | gestora | 226.09 | 2026-12-24 | 4 | 3 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.318 | 2026-12-28 | 2 | 1 | OK |
| fondo | myinvestor-value | FT | 1.33 | 2026-12-29 | 1 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.318 | 2026-12-28 | 2 | 1 | OK |
| fondo | numantia | Yahoo | 31.7113 | 2026-12-23 | 5 | 2 | OK |
| fondo | numantia | FT | 31.84 | 2026-12-27 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.8419 | 2026-12-24 | 4 | 1 | OK |
| fondo | numantia | gestora | 31.84 | 2026-12-27 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 35.27 | 2026-12-23 | 5 | 1 | OK |
| fondo | polar-capital | FT | 35.27 | 2026-12-23 | 5 | 1 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.29 | 2026-12-24 | 4 | 0 | OK |
| fondo | pictet-china | Yahoo | 123.82 | 2026-12-28 | 2 | 1 | OK |
| fondo | pictet-china | FT | 124.46 | 2026-12-29 | 1 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 125.41 | 2026-12-23 | 5 | 4 | OK |
| fondo | pictet-china | Renta 4 | 125.59 | 2026-12-24 | 4 | 3 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 304.72 | 2026-12-28 | 2 | 1 | OK |
| fondo | cobas-seleccion | FT | 306.55 | 2026-12-29 | 1 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 304.25 | 2026-12-24 | 4 | 3 | OK |
| fondo | cobas-seleccion | gestora | 306.548 | 2026-12-29 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.107 | 2026-12-22 | 6 | 5 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.2624 | 2026-12-24 | 4 | 3 | OK |
| plan | plan-myinvestor-indexado-global | gestora | 20.458 | 2026-12-29 | 1 | 0 | OK (gestora) |
| indice | msci-world-nr-usd | Yahoo | 15232.5 | 2026-12-30 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 529.3 | 2026-12-30 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 723.12 | 2026-12-30 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 723.11 | 2026-12-30 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 461.1 | 2026-12-30 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 473.77 | 2026-12-30 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4668.48 | 2026-12-30 | 0 | 0 | OK |

## Avisos

- ishares-developed-world: Yahoo va 4 días hábiles por detrás de la mejor fuente.
- ishares-developed-world: quefondos va 4 días hábiles por detrás de la mejor fuente.
- **ishares-emerging-markets**: incluso la fuente más al día va 5 días hábiles atrasada.
- horos-value-internacional: gestora va 3 días hábiles por detrás de la mejor fuente.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: Yahoo va 2 días hábiles por detrás de la mejor fuente.
- **polar-capital**: incluso la fuente más al día va 4 días hábiles atrasada.
- pictet-china: quefondos va 4 días hábiles por detrás de la mejor fuente.
- pictet-china: Renta 4 va 3 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 3 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: Yahoo va 5 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: quefondos va 3 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 608 | 100% | 2.1 | 0.1 | 579 |
| fondo | Renta 4 | 76 | 100% | 2.1 | 0.3 | 59 |
| fondo | Yahoo | 608 | 100% | 2.3 | 0.3 | 444 |
| fondo | gestora | 228 | 100% | 2.3 | 0.1 | 203 |
| fondo | quefondos | 532 | 100% | 3.2 | 1.2 | 59 |
| indice | Yahoo | 532 | 100% | 0.4 | 0.0 | 532 |
| plan | Yahoo | 76 | 100% | 3.0 | 0.4 | 53 |
| plan | gestora | 21 | 100% | 3.2 | 0.0 | 21 |
| plan | quefondos | 76 | 100% | 3.5 | 0.9 | 32 |
