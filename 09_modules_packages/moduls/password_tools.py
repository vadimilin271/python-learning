#generate_password(length=8) возвращает строку нужной длины из string.ascii_letters + string.digits.
#Собирай в цикле через random.choice.
import string
import random

def generate_password(length=8):
    line = string.ascii_letters + string.digits
    password = ''
    for num in range(length):
        password = password + random.choice(line)

    return password

#check_password(password) возвращает True, если пароль не короче 8 символов и содержит хотя бы одну цифру и хотя бы одну букву.
#Подсказка: у символа есть методы isdigit() и isalpha(), перебирай пароль циклом.
def check_password(password):
    has_digit = False
    has_letter = False
    if len(password) < 8:
        return False
    for word in password:
        if word.isdigit():
            has_digit = True
        if word.isalpha():
            has_letter = True
    return has_digit and has_letter

#log_event(message) дописывает в passwords_log.txt строку вида [06.12.2026 08:32] Сгенерирован пароль длиной 8.
#Сам пароль в лог не пиши, а в комментарии объясни почему (подсказка: что будет, если файл попадёт не в те руки).
from datetime import datetime
def log_event(message):
    now = datetime.now()
    with open('passwords_log.txt','a',encoding='utf-8') as file:
        file.write(f'[{now.strftime("%d.%m.%Y %H:%M")}] {message}\n')
#потому что , обычный txt файл это просто блокнот и его можно открыть и полсмотреть данные и те же саме пароли
if __name__ == "__main__":
    p = generate_password(8)
    print(p, check_password(p))
    log_event(f"Сгенерирован пароль длиной {len(p)}.")
