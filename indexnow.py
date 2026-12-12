#!/usr/bin/env python3
"""Avisa a IndexNow (Bing, Yandex, Seznam, Naver; Bing alimenta a ChatGPT/Copilot) las URLs del sitemap.
Sin cuenta: la clave es un archivo en static/. Uso tras un deploy con páginas nuevas: python3 indexnow.py"""
import json, pathlib, re, urllib.request
KEY = "1ec935f838e14faa80f52f0152e4487c"
BASE = "https://gyldenn.github.io/cuentas-claras/"
urls = re.findall(r"<loc>(.*?)</loc>", (pathlib.Path(__file__).with_name("docs") / "sitemap.xml").read_text())
body = json.dumps({"host": "gyldenn.github.io", "key": KEY, "keyLocation": f"{BASE}{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
try:
    r = urllib.request.urlopen(req, timeout=30); print(r.status, len(urls), "URLs")
except urllib.error.HTTPError as e:
    print(e.code, e.read()[:300])
