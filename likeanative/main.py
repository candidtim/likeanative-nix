import click

from .app import CorrectorApp
from .corrector import Corrector


@click.command()
@click.option(
    "--lang",
    default="English",
    help="Target language",
    show_default=True,
)
@click.option(
    "--api-key",
    required=True,
    envvar="OPENAI_API_KEY",
    help="OpenAI API key",
)
@click.option(
    "--base-url",
    envvar="OPENAI_BASE_URL",
    help="OpenAI API base URL",
)
@click.option(
    "--model",
    default="gpt-5.4-mini",
    help="Model name",
)
def main(lang: str, api_key: str, base_url: str, model: str):
    corrector = Corrector(lang, api_key, base_url, model)
    app = CorrectorApp(corrector)
    app.run()
