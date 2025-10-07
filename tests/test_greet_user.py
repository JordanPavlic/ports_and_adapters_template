from application.use_cases.greet_user import greet_user
from domain.entities import User


def test_greet_user_works():
    assert greet_user(User(name="Jordan")) == "Hello, Jordan!"
