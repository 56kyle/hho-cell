"""Command-line interface."""

import typer


app: typer.Typer = typer.Typer()


@app.command(name="hho-cell")
def main() -> None:
    """HHO Cell."""


if __name__ == "__main__":
    app()  # pragma: no cover
