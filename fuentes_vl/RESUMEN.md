# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-02 19:20

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.348 | 2026-11-30 | 2 | 1 | OK |
| fondo | ishares-developed-world | FT | 12.45 | 2026-12-01 | 1 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.348 | 2026-11-30 | 2 | 1 | OK |
| fondo | ishares-emerging-markets | Yahoo | 13.224 | 2026-11-30 | 2 | 1 | OK |
| fondo | ishares-emerging-markets | FT | 13.25 | 2026-12-01 | 1 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 217.926 | 2026-11-30 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 217.93 | 2026-11-30 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 217.926 | 2026-11-30 | 2 | 0 | OK |
| fondo | horos-value-internacional | gestora | 210.67 | 2026-11-25 | 5 | 3 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.29519 | 2026-11-30 | 2 | 1 | OK |
| fondo | myinvestor-value | FT | 1.3 | 2026-12-01 | 1 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1 | 2026-11-30 | 2 | 1 | OK |
| fondo | numantia | Yahoo | 30.4101 | 2026-11-26 | 4 | 2 | OK |
| fondo | numantia | FT | 31.05 | 2026-11-30 | 2 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 30.4101 | 2026-11-26 | 4 | 2 | OK |
| fondo | numantia | gestora | 31.05 | 2026-11-30 | 2 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 32.91 | 2026-11-30 | 2 | 1 | OK |
| fondo | polar-capital | FT | 34.1 | 2026-12-01 | 1 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 32.91 | 2026-11-30 | 2 | 1 | OK |
| fondo | pictet-china | Yahoo | 124.1 | 2026-11-30 | 2 | 1 | OK |
| fondo | pictet-china | FT | 123.17 | 2026-12-01 | 1 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 121.87 | 2026-11-27 | 3 | 2 | OK |
| fondo | pictet-china | Renta 4 | 116.64 | 2026-11-25 | 5 | 4 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 295.901 | 2026-11-30 | 2 | 1 | OK |
| fondo | cobas-seleccion | FT | 298.09 | 2026-12-01 | 1 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 295.589 | 2026-11-27 | 3 | 2 | OK |
| fondo | cobas-seleccion | gestora | 298.094 | 2026-12-01 | 1 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.4519 | 2026-11-26 | 4 | 1 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 19.701 | 2026-11-27 | 3 | 0 | OK |
| indice | msci-world-nr-usd | Yahoo | 15434.8 | 2026-12-02 | 0 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 525.87 | 2026-12-02 | 0 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 733.05 | 2026-12-02 | 0 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 733.02 | 2026-12-02 | 0 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 456.95 | 2026-12-02 | 0 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 459.54 | 2026-12-02 | 0 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4730.51 | 2026-12-02 | 0 | 0 | OK |

## Avisos

- horos-value-internacional: gestora va 3 días hábiles por detrás de la mejor fuente.
- numantia: Yahoo va 2 días hábiles por detrás de la mejor fuente.
- numantia: quefondos va 2 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 2 días hábiles por detrás de la mejor fuente.
- pictet-china: Renta 4 va 4 días hábiles por detrás de la mejor fuente.
- cobas-seleccion: quefondos va 2 días hábiles por detrás de la mejor fuente.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 3 días hábiles atrasada.
- Diferencia de precio: myinvestor-value (2026-11-30): Yahoo 1.29519 frente a quefondos 1 (22.79%)

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 344 | 100% | 1.7 | 0.0 | 344 |
| fondo | Renta 4 | 43 | 37% | 2.9 | 1.3 | 4 |
| fondo | Yahoo | 344 | 100% | 1.9 | 0.2 | 264 |
| fondo | gestora | 129 | 58% | 2.0 | 0.3 | 61 |
| fondo | quefondos | 301 | 100% | 2.4 | 0.7 | 128 |
| indice | Yahoo | 301 | 100% | 0.3 | 0.0 | 301 |
| plan | Yahoo | 43 | 100% | 2.0 | 0.1 | 38 |
| plan | quefondos | 43 | 100% | 2.4 | 0.5 | 28 |
