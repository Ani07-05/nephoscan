"""nephoscan command line: change-risk ranking and client-exposed secret detection."""

import typer

from nephoscan.public_env_cli import public_env
from nephoscan.risk_cli import risk_app

app = typer.Typer(
    name="nephoscan",
    help="Rank code changes by security risk and find secrets shipped to browsers.",
    add_completion=False,
    no_args_is_help=True,
)
app.add_typer(risk_app, name="risk")
app.command("public-env")(public_env)


def main() -> None:
    app()


if __name__ == "__main__":
    main()
