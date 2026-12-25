import json, sys, collections
from pathlib import Path

labels_dir = Path(sys.argv[1])  # e.g. D:\xbd\train\labels
counts = collections.defaultdict(collections.Counter)
bad = 0
for f in labels_dir.glob("*_post_disaster.json"):
    try:
        data = json.loads(f.read_text())
        event = f.name.split("_")[0]
        for b in data["features"]["xy"]:
            counts[event][b["properties"].get("subtype", "none")] += 1
    except Exception:
        bad += 1

classes = ["no-damage", "minor-damage", "major-damage", "destroyed", "un-classified"]
print("event".ljust(28), *[c[:12].rjust(13) for c in classes])
for event, c in sorted(counts.items()):
    print(event.ljust(28), *[str(c[k]).rjust(13) for k in classes])
print("unreadable files:", bad)