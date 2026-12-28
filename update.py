"""يقرأ apps.json ويكتب data.json بآخر إصدار لكل تطبيق."""
import json, os, re, time
from common import api, remaining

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
RESERVE = 100   # طلبات نتركها دون استعمال
REFRESH = 150   # عدد التطبيقات القديمة التي تُحدَّث في كل تشغيل
INSTALLER = re.compile(r"\.(apk|exe|msi|msix|msixbundle|dmg|pkg|appimage|deb|rpm|flatpak|zip|7z|tar\.gz|tar\.xz|tgz)$", re.I)
KEEP = ("stars", "version", "date", "license", "assets", "checked")

# نسخة التشغيل السابق: لا نعيد جلب كل شيء في كل مرة
old = {}
if os.path.exists("data.json"):
    old = {a["repo"].lower(): a for a in json.load(open("data.json", encoding="utf-8"))}
for app in apps:
    previous = old.get(app["repo"].lower(), {})
    app.update({k: previous[k] for k in KEEP if k in previous})

# الجديد أولاً، ثم الأقدم تحديثاً
queue = sorted(apps, key=lambda a: a.get("checked", 0))
new = sum(1 for a in apps if not a.get("checked"))
budget = max(0, remaining() - RESERVE) // 2
done = 0
for app in queue[:min(budget, new + REFRESH)]:
    try:
        repo = api("repos/" + app["repo"])
        app.update(stars=repo["stargazers_count"], license=(repo.get("license") or {}).get("spdx_id"),
                   checked=int(time.time()))
        rel = api("repos/" + app["repo"] + "/releases/latest")
        app.update(version=rel["tag_name"], date=rel["published_at"],
                   assets=[{"name": a["name"], "size": a["size"], "count": a["download_count"],
                            "url": a["browser_download_url"],
                            "sha256": a["digest"][7:] if (a.get("digest") or "").startswith("sha256:") else ""}
                           for a in rel["assets"] if INSTALLER.search(a["name"])])
        done += 1
    except Exception as e:
        print("FAIL", app["repo"], e)
        if getattr(e, "code", None) in (403, 429):
            break  # وصلنا إلى الحد، نكمل في التشغيل القادم

print("حُدِّث:", done, "من", len(apps))
json.dump(apps, open("data.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
