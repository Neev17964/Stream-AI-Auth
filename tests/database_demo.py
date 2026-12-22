from uuid import uuid4

from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError

from database import SessionLocal
from models import User, OAuthAccount


test_email = f"test-{uuid4().hex}@example.com"
test_subject = uuid4().hex

with SessionLocal() as db:

    # All test records will be rolled back.
    transaction = db.begin()

    try:

        print("--- Test 1: Create User ---")

        user = User(
            name="Test User",
            email=test_email,
            password_hash=None
        )

        db.add(user)
        db.flush()

        assert user.id is not None
        assert user.is_active is True

        print("User created:", user.id)
        print("PASSED")


        print("\n--- Test 2: Retrieve User ---")

        retrieved_user = db.scalar(
            select(User).where(
                User.email == test_email
            )
        )

        assert retrieved_user.id == user.id

        print("Retrieved:", retrieved_user.name)
        print("PASSED")


        print("\n--- Test 3: Duplicate Email ---")

        try:
            with db.begin_nested():

                duplicate = User(
                    name="Duplicate User",
                    email=test_email
                )

                db.add(duplicate)
                db.flush()

        except IntegrityError:
            print("Duplicate email rejected.")
            print("PASSED")

        else:
            raise AssertionError(
                "Duplicate email was accepted"
            )


        print("\n--- Test 4: OAuth Relationship ---")

        oauth_account = OAuthAccount(
            user_id=user.id,
            provider="google",
            provider_user_id=test_subject
        )

        db.add(oauth_account)
        db.flush()

        assert oauth_account.user.id == user.id

        assert any(
            account.id == oauth_account.id
            for account in user.oauth_accounts
        )

        print("Provider:", oauth_account.provider)
        print("Linked user:", oauth_account.user.name)
        print("PASSED")


        print("\n--- Test 5: Duplicate OAuth Identity ---")

        try:
            with db.begin_nested():

                duplicate_oauth = OAuthAccount(
                    user_id=user.id,
                    provider="google",
                    provider_user_id=test_subject
                )

                db.add(duplicate_oauth)
                db.flush()

        except IntegrityError:
            print("Duplicate OAuth identity rejected.")
            print("PASSED")

        else:
            raise AssertionError(
                "Duplicate OAuth identity was accepted"
            )


        print("\n--- Test 6: Cascade Deletion ---")

        db.delete(user)
        db.flush()

        remaining = db.scalar(
            select(func.count())
            .select_from(OAuthAccount)
            .where(
                OAuthAccount.provider_user_id
                == test_subject
            )
        )

        assert remaining == 0

        print("Associated OAuth account deleted.")
        print("PASSED")

        print("\nAll 6 database tests passed!")

    finally:
        transaction.rollback()
        print("Test transaction rolled back.")