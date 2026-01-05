from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import os

# Load key
with open("secret.key", "rb") as f:
    key = f.read()

iv = os.urandom(16)

cipher = Cipher(
    algorithms.AES(key),
    modes.CBC(iv),
    backend=default_backend()
)

encryptor = cipher.encryptor()
padder = padding.PKCS7(128).padder()

with open("input.jpg", "rb") as f:
    image_data = f.read()

padded_data = padder.update(image_data) + padder.finalize()
encrypted_data = encryptor.update(padded_data) + encryptor.finalize()

with open("encrypted_image.bin", "wb") as f:
    f.write(iv + encrypted_data)

print("Image encrypted successfully.")
