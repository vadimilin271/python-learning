#Первый пакет
#Создай пакет shop с двумя модулями:
#prices.py: apply_discount(price, percent) возвращает цену со скидкой, add_tax(price, rate=20) возвращает цену с налогом.
#text.py: format_price(price) возвращает строку вида 1200.00 руб..
#В packages.py подключи тремя способами: from shop import prices, from shop.prices import apply_discount, import shop.text as t.
#Вызови по одной функции каждым способом.
from shop import prices
print(f'Цена с налогом: {prices.add_tax(1200,10)}')
from shop.prices import apply_discount
print(f'Цена с скидкой: {apply_discount(1200,10)}')
import shop.text as t
print(f'Цена: {t.format_price(1200)}')

#Когда выполняется __init__.py
#Добавь в shop/__init__.py строку print("Пакет shop загружен").
#Предскажи в комментарии, сколько раз она выведется при трёх импортах из прошлого задания, потом запусти и объясни результат.
#Затем временно переименуй __init__.py, запусти ещё раз, опиши, что произошло, и верни обратно. Строку print удали.

#выведится 1 раз , потому что пайтон простматривает файл и прочитывает 1 раз, хоть сколько не импортируй файл , в прочем как и в прошлой теме
#ничего не произошло, кроме того что shop перестала быть пакетом , а стала обычной папкой

#Относительный импорт
#В text.py добавь format_price_with_tax(price), которая берёт add_tax из prices.py через from .prices import add_tax и возвращает отформатированную цену с налогом.
# Вызови её из packages.py. Затем запусти text.py напрямую, скопируй текст ошибки в комментарий и объясни, почему так.
from shop.text import format_price_with_tax
print(format_price_with_tax(1200))
#Ошибка: File "/Users/a1111/PycharmProjects/python-learning/09_modules_packages/shop/text.py", line 6, in <module>
    #from .prices import add_tax
#ImportError: attempted relative import with no known parent package
#это из за того что файл лежит в пакет и пайтон при запуске не видит этот пакет и поэтому выдает ошибку

#Первая внешняя библиотека
#Установи requests и посмотри, что он появился в pip list.
#Сделай запрос к https://jsonplaceholder.typicode.com/todos/1: выведи статус-код, тип результата response.json(), поля title и completed.
#Затем запроси несуществующий адрес .../todos/99999, посмотри статус и результат .json(), и оберни запрос в try/except requests.RequestException с raise_for_status(), чтобы программа выводила понятное сообщение и не падала.
#Потом выполни pip freeze > requirements.txt и открой файл. Добавь в .gitignore строки .venv/, __pycache__/ и passwords_log.txt.
import requests

response = requests.get('https://jsonplaceholder.typicode.com/todos/1')
print(f'статус-код: {response.status_code}')
data = response.json()
print(f'тип результата:{type(data)}')
print(f'поля: {data["title"]} {data["completed"]}')

no_response = requests.get('https://jsonplaceholder.typicode.com/todos/99999')
print(f'статус-код: {no_response.status_code}')
data = no_response.json()
print(f'результат: {data}')

try:
    response = requests.get('https://jsonplaceholder.typicode.com/todos/99999')
    print(f'статус-код: {response.status_code}, результат: {response.json()}')
    response.raise_for_status()
except requests.RequestException as e:
    print(f'запрос не найден, ошибка: {e}')

#Пакет api_tools
#Создай пакет с тремя модулями. Пиши и проверяй функции по одной.
#client.py: fetch_users() делает запрос к https://jsonplaceholder.typicode.com/users с timeout=10, вызывает raise_for_status(), возвращает response.json(). При requests.RequestException выводит сообщение и возвращает пустой список.
#storage.py: save_json(data, filename) и load_json(filename). Ты уже писал такие для задач: используй ту же логику с FileNotFoundError и JSONDecodeError.
#report.py: get_cities(users) возвращает отсортированный список уникальных городов (в каждой записи есть вложенный словарь address с ключом city). emails_by_domain(users) возвращает словарь {домен: сколько раз встречается} (подсказка: email.split("@")).
#Через __init__.py сделай так, чтобы все пять функций импортировались как from api_tools import fetch_users, ....
#В packages.py: получи пользователей, сохрани в users_api.json, загрузи обратно, проверь равенство, выведи количество людей, города и домены. Затем замени адрес на заведомо неверный и убедись, что программа выводит сообщение, а не падает. Верни адрес обратно.
from api_tools import fetch_users,save_json,load_json,get_cities,emails_by_domain

users = fetch_users()
save_json(users, "users_api.json")
loaded_users = load_json("users_api.json")
print(f'равенство {users == loaded_users}')
print(f'длина {len(loaded_users)}')
print(f'результат {get_cities(loaded_users)}')
print(f'{emails_by_domain(loaded_users)}')