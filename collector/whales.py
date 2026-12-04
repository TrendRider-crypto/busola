#!/usr/bin/env python3
"""Lista wielorybów Hyperliquid dla Nawigatora (raz dziennie).

Pobiera publiczny ranking traderów Hyperliquid (stats-data.hyperliquid.xyz, ok. 40 MB, bez klucza)
i zapisuje mały plik whales.json: 150 portfeli z największą wartością konta (co najmniej 1 mln $).
Nawigator czyta ten plik i sam pyta Hyperliquid o bieżące pozycje tych portfeli na wybranym coinie.
To tylko lista adresów i wartości kont, bez pozycji (pozycje zmieniają się co chwilę).
"""
import json, sys, time, urllib.request

URL = "https://stats-data.hyperliquid.xyz/Mainnet/leaderboard"
out = sys.argv[1] if len(sys.argv) > 1 else "whales.json"
req = urllib.request.Request(URL, headers={"User-Agent": "busola-nawigator/1.0"})
with urllib.request.urlopen(req, timeout=120) as r:
    data = json.load(r)
rows = data.get("leaderboardRows") or []
def av(x):
    try: return float(x.get("accountValue") or 0)
    except Exception: return 0.0
rows = sorted((x for x in rows if x.get("ethAddress") and av(x) >= 1e6), key=av, reverse=True)[:150]
res = {"updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "source": URL, "n": len(rows),
       "rows": [{"a": x["ethAddress"].lower(), "av": round(av(x)), "name": x.get("displayName") or ""} for x in rows]}
with open(out, "w") as f:
    json.dump(res, f, separators=(",", ":"))
print(f"zapisano {len(rows)} portfeli do {out}")
