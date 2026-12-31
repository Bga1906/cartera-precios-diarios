# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-31 02:59

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.695 | 2026-12-29 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.7 | 2026-12-29 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.641 | 2026-12-23 | 6 | 4 | OK |
| fondo | ishares-emerging-markets | Yahoo | 13.045 | 2026-12-29 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 13.05 | 2026-12-29 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 226.483 | 2026-12-29 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 226.48 | 2026-12-29 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 225.457 | 2026-12-28 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 226.48 | 2026-12-29 | 2 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.32694 | 2026-12-29 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.33 | 2026-12-29 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.318 | 2026-12-28 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 31.943 | 2026-12-28 | 3 | 0 | OK |
| fondo | numantia | FT | 31.94 | 2026-12-28 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.8419 | 2026-12-24 | 5 | 2 | OK |
| fondo | numantia | gestora | 31.84 | 2026-12-27 | 4 | 1 | OK (gestora) |
| fondo | polar-capital | Yahoo | 35.27 | 2026-12-23 | 6 | 1 | OK |
| fondo | polar-capital | FT | 35.29 | 2026-12-24 | 5 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.29 | 2026-12-24 | 5 | 0 | OK |
| fondo | pictet-china | Yahoo | 124.46 | 2026-12-29 | 2 | 0 | OK |
| fondo | pictet-china | FT | 124.46 | 2026-12-29 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 125.41 | 2026-12-23 | 6 | 4 | OK |
| fondo | pictet-china | Renta 4 | 124.46 | 2026-12-29 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 306.548 | 2026-12-29 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 306.55 | 2026-12-29 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 304.25 | 2026-12-24 | 5 | 3 | OK |
| fondo | cobas-seleccion | gestora | 306.548 | 2026-12-29 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.4576 | 2026-12-29 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.2624 | 2026-12-24 | 5 | 3 | OK |
| plan | plan-myinvestor-indexado-global | gestora | 20.458 | 2026-12-29 | 2 | 0 | OK (gestora) |
| indice | msci-world-nr-usd | Yahoo | 15271.2 | 2026-12-30 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 530.84 | 2026-12-30 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 721.83 | 2026-12-30 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 721.78 | 2026-12-30 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 461.26 | 2026-12-30 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 472.65 | 2026-12-30 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4696.77 | 2026-12-30 | 1 | 0 | OK |

## Avisos

- ishares-developed-world: quefondos va 4 días hábiles por detrás de la mejor fuente.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **polar-capital**: incluso la fuente más al día va 5 días hábiles atrasada.
- pictet-china: quefondos va 4 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 3 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: quefondos va 3 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 568 | 100% | 2.1 | 0.1 | 539 |
| fondo | Renta 4 | 71 | 100% | 2.1 | 0.3 | 57 |
| fondo | Yahoo | 568 | 100% | 2.4 | 0.3 | 419 |
| fondo | gestora | 213 | 100% | 2.3 | 0.2 | 189 |
| fondo | quefondos | 497 | 100% | 3.3 | 1.2 | 61 |
| indice | Yahoo | 497 | 100% | 0.5 | 0.0 | 497 |
| plan | Yahoo | 71 | 100% | 3.1 | 0.4 | 48 |
| plan | gestora | 23 | 100% | 3.1 | 0.0 | 23 |
| plan | quefondos | 71 | 100% | 3.5 | 0.8 | 32 |
