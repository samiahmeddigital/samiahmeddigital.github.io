# Loads the service pages from content/services.json (edit that file, not this one).
import json, os
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_D = json.load(open(os.path.join(_ROOT, "content", "services.json"), encoding="utf8"))
MARKETS = _D["markets"]
GROUPS = [(g["name"], g["slugs"]) for g in _D["groups"]]
SVC = _D["services"]
BY = {s["slug"]: s for s in SVC}
HOME_MAP = _D["home_map"]
KW_MAP = _D["kw_map"]
