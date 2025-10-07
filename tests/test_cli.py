import sys

from adapters.inbound.cli import run_cli


class FakeWriter:
    def __init__(self) -> None:
        self.messages: list[str] = []

    def write(self, message: str) -> None:
        self.messages.append(message)


def test_run_cli_uses_name(mocker):
    writer = FakeWriter()
    argv = ["app", "--name", "Jordan"]
    mocker.patch.object(sys, "argv", argv)

    run_cli(writer)

    assert writer.messages and writer.messages[0] == "Hello, Jordan!"
