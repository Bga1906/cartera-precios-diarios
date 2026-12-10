# Comparativa de fuentes de VL e índices

Generado automáticamente por `fuentes_vl/comparar_fuentes.py` (GitHub Actions, 09:15 y 22:40 aprox.).
Desfase = días hábiles (lunes a viernes) entre la captura y la fecha real del dato. Retraso = días hábiles que una fuente va por detrás de la más al día para ese mismo fondo o índice.

## Última captura: 2026-12-10 04:16

| Tipo | Instrumento | Fuente | Precio | Fecha del dato | Desfase (háb.) | Retraso vs mejor | Estado |
|---|---|---|---|---|---|---|---|
| fondo | ishares-developed-world | Yahoo | 12.294 | 2026-12-08 | 2 | 0 | OK |
| fondo | ishares-developed-world | FT | 12.29 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | ishares-developed-world | quefondos | 12.552 | 2026-12-03 | 5 | 3 | OK |
| fondo | ishares-emerging-markets | Yahoo | 12.932 | 2026-12-08 | 2 | 0 | OK |
| fondo | ishares-emerging-markets | FT | 12.93 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | Yahoo | 219.586 | 2026-12-08 | 2 | 0 | OK |
| fondo | horos-value-internacional | FT | 219.59 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | horos-value-internacional | quefondos | 219.011 | 2026-12-03 | 5 | 3 | OK |
| fondo | horos-value-internacional | gestora | 219.58 | 2026-12-07 | 3 | 1 | OK (gestora) |
| fondo | myinvestor-value | Yahoo | 1.2908 | 2026-12-08 | 2 | 0 | OK |
| fondo | myinvestor-value | FT | 1.29 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | myinvestor-value | quefondos | 1.30803 | 2026-12-03 | 5 | 3 | OK |
| fondo | numantia | Yahoo | 30.8435 | 2026-12-07 | 3 | 0 | OK |
| fondo | numantia | FT | 30.84 | 2026-12-07 | 3 | 0 | OK (2 decimales) |
| fondo | numantia | quefondos | 31.3899 | 2026-12-02 | 6 | 3 | OK |
| fondo | numantia | gestora | 30.84 | 2026-12-07 | 3 | 0 | OK (gestora) |
| fondo | polar-capital | Yahoo | 32.31 | 2026-12-08 | 2 | 0 | OK |
| fondo | polar-capital | FT | 32.31 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | polar-capital | quefondos | 34.86 | 2026-12-03 | 5 | 3 | OK |
| fondo | pictet-china | Yahoo | 121.72 | 2026-12-08 | 2 | 0 | OK |
| fondo | pictet-china | FT | 121.72 | 2026-12-08 | 2 | 0 | OK (2 decimales) |
| fondo | pictet-china | quefondos | 122.53 | 2026-12-02 | 6 | 4 | OK |
| fondo | pictet-china | Renta 4 | 120.44 | 2026-12-07 | 3 | 1 | OK (gestora) |
| fondo | cobas-seleccion | Yahoo | 297.336 | 2026-12-04 | 4 | 0 | OK |
| fondo | cobas-seleccion | FT | 297.34 | 2026-12-04 | 4 | 0 | OK (2 decimales) |
| fondo | cobas-seleccion | quefondos | 297.382 | 2026-12-03 | 5 | 1 | OK |
| fondo | cobas-seleccion | gestora | 297.336 | 2026-12-04 | 4 | 0 | OK (gestora) |
| plan | plan-myinvestor-indexado-global | Yahoo | 19.7676 | 2026-12-07 | 3 | 0 | OK |
| plan | plan-myinvestor-indexado-global | quefondos | 20.2233 | 2026-12-02 | 6 | 3 | OK |
| indice | msci-world-nr-usd | Yahoo | 15193.3 | 2026-12-09 | 1 | 0 | OK |
| indice | msci-acwi-nr-eur | Yahoo | 515.59 | 2026-12-09 | 1 | 0 | OK |
| indice | msci-em-nr-eur | Yahoo | 716.84 | 2026-12-09 | 1 | 0 | OK |
| indice | msci-em-nr-eur-alt | Yahoo | 716.76 | 2026-12-09 | 1 | 0 | OK |
| indice | msci-europe-nr-eur | Yahoo | 456.72 | 2026-12-09 | 1 | 0 | OK |
| indice | msci-china-nr-eur | Yahoo | 456.49 | 2026-12-09 | 1 | 0 | OK |
| indice | dj-global-technology | Yahoo | 4587.26 | 2026-12-09 | 1 | 0 | OK |

## Avisos

- ishares-developed-world: quefondos va 3 días hábiles por detrás de la mejor fuente.
- horos-value-internacional: quefondos va 3 días hábiles por detrás de la mejor fuente.
- myinvestor-value: quefondos va 3 días hábiles por detrás de la mejor fuente.
- **numantia**: incluso la fuente más al día va 3 días hábiles atrasada.
- numantia: quefondos va 3 días hábiles por detrás de la mejor fuente.
- polar-capital: quefondos va 3 días hábiles por detrás de la mejor fuente.
- pictet-china: quefondos va 4 días hábiles por detrás de la mejor fuente.
- **cobas-seleccion**: incluso la fuente más al día va 4 días hábiles atrasada.
- **plan-myinvestor-indexado-global**: incluso la fuente más al día va 3 días hábiles atrasada.
- plan-myinvestor-indexado-global: quefondos va 3 días hábiles por detrás de la mejor fuente.

## Últimos 14 días, por fuente

| Tipo | Fuente | Capturas | Con dato | Desfase medio (háb.) | Retraso medio vs mejor | Veces la más al día |
|---|---|---|---|---|---|---|
| fondo | FT | 480 | 100% | 1.8 | 0.0 | 474 |
| fondo | Renta 4 | 60 | 63% | 2.7 | 1.2 | 4 |
| fondo | Yahoo | 480 | 100% | 1.9 | 0.2 | 400 |
| fondo | gestora | 180 | 76% | 2.6 | 0.5 | 110 |
| fondo | quefondos | 420 | 100% | 2.6 | 0.8 | 193 |
| indice | Yahoo | 420 | 100% | 0.2 | 0.0 | 420 |
| plan | Yahoo | 60 | 100% | 2.1 | 0.1 | 55 |
| plan | quefondos | 60 | 100% | 3.0 | 1.0 | 19 |
