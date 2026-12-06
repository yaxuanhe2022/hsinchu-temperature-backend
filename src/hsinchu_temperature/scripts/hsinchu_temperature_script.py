"""Command-line interface for the Hsinchu temperature package."""

import json

import click

from hsinchu_temperature.analysis import analyze_november
from hsinchu_temperature.hsinchu_temperature import hello_world


@click.command()
@click.option("--message", help="Type a message to say")
@click.option(
    "--csv",
    "csv_file",
    type=click.File("r", encoding="utf-8-sig"),
    help="Path to a November temperature CSV file.",
)
@click.version_option()
def hsinchu_temperature_cli(message, csv_file):
    """Analyze November temperature trends in Hsinchu."""
    if csv_file is not None:
        try:
            results = analyze_november(csv_file)
        except ValueError as error:
            raise click.ClickException(str(error)) from error

        click.echo(json.dumps(results, indent=2))
    else:
        click.echo(hello_world(message))
