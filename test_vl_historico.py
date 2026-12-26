"""Pruebas del historico de VL por fecha real y de sus fuentes nuevas. Datos INVENTADOS, sin red. python3 -m pytest -q"""
import csv
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "fuentes_vl"))
import comparar_fuentes as c  # noqa: E402
import inspector  # noqa: E402
import vl_historico as h  # noqa: E402

UTC = datetime.timezone.utc
HASTA = datetime.datetime(2026, 12, 10, 12, tzinfo=UTC)
UNI = {"vehiculos": [
    {"id": "f:A", "tipo": "fondo", "isin": "A", "id_comparador": "a", "moneda": "EUR", "estado": "activo", "fuentes": [{"fuente": "ft"}]},
    {"id": "p:P", "tipo": "plan", "id_comparador": "p", "moneda": "EUR", "estado": "activo", "fuentes": [{"fuente": "quefondos"}]},
    {"id": "m:X", "tipo": "accion", "moneda": "EUR", "estado": "activo", "fuentes": [{"fuente": "yahoo", "ticker": "X"}]}]}


def crudo(tmp_path, filas):
    with (tmp_path / "2026-12.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["captura_utc", "origen", "id", "fuente", "ticker", "precio", "moneda", "fecha_dato", "estado", "detalle"])
        for t, id_, fuente, precio, fecha, *estado in filas:
            w.writerow([t, "github", id_, fuente, "", precio, "EUR", fecha, estado[0] if estado else "ok", ""])


def hacer(tmp_path, filas, rellenos=None):
    crudo(tmp_path, filas)
    por_id, vistas = h.leer_todo_el_crudo(HASTA, {"f:A", "p:P"}, tmp_path)
    return h.construir(UNI, por_id, vistas, rellenos or {}, HASTA)["fondos"]


def test_cada_vl_va_a_su_dia_y_no_al_de_la_captura(tmp_path):
    f = hacer(tmp_path, [("2026-12-08T18:00:00Z", "f:A", "ft", 100.00, "2026-12-07"), ("2026-12-10T08:00:00Z", "f:A", "ft", 102.00, "2026-12-08")])["f:A"]
    assert [x["fecha"] for x in f["serie"]] == ["2026-12-07", "2026-12-08"]
    m = f["ultimo_movimiento"]
    assert (m["fecha"], m["fecha_anterior"], m["variacion_pct"], m["dias_habiles"]) == ("2026-12-08", "2026-12-07", 2.0, 1)


def test_repetir_la_lectura_no_repite_el_dia_y_guarda_cuando_se_vio(tmp_path):
    f = hacer(tmp_path, [("2026-12-08T18:00:00Z", "f:A", "ft", 100.00, "2026-12-07"), ("2026-12-09T18:00:00Z", "f:A", "ft", 100.00, "2026-12-07")])["f:A"]
    assert len(f["serie"]) == 1 and f["serie"][0]["visto_utc"] == "2026-12-08T18:00:00Z" and f["ultimo_movimiento"] is None


def test_decimales_correccion_posterior_y_desacuerdo(tmp_path):
    f = hacer(tmp_path, [
        ("2026-12-08T18:00:00Z", "f:A", "ft", 100.12, "2026-12-07"), ("2026-12-09T01:00:00Z", "f:A", "yahoo", 100.1234, "2026-12-07"),
        ("2026-12-09T18:00:00Z", "f:A", "ft", 101.00, "2026-12-08"), ("2026-12-10T08:00:00Z", "f:A", "ft", 101.50, "2026-12-08"),
        ("2026-12-10T08:00:00Z", "f:A", "ft", 100.00, "2026-12-09"), ("2026-12-10T08:00:00Z", "f:A", "yahoo", 103.0, "2026-12-09")])["f:A"]["serie"]
    assert f[0]["vl"] == 100.1234 and f[1]["vl"] == 101.50          # manda la lectura mas reciente
    assert f[2]["vl"] == 100.00 and f[2]["estado"] == "dudoso"       # dos fuentes, misma fecha, >0,5 %


def test_descarta_fin_de_semana_fallos_futuro_y_solo_contraste(tmp_path):
    f = hacer(tmp_path, [
        ("2026-12-07T18:00:00Z", "f:A", "ft", 100, "2026-12-05"),            # sabado
        ("2026-12-08T18:00:00Z", "f:A", "ft", 100, "2026-12-08"),            # fecha = dia de captura
        ("2026-12-08T18:00:00Z", "f:A", "ft", "", "2026-12-07", "HTTP 500"),
        ("2026-12-11T18:00:00Z", "f:A", "ft", 100, "2026-12-10"),            # posterior a «hasta»
        ("2026-12-08T18:00:00Z", "f:A", "renta4", 100, "2026-12-07"),        # en un fondo solo contrasta
        ("2026-12-08T18:00:00Z", "m:X", "yahoo", 5, "2026-12-07")])
    assert f["f:A"]["serie"] == [] and "m:X" not in f


def test_relleno_tapa_huecos_pero_nunca_cambia_lo_leido(tmp_path):
    f = hacer(tmp_path, [("2026-12-08T18:00:00Z", "f:A", "ft", 100.12, "2026-12-07"), ("2026-12-10T08:00:00Z", "f:A", "ft", 101.00, "2026-12-09")],
              {("f:A", "2026-12-08"): (100.5, "manual"), ("f:A", "2026-12-07"): (100.1234, "serie"), ("f:A", "2026-12-09"): (150.0, "manual")})["f:A"]
    assert [x["vl"] for x in f["serie"]] == [100.1234, 100.5, 101.00]
    assert f["serie"][1]["estado"] == "relleno" and f["laborables_sin_vl"] == []


def test_un_vl_dudoso_marca_el_ultimo_movimiento(tmp_path):
    filas = [("2026-12-08T18:00:00Z", "f:A", "ft", 100, "2026-12-07"), ("2026-12-10T08:00:00Z", "f:A", "ft", 101, "2026-12-09")]
    assert hacer(tmp_path, filas)["f:A"]["ultimo_movimiento"]["estado"] == "ok"
    filas.append(("2026-12-10T08:00:00Z", "f:A", "yahoo", 103, "2026-12-09"))
    assert hacer(tmp_path, filas)["f:A"]["ultimo_movimiento"]["estado"] == "dudoso"


def test_hueco_se_ve(tmp_path):
    f = hacer(tmp_path, [("2026-12-08T18:00:00Z", "f:A", "ft", 100, "2026-12-07"), ("2026-12-10T08:00:00Z", "f:A", "ft", 101, "2026-12-09")])["f:A"]
    assert f["laborables_sin_vl"] == ["2026-12-08"] and f["ultimo_movimiento"]["dias_habiles"] == 2


def test_relleno_con_lineas_malas_y_ficheros_que_faltan(tmp_path):
    p = tmp_path / "r.csv"
    p.write_text("id,fecha,precio,fuente\nf:A,2026-12-07,1.5,x\nf:A,basura,1,x\nf:A,2026-12-08,cero,x\nf:A,2026-12-05,1,x\n")
    assert h.leer_rellenos([("a", tmp_path / "no.csv"), ("b", p)]) == {("f:A", "2026-12-07"): (1.5, "x")}


MERCHBANC = ('<div class="value"><span content="2026-12-23T00:00:00+01:00">23-Dic-2026</span></div>\r\n<div class="label">Fecha</div>'
             '<div class="value">16,53%</div><div class="label">Rentab. 2026</div><div class="value">20,250 €</div>\r\n<div class="label">Valor Liquidativo</div>'
             '<div class="value">215.218.570 €</div><div class="label">Patrimonio</div>')


def test_merchbanc():
    assert c.parse_merchbanc(MERCHBANC) == {"precio": 20.25, "fecha": "2026-12-23", "estado": "OK (gestora)"}
    assert c.parse_merchbanc(MERCHBANC.replace("Valor Liquidativo", "Otra cosa"))["precio"] is None
    assert c.parse_merchbanc(MERCHBANC.replace("23-Dic-2026", ""))["precio"] is None
    assert c.parse_merchbanc("<html>Acceso denegado</html>")["estado"] == "formato no reconocido"


def _lec(fuente, precio, fecha):
    return {"fuente": fuente, "precio": precio, "moneda": "EUR", "fecha_dato": fecha, "estado": "ok", "captura_utc": "2026-12-26T03:00:00Z"}


def test_plan_gana_la_gestora_si_va_por_delante_y_toma_decimales_si_empata():
    plan = UNI["vehiculos"][1]
    r = inspector.decidir(plan, {"gestora": _lec("gestora", 20.250, "2026-12-23"), "yahoo": _lec("yahoo", 20.107009, "2026-12-22")}, "2026-12-26")
    assert (r["precio"], r["fecha_dato"], r["estado_precio"], r["fuente_elegida"]) == (20.250, "2026-12-23", "ok", "gestora")
    r = inspector.decidir(plan, {"gestora": _lec("gestora", 20.107, "2026-12-23"), "yahoo": _lec("yahoo", 20.107009, "2026-12-23")}, "2026-12-26")
    assert r["precio"] == 20.107009 and r["estado_precio"] == "ok"
    r = inspector.decidir(plan, {"gestora": _lec("gestora", 20.107, "2026-12-22"), "yahoo": _lec("yahoo", 20.25, "2026-12-23")}, "2026-12-26")
    assert r["precio"] == 20.25 and r["fuente_elegida"] == "yahoo"


def test_si_merchbanc_no_contesta_el_plan_sigue_ok_como_hasta_ahora():
    plan = UNI["vehiculos"][1]
    lecs = {"yahoo": _lec("yahoo", 20.107009, "2026-12-23"), "quefondos": _lec("quefondos", 20.107, "2026-12-23")}
    for extra in ({}, {"gestora": {**_lec("gestora", None, None), "estado": "HTTP 403"}}):
        r = inspector.decidir(plan, {**lecs, **extra}, "2026-12-26")
        assert (r["estado_precio"], r["fuente_elegida"], r["motivo"]) == ("ok", "yahoo", "primera fuente al dia")


def test_en_un_fondo_la_gestora_sigue_sin_ganar():
    r = inspector.decidir(UNI["vehiculos"][0], {"gestora": _lec("gestora", 5, "2026-12-23"), "ft": _lec("ft", 4.99, "2026-12-23")}, "2026-12-26")
    assert r["fuente_elegida"] == "ft"


def test_series_de_yahoo_solo_anade_dias_nuevos(tmp_path):
    ts = lambda d: int(datetime.datetime(2026, 12, d, 16, tzinfo=UTC).timestamp())  # noqa: E731
    txt = json.dumps({"chart": {"result": [{"meta": {"exchangeTimezoneName": "Europe/Berlin"}, "timestamp": [ts(7), ts(8), ts(9)],
                                            "indicators": {"quote": [{"close": [1.1, None, 1.3]}]}}]}})
    r = c.parse_yahoo_con_serie(txt)
    assert r["precio"] == 1.3 and r["serie"] == [("2026-12-07", 1.1), ("2026-12-09", 1.3)]
    assert "serie" not in c.parse_yahoo_con_serie("basura")
    fila = {"id": "a", "captura": "2026-12-10", "_serie": r["serie"]}
    p = tmp_path / "s.csv"
    assert c.guardar_series_yahoo([fila], UNI, p) == 2 and c.guardar_series_yahoo([fila], UNI, p) == 0
    assert c.guardar_series_yahoo([{**fila, "_serie": [("2026-12-07", 9.9), ("2026-12-10", 1.4)]}], UNI, p) == 0   # ni cambia uno escrito ni entra el de hoy
    assert h.leer_rellenos([("y", p)])[("f:A", "2026-12-09")] == (1.3, "yahoo_serie")


def test_el_relleno_del_repo_es_valido():
    ids = {v["id"] for v in json.loads((h.HERE / "universo.json").read_text())["vehiculos"]}
    r = h.leer_rellenos([("manual", h.HERE / "fuentes_vl" / "vl_relleno.csv")])
    lineas = (h.HERE / "fuentes_vl" / "vl_relleno.csv").read_text().splitlines()[1:]
    assert len(r) == len(lineas) > 0 and {k[0] for k in r} <= ids


# ---- Arreglos de la auditoria (26/12/2026)
def test_dos_decimales_sin_confirmar_es_provisional_y_deja_de_serlo(tmp_path):
    filas = [("2026-12-08T18:00:00Z", "f:A", "ft", 1.25, "2026-12-07"), ("2026-12-08T20:00:00Z", "f:A", "yahoo", 1.2475, "2026-12-07"),
             ("2026-12-09T18:00:00Z", "f:A", "ft", 1.25, "2026-12-08")]
    m = hacer(tmp_path, filas)["f:A"]["ultimo_movimiento"]
    assert m["estado"] == "provisional"
    m = hacer(tmp_path, filas + [("2026-12-10T01:00:00Z", "f:A", "yahoo", 1.2462, "2026-12-08")])["f:A"]["ultimo_movimiento"]
    assert m["estado"] == "ok" and m["variacion_pct"] < 0        # con los decimales, en realidad bajaba


def test_en_un_vl_grande_el_redondeo_no_molesta_y_quien_repite_el_vl_lo_confirma(tmp_path):
    filas = [("2026-12-08T18:00:00Z", "f:A", "ft", 210.12, "2026-12-07"), ("2026-12-09T18:00:00Z", "f:A", "ft", 211.00, "2026-12-08")]
    assert hacer(tmp_path, filas)["f:A"]["ultimo_movimiento"]["estado"] == "ok"
    filas = [(t, "f:A", fu, p, d) for t, p, d in (("2026-12-08T18:00:00Z", 1.25, "2026-12-07"), ("2026-12-09T18:00:00Z", 1.26, "2026-12-08")) for fu in ("ft", "quefondos")]
    assert hacer(tmp_path, filas)["f:A"]["ultimo_movimiento"]["estado"] == "ok"


def _inspeccionar_plan(**precios):
    filas = [{"id": "p:P", "fuente": f, "precio": str(p), "moneda": "EUR", "fecha_dato": d, "estado": "ok", "captura_utc": "2026-12-24T03:00:00Z"}
             for f, (p, d) in precios.items()]
    return inspector.inspeccionar(UNI, filas, datetime.datetime(2026, 12, 24, 12, tzinfo=UTC))["activos"]["p:P"]


def test_freno_de_merchbanc():
    y = (20.107, "2026-12-22")
    r = _inspeccionar_plan(gestora=(20.25, "2026-12-23"), yahoo=y)
    assert (r["precio"], r["estado_precio"], r["fuente_elegida"]) == (20.25, "ok", "gestora")
    for malo in (215.21, 17.9, 22.5, 0.01):
        r = _inspeccionar_plan(gestora=(malo, "2026-12-23"), yahoo=y)
        assert (r["precio"], r["estado_precio"], r["fuente_elegida"]) == (20.107, "ok", "yahoo") and "descartada" in r["motivo"]
    r = _inspeccionar_plan(gestora=(215.21, "2026-12-22"), yahoo=y)      # mismo dia: tampoco estropea a Yahoo
    assert (r["precio"], r["estado_precio"]) == (20.107, "ok")
    assert _inspeccionar_plan(gestora=(20.25, "2026-12-23"))["estado_precio"] == "dudoso"   # sola: nadie la contrasta


def test_freno_de_merchbanc_en_el_historico(tmp_path):
    base = [("2026-12-08T18:00:00Z", "p:P", "yahoo", 20.10, "2026-12-07")]
    bien = hacer(tmp_path, base + [("2026-12-09T18:00:00Z", "p:P", "gestora", 20.25, "2026-12-08")])["p:P"]["ultimo_movimiento"]
    assert bien["estado"] == "ok" and bien["vl"] == 20.25
    mala = base + [("2026-12-09T18:00:00Z", "p:P", "gestora", 215.21, "2026-12-08")]
    assert hacer(tmp_path, mala)["p:P"]["ultimo_movimiento"]["estado"] == "dudoso"
    m = hacer(tmp_path, mala + [("2026-12-10T01:00:00Z", "p:P", "yahoo", 20.24, "2026-12-08")])["p:P"]["ultimo_movimiento"]
    assert (m["vl"], m["estado"]) == (20.24, "ok")


def _con_relleno(precio):
    lec = lambda p, d: {"ft": {"fuente": "ft", "precio": p, "moneda": "EUR", "fecha_dato": d, "estado": "ok", "captura_utc": "2026-12-09T18:00:00Z"}}
    return h.construir(UNI, {"f:A": {"2026-12-04": lec(200.0, "2026-12-04"), "2026-12-08": lec(202.0, "2026-12-08")}}, {},
                       {("f:A", "2026-12-07"): (precio, "manual")}, HASTA)


def test_un_relleno_disparatado_queda_dudoso_y_uno_normal_no():
    assert _con_relleno(260.0)["fondos"]["f:A"]["ultimo_movimiento"]["estado"] == "dudoso"
    m = _con_relleno(201.0)["fondos"]["f:A"]["ultimo_movimiento"]
    assert m["estado"] == "ok" and m["fecha_anterior"] == "2026-12-07"


def test_fichero_ligero_dice_lo_mismo_sin_las_series():
    doc = _con_relleno(201.0)
    lig = h.ligero(doc)
    assert lig["hasta"] == doc["hasta"] and set(lig["fondos"]) == set(doc["fondos"])
    assert all(lig["fondos"][i]["ultimo_movimiento"] == f["ultimo_movimiento"] and "serie" not in lig["fondos"][i] for i, f in doc["fondos"].items())
