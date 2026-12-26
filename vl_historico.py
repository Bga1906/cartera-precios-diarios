"""Historico de valores liquidativos (VL) por su FECHA REAL (propuesta 26/12/2026).

oficial/ultimo.json dice cual es el ultimo VL conocido. Este script escribe oficial/vl_fondos.json: para cada fondo y
el plan, TODOS los VL vistos, cada uno en el dia al que pertenece, y el ultimo movimiento (ultimo VL frente al anterior).

De donde sale cada dia:
  1. crudo/*.csv: todas las lecturas con esa fecha_dato. Decide el mismo inspector que elige el precio oficial.
  2. fuentes_vl/series_yahoo.csv: dias recientes que Yahoo da en su serie y que no se leyeron en su momento.
  3. fuentes_vl/vl_relleno.csv: dias anotados a mano, con su fuente. Solo rellenan huecos o anaden decimales.
Un relleno NUNCA cambia un VL ya leido: solo entra si falta el dia o si redondea exactamente al que habia (2 decimales).

Solo datos publicos de mercado: ni cantidades ni importes. No toca precios/, crudo/ ni oficial/ultimo.json.
Uso:  python3 vl_historico.py [--hasta 2026-12-26T12:00:00Z] [--salida carpeta]
"""
import csv
import datetime
import json
import sys
from pathlib import Path

import crudo as _crudo
import inspector as _inspector
import universo as _universo

HERE = Path(__file__).resolve().parent
RELLENOS = [("series_yahoo", HERE / "fuentes_vl" / "series_yahoo.csv"), ("manual", HERE / "fuentes_vl" / "vl_relleno.csv")]
TIPOS = ("fondo", "plan")
SALIDA = "vl_fondos.json"
SALIDA_LIGERA = "vl_movimientos.json"  # solo el ultimo movimiento: es lo que lee la app (el completo crece cada dia)
# Un relleno que se separa mas de esto del VL anterior o del siguiente no es de fiar. (Mayor salto real en dos meses: 7,9 %.)
FRENO_RELLENO = 0.10
# FT da 2 decimales. Si nadie ha dado aun los exactos, el redondeo puede inventarse un movimiento (en un fondo de 1,27 EUR,
# hasta un 0,4 %). Por encima de este margen el movimiento sale «provisional».
MAX_REDONDEO_PCT = 0.05


def _laborable(iso):
    return datetime.date.fromisoformat(iso).weekday() < 5


def _precio(txt):
    try:
        p = float(txt)
        return p if p > 0 else None
    except (TypeError, ValueError):
        return None


def leer_todo_el_crudo(hasta, ids, carpeta=None):
    """{id: {fecha_dato: {fuente: lectura}}} con la lectura mas reciente de cada fuente para CADA fecha del dato."""
    carpeta = Path(carpeta) if carpeta else _crudo.CRUDO_DIR
    limite = hasta.strftime("%Y-%m-%dT%H:%M:%SZ")
    out, vistas = {}, {}
    for p in sorted(carpeta.glob("????-??.csv")):
        with p.open(encoding="utf-8", newline="") as fh:
            for f in csv.DictReader(fh):
                id_, fecha, t = f.get("id"), f.get("fecha_dato"), f.get("captura_utc") or ""
                if id_ not in ids or not fecha or t > limite:
                    continue
                precio = _precio(f.get("precio"))
                if precio is None or f.get("estado") != "ok" or fecha >= t[:10] or not _laborable(fecha):
                    continue
                dia = out.setdefault(id_, {}).setdefault(fecha, {})
                previa = dia.get(f["fuente"])
                if previa is None or t >= previa["captura_utc"]:
                    dia[f["fuente"]] = {"fuente": f["fuente"], "precio": precio, "moneda": f.get("moneda") or None,
                                        "fecha_dato": fecha, "estado": "ok", "captura_utc": t}
                clave = (id_, fecha)
                if clave not in vistas or t < vistas[clave]:
                    vistas[clave] = t
    return out, vistas


def leer_rellenos(rutas=None):
    """{(id, fecha): (precio, fuente)}. Manda el primer fichero que tenga el dia. Una linea mala se ignora."""
    out = {}
    for nombre, ruta in (RELLENOS if rutas is None else rutas):
        ruta = Path(ruta)
        if not ruta.exists():
            continue
        with ruta.open(encoding="utf-8", newline="") as fh:
            for f in csv.DictReader(fh):
                precio = _precio(f.get("precio"))
                try:
                    laborable = _laborable(f.get("fecha") or "")
                except ValueError:
                    continue
                if precio and laborable:
                    out.setdefault((f.get("id"), f["fecha"]), (precio, f.get("fuente") or nombre))
    return out


def _redondeo_pct(r, lecturas):
    """Cuanto puede desviarse el VL por venir redondeado y sin confirmar (en %). 0 si otra fuente ya lo confirma."""
    tolerancia = _inspector.REDONDEO.get(r["fuente_elegida"])
    if tolerancia is None or r.get("decimales_de"):
        return 0.0
    for n, l in lecturas.items():
        if n not in _inspector.REDONDEO and n in _inspector.JERARQUIA[r["tipo"]] and abs(l["precio"] - r["precio"]) <= tolerancia:
            return 0.0
    return tolerancia / r["precio"] * 100


def _estado_movimiento(a, b):
    if "dudoso" in (a["estado"], b["estado"]):
        return "dudoso"
    return "provisional" if a.get("redondeo_pct", 0) + b.get("redondeo_pct", 0) > MAX_REDONDEO_PCT else "ok"


def _movimiento(serie):
    """Ultimo VL frente al anterior conocido. dias_habiles > 1 = entre medias falta algun dia (o fue festivo)."""
    if len(serie) < 2:
        return None
    a, b = serie[-2], serie[-1]
    return {"fecha": b["fecha"], "vl": b["vl"], "fecha_anterior": a["fecha"], "vl_anterior": a["vl"],
            "variacion_pct": round((b["vl"] / a["vl"] - 1) * 100, 4),
            "estado": _estado_movimiento(a, b),
            "dias_habiles": _inspector.dias_habiles(a["fecha"], b["fecha"])}


def construir(universo, por_id, vistas, rellenos, hasta):
    fondos = {}
    for v in _universo.vehiculos(universo):
        if v["tipo"] not in TIPOS:
            continue
        id_, dias = v["id"], {}
        solo_gestora = set()
        for fecha, lecturas in por_id.get(v["id"], {}).items():
            lecturas, _ = _inspector.frenar(v, lecturas)
            r = _inspector.decidir(v, lecturas, fecha)
            if r["precio"] is None:
                continue  # solo habia fuentes de contraste
            dias[fecha] = {"fecha": fecha, "vl": r["precio"], "fuente": r["fuente_elegida"],
                           "estado": "dudoso" if r["estado_precio"] == "dudoso" else "ok",
                           "visto_utc": vistas.get((id_, fecha))}
            red = _redondeo_pct(r, lecturas)
            if red:
                dias[fecha]["redondeo_pct"] = round(red, 4)
            if r["fuente_elegida"] == "gestora" and set(lecturas) & set(_inspector.JERARQUIA[v["tipo"]]) == {"gestora"}:
                solo_gestora.add(fecha)
        for (rid, fecha), (precio, fuente) in rellenos.items():
            if rid != id_ or fecha >= hasta.strftime("%Y-%m-%d"):
                continue
            ya = dias.get(fecha)
            if ya is None:
                dias[fecha] = {"fecha": fecha, "vl": precio, "fuente": fuente, "estado": "relleno", "visto_utc": None}
            elif ya["vl"] == round(ya["vl"], 2) and precio != ya["vl"] and abs(precio - ya["vl"]) <= _inspector.TOLERANCIA_REDONDEO:
                ya["vl"], ya["decimales_de"] = precio, fuente
                ya.pop("redondeo_pct", None)
        serie = [dias[f] for f in sorted(dias)]
        # Un VL que solo ha dado la gestora y que salta demasiado frente al anterior queda dudoso hasta que alguien lo confirme.
        for a, b in zip(serie, serie[1:]):
            if b["fecha"] in solo_gestora and abs(b["vl"] / a["vl"] - 1) > _inspector.FRENO_GESTORA.get(v["tipo"], 1):
                b["estado"] = "dudoso"
        for a, b in zip(serie, serie[1:]):
            if abs(b["vl"] / a["vl"] - 1) > FRENO_RELLENO:
                for x in (a, b):
                    if x["estado"] == "relleno":
                        x["estado"] = "dudoso"
        huecos = []
        if serie:
            d, fin = datetime.date.fromisoformat(serie[0]["fecha"]), datetime.date.fromisoformat(serie[-1]["fecha"])
            while d < fin:
                if d.weekday() < 5 and d.isoformat() not in dias:
                    huecos.append(d.isoformat())
                d += datetime.timedelta(days=1)
        fondos[id_] = {"tipo": v["tipo"], "moneda": v["moneda"], "ultimo_movimiento": _movimiento(serie),
                       "laborables_sin_vl": huecos, "serie": serie}
    return {"version": 1, "hasta": hasta.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "nota": "VL por su fecha real. laborables_sin_vl incluye festivos: no todo hueco es un fallo.", "fondos": fondos}


def ligero(doc):
    """El mismo documento sin las series."""
    return {"version": doc["version"], "hasta": doc["hasta"],
            "fondos": {i: {k: f[k] for k in ("tipo", "moneda", "ultimo_movimiento")} for i, f in doc["fondos"].items()}}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    hasta = (_inspector._dt(argv[argv.index("--hasta") + 1]) if "--hasta" in argv
             else datetime.datetime.now(datetime.timezone.utc))
    carpeta = Path(argv[argv.index("--salida") + 1]) if "--salida" in argv else _inspector.OFICIAL_DIR
    universo = _universo.cargar_universo()
    ids = {v["id"] for v in _universo.vehiculos(universo) if v["tipo"] in TIPOS}
    por_id, vistas = leer_todo_el_crudo(hasta, ids)
    doc = construir(universo, por_id, vistas, leer_rellenos(), hasta)
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre, d in ((SALIDA, doc), (SALIDA_LIGERA, ligero(doc))):
        (carpeta / nombre).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n", encoding="utf-8")
    for id_, f in doc["fondos"].items():
        m = f["ultimo_movimiento"]
        print(f"  {id_:<32} {len(f['serie']):>3} dias  " + (f"{m['fecha_anterior']} -> {m['fecha']}  {m['variacion_pct']:+.2f} %" if m else "sin movimiento")
              + (f"  sin VL: {', '.join(x[5:] for x in f['laborables_sin_vl'][-6:])}" if f["laborables_sin_vl"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
