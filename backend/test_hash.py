from app.auth.hashing import hash_password, verify_password

password = "finagent123"

hashed = hash_password(password)

print("Hashed:", hashed)

print(
    verify_password(
        password,
        hashed,
    )
)