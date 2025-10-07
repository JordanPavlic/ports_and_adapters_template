from typing import Protocol


class GreetingWriterPort(Protocol):
    def write(self, message: str) -> None:  # pragma: no cover - interface only
        ...
