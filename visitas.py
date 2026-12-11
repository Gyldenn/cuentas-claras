#!/usr/bin/env python3
"""Lee los contadores anónimos de visitas (abacus) por página. Uso: python3 visitas.py"""
import json, pathlib, urllib.request
NS = "cuentas-claras-gyl"
pags = ["inicio"] + sorted(p.name for p in pathlib.Path(__file__).with_name("docs").iterdir()
                           if p.is_dir() and p.name != "assets")
tot = 0
for s in pags:
    try:
        v = json.load(urllib.request.urlopen(f"https://abacus.jasoncameron.dev/get/{NS}/{s}", timeout=15))["value"]
    except Exception:
        v = 0  # 404 = todavía sin visitas
    tot += max(v, 0); print(f"{s:28} {v}")
print(f"{'TOTAL':28} {tot}")
