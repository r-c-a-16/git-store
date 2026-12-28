import json, os, urllib.request

TOKEN = os.environ.get("GITHUB_TOKEN")

def remaining():
    """عدد الطلبات المتبقية في هذه الساعة (هذا الطلب لا يُحسب)."""
    return api("rate_limit")["resources"]["core"]["remaining"]

def api(path):
    req = urllib.request.Request("https://api.github.com/" + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "git-store"})
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
