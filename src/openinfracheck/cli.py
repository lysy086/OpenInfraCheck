from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from openinfracheck.checks.host import host_check
from openinfracheck.checks.network import network_check
from openinfracheck.checks.security import security_check
from openinfracheck.reporting import build_report, render_json, render_markdown

app = typer.Typer(help="Read-only infrastructure diagnostics for Linux.")
console = Console()


@app.command()
def checks() -> None:
    """List the checks currently included in OpenInfraCheck."""
    table = Table("Check ID", "Description")
    table.add_row("host.inventory", "Operating system and resource inventory")
    table.add_row("network.basics", "Default route and listening TCP sockets")
    table.add_row("security.baseline", "Basic SSH and firewall configuration indicators")
    console.print(table)


@app.command()
def audit(
    format: str = typer.Option("terminal", "--format", "-f",
                               help="Output format: terminal, json, markdown."),
    output: Optional[Path] = typer.Option(None, "--output", "-o",
                                          help="Write report to this file."),
) -> None:
    """Run all available read-only checks."""
    results = [check().to_dict() for check in (host_check, network_check, security_check)]
    report = build_report(results)

    if format == "json":
        rendered = render_json(report)
    elif format == "markdown":
        rendered = render_markdown(report)
    elif format == "terminal":
        summary = report["summary"]
        console.print("\n[bold]OpenInfraCheck — infrastructure audit[/bold]")
        console.print(f"Checks: {summary['total']} | OK: {summary['OK']} | "
                      f"WARN: {summary['WARN']} | INFO: {summary['INFO']} | "
                      f"ERROR: {summary['ERROR']}\n")
        table = Table("Status", "Check", "Summary")
        for item in results:
            table.add_row(item["status"], item["title"], item["summary"])
        console.print(table)
        rendered = None
    else:
        raise typer.BadParameter("format must be terminal, json, or markdown")

    if rendered is not None:
        if output:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(rendered + "\n", encoding="utf-8")
            console.print(f"Report written to {output}")
        else:
            console.print(rendered)


if __name__ == "__main__":
    app()
