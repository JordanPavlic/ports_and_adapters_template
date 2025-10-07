from application.ports.greeting_writer import GreetingWriterPort


class ConsoleGreetingWriter(GreetingWriterPort):
    def write(self, message: str) -> None:
        print(message)
