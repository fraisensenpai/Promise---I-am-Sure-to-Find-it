from banner import show_banner
from scanners.username_scan import username_scan
from scanners.email_scan import email_scan
from rich.console import Console
from rich.rule import Rule

console = Console()

def main():
    show_banner()

    console.print("[1] Username Scan")
    console.print("[2] Email Scan\n")

    scan_type = console.input("Select scan type > ")

    if scan_type == "1":
        target = console.input("Username > ")

        console.print(Rule("Scan Mode", style="purple"))
        console.print("[1] Basic Scan   (fast)")
        console.print("[2] Detailed Scan   (maximum accuracy)\n")

        mode = console.input("Select mode > ")
        console.print()

        checked, found = username_scan(target, mode)

    elif scan_type == "2":
        target = console.input("Email > ")
        console.print()
        checked, found = email_scan(target)

    else:
        console.print("Invalid selection", style="red")
        return

    console.print(Rule("Scan Complete", style="purple"))
    console.print(f"Platforms checked: {checked}")
    console.print(f"Found: {found}")
    console.print("\nPromise OSINT v2 finished successfully.", style="bold green")

if __name__ == "__main__":
    main()
