import requests
from rich.console import Console
from time import sleep
from scanners.platforms import USERNAME_PLATFORMS

console = Console()

def username_scan(username, mode):
    found = 0

    for platform, data in USERNAME_PLATFORMS.items():
        url = data["url"].format(target=username)

        console.print(f"[*] Checking {platform}...", style="yellow")
        sleep(0.8 if mode == "1" else 1.5)

        try:
            r = requests.get(url, timeout=10, headers={
                "User-Agent": "PromiseOSINT"
            })

            if data["method"] == "status":
                exists = r.status_code == 200
            else:
                exists = username.lower() in r.text.lower()

            if exists:
                console.print(f"[✔] {platform} status: OK", style="green")
                console.print(f"    ↳ {url}\n")
                found += 1
            else:
                console.print(f"[✘] {platform} status: NOT FOUND", style="red\n")

        except Exception as e:
            console.print(f"[!] {platform} error: {e}", style="red")

    return len(USERNAME_PLATFORMS), found
