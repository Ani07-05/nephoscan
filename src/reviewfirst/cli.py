"""reviewfirst command line: change-risk ranking and client-exposed secret detection."""

import typer

from reviewfirst.public_env_cli import public_env
from reviewfirst.risk_cli import risk_app

app = typer.Typer(
    name="reviewfirst",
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
