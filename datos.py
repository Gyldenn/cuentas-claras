#!/usr/bin/env python3
"""Genera feeds CSV para las planillas (IMPORTDATA). Se corre en CI cada hora después de build.py.
Salida: docs/data/dolar.csv, docs/data/dolar-historico.csv, docs/data/inflacion.csv"""
import csv, json, pathlib, urllib.request, collections, datetime

OUT = pathlib.Path(__file__).parent / "docs" / "data"
UA = {"User-Agent": "cuentas-claras-feed/1.0"}
CASAS = ["oficial", "blue", "bolsa", "contadoconliqui", "tarjeta", "cripto"]


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    now = get("https://dolarapi.com/v1/dolares")
    with open(OUT / "dolar.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["casa", "nombre", "compra", "venta", "actualizado"])
        for x in now:
            w.writerow([x["casa"], x["nombre"], x.get("compra") or "", x["venta"], x["fechaActualizacion"]])
    hist = get("https://api.argentinadatos.com/v1/cotizaciones/dolares")
    desde = "2024-01-01"
    rows = collections.defaultdict(dict)
    for x in hist:
        if x["fecha"] >= desde and x["casa"] in CASAS:
            rows[x["fecha"]][x["casa"]] = x["venta"]
    with open(OUT / "dolar-historico.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["fecha"] + CASAS)
        last = {}
        d = datetime.date.fromisoformat(desde)
        hoy = datetime.date.today()
        while d <= hoy:  # completa fines de semana/feriados con el último valor
            k = d.isoformat(); last.update(rows.get(k, {}))
            if last:
                w.writerow([k] + [last.get(c, "") for c in CASAS])
            d += datetime.timedelta(days=1)
    inf = get("https://api.argentinadatos.com/v1/finanzas/indices/inflacion")
    with open(OUT / "inflacion.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["fin_de_mes", "ipc_mensual_pct"])
        for x in inf:
            if x["fecha"] >= "2017-01-01":
                w.writerow([x["fecha"], x["valor"]])
    print("feeds OK:", [p.name for p in OUT.iterdir()])


if __name__ == "__main__":
    main()
