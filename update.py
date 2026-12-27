"""يقرأ apps.json ويكتب data.json بآخر إصدار لكل تطبيق."""
import json, os
from common import api

apps = json.load(open("apps.json", encoding="utf-8"))
if os.path.exists("found.json"):
    apps += json.load(open("found.json", encoding="utf-8"))
blocked = set()
if os.path.exists("blocked.json"):
    blocked = {r.lower() for r in json.load(open("blocked.json", encoding="utf-8"))}
unique = {}
for a in apps:
    if a["repo"].lower() not in blocked:
        unique.setdefault(a["repo"].lower(), a)
apps = list(unique.values())
ok = 0
for app in apps:
    try:
        repo = api("repos/" + app["repo"])
        rel = api("repos/" + app["repo"] + "/releases/latest")
        app.update(stars=repo["stargazers_count"], version=rel["tag_name"],
                   date=rel["published_at"],
                   license=(repo.get("license") or {}).get("spdx_id"),
                   assets=[{"name": a["name"], "size": a["size"], "count": a["download_count"],
                            "url": a["browser_download_url"],
                            "sha256": a["digest"][7:] if (a.get("digest") or "").startswith("sha256:") else ""} for a in rel["assets"]])
        ok += 1
        print("OK  ", app["repo"], app["version"], len(app["assets"]))
    except Exception as e:
        print("FAIL", app["repo"], e)

if not ok:
    raise SystemExit("لم يتم جلب أي تطبيق")
json.dump(apps, open("data.json", "w", encoding="utf-8"), ensure_ascii=False)
