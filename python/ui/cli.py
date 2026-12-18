from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from utils.config import LEVEL_STYLES, SCENARIO_LABELS

console = Console()

def build_score_bar(score: int, width: int = 20, color: str = "yellow") -> Text:
    filled = int((score / 100) * width)
    empty = width - filled
    bar = Text()
    bar.append("█" * filled, style=color)
    bar.append("░" * empty, style="bright_black")
    return bar


def render_result(result: dict) -> None:
    score = result["score"]
    level = result["level"]
    reasons = result.get("reasons", [])
    brute_force = result.get("brute_force", {})

    color, label = LEVEL_STYLES.get(level, ("white", level.upper()))

    # Painel principal
    bar = build_score_bar(score, color=color)
    header = Text()
    header.append("Força: ")
    header.append_text(bar)
    header.append(f"  {score}/100  ")
    header.append(f"({label})", style=f"bold {color}")

    if brute_force:
        entropy = brute_force.get("entropy_bits", 0)
        charset = brute_force.get("charset_size", 0)
        header.append(f"\nEntropia: ", style="dim")
        header.append(f"{entropy} bits", style="bold cyan")
        header.append("  |  Alfabeto: ", style="dim")
        header.append(f"{charset} chars", style="bold cyan")

    console.print(
        Panel(
            header,
            title="[bold]PSA · Password Strength Analyzer[/bold]",
            title_align="left",
            border_style=color,
            box=box.ROUNDED,
            padding=(1, 2),
        )
    )

    # Tabela de cenários de Brute Force
    scenarios = brute_force.get("scenarios", {})
    if scenarios:
        table = Table(
            box=box.SIMPLE_HEAD,
            show_header=True,
            header_style="bold cyan",
            padding=(0, 2),
        )
        table.add_column("Cenário", style="white")
        table.add_column("Tempo estimado", style="bold")

        for key, data in scenarios.items():
            name = SCENARIO_LABELS.get(key, key)
            human_time = data.get("human", "—")
            table.add_row(name, human_time)

        console.print(table)

    # Pontos de atençao ou motivos
    if reasons:
        console.print("[bold yellow]Pontos de atenção: [/bold yellow]")
        for reason in reasons: console.print(f"  [yellow]•[/yellow] {reason}")
    else:
        console.print("[bold green]✔ Nenhum ponto fraco óbvio encontrado.[/bold green]")
