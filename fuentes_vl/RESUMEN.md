# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2027-01-01 03:14

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.669 | 2026-12-30 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.67 | 2026-12-30 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.695 | 2026-12-29 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 13.076 | 2026-12-30 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 13.08 | 2026-12-30 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 225.891 | 2026-12-30 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 225.89 | 2026-12-30 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 226.483 | 2026-12-29 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 226.48 | 2026-12-29 | 3 | 1 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.3252 | 2026-12-30 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.33 | 2026-12-30 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.32694 | 2026-12-29 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 32.0993 | 2026-12-29 | 3 | 0 | OK |
| fondo | numantia | FT | 32.1 | 2026-12-29 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.8354 | 2026-12-27 | 5 | 2 | OK |
| fondo | numantia | gestora | 32.1 | 2026-12-29 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 35.13 | 2026-12-30 | 2 | 0 | OK |
| fondo | polar-capital | FT | 35.13 | 2026-12-30 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.29 | 2026-12-24 | 6 | 4 | OK |
| fondo | pictet-china | Yahoo | 126.24 | 2026-12-30 | 2 | 0 | OK |
| fondo | pictet-china | FT | 126.24 | 2026-12-30 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 123.82 | 2026-12-28 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 126.24 | 2026-12-30 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 306.332 | 2026-12-30 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 306.33 | 2026-12-30 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 304.72 | 2026-12-28 | 4 | 2 | OK |
| fondo | cobas-seleccion | gestora | 306.332 | 2026-12-30 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.5212 | 2026-12-30 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.2624 | 2026-12-24 | 6 | 4 | OK |
| plan | plan-myinvestor-indexado-global | gestora | 20.521 | 2026-12-30 | 2 | 0 | OK (gestora) |
| indice | msci-world-nr-usd | Yahoo | 15162.1 | 2026-12-31 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 528.98 | 2026-12-31 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 726.92 | 2026-12-31 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 726.92 | 2026-12-31 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 461.08 | 2026-12-31 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 477.85 | 2026-12-31 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4653.21 | 2026-12-31 | 1 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- polar-capital: quefondos va 4 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 2 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: quefondos va 4 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 560 | 100% | 2.1 | 0.1 | 532 |
| fondo | Renta 4 | 70 | 100% | 2.1 | 0.3 | 55 |
| fondo | Yahoo | 560 | 100% | 2.4 | 0.3 | 407 |
| fondo | gestora | 210 | 100% | 2.3 | 0.2 | 186 |
| fondo | quefondos | 490 | 100% | 3.3 | 1.2 | 60 |
| indice | Yahoo | 490 | 100% | 0.5 | 0.0 | 490 |
| plan | Yahoo | 70 | 100% | 3.1 | 0.4 | 46 |
| plan | gestora | 28 | 100% | 2.9 | 0.0 | 28 |
| plan | quefondos | 70 | 100% | 3.6 | 0.9 | 32 |
