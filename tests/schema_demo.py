from pydantic import ValidationError

from schemas import UserRegister


def test_schema(label, data, expected_valid):

    try:
        user = UserRegister(**data)
        valid = True

    except ValidationError:
        valid = False

    assert valid == expected_valid, label

    print(f"{label}: PASSED")


test_schema(
    "Valid registration",
    {
        "name": "Neev",
        "email": "neev@example.com",
        "password": "StrongPassword123"
    },
    True
)


test_schema(
    "Invalid email",
    {
        "name": "Neev",
        "email": "invalid-email",
        "password": "StrongPassword123"
    },
    False
)


test_schema(
    "Short password",
    {
        "name": "Neev",
        "email": "neev@example.com",
        "password": "123"
    },
    False
)


test_schema(
    "Empty name",
    {
        "name": "",
        "email": "neev@example.com",
        "password": "StrongPassword123"
    },
    False
)


test_schema(
    "Whitespace-only name",
    {
        "name": "   ",
        "email": "neev@example.com",
        "password": "StrongPassword123"
    },
    False
)


user = UserRegister(
    name="  Neev  ",
    email="NEEV@EXAMPLE.COM",
    password="StrongPassword123"
)

assert user.email == "neev@example.com"
assert user.name == "Neev"

print("Email and name normalization: PASSED")

print("\nAll 6 schema tests passed!")