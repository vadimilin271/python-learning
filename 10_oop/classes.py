#Первый класс
#Создай класс Car с атрибутами brand, model, year и методом info(), который печатает Toyota Camry, 2022.
#Создай два объекта с разными данными, вызови info() у каждого, выведи отдельно атрибут year первого, измени year у второго и снова вызови info().
#Убедись, что первый объект не изменился.
class Car:
    def __init__(self,brand,model,year):
        self.brand = brand
        self.model = model
        self.year = year

    def info(self):
        print(f"{self.brand} {self.model}, {self.year}")

car_1 = Car('Toyota','Camry',2022)
car_2 = Car('Kia','Rio',2022)

car_1.info()
car_2.info()

print(car_1.year)
car_2.year = 2021

car_1.info()
car_2.info()

#Методы с результатом
#Создай класс Rectangle(width, height) с методами area() и perimeter(), которые возвращают значения (не печатают).
#Создай три прямоугольника, для каждого выведи площадь и периметр.
#Результат одного вызова area() сохрани в переменную и используй в выражении.
class Rectangle():
    def __init__(self,width,height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    def perimeter(self):
        return (self.height + self.width) * 2

rectangle_1 = Rectangle(170,80)
rectangle_2 = Rectangle(10,10)
rectangle_3 = Rectangle(19,18)

print(f'Площадь:\nТреуголник 1 :{rectangle_1.area()}см.\nТреуголник 2 :{rectangle_2.area()}см.\nТреуголник 3 :{rectangle_3.area()}см.')
print(f"Периметр:\nТреуголник 1 :{rectangle_1.perimeter()}см.\nТреуголник 2 :{rectangle_2.perimeter()}см.\nТреуголник 3 :{rectangle_3.perimeter()}см.")

sofa_area = rectangle_1.area()
print(f'2 Дивана занимиают {sofa_area*2}см от площади всей комнаты')
#Предскажи ошибку
#Дан код. Для каждого из трёх случаев сначала предскажи в комментарии, какая ошибка будет, потом запусти (по одному), прочитай traceback и исправь:
# Случай 1
#class A:
#    def hello():
#        print("Привет")
#A().hello()

# Случай 2
#class B:
#    def __init__(self, name):
#        name = name
#b = B("Max")
#print(b.name)

# Случай 3
#class C:
#    def __init__(self, name):
#        self.name = name
#    def show(self):
#        print(name)
#C("Alex").show()
#В случай 1 будет ошибка из-за того что нету функции __init__ и не передали self в функцию hello()
#TypeError — проблема с количеством или типом переданных аргументов (в том числе забытый self).
#Вот исправленая версия
class A:
    def __init__(self):
        pass
    def hello(self):
        print(f"Привет")
A().hello()
#В случай 2 в функции __init__ нету self. перед name
#AttributeError — обращение к несуществующему атрибуту или методу объекта (после точки .).
#Вот исправленая версия
class B:
    def __init__(self, name):
        self.name = name
b = B("Max")
print(b.name)
#В случай 3 таже ситуация что в случае 2 , толко ошибка уже в функции в show(), нету self. перед name
#NameError — обращение к переменной, которую Python не нашёл в области видимости.
#Вот исправленая версия
class C:
    def __init__(self, name):
        self.name = name
    def show(self):
        print(self.name)
C("Alex").show()
#Средняя: Товар
#Создай класс Product(name, price, quantity=1):
#Метод total() возвращает price * quantity.
#Метод apply_discount(percent) уменьшает self.price на процент (ничего не возвращает).
#__str__ возвращает строку вида Laptop: 1200.00 руб. x 2.
#Сначала выведи объект через print без __str__ и посмотри на результат (потом раскомментируй __str__).
#Создай два товара и убедись, что скидка на один не влияет на другой. Вызови total() до и после скидки.
class  Product:
    def __init__(self,name, price, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity
    def total(self):
        return self.price * self.quantity
    def apply_discount(self,percent):
        self.price = self.price * (1 - percent / 100)
    def __str__(self):
        return f'{self.name}: {self.price:.2f} руб. x {self.quantity}'

product_1 = Product('Laptop', 1200, 2)
product_2 = Product('Mouse', 500)

print(product_1.total())
print(product_2.total())

product_1.apply_discount(10)

print(product_1.total())
print(product_2.total())

#Банковский счёт
#Создай класс BankAccount(owner, balance=0):
#deposit(amount): если сумма <= 0, raise ValueError("Сумма должна быть положительной"), иначе увеличивает баланс.
#withdraw(amount): то же условие, плюс ValueError("Недостаточно средств"), если суммы не хватает.
#__str__ возвращает Счёт Vadim: 1500.00 руб.
#Вызови методы в try/except ValueError as e для двух разных счетов: нормальные операции, отрицательная сумма, снятие больше баланса.
#После каждой операции выводи объект. Эту логику ты уже писал функцией withdraw(balance, amount).
#В комментарии объясни, что стало удобнее: что больше не нужно передавать и возвращать баланс?
class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
            if amount <= 0:
                raise ValueError("Сумма должна быть положительной")
            else:
                self.balance+=amount

    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        elif self.balance < amount:
            raise ValueError("Недостаточно средств")
        else:
            self.balance -= amount

    def __str__(self):
        return f"Счёт {self.owner}: {self.balance:.2f} руб."

account_1 = BankAccount('Vadim',1000)
account_2 = BankAccount('Max')
print(account_1)
print(account_2)

try:
    account_1.deposit(500)
    print(account_1)
except ValueError as e:
    print(f'Ошибка: {e}')

try:
    account_1.withdraw(-200)
    print(account_1)
except ValueError as e:
    print(f'Ошибка: {e}')

try:
    account_1.withdraw(12000)
    print(account_1)
except ValueError as e:
    print(f'Ошибка: {e}')

try:
    account_2.deposit(500)
    print(account_2)
except ValueError as e:
    print(f'Ошибка: {e}')

try:
    account_2.withdraw(-200)
    print(account_2)
except ValueError as e:
    print(f'Ошибка: {e}')

try:
    account_2.withdraw(12000)
    print(account_2)
except ValueError as e:
    print(f'Ошибка: {e}')

print(account_1)
print(account_2)
# С классом работать гораздо проще: один раз прописываешь внутри всю логику,а потом просто создаёшь нужные счета (переменные) и вызываешь их методы.
# Не приходится каждый раз таскать баланс за собой через аргументы и return,потому что каждый объект сам хранит и обновляет свои данные.


#Менеджер задач на классах
#Перепиши свою программу со списком задач, но на классах. Пиши и проверяй по одному методу.

#Класс Task(id, title, done=False): метод complete() помечает задачу выполненной, __str__ возвращает [x] 1. Купить хлеб или [ ] 2. Выучить Python, метод to_dict() возвращает словарь {"id":..., "title":..., "done":...}.
#Класс TaskManager(filename): внутри хранит список объектов Task (в __init__ создаётся пустой список self.tasks = []).
#add(title) создаёт Task с id на единицу больше максимального и возвращает его.
#complete(task_id) находит задачу, вызывает у неё complete(), возвращает True или False.
#show() печатает все задачи (используй print(task)).
#save() записывает в JSON список to_dict() всех задач.
#load() читает файл и превращает словари обратно в объекты Task. Если файла нет или он повреждён, список остаётся пустым.

#В основной части: создай менеджер, загрузи, добавь три задачи, отметь одну, покажи, сохрани.
# Запусти два раза, нумерация должна продолжаться. Файл с задачами в начале теста удали или перенеси, чтобы не копились дубликаты, как раньше.
# В конце напиши в комментарии, чем это решение отличается от версии на функциях.
import json
class Task:
    def __init__(self,id,title,done=False):
        self.id = id
        self.title = title
        self.done = done

    def complete(self):
        self.done = True

    def __str__(self):
        if self.done:
            x = "[x]"
            return f"{x} {self.id}. {self.title}"
        else:
            x = '[ ]'
            return f"{x} {self.id}. {self.title}"

    def to_dict(self):
        return {'id':self.id,'title':self.title,'done':self.done }

class TaskManager:
    def __init__(self,filename):
        self.filename = filename
        self.tasks = []

    def add(self,title):
        max_id = 0
        for num in self.tasks:
            if max_id < num.id:
                max_id = num.id

        new_task = Task(max_id + 1, title)
        self.tasks.append(new_task)
        return new_task

    def complete(self,task_id):
            for task in self.tasks:
                if task.id == task_id:
                    task.complete()
                    return True
            return False

    def show(self):
        for task in self.tasks:
            print(task)

    def save(self):
        data = []
        for task in self.tasks:
            data.append(task.to_dict())
        with open(self.filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def load(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                self.tasks = []
                for item in data:
                    task = Task(item['id'], item['title'], item['done'])
                    self.tasks.append(task)
        except FileNotFoundError as e:
            print(f'Файл не загружен.Ошибка: {e}')
            self.tasks = []
        except json.JSONDecodeError as e:
            print(f'Список пуст.Ошибка: {e}')
            self.tasks = []

manager = TaskManager('tasks.json')
manager.load()
manager.add("Купить хлеб")
manager.add("Выучить ООП")
manager.add("Выучить Python")
manager.complete(1)
manager.show()
manager.save()
#отличается тем, что при работе с классами не нужно обращатся к словарю/списку а сразу пишешь self.переменую для работы

#Студент
#Создай класс Student(name) с атрибутом grades (изначально пустой список),
#методами add_grade(grade) (с проверкой, что оценка от 1 до 5, иначе ValueError) и average() (возвращает среднее, а для пустого списка 0).
#Подумай, почему список grades нужно создавать в __init__, а не передавать как grades=[] по умолчанию. Не знаешь, ничего страшного, мы разберём это в следующей теме.
class Student:
    def __init__(self,name):
        self.name = name
        self.grades = []

    def add_grade(self,grade):
            if 1 <= grade <= 5 :
                self.grades.append(grade)
            else:
                raise ValueError("Оценка должна быть от 1 до 5")

    def average(self):
        if self.grades == []:
            return 0
        return sum(self.grades) / len(self.grades)

student_1 = Student('Вадим')
student_2 = Student('Максим')

print(student_1.average())

student_1.add_grade(5)
student_1.add_grade(4)
student_2.add_grade(3)

print(student_1.average())
print(student_2.average())
try:
    student_1.add_grade(7)
except ValueError as e:
    print(f'Ошибка: {e}')
#ну я думаю , чтобы было проще, зачем при каждой функции создовать список если можно раз создать и исползовать потом и не запутатся