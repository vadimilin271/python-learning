#math
#Радиус r = 5. Выведи площадь круга с двумя знаками (math.pi * r ** 2), корень из 144, ceil(4.2) и floor(4.8).
#Затем подключи sqrt отдельно через from math import sqrt и вызови без префикса.
#В комментарии объясни, чем отличается запись math.sqrt(144) от sqrt(144).
import math
r = 5
area_circle = math.pi * r ** 2
print(f'площадь круга: {area_circle:.2f}')
sqrt_144 = math.sqrt(144)
print(f'корень из 144: {sqrt_144:.2f}')
ceil_4_2 = math.ceil(4.2)
print(f'округление числа 4.2 (в большую сторону): {ceil_4_2:.2f}')
floor_4_8 = math.floor(4.8)
print(f'округление числа 4.8 (в меньшую сторону): {floor_4_8:.2f}')

#random
#Брось кубик пять раз в цикле (randint(1, 6)).
#Создай список фруктов и выведи случайный через choice.
#Перемешай список через shuffle, выведи до и после.
#Запиши result = random.shuffle(fruits), выведи result и в комментарии объясни, почему там None.
#Подумай, где ты уже видел такое поведение (подсказка: тема про return).
import random

for i in range(1,6):
    cube = random.randint(1, 6)
    print(f'{i}. Сторона Кубика:{cube}')

fruits = ['Яблоко','Банан','Виноград','Груша','Арбуз']
print(random.choice(fruits))

print('До:', fruits)
random.shuffle(fruits)
print('После:', fruits)

result = random.shuffle(fruits)
print(result)
#None выходит потому что метод .shuffle ничего не возрощает , а точней None и он работает сразу
#Я увидел это поведение где сравнивались print() и return и при повторном работе с функцией print() выходила None , ведь print() не возрощает данные

#datetime
#Выведи текущую дату и время в формате 06.12.2026 08:32.
#Выведи дату через 30 дней.
#Выведи, сколько дней осталось до Нового года (год бери из date.today().year + 1, не пиши вручную).
from datetime import datetime, date, timedelta
now = datetime.now()
print(f'текущая дата и время: {now.strftime("%d.%m.%Y %H:%M")}')

today = date.today()
print(f'дата через 30 дней: {today + timedelta(days=30)}')

delta = date(today.year + 1, 1, 1) - today
print(f'сколько дней осталось до Нового года: {delta.days} дней')

#Свой модуль
#Создай shop_utils.py с тремя функциями из прошлых тем: calculate_total(price, quantity, discount=0), get_grade(score), is_even(number). В самом верху модуля добавь print("Модуль shop_utils загружен").
#В modules.py подключи модуль тремя способами: import shop_utils, from shop_utils import get_grade, import shop_utils as su. Вызови по функции каждым способом.
#Запусти и посмотри, сколько раз появилась фраза «Модуль загружен». В комментарии объясни, почему.
#В shop_utils.py добавь внизу тестовые вызовы функций с print. Запусти modules.py и убедись, что тесты мешают.
#Оберни их в if __name__ == "__main__": и проверь ещё раз. Затем запусти сам shop_utils.py: тесты должны выполниться.
from moduls import shop_utils
print(shop_utils.calculate_total(1900,2))

from moduls.shop_utils import  get_grade
score=[95, 80, 65, 30, 120]
for num in score:
    print(get_grade(num))

from moduls import shop_utils as su
my_list = [1, 4, 7, 10, 15]
for i in my_list:
    print(f"Число {i} чётное: {su.is_even(i)}")
#фраза «Модуль загружен» поаявился 1 раз, и скорее всего потому что пайтон смотрить файл и берет от туда все по 1 разу , а функции уже как готовые инструменты

#Генератор паролей
#Создай модуль password_tools.py с тремя функциями. Пиши и проверяй их по одной, и только потом переходи к следующей:
#generate_password(length=8) возвращает строку нужной длины из string.ascii_letters + string.digits. Собирай в цикле через random.choice.
#check_password(password) возвращает True, если пароль не короче 8 символов и содержит хотя бы одну цифру и хотя бы одну букву. Подсказка: у символа есть методы isdigit() и isalpha(), перебирай пароль циклом.
#log_event(message) дописывает в passwords_log.txt строку вида [06.12.2026 08:32] Сгенерирован пароль длиной 8. Сам пароль в лог не пиши, а в комментарии объясни почему (подсказка: что будет, если файл попадёт не в те руки).
#Внизу модуля в if __name__ == "__main__": сделай быстрый тест функций. В modules.py подключи модуль, сгенерируй в цикле пять паролей длиной 4, 6, 8, 12, 16, для каждого выведи пароль и результат check_password, а событие записывай в лог.
from moduls import password_tools
lengths = [4,6,8,12,16]
for length in lengths:
    password = password_tools.generate_password(length)
    is_ok = password_tools.check_password(password)
    print(f'Пароль: {password}')
    print(f'Надежный пароль: {is_ok}')
    password_tools.log_event(f'Сгенерирован пароль длиной {length}, проверка: {is_ok}')
#seed
#Вызови random.seed(1), затем три раза random.randint(1, 100).
#Повтори то же ещё раз и сравни результаты.
#Объясни в комментарии, что делает seed и зачем это нужно (подсказка: тесты и повторяемость).
random.seed(1)
for i in range(3):
    print(random.randint(1, 100))
random.seed(1)
for i in range(3):
    print(random.randint(1, 100))
#1 и 2 результат полностью индетичны, хотя исползовался рандом
#seed дает начальные значение и при повторном вызове будет одни и теже данные и нужно для тестов и проверок данных

