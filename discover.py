"""يبحث في GitHub عن تطبيقات جديدة لها ملفات تثبيت، ويصنفها في found.json."""
import json, os, re, time, urllib.parse
from common import api, remaining

MAX_TOTAL = 1000  # سقف أمان حتى لا يثقل الموقع على الزوار
PER_RUN = 60      # أقصى عدد مشاريع تُفحص في كل تشغيل
ADD_PER_RUN = 15  # أقصى عدد تطبيقات تُضاف في كل تشغيل
RESERVE = 300     # لا يبدأ البحث إذا كانت الطلبات المتبقية أقل من هذا
TOPICS = {
    "أدوات": ["utility", "file-sharing"],
    "برمجة": ["developer-tools", "code-editor"],
    "وسائط": ["video", "music-player"],
    "أمان": ["password-manager", "privacy"],
    "إنتاجية": ["productivity", "note-taking"],
    "تعليم": ["education"],
    "ألعاب": ["game"],
}

def load(path, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def platform_of(name):
    n = name.lower()
    for pattern, platform in ((r"\.apk$", "android"), (r"\.(dmg|pkg)$", "mac"),
                              (r"\.(exe|msi|msixbundle|msix)$", "windows"),
                              (r"\.(appimage|deb|rpm|flatpak)$", "linux")):
        if re.search(pattern, n):
            return platform

def main():
    curated = load("apps.json", [])
    found = load("found.json", [])
    state = load("state.json", {"run": 0, "skipped": []})
    blocked = {r.lower() for r in load("blocked.json", [])}
    found = [a for a in found if a["repo"].lower() not in blocked]
    seen = {a["repo"].lower() for a in curated + found} | blocked | set(state["skipped"])

    left = remaining()
    if left < RESERVE:
        print("الطلبات المتبقية قليلة، ننتظر التشغيل القادم:", left)
        return

    queues = []
    for cat, topics in TOPICS.items():
        topic = topics[state["run"] % len(topics)]
        page = state["run"] // len(topics) % 10 + 1
        q = urllib.parse.quote(f"topic:{topic} stars:>1000 archived:false fork:false")
        try:
            items = api(f"search/repositories?q={q}&sort=stars&per_page=20&page={page}")["items"]
            queues.append((cat, [r for r in items if r["full_name"].lower() not in seen]))
        except Exception as e:
            print("SEARCH FAIL", topic, e)
        time.sleep(3)

    checked = 0
    start = len(found)
    while any(q for _, q in queues) and checked < PER_RUN and len(found) < MAX_TOTAL and len(found) - start < ADD_PER_RUN:
        for cat, q in queues:  # دور لكل تصنيف
            if not q or checked >= PER_RUN or len(found) >= MAX_TOTAL or len(found) - start >= ADD_PER_RUN:
                continue
            repo = q.pop(0)
            key = repo["full_name"].lower()
            if key in seen:
                continue
            seen.add(key)
            checked += 1
            try:
                assets = api(f"repos/{repo['full_name']}/releases/latest")["assets"]
            except Exception as e:
                if getattr(e, "code", None) == 404:
                    state["skipped"].append(key)
                continue
            platforms = sorted({platform_of(a["name"]) for a in assets} - {None})
            if not platforms:
                state["skipped"].append(key)
                continue
            found.append({"repo": repo["full_name"], "name": repo["name"], "cat": cat,
                          "desc": repo["description"] or "", "platforms": platforms, "auto": True,
                          "added": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
            print("NEW", repo["full_name"], cat, platforms)

    state["run"] += 1
    state["skipped"] = state["skipped"][-3000:]
    for path, value in (("found.json", found), ("state.json", state)):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(value, f, ensure_ascii=False, indent=1)
    print("المكتشفة:", len(found), "| فُحص الآن:", checked)

if __name__ == "__main__":
    main()
