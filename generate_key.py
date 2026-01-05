from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import os

password = b"strong_password"   # demo password
salt = os.urandom(16)

kdf = PBKDF2HMAC(
    algorithm=hashes.SHA256(),
    length=32,        # ✅ 32 bytes = 256-bit AES key
    salt=salt,
    iterations=100000,
    backend=default_backend()
)

key = kdf.derive(password)

with open("secret.key", "wb") as f:
    f.write(key)

with open("salt.bin", "wb") as f:
    f.write(salt)

print("256-bit AES key generated successfully.")

