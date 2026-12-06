"""Command-line interface for the Hsinchu temperature package."""

import click

from hsinchu_temperature.hsinchu_temperature import hello_world


@click.command()
@click.option("--message", prompt="message", help="Type a message to say")
@click.version_option()
def hsinchu_temperature_cli(message):
    """Example script. This function is referenced in setup.cfg"""
    click.echo(hello_world(message))
