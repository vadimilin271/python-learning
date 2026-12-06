#dumps и loads
#Создай словарь person = {"name": "Вадим", "age": 18, "city": "Чебоксары", "skills": ["Python", "SQL"]}.
#Преврати в строку через dumps, выведи строку и её тип.
#Выведи ту же строку с indent=4.
#Выведи её ещё раз с ensure_ascii=False и в комментарии объясни, чем отличается результат без него.
#Преврати строку обратно через loads, выведи тип и проверь, что результат равен исходному словарю.
import json
person = {"name": "Вадим",
          "age": 18,
          "city": "Чебоксары",
          "skills": ["Python", "SQL"]
}
json_text = json.dumps(person)
print(f'строка: {json_text}\nтип: {type(json_text)}\n')
json_text = json.dumps(person,indent=4)
print(f'строка: {json_text}\n')
json_text = json.dumps(person,indent=4,ensure_ascii=False)
print(f'строка: {json_text}\n')
#отличия в том что первый выводит в одну строку и с место руский букв не понятный символы , воторой с indent=4 выводит уже полее понятно , а именно распределяет по абзацам и по отсупам,а третий с всем , а именно с ensure_ascii=False место непонятных символов стали руские слова и скорее всего (как я понял) indent=4 делает так чтобы было понятно читать и что и где находится, а ensure_ascii=False уже как чтобы не толко возврощать цифры и ангийские буква , но и друшие символы
loads_person = json.loads(json_text)
print(f'строка: {loads_person}\nтип: {type(loads_person)}\n')
print(f'результат равен исходному словарю: {loads_person == person}\n')
#Чтение JSON-файла
#Прочитай data.json через json.load и выведи: имя, первый навык, город.
#Затем выведи значения и типы is_student и zip в Python.
#В комментарии объясни, как true и null превратились в Python-значения.
with open('json_file/data.json','r',encoding='utf-8') as file:
    json_file = json.load(file)
print(f"имя: {json_file['name']}\nпервый навык: {json_file["skills"][0]}\nгород: {json_file['address']['city']}")
print(f'значения:\ncтудент: {json_file["is_student"]},тип {type(json_file["is_student"])}\nпочтовый индекс: {json_file["address"]["zip"]},тип {type(json_file["address"]["zip"])}')
#true и null превратились в Python-значения, потому что пайтон так же работает в словарях для него True/Fulse булево, но также есть null  и это тоже самое что и None, ведь в пайтоне исползуют место null , None
#Запись в файл
#Создай свой словарь профиля: имя, возраст, список языков, вложенный словарь с контактами.
#Запиши в profile.json через json.dump с indent=4 и ensure_ascii=False.
#Открой файл в PyCharm и посмотри глазами. Затем прочитай обратно и проверь, что данные равны исходным.
with open('json_file/profile.json','w',encoding='utf-8') as file:
    text = {'имя':'Вадим',
            'возраст':18,
            'список языков':["Python","C++","SQL"],
            "контакты":{'Вадим':'+9373959460','Аноним':"+9999999999"}
            }
    json_profile = json.dump(text,file,indent=4,ensure_ascii=False)
with open('json_file/profile.json','r',encoding='utf-8') as file:
    win_text = json.load(file)
print(f"данные равны исходным: {win_text == text}")
#Типы туда и обратно
#Дан словарь:
#data = {"coords": (10, 20), 1: "one", "active": True, "nothing": None}
#Преврати в строку и обратно через dumps/loads, выведи результат.
#В комментарии запиши три отличия от исходного словаря (подсказка: смотри на coords и на ключ 1).
#Затем добавь в словарь множество {1, 2, 3} и вызови dumps внутри try/except TypeError: выведи сообщение ошибки.
data = {"coords": (10, 20), 1: "one", "active": True, "nothing": None}
str_data = json.dumps(data)
dict_data = json.loads(str_data)
print(f'строка {str_data}, тип {type(str_data)}')
print(f'обратно {dict_data}, тип {type(dict_data)}')
print(f'одикаовы: {dict_data == data}')
#три отличия от исходного словаря , в строке в отличие от словря в том что в coords вместо кортежа появился список, в строке вместо None стала null и dict_data с data перестали быть равными
dict_data.update({'set':{1,2,3}})
try:
    print(json.dumps(dict_data))
except TypeError as e :
    print(f'ошибка {e}')
#Список товаров
#Прочитай products.json и выведи:
#Названия товаров, которые есть в наличии.
#Общую стоимость товаров в наличии.
#Добавь товар {"id": 4, "title": "Monitor", "price": 300, "in_stock": true} и сохрани файл обратно через схему «прочитал, изменил, записал».
#Запусти программу один раз. В комментарии подумай, что произойдёт при втором запуске (не запускай, пока не предположишь), потом запусти и сравни.
with open('json_file/products.json','r',encoding='utf-8') as file:
    products = json.load(file)
summ_product= 0
for product in products:
    if product['in_stock']:
        print(f'Названия товара: {product['title']}')
        summ_product += product['price']
print(f'Общую стоимость товаров в наличии: {summ_product}руб.')
products.append({"id": 4, "title": "Monitor", "price": 300, "in_stock": True})
with open('json_file/products.json','w',encoding='utf-8') as file:
    json.dump(products,file)
#ну на втором поменяется цена так как новый товар только добавится и сумма увеличися на цену товара , ну да было 1280руб а стало 1580руб (ну если это надо было заметит что произойдет)
#Список задач
#Создай мини-приложение с хранением в tasks.json. Каждая задача: {"id": 1, "title": "Купить хлеб", "done": False}. Оформи функциями:
#load_tasks(filename) возвращает список задач. Если файла нет, возвращает пустой список. Если файл повреждён (JSONDecodeError), выводит сообщение и тоже возвращает пустой список.
#save_tasks(tasks, filename) сохраняет список в файл красиво и с русским текстом.
#add_task(tasks, title) добавляет задачу, id на единицу больше самого большого существующего (в пустом списке — 1). Возвращает созданную задачу.
#complete_task(tasks, task_id) помечает задачу выполненной. Возвращает True, если нашла, и False, если такого id нет.
#show_tasks(tasks) печатает в виде [x] 1. Купить хлеб или [ ] 2. Выучить JSON.
#В основной части: загрузи задачи, добавь три, одну отметь выполненной, покажи список, сохрани.
#Запусти программу два раза: во второй запуск задачи должны подтянуться из файла, а новые должны получить продолжение нумерации, без повторов.
def load_tasks(filename):
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                return  json.load(file)
        except FileNotFoundError as e:
            print(f'файл не найден, ошибка: {e}')
            return []
        except json.JSONDecodeError as e:
            print(f'файл повержден, ошибка: {e}')
            return []

def save_tasks(tasks, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)

def add_task(tasks, title):
    max_id = 0
    for num in tasks:
        if max_id < num['id']:
            max_id = num['id']
    max_id +=1
    task = {"id": max_id,
        "title": title,
        "done": False}
    tasks.append(task)
    return task

def complete_task(tasks, task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = True
            return True
    return False

def show_tasks(tasks):
    for task in tasks:
        if task['done']:
            x = "[x]"
            print(f"{x} {task['id']}. {task['title']}")
        else:
            x = '[ ]'
            print(f"{x} {task['id']}. {task['title']}")

save_tasks([], 'json_file/tasks.json')
tasks = load_tasks('json_file/tasks.json')

add_task(tasks, 'Купить хлеб')
add_task(tasks, 'Выучить Python')
add_task(tasks, 'Погулять')

complete_task(tasks, 1)
show_tasks(tasks)
save_tasks(tasks, 'json_file/tasks.json')
#Конвертер
#Возьми свою функцию read_users("users.txt") из прошлой темы и сохрани результат в users.json.
#Затем напиши обратную функцию, которая читает users.json и выводит всех пользователей старше 20 лет.
#Сломай users.json вручную (убери запятую или закрывающую скобку) и проверь, что программа не падает, а выводит понятное сообщение.
def read_users(filename):
    user_list = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for user in file:
                line = user.strip()
                if line == '':
                    continue
                name, age, city = line.split(',')
                user_list.append(
                    {'name': name.strip(), 'age': int(age.strip()), 'city': city.strip()}
                )
    except FileNotFoundError:
        print('Файл не найден')
        return []
    return user_list

users = read_users('txt_file/users.txt')
with open('json_file/users.json', 'w', encoding='utf-8') as file:
    json.dump(users, file, ensure_ascii=False, indent=4)

def adult_users(filename):
    try:
        with open(filename,'r',encoding='utf-8') as file:
            users = json.load(file)
        age_list = []
        for user in users:
            if user['age'] > 20:
                age_list.append(user)
        for user in age_list:
            print(user)
    except  FileNotFoundError as e:
        print(f'Ошибка: {filename} не найден/{e}')
    except json.JSONDecodeError as e:
        print(f'Ошибка: {filename} поврежден/{e}')

adult_users('json_file/users.json')