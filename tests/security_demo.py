import jwt
import json
import base64

from datetime import timedelta
from jwt.exceptions import InvalidTokenError

from security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
    SECRET_KEY,
    ALGORITHM
)

password = "Lucario@123"

hashed = hash_password(password)


# Test 1: Password hashing
assert hashed != password
assert hashed.startswith("$argon2id$")
print("Test 1 PASSED: Password securely hashed")


# Test 2: Correct password
assert verify_password(password, hashed)
print("Test 2 PASSED: Correct password accepted")


# Test 3: Incorrect password
assert not verify_password("WrongPassword", hashed)
print("Test 3 PASSED: Incorrect password rejected")


# Test 4: Random salts
second_hash = hash_password(password)

assert hashed != second_hash
assert verify_password(password, second_hash)
print("Test 4 PASSED: Random salts verified")


# Test 5: Missing password hash
assert not verify_password(password, None)
print("Test 5 PASSED: Missing hash rejected")


# Test 6: Invalid password hash
assert not verify_password(password, "invalid_hash")
print("Test 6 PASSED: Invalid hash rejected")

def assert_token_rejected(token, description):

    try:
        decode_access_token(token)

    except InvalidTokenError:
        print(f"PASSED: {description}")

    else:
        raise AssertionError(
            f"FAILED: {description}"
        )


# Test 7: JWT generation
token = create_access_token(user_id=101)

assert isinstance(token, str)
assert len(token.split(".")) == 3
print("Test 7 PASSED: JWT generated")


# Test 8: Valid token
payload = decode_access_token(token)

assert payload["sub"] == "101"
assert payload["type"] == "access"
print("Test 8 PASSED: Valid JWT decoded")


# Test 9: Expired token
expired_token = create_access_token(
    user_id=101,
    expires_delta=timedelta(seconds=-10)
)

assert_token_rejected(
    expired_token,
    "Test 9 - Expired token rejected"
)

# Test 10: Tampered payload

header, encoded_payload, signature = token.split(".")

tampered_payload = jwt.decode(
    token,
    options={"verify_signature": False}
)

tampered_payload["sub"] = "999"

new_payload = base64.urlsafe_b64encode(
    json.dumps(tampered_payload).encode()
).decode().rstrip("=")

tampered_token = (
    f"{header}.{new_payload}.{signature}"
)

assert_token_rejected(
    tampered_token,
    "Test 10 - Tampered token rejected"
)


# Test 11: Incorrect signing key

wrong_key_token = jwt.encode(
    payload,
    "wrong-secret-key-for-testing-only-123456",
    algorithm=ALGORITHM
)

assert_token_rejected(
    wrong_key_token,
    "Test 11 - Incorrect signature rejected"
)


# Test 12: Malformed token

assert_token_rejected(
    "invalid.jwt.token",
    "Test 12 - Malformed token rejected"
)

# Test 13: Missing required claim

missing_exp_payload = payload.copy()
missing_exp_payload.pop("exp")

missing_exp_token = jwt.encode(
    missing_exp_payload,
    SECRET_KEY,
    algorithm=ALGORITHM
)

assert_token_rejected(
    missing_exp_token,
    "Test 13 - Missing expiration rejected"
)


# Test 14: Incorrect token type

wrong_type_payload = payload.copy()
wrong_type_payload["type"] = "refresh"

wrong_type_token = jwt.encode(
    wrong_type_payload,
    SECRET_KEY,
    algorithm=ALGORITHM
)

assert_token_rejected(
    wrong_type_token,
    "Test 14 - Incorrect token type rejected"
)


# Test 15: Invalid user ID

invalid_sub_payload = payload.copy()
invalid_sub_payload["sub"] = "abc"

invalid_sub_token = jwt.encode(
    invalid_sub_payload,
    SECRET_KEY,
    algorithm=ALGORITHM
)

assert_token_rejected(
    invalid_sub_token,
    "Test 15 - Invalid user ID rejected"
)


print("\n" + "=" * 45)
print("ALL 15 SECURITY TESTS PASSED!")
print("=" * 45)