# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-16 11:13

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 11.996 | 2026-12-14 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12 | 2026-12-14 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.062 | 2026-12-11 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.754 | 2026-12-14 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.75 | 2026-12-14 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 217.845 | 2026-12-14 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 217.84 | 2026-12-14 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 218.154 | 2026-12-11 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 217.84 | 2026-12-14 | 2 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.28691 | 2026-12-14 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.29 | 2026-12-14 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.29024 | 2026-12-11 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 30.7569 | 2026-12-11 | 3 | 0 | OK |
| fondo | numantia | FT | 30.76 | 2026-12-11 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.6471 | 2026-12-10 | 4 | 1 | OK |
| fondo | numantia | gestora | 30.76 | 2026-12-11 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 32.18 | 2026-12-14 | 2 | 1 | OK |
| fondo | polar-capital | FT | 32.09 | 2026-12-15 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 32.18 | 2026-12-11 | 3 | 2 | OK |
| fondo | pictet-china | Yahoo | 123.34 | 2026-12-14 | 2 | 0 | OK |
| fondo | pictet-china | FT | 123.34 | 2026-12-14 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 122.47 | 2026-12-10 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 123.34 | 2026-12-14 | 2 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 294.755 | 2026-12-14 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 294.75 | 2026-12-14 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 297.187 | 2026-12-10 | 4 | 2 | OK |
| fondo | cobas-seleccion | gestora | 294.755 | 2026-12-14 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.5398 | 2026-12-14 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.6414 | 2026-12-10 | 4 | 2 | OK |
| indice | msci-world-nr-usd | Yahoo | 14430.2 | 2026-12-16 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 497.23 | 2026-12-16 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 695.23 | 2026-12-16 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 695.25 | 2026-12-16 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 438.89 | 2026-12-16 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 457.18 | 2026-12-16 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4353.37 | 2026-12-16 | 0 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- polar-capital: quefondos va 2 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 2 días hábiles por detrás de la mejor fuente.
- plan-myinvestor-indexado-global: quefondos va 2 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 552 | 100% | 1.8 | 0.0 | 545 |
| fondo | Renta 4 | 69 | 97% | 2.4 | 0.9 | 18 |
| fondo | Yahoo | 552 | 100% | 1.9 | 0.2 | 475 |
| fondo | gestora | 207 | 98% | 2.5 | 0.3 | 167 |
| fondo | quefondos | 483 | 100% | 2.6 | 0.8 | 233 |
| indice | Yahoo | 483 | 100% | 0.2 | 0.0 | 483 |
| plan | Yahoo | 69 | 100% | 2.1 | 0.1 | 64 |
| plan | quefondos | 69 | 100% | 2.9 | 0.9 | 27 |
