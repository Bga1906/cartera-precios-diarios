# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-03 22:14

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
| fondo | myinvestor-value | Yahoo | 1.29871 | 2026-12-01 | 2 | 1 | OK |
| fondo | myinvestor-value | FT | 1.3 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.29871 | 2026-12-01 | 2 | 1 | OK |
| fondo | numantia | Yahoo | 31.0456 | 2026-11-30 | 3 | 1 | OK |
| fondo | numantia | FT | 31.24 | 2026-12-01 | 2 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.4101 | 2026-11-26 | 5 | 3 | OK |
| fondo | numantia | gestora | 31.24 | 2026-12-01 | 2 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 34.1 | 2026-12-01 | 2 | 1 | OK |
| fondo | polar-capital | FT | 33.84 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 34.1 | 2026-12-01 | 2 | 1 | OK |
| fondo | pictet-china | Yahoo | 123.17 | 2026-12-01 | 2 | 1 | OK |
| fondo | pictet-china | FT | 122.53 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 124.1 | 2026-11-30 | 3 | 2 | OK |
| fondo | pictet-china | Renta 4 | 123.17 | 2026-12-01 | 2 | 1 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 298.094 | 2026-12-01 | 2 | 1 | OK |
| fondo | cobas-seleccion | FT | 298.29 | 2026-12-02 | 1 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 298.094 | 2026-12-01 | 2 | 1 | OK |
| fondo | cobas-seleccion | gestora | 298.29 | 2026-12-02 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 20.1698 | 2026-12-01 | 2 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.9607 | 2026-11-30 | 3 | 1 | OK |
| indice | msci-world-nr-usd | Yahoo | 15431.6 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 527.48 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 741.21 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 741.3 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 457.42 | 2026-12-03 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 457.84 | 2026-12-03 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4764.04 | 2026-12-03 | 0 | 0 | OK |

## Avisos

- **horos-value-internacional**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: quefondos va 3 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 360 | 100% | 1.7 | 0.0 | 359 |
| fondo | Renta 4 | 45 | 40% | 2.8 | 1.3 | 4 |
| fondo | Yahoo | 360 | 100% | 1.9 | 0.3 | 269 |
| fondo | gestora | 135 | 60% | 2.1 | 0.3 | 69 |
| fondo | quefondos | 315 | 100% | 2.4 | 0.7 | 137 |
| indice | Yahoo | 315 | 100% | 0.3 | 0.0 | 315 |
| plan | Yahoo | 45 | 100% | 2.0 | 0.1 | 40 |
| plan | quefondos | 45 | 100% | 2.4 | 0.5 | 28 |
