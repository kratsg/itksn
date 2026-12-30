from __future__ import annotations

import typer
from construct import ConstructError, StreamError, TerminatedError

from itksn import __version__
from itksn.core import SerialNumberStruct

app = typer.Typer(context_settings={"help_option_names": ["-h", "--help"]})


@app.callback(invoke_without_command=True)
def main(
    version: bool = typer.Option(False, "--version", help="Print the current version."),
) -> None:
    """
    Manage top-level options
    """
    if version:
        typer.echo(__version__)
        raise typer.Exit()


@app.command()
def parse(serialnumber: str) -> None:
    """
    Parse the provided serial number.
    """
    try:
        parsed = SerialNumberStruct.parse(serialnumber.encode("utf-8"))
    except ConstructError as exc:
        if isinstance(exc, TerminatedError):
            reason = "unexpected trailing data"
        elif isinstance(exc, StreamError):
            reason = "incomplete serial number"
        else:
            # Keep the field path for e.g. an unknown component code.
            reason = str(exc)
        message = f"{serialnumber!r}: {reason}"
        raise typer.BadParameter(message, param_hint="SERIALNUMBER") from exc

    typer.echo(parsed)


# for generating documentation using mkdocs-click
typer_click_object = typer.main.get_command(app)

if __name__ == "__main__":
    typer.run(main)
