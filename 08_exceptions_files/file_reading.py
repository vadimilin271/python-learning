#Лёгкая: Чтение целиком
#Прочитай notes.txt через read() и выведи содержимое.
#Затем выведи, сколько в нём символов (len), и сколько строк (через .split("\n") или .splitlines()).
with open("txt_file/notes.txt", "r", encoding="utf-8") as file:
    text = file.read()
print(text)
print(f"Сколько в нём символов: {len(text)}, и сколько строк: {len(text.split('\n'))}")
#Построчное чтение
#Переберёшь notes.txt циклом for line in file и выведи каждую строку с номером, без лишних пустых строк:
#1: Python is easy
#2: Backend is interesting
#...
#Подсказка: счётчик заведи сам, а лишние переносы убери через strip().
with open("txt_file/notes.txt", "r", encoding="utf-8") as file:
    count = 0
    for line in file:
        count+=1
        print(f"{count}: {line.strip()}")
#readline и readlines
#В первом with прочитай readline() три раза подряд и выведи результаты.
#Объясни в комментарии, почему каждый вызов выводит новую строку.
#Во втором with вызови readlines(). Выведи сам список, количество элементов и последний элемент.
#В комментарии объясни, почему в элементах списка виден \n.
with open("txt_file/notes.txt", "r", encoding="utf-8") as file:
    print(file.readline())
    print(file.readline())
    print(file.readline())
#readline() каждый вызов выводит новую строку потому что он смотрит на новую строку /n и останавливается и при повторном продолжает где остановился
with open("txt_file/notes.txt", "r", encoding="utf-8") as file:
    text = file.readlines()
    print(f"Список: {text}")
    count = 0
    for i in text:
        count += 1
    print(f"Количество элементов: {count}")
    print(f"Последний элемент: {text[-1]}")

#в элементах списка виден \n, виден потому что readlines() читает все, а для переброса на новую строку используется /n и поэтому он тоже это показывает
#Безопасное чтение
#Создай функцию read_file(filename), которая возвращает содержимое файла.
#Если файла нет, она выводит Файл <имя> не найден и возвращает None.
#Вызови для notes.txt и для missing.txt, результаты выведи. Используй try/except FileNotFoundError.
def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Файл {filename} не найден")
        return None
print(read_file("txt_file/notes.txt"))
print(read_file("missing.txt"))
#Файл в словарь
#Прочитай prices.txt и собери словарь {"apple": 80, "banana": 60, ...}.
#Каждую строку разбей через split(), цену преврати в int. Выведи:
#Сам словарь.
#Общую сумму цен.
#Самый дорогой товар (max() нельзя, только цикл).
my_dict = {}
with open("txt_file/prices.txt", "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split()
        name =' '.join(parts[:-1])
        price = int(parts[-1])
        my_dict[name] = price
print(f"Сам словарь: {my_dict}")
total = 0
max_price = 0
max_name = ""
for name, price in my_dict.items():
    total += price
    if max_price < price:
        max_price = price
        max_name = name
print(f"Общая сумма цен: {total}")
print(f"Самый дорогой товар: {max_name} : {max_price}")
#Список пользователей
#Прочитай users.txt и преврати в список словарей:
#[{"name": "Vadim", "age": 18, "city": "Cheboksary"}, ...]
#Затем выведи:
#Всех, кто старше 20 лет, в формате Alex (24), Moscow.
#Средний возраст.
#Множество всех городов (set).
#Потом проверь устойчивость: допиши в конец users.txt пустую строку и запусти ещё раз.
#Если программа упала, исправь её так, чтобы пустые строки пропускались (подсказка: пустая строка после strip() равна "", а continue ты знаешь).
user_dict = []
with open("txt_file/users.txt", "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip()
        if parts == "":
            continue
        name,age,city = parts.split(',')
        dict = {"name":name,"age": int(age),"city":city}
        user_dict.append(dict)
summ_age = 0
count = 0
city_set = set()
for  user in user_dict:
    if user['age'] > 20:
        print(f"{user['name']} ({user['age']}), {user['city']}")
    summ_age += user["age"]
    count += 1
    city_set.add(user['city'])
avg_age = summ_age/count
print(f'Средний возраст: {avg_age:.2f}')
print(f"Множество всех городов {city_set}")


