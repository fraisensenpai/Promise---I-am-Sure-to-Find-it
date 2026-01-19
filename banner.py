from rich.console import Console
from rich.panel import Panel

console = Console()

def show_banner():
    ascii_logo = """
    ▄▄▄▄▄▄▄
    ███▀▀███▄                      ▀▀
    ███▄▄███▀ ████▄ ▄███▄ ███▄███▄ ██  ▄█▀▀▀ ▄█▀█▄
    ███▀▀▀▀   ██ ▀▀ ██ ██ ██ ██ ██ ██  ▀███▄ ██▄█▀
    ███       ██    ▀███▀ ██ ██ ██ ██▄ ▄▄▄█▀ ▀█▄▄▄
    """

    console.print(ascii_logo, style="bold purple")
    console.print("        I am sure to find it.\n", style="italic")

    info = (
        "Promise OSINT v2\n\n"
        "Usage:\n"
        "  1. Enter username\n"
        "  2. Select scan mode\n"
        "  3. Watch results in real-time\n\n"
        "made with ♥ by FraisenSenpai"
    )

    console.print(Panel(info, border_style="purple"))
