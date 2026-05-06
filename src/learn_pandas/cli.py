"""CLI interface for learn-pandas trainer."""

from __future__ import annotations

from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from learn_pandas import progress, runner

app = typer.Typer(
    name="learn-pandas",
    help="Interactive data engineering trainer - learn pandas, duckdb, and delta tables.",
    no_args_is_help=False,
)
console = Console()

MODULE_NAMES = {
    1: "Pandas Basics",
    2: "Joins, Transforms & Aggregations",
    3: "Advanced Pandas",
    4: "I/O & File Formats",
    5: "DuckDB Intro",
    6: "Delta Tables",
}

NOTEBOOK_PATHS = {
    1: "notebooks/01_pandas_basics.ipynb",
    2: "notebooks/02_transforms_joins.ipynb",
    3: "notebooks/03_advanced_pandas.ipynb",
    4: "notebooks/04_io_formats.ipynb",
    5: "notebooks/05_duckdb_intro.ipynb",
    6: "notebooks/06_delta_tables.ipynb",
}


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context) -> None:
    """Show the main menu when no subcommand is given."""
    if ctx.invoked_subcommand is not None:
        return

    console.print()
    console.print(
        Panel.fit(
            "[bold cyan]Learn Pandas[/] - Interactive Data Engineering Trainer\n\n"
            "Commands:\n"
            "  [green]learn-pandas list[/]              List all exercises\n"
            "  [green]learn-pandas learn [MODULE][/]    Show notebook path for a module\n"
            "  [green]learn-pandas run [ID][/]          Run an exercise (e.g. 1.1)\n"
            "  [green]learn-pandas validate [ID][/]     Validate your solution\n"
            "  [green]learn-pandas progress[/]          View your progress dashboard\n"
            "  [green]learn-pandas hint [ID][/]         Get a hint for an exercise\n"
            "  [green]learn-pandas reset[/]             Reset all progress",
            title="Welcome!",
            border_style="cyan",
        )
    )


@app.command()
def list(module: Optional[int] = typer.Argument(None, help="Module number (1-5)")) -> None:
    """List all exercises, optionally filtered by module."""
    prog = progress.get_all()

    table = Table(title="Exercises", show_lines=True)
    table.add_column("ID", style="bold", width=6)
    table.add_column("Module", width=25)
    table.add_column("Title", width=30)
    table.add_column("Type", width=8)
    table.add_column("Status", width=10)

    exercises = runner.EXERCISES
    if module:
        exercises = runner.get_module_exercises(module)

    for ex in exercises:
        status_entry = prog.get(ex.id, {})
        status = status_entry.get("status", "pending")
        status_style = {
            "passed": "[green]passed[/]",
            "failed": "[red]failed[/]",
            "pending": "[dim]pending[/]",
        }.get(status, status)

        module_name = MODULE_NAMES.get(int(ex.id.split(".")[0]), ex.module)
        table.add_row(ex.id, module_name, ex.title, ex.validation_type, status_style)

    console.print(table)


@app.command()
def learn(module: int = typer.Argument(..., help="Module number (1-6)")) -> None:
    """Show the notebook path for a learning module."""
    if module not in NOTEBOOK_PATHS:
        console.print(f"[red]Invalid module number: {module}. Use 1-6.[/]")
        raise typer.Exit(1)

    path = NOTEBOOK_PATHS[module]
    name = MODULE_NAMES[module]
    console.print(f"\n[bold cyan]Module {module}: {name}[/]")
    console.print(f"\nOpen this notebook to learn the concepts:")
    console.print(f"  [green]{path}[/]")
    console.print(f"\nRun with: [dim]jupyter notebook {path}[/]\n")


@app.command()
def run(exercise_id: str = typer.Argument(..., help="Exercise ID (e.g. 1.1)")) -> None:
    """Run an exercise script."""
    ex = runner.get_exercise(exercise_id)
    if not ex:
        console.print(f"[red]Exercise {exercise_id} not found.[/]")
        raise typer.Exit(1)

    console.print(f"\n[bold]Running exercise {ex.id}: {ex.title}[/]")
    console.print(f"[dim]{ex.description}[/]\n")

    success = runner.run_exercise(ex)
    if success:
        console.print("[green]Script executed successfully.[/]")
        console.print(f"Now validate with: [cyan]learn-pandas validate {ex.id}[/]\n")
    else:
        console.print("[red]Script failed. Check the errors above.[/]\n")


@app.command()
def validate(exercise_id: str = typer.Argument(..., help="Exercise ID (e.g. 1.1)")) -> None:
    """Validate an exercise solution."""
    ex = runner.get_exercise(exercise_id)
    if not ex:
        console.print(f"[red]Exercise {exercise_id} not found.[/]")
        raise typer.Exit(1)

    console.print(f"\n[bold]Validating exercise {ex.id}: {ex.title}[/]\n")

    result = runner.validate_exercise(ex)
    progress.mark(ex.id, result.passed)

    if result.passed:
        console.print(f"[bold green]PASSED[/] - {result.message}")
    else:
        console.print(f"[bold red]FAILED[/] - {result.message}")

    for detail in result.details:
        console.print(f"  {detail}")
    console.print()


@app.command()
def hint(exercise_id: str = typer.Argument(..., help="Exercise ID (e.g. 1.1)")) -> None:
    """Get a hint for an exercise."""
    ex = runner.get_exercise(exercise_id)
    if not ex:
        console.print(f"[red]Exercise {exercise_id} not found.[/]")
        raise typer.Exit(1)

    console.print(f"\n[bold cyan]Hint for {ex.id}: {ex.title}[/]\n")
    if ex.hints:
        for i, h in enumerate(ex.hints, 1):
            console.print(f"  {i}. {h}")
    else:
        console.print("  No hints available for this exercise.")
    console.print()


@app.command(name="progress")
def show_progress() -> None:
    """View your progress dashboard."""
    prog = progress.get_all()

    console.print("\n[bold cyan]Progress Dashboard[/]\n")

    for mod_num, mod_name in MODULE_NAMES.items():
        exercises = runner.get_module_exercises(mod_num)
        passed = sum(1 for ex in exercises if prog.get(ex.id, {}).get("status") == "passed")
        total = len(exercises)
        pct = (passed / total * 100) if total > 0 else 0

        bar_filled = int(pct / 5)  # 20 chars total
        bar = "[green]" + "█" * bar_filled + "[/]" + "[dim]░[/]" * (20 - bar_filled)

        console.print(f"  Module {mod_num}: {mod_name}")
        console.print(f"    {bar} {passed}/{total} ({pct:.0f}%)")

        for ex in exercises:
            status = prog.get(ex.id, {}).get("status", "pending")
            icon = {"passed": "[green]✓[/]", "failed": "[red]✗[/]", "pending": "[dim]○[/]"}
            console.print(f"      {icon.get(status, '○')} {ex.id} {ex.title}")
        console.print()

    # Overall
    all_exercises = runner.EXERCISES
    total_passed = sum(1 for ex in all_exercises if prog.get(ex.id, {}).get("status") == "passed")
    total = len(all_exercises)
    console.print(f"  [bold]Overall: {total_passed}/{total} exercises completed[/]\n")


@app.command()
def reset() -> None:
    """Reset all progress."""
    confirm = typer.confirm("Are you sure you want to reset all progress?")
    if confirm:
        progress.reset()
        console.print("[green]Progress reset successfully.[/]")
    else:
        console.print("[dim]Cancelled.[/]")


if __name__ == "__main__":
    app()
