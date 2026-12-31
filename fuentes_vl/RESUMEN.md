# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-31 16:15

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.695 | 2026-12-29 | 2 | 1 | OK |
| fondo | ishares-developed-world | FT | 12.67 | 2026-12-30 | 1 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.695 | 2026-12-29 | 2 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 13.045 | 2026-12-29 | 2 | 1 | OK |
| fondo | ishares-emerging-markets | FT | 13.08 | 2026-12-30 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 226.483 | 2026-12-29 | 2 | 1 | OK |
| fondo | horos-value-internacional | FT | 225.89 | 2026-12-30 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 226.483 | 2026-12-29 | 2 | 1 | OK |
| fondo | horos-value-internacional | gestora | 226.48 | 2026-12-29 | 2 | 1 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.32694 | 2026-12-29 | 2 | 1 | OK |
| fondo | myinvestor-value | FT | 1.33 | 2026-12-30 | 1 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.32694 | 2026-12-29 | 2 | 1 | OK |
| fondo | numantia | Yahoo | 31.943 | 2026-12-28 | 3 | 1 | OK |
| fondo | numantia | FT | 32.1 | 2026-12-29 | 2 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.8354 | 2026-12-27 | 4 | 2 | OK |
| fondo | numantia | gestora | 32.1 | 2026-12-29 | 2 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 35.27 | 2026-12-23 | 6 | 5 | OK |
| fondo | polar-capital | FT | 35.13 | 2026-12-30 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.29 | 2026-12-24 | 5 | 4 | OK |
| fondo | pictet-china | Yahoo | 124.46 | 2026-12-29 | 2 | 1 | OK |
| fondo | pictet-china | FT | 126.24 | 2026-12-30 | 1 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 123.82 | 2026-12-28 | 3 | 2 | OK |
| fondo | pictet-china | Renta 4 | 124.46 | 2026-12-29 | 2 | 1 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 306.548 | 2026-12-29 | 2 | 1 | OK |
| fondo | cobas-seleccion | FT | 306.33 | 2026-12-30 | 1 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 304.72 | 2026-12-28 | 3 | 2 | OK |
| fondo | cobas-seleccion | gestora | 306.332 | 2026-12-30 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.4576 | 2026-12-29 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.2624 | 2026-12-24 | 5 | 3 | OK |
| plan | plan-myinvestor-indexado-global | gestora | 20.458 | 2026-12-29 | 2 | 0 | OK (gestora) |
| indice | msci-world-nr-usd | Yahoo | 15212.4 | 2026-12-31 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 530.13 | 2026-12-31 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 726.28 | 2026-12-31 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 726.29 | 2026-12-31 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 461.06 | 2026-12-31 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 477.44 | 2026-12-31 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4675.29 | 2026-12-31 | 0 | 0 | OK |

## Avisos

- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- polar-capital: Yahoo va 5 días hábiles por detrás de la mejor fuente.
- polar-capital: quefondos va 4 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 2 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: quefondos va 3 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 584 | 100% | 2.1 | 0.1 | 555 |
| fondo | Renta 4 | 73 | 100% | 2.1 | 0.3 | 58 |
| fondo | Yahoo | 584 | 100% | 2.4 | 0.3 | 426 |
| fondo | gestora | 219 | 100% | 2.3 | 0.2 | 194 |
| fondo | quefondos | 511 | 100% | 3.3 | 1.2 | 62 |
| indice | Yahoo | 511 | 100% | 0.5 | 0.0 | 511 |
| plan | Yahoo | 73 | 100% | 3.0 | 0.4 | 50 |
| plan | gestora | 25 | 100% | 3.0 | 0.0 | 25 |
| plan | quefondos | 73 | 100% | 3.5 | 0.9 | 32 |
