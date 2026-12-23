#!/usr/bin/env python3
"""Compare the kit's facts with the app and extension repos, when they are checked out next to the kit."""
import json, pathlib, re, sys

kit = pathlib.Path(__file__).resolve().parent.parent
side = kit.parent
read = lambda p: p.read_text(encoding="utf-8")
prompt = read(kit / "kit/ai-coach-setup-prompt.md")
readme = read(kit / "README.md")
bad = []

ext = side / "ai-coach-mcp/manifest.json"
if ext.exists():
    m = json.loads(read(ext))
    if sorted(t["name"] for t in m["tools"]) != read(kit / "extension/tools.txt").split():
        bad.append("extension/tools.txt differs from the extension's manifest")
    if f"**Version:** {m['version']}" not in read(kit / "extension/INSTALL.md"):
        bad.append(f"extension/INSTALL.md does not name version {m['version']}")

watch = side / "strength-watch/strength"
if watch.exists():
    v = re.search(r'APP_VERSION = "([\d.]+)"', read(watch / "source/Plan.mc")).group(1)
    if v not in prompt:
        bad.append(f"setup prompt does not mention Strength Coach {v}")
    names = {"fr955": "955", "fr255": "255", "fr255s": "255S", "fr965": "965", "fr265": "265", "fr265s": "265S",
             "fr165m": "165 Music", "fr735xt": "735XT", "fenix7": "fenix 7", "fenix7s": "7S", "fenix7x": "7X", "fenixe": "fenix E"}
    for d in re.findall(r'iq:product id="(\w+)"', read(watch / "manifest.xml")):
        n = names.get(d)
        for label, text in (("README.md", readme), ("setup prompt", prompt)):
            if n is None or n not in text:
                bad.append(f"{label} does not list Strength Coach watch {n or d}")

route = side / "connect-iq-route-coach/watch/manifest.xml"
if route.exists():
    v = re.findall(r'version="(\d+\.\d+\.\d+)"', read(route))[-1]
    if v not in read(kit / "kit/coach-kit-routecoach.md"):
        bad.append(f"coach-kit-routecoach.md does not mention RouteCoach {v}")

for b in bad:
    print("check-apps:", b)
sys.exit(1 if bad else 0)
