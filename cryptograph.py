from cryptography.fernet import Fernet
from dotenv import load_dotenv
import os


load_dotenv()
key = os.getenv("KEY")
key = Fernet(key)


# Шифровка
def encrypt(item) -> bytes:
    return key.encrypt(item.encode("utf-8"))

# Дешифровка
def decrypt(item) -> str:
    return key.decrypt(item).decode("utf-8")

