from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.rule import Rule

console = Console()


def banner():
    # ASCII ART (sol hizalı, aynı kolon)
    console.print("""
[bold magenta]
    ▄▄▄▄▄▄▄                                        
    ███▀▀███▄                      ▀▀              
    ███▄▄███▀ ████▄ ▄███▄ ███▄███▄ ██  ▄█▀▀▀ ▄█▀█▄ 
    ███▀▀▀▀   ██ ▀▀ ██ ██ ██ ██ ██ ██  ▀███▄ ██▄█▀ 
    ███       ██    ▀███▀ ██ ██ ██ ██▄ ▄▄▄█▀ ▀█▄▄▄ 

                  I am sure to find it.
[/bold magenta]
""")

    banner_text = Text.assemble(
        Text("Promise OSINT v2\n\n", style="bold magenta"),
        Text(
            "Usage:\n"
            "  1. Enter username\n"
            "  2. Select scan mode\n"
            "  3. Watch results in real-time\n\n",
            style="bright_black"
        ),
        Text("made with ♥ by FraisenSenpai", style="bright_black")
    )

    console.print(
        Panel(
            banner_text,
            border_style="magenta",
            expand=False
        )
    )


def choose_mode():
    console.print(Rule("[bold]Scan Mode[/bold]"))

    console.print("[1] Basic Scan   [dim](fast)[/dim]")
    console.print("[2] Detailed Scan   [dim](maximum accuracy)[/dim]")

    choice = console.input("\nSelect mode > ")
    return "detailed" if choice == "2" else "basic"


def checking(platform_name):
    console.print(f"\n[magenta][*][/magenta] Checking {platform_name}...")


def show_result(result):
    platform = result["platform"]

    if result["found"]:
        console.print(
            f"[green][✔][/green] {platform} "
            f"[dim]status:[/dim] [bold green]OK[/bold green]\n"
            f"    ↳ {result['url']}"
        )
    else:
        console.print(
            f"[red][✘][/red] {platform} "
            f"[dim]status:[/dim] [bold red]NOT FOUND[/bold red]"
        )


def summary(found_count, total):
    console.print(Rule("[bold]Scan Complete[/bold]"))
    console.print(
        f"[magenta]Platforms checked:[/magenta] {total}\n"
        f"[green]Found:[/green] {found_count}\n"
        f"[dim]Promise OSINT v2 finished successfully.[/dim]"
    )
