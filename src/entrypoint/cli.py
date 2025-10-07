from adapters.inbound.cli import run_cli
from adapters.outbound.console_writer import ConsoleGreetingWriter
from config.settings import load_settings


def main() -> None:
    # Load settings (base + env overlay); not strictly required for demo
    _settings = load_settings()
    writer = ConsoleGreetingWriter()
    run_cli(writer)


if __name__ == "__main__":
    main()
