from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

# Load key
with open("secret.key", "rb") as f:
    key = f.read()

with open("encrypted_image.bin", "rb") as f:
    data = f.read()

iv = data[:16]
encrypted_data = data[16:]

cipher = Cipher(
    algorithms.AES(key),
    modes.CBC(iv),
    backend=default_backend()
)

decryptor = cipher.decryptor()
unpadder = padding.PKCS7(128).unpadder()

decrypted_padded = decryptor.update(encrypted_data) + decryptor.finalize()
decrypted_data = unpadder.update(decrypted_padded) + unpadder.finalize()

with open("decrypted.jpg", "wb") as f:
    f.write(decrypted_data)

print("Image decrypted successfully.")
