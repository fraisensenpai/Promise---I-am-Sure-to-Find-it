# main.py

import argparse
import asyncio
from rich import print
from rich.table import Table

from promise.username import search_username
from promise.exporter import export_txt, export_json


def banner():
    print("""
                                               
▄▄▄▄▄▄▄                                        
███▀▀███▄                      ▀▀              
███▄▄███▀ ████▄ ▄███▄ ███▄███▄ ██  ▄█▀▀▀ ▄█▀█▄ 
███▀▀▀▀   ██ ▀▀ ██ ██ ██ ██ ██ ██  ▀███▄ ██▄█▀ 
███       ██    ▀███▀ ██ ██ ██ ██▄ ▄▄▄█▀ ▀█▄▄▄ 
                                               
                                               """)
    
   

    print("Made with [bold red]❤[/bold red] [white] by[/white] [bold cyan]FraisenSenpai[/bold cyan]\n")
    print("[bold green][+][/bold green] Promise OSINT Tool Initialized")
    print("[bold green][+][/bold green] Mode: Username Enumeration")
    print("[bold green][+][/bold green] Status: Ready\n")


def run_username(username, export):
    print(f"[bold yellow][*][/bold yellow] Target username set: [cyan]{username}[/cyan]")
    print("[bold yellow][*][/bold yellow] Scanning platforms...\n")

    results = asyncio.run(search_username(username))

    table = Table(title=f"[+] Username Search Results: {username}")
    table.add_column("Platform", style="cyan", no_wrap=True)
    table.add_column("Found", style="green")
    table.add_column("URL", style="magenta")

    for platform, found, url in results:
        status = "[green]YES[/green]" if found else "[red]NO[/red]"
        table.add_row(platform, status, url)

    print(table)

    if export:
        export_txt(results, username)
        export_json(results, username)
        print("\n[bold green][+][/bold green] Results successfully exported to [cyan]output/[/cyan]")


def main():
    banner()

    parser = argparse.ArgumentParser(description="Promise OSINT Tool")
    parser.add_argument("-u", "--username", help="Username to search")
    parser.add_argument("--export", action="store_true", help="Export results (TXT & JSON)")

    args = parser.parse_args()

    if args.username:
        run_username(args.username, args.export)
    else:
        print("[bold red][-][/bold red] No search type selected. Use --username")


if __name__ == "__main__":
    main()
