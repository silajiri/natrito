"""Nahlásí změny webu vyhledávačům přes IndexNow (Bing, Seznam a další; Google ho nepodporuje).

Použití:  python tools/indexnow.py            (adresy ze sitemap.xml)
          python tools/indexnow.py --stare    (i přesměrované adresy ze starého webu)
Spouštějte až po zveřejnění změn. Klíč je v souboru <klíč>.txt v kořeni webu (je veřejný záměrně).
"""
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "www.natrito.cz"
KEY = next(p.stem for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
if "--stare" in sys.argv:
    for d in ("home", "o-nas", "sruby", "ostatni", "media", "news"):
        urls += [f"https://{HOST}/{f.parent.relative_to(ROOT).as_posix()}/" for f in sorted((ROOT / d).rglob("index.html"))]
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
print(len(urls), "adres")
for api in ("https://api.indexnow.org/indexnow", "https://search.seznam.cz/indexnow", "https://www.bing.com/indexnow"):
    req = urllib.request.Request(api, body, {"Content-Type": "application/json; charset=utf-8", "User-Agent": "indexnow-script"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            print(r.status, api)
    except urllib.error.HTTPError as e:
        print(e.code, api, e.read()[:200].decode("utf-8", "replace"))
    except OSError as e:
        print("chyba", api, e)
