# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-15 04:34

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.062 | 2026-12-11 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.06 | 2026-12-11 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.08 | 2026-12-10 | 3 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.629 | 2026-12-11 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.63 | 2026-12-11 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 218.154 | 2026-12-11 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 218.15 | 2026-12-11 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 218.445 | 2026-12-10 | 3 | 1 | OK |
| fondo | horos-value-internacional | gestora | 218.15 | 2026-12-11 | 2 | 0 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.29024 | 2026-12-11 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.29 | 2026-12-11 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.28695 | 2026-12-10 | 3 | 1 | OK |
| fondo | numantia | Yahoo | 30.6472 | 2026-12-10 | 3 | 0 | OK |
| fondo | numantia | FT | 30.65 | 2026-12-10 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.9215 | 2026-12-09 | 4 | 1 | OK |
| fondo | numantia | gestora | 30.65 | 2026-12-10 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 32.18 | 2026-12-11 | 2 | 0 | OK |
| fondo | polar-capital | FT | 32.18 | 2026-12-11 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 31.98 | 2026-12-10 | 3 | 1 | OK |
| fondo | pictet-china | Yahoo | 122.27 | 2026-12-11 | 2 | 0 | OK |
| fondo | pictet-china | FT | 122.27 | 2026-12-11 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 121.02 | 2026-12-09 | 4 | 2 | OK |
| fondo | pictet-china | Renta 4 | 122.47 | 2026-12-10 | 3 | 1 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 294.78 | 2026-12-11 | 2 | 0 | OK |
| fondo | cobas-seleccion | FT | 294.78 | 2026-12-11 | 2 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 297.187 | 2026-12-10 | 3 | 1 | OK |
| fondo | cobas-seleccion | gestora | 294.78 | 2026-12-11 | 2 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.6414 | 2026-12-10 | 3 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.6414 | 2026-12-10 | 3 | 0 | OK |
| indice | msci-world-nr-usd | Yahoo | 14626.9 | 2026-12-14 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 502.29 | 2026-12-14 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 692.47 | 2026-12-14 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 692.26 | 2026-12-14 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 446.93 | 2026-12-14 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 457.3 | 2026-12-14 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4402.97 | 2026-12-14 | 1 | 0 | OK |

## Avisos

- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 3 días hábiles atrasada.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 512 | 100% | 1.8 | 0.0 | 506 |
| fondo | Renta 4 | 64 | 94% | 2.5 | 0.9 | 14 |
| fondo | Yahoo | 512 | 100% | 1.9 | 0.1 | 452 |
| fondo | gestora | 192 | 96% | 2.5 | 0.4 | 146 |
| fondo | quefondos | 448 | 100% | 2.5 | 0.7 | 237 |
| indice | Yahoo | 448 | 100% | 0.2 | 0.0 | 448 |
| plan | Yahoo | 64 | 100% | 2.1 | 0.1 | 59 |
| plan | quefondos | 64 | 100% | 2.9 | 0.8 | 27 |
