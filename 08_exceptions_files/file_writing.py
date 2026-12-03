#Лёгкая: Создание файла
#Создай hello.txt и запиши в него три строки через write():
#Привет, файл!
#Я учу Python
#Это третья строка
#Затем открой файл на чтение и выведи содержимое, чтобы убедиться, что запись прошла.
with open("txt_file/hello.txt",'w',encoding='utf-8') as file:
    file.write('Привет, файл!\nЯ учу Python\nЭто третья строка\n')
with open("txt_file/hello.txt",'r',encoding='utf-8') as file:
    print(file.read())
#Перезапись
#Открой test.txt в режиме "w" и запиши Первый запуск.
#Потом ещё раз открой в режиме "w" и запиши Второй запуск. Прочитай и выведи.
#В комментарии объясни, что случилось с первой записью и почему.
with open('txt_file/test.txt',"w",encoding='utf-8') as file:
    file.write('Первый запуск')
with open('txt_file/test.txt', "w", encoding='utf-8') as file:
    file.write('Второй запуск')
with open('txt_file/test.txt', "r", encoding='utf-8') as file:
    print(file.read())
#первая запись стерлась из-за режима 'w', ведб он создает с нуля то что мы записали ранее
#Дозапись и лог
#Создай функцию write_log(message), которая добавляет в log.txt строку Сообщение: <текст> в режиме "a".
#Вызови её в цикле для трёх сообщений. Запусти программу два раза подряд и посмотри на файл.
#В комментарии объясни, почему строк стало шесть. Затем замени "a" на "w", запусти ещё раз и объясни, что изменилось.
def write_log(message):
    with open('txt_file/log.txt', 'a', encoding='utf-8') as file:
        file.write(f'Сообщение: {message}\n')
    return message
for i in range(3):
    (write_log("Привет!"))
#строк стало шесть потому что 'a' добовляет в конец ,а не создает новое и стрирает старое и тп.
def write_log(message):
    with open('txt_file/log.txt', 'w', encoding='utf-8') as file:
        file.write(f'Сообщение: {message}\n')
    return message
for i in range(3):
    (write_log("Привет!"))
#при повторном записи через 'w' все стерлосьстраое и добавилось новое, но из за того что мы исползуем цикл и получается он берет последнее запись из цикла, поэтому там 1 строка
#Список в файл
#Дан список names = ["Vadim", "Alex", "Max", "Daniel"].
#Запиши имена в names.txt по одному в строке через writelines().
#Сначала сделай без \n, посмотри на результат и объясни, что не так. Потом исправь.
#Запиши ту же информацию ещё раз в names_numbered.txt через обычный цикл с нумерацией: 1. Vadim и так далее.
names = ["Vadim", "Alex", "Max", "Daniel"]
names_lines = []
for name in names:
    names_lines.append(f'{name}\n')
with open("txt_file/names.txt",'w',encoding='utf-8') as file:
#   file.writelines(names) в резултате вышли имена из списка и в одну строку без переноса
    file.writelines(names_lines)
number = 1
with open('txt_file/names_numbered.txt','w',encoding='utf-8') as file:
    for name in names:
        file.write(f'{number}. {name}\n')
        number+=1
#Словарь в файл и обратно
#Возьми словарь цен из прошлой темы: prices = {"apple": 80, "banana": 60, "orange": 95, "milk": 70}.
#Запиши его в prices_new.txt в том же формате, как у prices.txt (apple 80, по одному на строку).
#Затем прочитай файл обратно в новый словарь (код чтения у тебя уже есть, оформи его в функцию read_prices(filename)).
#Проверь, что prices == restored_prices выводит True.
prices = {"apple": 80, "banana": 60, "orange": 95, "milk": 70}
with open("txt_file/prices_new.txt", "w", encoding="utf-8") as file:
    for name,price in prices.items():
            file.write(f'{name} {price}\n')
def read_prices(filename):
    with open(filename, "r", encoding="utf-8") as file:
        my_dict = {}
        for line in file:
            parts = line.strip().split()
            name =' '.join(parts[:-1])
            price = int(parts[-1])
            my_dict[name] = price
        return my_dict
restored_prices = read_prices("txt_file/prices_new.txt")
print(prices == restored_prices)
#Отчёт по пользователям
#Используй users.txt из прошлого задания. Оформи работу в виде функций:
#read_users(filename) читает файл и возвращает список словарей. Если файла нет, выводит сообщение и возвращает пустой список.
#write_adults(users, filename) записывает в файл тех, кто старше 20 лет, в формате Alex,24,Moscow (по одному на строку).
#write_report(users, filename) записывает отчёт: количество людей, средний возраст с двумя знаками и отсортированный список городов.
#Если пользователей нет, в отчёте должно быть Нет данных, а не ошибка деления.
#Вызови все три и в конце прочитай и выведи report.txt для проверки.
def read_users(filename):
    user_list = []
    try:
        with open(filename, 'r',encoding='utf-8') as file:
            for user in file:
                line = user.strip()
                if line == "":
                    continue
                name, age, city = line.split(',')
                user_list.append({'name':name.strip(),
                                  'age':age.strip(),
                                  'city':city.strip()})
    except FileNotFoundError:
        print("Файл не найден")
        return []
    return user_list

def write_adults(users, filename):
    with open(filename,'w',encoding='utf-8') as file:
        for user in users:
            if int(user['age']) > 20:
                file.write(f"{user['name']},{user['age']},{user['city']}\n")

def write_report(users, filename):
    summ_age = 0
    count = 0
    city_set = set()
    with open(filename,'w',encoding='utf-8')as file:
        if not users:
            return file.write("Нет данных")
        for user in users:
            summ_age+=int(user['age'])
            count+=1
            avg_age = summ_age / count
            city_set.add(user['city'])
        return file.write(f'Количество людей: {count}\nСредний возраст: {avg_age:.2f}\nОтсортированный список городов: {sorted(city_set)}\n')

users = read_users("txt_file/users.txt")
write_adults(users, "txt_file/adults.txt")
write_report(users, "txt_file/report.txt")

with open("txt_file/report.txt", "r", encoding="utf-8") as file:
  print(file.read())
#Дневник
#Напиши программу с циклом while True: пользователь вводит заметку, и она дописывается в diary.txt со своим порядковым номером (1: ..., 2: ...).
#Слово exit завершает программу. При следующем запуске нумерация должна продолжаться с того номера, на котором остановились
#(подсказка: сначала прочитай, сколько строк уже есть, и учти, что файла ещё может не быть).
try:
    count = len(open("txt_file/diary.txt", "r", encoding="utf-8").readlines()) + 1
except FileNotFoundError:
    print("Файл не найден")
    count = 1
while True:
    note = input("Заметка:")
    if note == 'exit':
        break
    with open('txt_file/diary.txt','a',encoding='utf-8') as file:
        file.write(f'{count}: {note}\n')
        count += 1