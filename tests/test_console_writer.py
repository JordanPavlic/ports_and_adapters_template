from adapters.outbound.console_writer import ConsoleGreetingWriter


def test_console_writer_prints(capsys):
    w = ConsoleGreetingWriter()
    w.write("Hello")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello"
