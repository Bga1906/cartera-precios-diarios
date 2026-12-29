# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-29 21:05

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.641 | 2026-12-23 | 4 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.64 | 2026-12-23 | 4 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.641 | 2026-12-23 | 4 | 0 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.873 | 2026-12-23 | 4 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.87 | 2026-12-23 | 4 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 225.471 | 2026-12-23 | 4 | 1 | OK |
| fondo | horos-value-internacional | FT | 226.09 | 2026-12-24 | 3 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 225.471 | 2026-12-23 | 4 | 1 | OK |
| fondo | horos-value-internacional | gestora | 226.09 | 2026-12-24 | 3 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.3105 | 2026-12-23 | 4 | 1 | OK |
| fondo | myinvestor-value | FT | 1.32 | 2026-12-24 | 3 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.316 | 2026-12-24 | 3 | 0 | OK |
| fondo | numantia | Yahoo | 31.7113 | 2026-12-23 | 4 | 1 | OK |
| fondo | numantia | FT | 31.71 | 2026-12-23 | 4 | 1 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.4201 | 2026-12-22 | 5 | 2 | OK |
| fondo | numantia | gestora | 31.84 | 2026-12-24 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 35.27 | 2026-12-23 | 4 | 0 | OK |
| fondo | polar-capital | FT | 35.27 | 2026-12-23 | 4 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 35.27 | 2026-12-23 | 4 | 0 | OK |
| fondo | pictet-china | Yahoo | 125.59 | 2026-12-24 | 3 | 0 | OK |
| fondo | pictet-china | FT | 125.59 | 2026-12-24 | 3 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 125.41 | 2026-12-23 | 4 | 1 | OK |
| fondo | pictet-china | Renta 4 | 125.59 | 2026-12-24 | 3 | 0 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 303.47 | 2026-12-23 | 4 | 3 | OK |
| fondo | cobas-seleccion | FT |  | — |  |  | TimeoutError: The read operation timed out |
| fondo | cobas-seleccion | quefondos | 303.47 | 2026-12-23 | 4 | 3 | OK |
| fondo | cobas-seleccion | gestora | 304.72 | 2026-12-28 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.107 | 2026-12-22 | 5 | 1 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.107 | 2026-12-22 | 5 | 1 | OK |
| plan | plan-myinvestor-indexado-global | gestora | 20.25 | 2026-12-23 | 4 | 0 | OK (gestora) |
| indice | msci-world-nr-usd | Yahoo | 15361.5 | 2026-12-29 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 532.3 | 2026-12-29 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 723.07 | 2026-12-29 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 723.05 | 2026-12-29 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 460.46 | 2026-12-29 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 467.96 | 2026-12-29 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4727.04 | 2026-12-29 | 0 | 0 | OK |

## Avisos

- **ishares-developed-world**: incluso la fuente más al día va 4 días hábiles atrasada.
- **ishares-emerging-markets**: incluso la fuente más al día va 4 días hábiles atrasada.
- **horos-value-internacional**: incluso la fuente más al día va 3 días hábiles atrasada.
- **myinvestor-value**: incluso la fuente más al día va 3 días hábiles atrasada.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **polar-capital**: incluso la fuente más al día va 4 días hábiles atrasada.
- **pictet-china**: incluso la fuente más al día va 3 días hábiles atrasada.
- cobas-seleccion: Yahoo va 3 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 3 días hábiles por detrás de la mejor fuente.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 4 días hábiles atrasada.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 608 | 100% | 2.0 | 0.0 | 597 |
| fondo | Renta 4 | 76 | 100% | 2.0 | 0.2 | 60 |
| fondo | Yahoo | 608 | 100% | 2.2 | 0.3 | 440 |
| fondo | gestora | 228 | 100% | 2.2 | 0.1 | 208 |
| fondo | quefondos | 532 | 100% | 3.1 | 1.2 | 60 |
| indice | Yahoo | 532 | 100% | 0.4 | 0.0 | 532 |
| plan | Yahoo | 76 | 100% | 2.8 | 0.2 | 58 |
| plan | gestora | 16 | 100% | 2.9 | 0.0 | 16 |
| plan | quefondos | 76 | 100% | 3.4 | 0.8 | 36 |
