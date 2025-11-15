from dotenv import load_dotenv
import os
from cryptograph import encrypt, decrypt
from gen_password import generate_password
import pickle
import pprint

load_dotenv()
key = os.getenv("KEY")
TIME_DB = {}

def add(item: str):
    try:
        print("Нажмите следующие цифры для:")
        a = input("1.Сгенерировать надежный пароль \n2.Написать пароль самому\n")
        password = ''
        match a:
            case "1":
                b = int(input("Введите длину пароля (default=16): "))
                password += generate_password(b)
            case "2":
                b = input("Введите пароль(Пароль идет в бинарной шифровке, значит должен быть только из латинских букв): ")
                password += b
            case _:
                print("Неправильный ввод")

        with open("vault.bin", "ab") as file:
            item = encrypt(item)
            password = encrypt(password)
            data = {item: {"password": password}}
            pickle.dump(data, file)


        print("Успешно сохраненно")
    except Exception as e:
        raise ValueError(f"Ошибка: {e}")


def read_all_decrypted():
    try:
        with open("vault.bin", "rb") as file:
            while True:
                try:
                    data = pickle.load(file)
                    decrypted_data = {}
                    for k, v in data.items():
                        decrypted_key = decrypt(k)
                        decrypted_value = {kk: decrypt(vv) for kk, vv in v.items()}
                        decrypted_data[decrypted_key] = decrypted_value
                    pprint.pprint(decrypted_data)
                except EOFError:
                    break
    except Exception as e:
        print(f"Ошибка: {e}")


def clear_vault():
    with open("vault.bin", "wb") as file:
        print("Vault был очищен")

def get(item: str):
    try:
        with open("vault.bin", "rb") as file:
            while True:
                try:
                    data = pickle.load(file)
                    decrypted_data = {}
                    for k, v in data.items():
                        decrypted_key = decrypt(k)
                        decrypted_value = {kk: decrypt(vv) for kk, vv in v.items()}
                        decrypted_data[decrypted_key] = decrypted_value
                    if decrypted_key == item:
                        pprint.pprint(f"{decrypted_key}: {decrypted_value["password"]}")
                    else:
                        print("Не найденно такого запроса")
                except EOFError:
                    break
    except Exception as e:
        print(f"Ошибка: {e}")


def delete(item: str):
    try:
        all_data = []

        with open("vault.bin", "rb") as file:
            while True:
                try:
                    data = pickle.load(file)
                    all_data.append(data)
                except EOFError:
                    break

        filtered_data = []
        for data in all_data:
            new_data = {}
            for k, v in data.items():
                decrypted_key = decrypt(k)
                if decrypted_key != item:
                    new_data[k] = v
            if new_data:
                filtered_data.append(new_data)

        with open("vault.bin", "wb") as file:
            for data in filtered_data:
                pickle.dump(data, file)

        print(f"Элемент '{item}' успешно удалён")
    except Exception as e:
        print(f"Ошибка: {e}")


