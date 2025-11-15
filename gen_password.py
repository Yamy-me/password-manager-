from string import digits, ascii_letters, ascii_uppercase, ascii_lowercase
import random

# Генерация паролей
def generate_password(lenght=16):
    symbols = "!@#$%^&*()-_=+"
    all_char = digits + ascii_lowercase + ascii_letters + ascii_uppercase + symbols

    password = "".join(random.choice(all_char) for _ in range(lenght))
    return password

