from rich.console import Console
from rich.panel import Panel


def f11():
    console = Console()
    message = "Це приклад оформлення консолі за допомогою Rich."
    console.print(Panel(message, title="Інформація", border_style="green"))
