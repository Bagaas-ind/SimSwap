"""Command-line entry point for SimSwapLab."""

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from simswaplab import __version__
from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import Subscriber, VerificationPolicy

app = typer.Typer(
    name="simswap",
    help="Local-only SIM swap and account security simulation lab.",
    no_args_is_help=True,
)
console = Console()


@app.command()
def version() -> None:
    """Show the installed version."""
    console.print(f"SimSwapLab [bold green]v{__version__}[/bold green]")


@app.command()
def lab() -> None:
    """Run a harmless demonstration using fictional subscriber data."""
    subscriber = Subscriber(
        subscriber_id="SUB-DEMO-001",
        display_name="Demo Subscriber",
        phone_number="+00000000001",
        active_sim_id="SIM-A",
        identity_verified=True,
    )
    simulation = LocalSimSwapLab(subscriber)
    approved = simulation.request_sim_change(
        replacement_sim_id="SIM-B",
        policy=VerificationPolicy.STRONG,
        identity_check_passed=False,
    )

    table = Table(title="Local SIM Swap Scenario")
    table.add_column("Field", style="cyan")
    table.add_column("Result")
    table.add_row("Subscriber", subscriber.display_name)
    table.add_row("Phone", subscriber.phone_number)
    table.add_row("Verification policy", VerificationPolicy.STRONG.value)
    table.add_row("Replacement request", "Approved" if approved else "Rejected")
    table.add_row("Active SIM after scenario", simulation.subscriber.active_sim_id)
    console.print(Panel("SIMGuard-style defensive training scenario · synthetic data only"))
    console.print(table)
    console.print(f"Recorded local events: {len(simulation.events)}")


if __name__ == "__main__":
    app()
