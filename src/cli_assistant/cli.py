import asyncio

import click

from cli_assistant.core.assistant import Assistant
from cli_assistant.services.litellm_provider import LiteLLMProvider


@click.command()
@click.argument("message", required=False)
@click.option("--model", default="gpt-4o-mini", help="Model to use")
def main(message: str | None, model: str) -> None:
    llm_provider = LiteLLMProvider(model=model)
    assistant = Assistant(provider=llm_provider)

    if message:
        response = asyncio.run(assistant.ask(message))
        click.echo(response.content)
    else:
        click.echo("CLI AI Assistant. Type a message or /quit to exit.")
        while True:
            msg = click.prompt("You")
            if msg.strip().lower() in ("/quit", "/exit", "/q"):
                break
            response = asyncio.run(assistant.ask(msg))
            click.echo(f"Assistant: {response.content}")
