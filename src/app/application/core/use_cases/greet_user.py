from domain.entities import User


def greet_user(user: User) -> str:
    return f"Hello, {user.name}!"
