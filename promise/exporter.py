import json
from pathlib import Path

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

def export_txt(results, username):
    path = OUTPUT_DIR / f"{username}.txt"
    with open(path, "w", encoding="utf-8") as f:
        for platform, found, url in results:
            f.write(f"{platform}: {'FOUND' if found else 'NOT FOUND'} - {url}\n")
    return path


def export_json(results, username):
    path = OUTPUT_DIR / f"{username}.json"
    data = [
        {"platform": p, "found": f, "url": u}
        for p, f, u in results
    ]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    return path
