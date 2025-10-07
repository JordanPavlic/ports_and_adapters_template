import argparse

from application.ports.greeting_writer import GreetingWriterPort
from application.use_cases.greet_user import greet_user
from domain.entities import User


def run_cli(writer: GreetingWriterPort) -> None:
    parser = argparse.ArgumentParser(prog="app", description="Simple greeting CLI")
    parser.add_argument("--name", default="World", help="Name to greet")
    args = parser.parse_args()

    user = User(name=args.name)
    message = greet_user(user)
    writer.write(message)
