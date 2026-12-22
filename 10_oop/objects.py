#Атрибуты класса
#Создай класс Employee(name, salary) с общим атрибутом company = "Tech" и общим счётчиком count = 0.
#В __init__ увеличивай счётчик: Employee.count += 1. Создай три объекта, выведи count через класс и через объект. Измени Employee.company и проверь, что изменилось у всех.
#В комментарии объясни: что произойдёт, если написать emp1.company = "Other" (подсказка: выведи у остальных и посмотри emp1.__dict__).
class Employee:
    company = 'Tech'
    count = 0
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        Employee.count += 1

object_1 = Employee('Вадим',50000)
object_2 = Employee('Максим',40000)
object_3 = Employee('Рома',30000)
print(Employee.count)
print(object_1.count)
Employee.company = 'Тех'
print(Employee.company)
print(f'Первый: {object_1.company}')
print(f'Второй: {object_2.company}')
print(f'Третий: {object_3.company}')
#если написать emp1.company = "Other", он создаст новый атрибут для первого объекта

#Ссылки
#Создай объект Car (из прошлой темы), запиши car_a = car_b = Car(...) или car_b = car_a, измени год через car_b и выведи у car_a.
#Объясни, почему изменился. Затем создай два отдельных объекта с одинаковыми данными и выведи ==, is и id(...) обоих.
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def info(self):
        print(f"{self.brand} {self.model}, {self.year}")

car_a = car_b = Car('Toyota', 'Camry', 2022)
car_b.year = 2020
print(car_a.year)
#потому что переменные не хранят объекты а ссылку на него
car_1 = Car('Toyota' ,'Camry', 2021)
car_2 = Car('Toyota' ,'Camry', 2021)
print(car_1 == car_2)
print(car_1 is car_2)
print(id(car_1))
print(id(car_2))

#Ловушка списка
#Создай класс BadStudent(name, grades=[]), как в теории. Создай двух студентов, добавь оценку первому и выведи оценки обоих.
# Объясни в комментарии, что произошло и почему. Затем создай GoodStudent с grades=None и убедись, что ошибка исчезла.
# Для проверки выведи a.grades is b.grades у обоих классов.
class BadStudent:
    def __init__(self,name,grades=[]):
        self.name = name
        self.grades = grades

a = BadStudent("Вадим",)
b = BadStudent("Максим")
a.grades.append(5)
print(a.grades is b.grades)
print(a.grades)
print(b.grades)
#список создаётся один раз, когда Python читает определение функции, и каждый объект без явно переданного списка получает ссылку на один и тот же.
class GoodStudent:
    def __init__(self,name,grades=None):
        self.name = name
        self.grades = grades if grades is not None else []

a = GoodStudent("Вадим",)
b = GoodStudent("Максим")
a.grades.append(5)
print(a.grades is b.grades)
print(a.grades)
print(b.grades)

#Композиция
#Создай классы Author(name, country) и Book(title, author, price).
#Создай двух авторов и четыре книги, причём одного автора используй для двух книг.
#Выведи для каждой книги Название: ..., автор: ..., страна ....
#Измени страну у автора и проверь, что она поменялась во всех его книгах.Объясни почему.
class Author:
    def __init__(self,name,country):
        self.name = name
        self.country = country

class Book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price

author_1 = Author(' Михаил Булгаков','СССР')
author_2 = Author('Фёдор Достоевский','Россия')

book_1 = Book('Мастер и Маргарита',author_1,319)
book_2 = Book('Собачье сердце',author_1,329)
book_3 = Book('Преступление и наказание',author_2,349)
book_4 = Book('Идиот',author_2,339)

print(f'Название: {book_1.title}, автор: {book_1.author.name}, страна {book_1.author.country}')
print(f'Название: {book_2.title}, автор: {book_2.author.name}, страна {book_2.author.country}')
print(f'Название: {book_3.title}, автор: {book_3.author.name}, страна {book_3.author.country}')
print(f'Название: {book_4.title}, автор: {book_4.author.name}, страна {book_4.author.country}')

book_3.author.country = 'РСФСР'

print(f'Название: {book_3.title}, автор: {book_3.author.name}, страна {book_3.author.country}')
print(f'Название: {book_4.title}, автор: {book_4.author.name}, страна {book_4.author.country}')
#потому что две переменные указывают на  один и тот же созданный объект и при смене страны в этом обекте уже читают обновленый значение

#repr и список объектов
#Возьми класс Product из прошлой темы. Создай список из трёх товаров и выведи print(products). Добавь __repr__ и выведи снова. Затем:
#Выведи только товары дороже 500 (через цикл).
#Отсортируй список по цене через sorted(products, key=lambda p: p.price). Про lambda не переживай: это короткая запись «возьми объект p и верни его цену», разберём позже.
#Выведи isinstance(products[0], Product) и products[0].__dict__.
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

    def __repr__(self):
        return f"Product({self.name!r},{self.price})"

product_1 = Product('Laptop', 1200, 2)
product_2 = Product('Mouse', 100)
product_3 = Product('Keyboard', 200, 3)

products = [product_1, product_2, product_3]

print(products)

for product in products:
    if product.price > 500:
        print(f'Товары дороже 500 руб.: ({product})')

print(sorted(products, key=lambda p: p.price))
print(isinstance(products[0], Product))
print(products[0].__dict__)

#Библиотека
#Создай три класса и пиши по одному, проверяя каждый:
#Book(title, author, year): атрибут is_available = True, метод __str__.
#Reader(name): хранит список borrowed (пустой, создаётся в __init__).
#Library(name): хранит список книг self.books. Методы:
#add_book(book).
#find(title) возвращает объект Book или None.
#lend(title, reader): если книги нет, raise ValueError("Книга не найдена"); если она занята, raise ValueError("Книга уже выдана"); иначе помечает её недоступной и добавляет в reader.borrowed.
#take_back(title, reader): возвращает книгу (проверь, что она действительно у этого читателя, иначе ValueError).
#show() выводит все книги, у каждой пометка «в наличии» или «выдана».
#В основной части: добавь четыре книги, создай двух читателей, выдай три книги (одну попробуй выдать второму читателю в try/except), верни одну, покажи состояние библиотеки и списки borrowed у обоих.
#После этого сделай проверку: reader.borrowed[0] is library.find(...). Объясни в комментарии, почему результат True: в списке читателя тот же объект, что и в библиотеке, а не копия.
class Book:
    def __init__(self,title,author,year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def __str__(self):
        return f'Название: {self.title}, автор: {self.author}, год: {self.year}, в наличии: {self.is_available}'

class Reader:
    def __init__(self,name):
        self.name = name
        self.borrowed = []

class Library:
    def __init__(self,name):
        self.name = name
        self.books = []

    def add_book(self,book):
        self.books.append(book)

    def find(self,title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def lend(self,title,reader):
        for book in self.books:
            if book.title == title:
                if not book.is_available:
                    raise ValueError("Книга уже выдана")
                book.is_available = False
                return reader.borrowed.append(book)
        raise ValueError("Книга не найдена")

    def take_back(self,title, reader):
        for book in reader.borrowed:
            if book.title == title:
                reader.borrowed.remove(book)
                book.is_available = True
                return
        raise ValueError

    def show(self):
        for book in self.books:
            if not book.is_available:
                print(f'{book} выдана')
            else:
                print(f'{book} в наличии')

book_1 = Book('Мастер и Маргарита','Михаил Булгаков',1967)
book_2 = Book('Преступление и наказание','Фёдор Достоевский',1866)
book_3 = Book('Пикник на обочине','Аркадий и Борис Стругацкие',1972)
book_4 = Book('Герой нашего времени','Михаил Лермонтов',1840)

reader_1 = Reader('Соколова Анна Сергеевна')
reader_2 = Reader('Морозов Дмитрий Игоревич')

lib = Library('Городская библиотека')
lib.add_book(book_1)
lib.add_book(book_2)
lib.add_book(book_3)
lib.add_book(book_4)

lib.lend('Преступление и наказание', reader_2)
lib.lend('Пикник на обочине',reader_1)
lib.lend('Мастер и Маргарита', reader_1)

try:
    lib.lend('Мастер и Маргарита', reader_2)
except ValueError as e:
    print(f'Ошибка: {e}')

lib.take_back('Мастер и Маргарита', reader_1)

for book in reader_1.borrowed:
    print(book)
for book in reader_2.borrowed:
    print(book)

lib.show()

print(reader_1.borrowed[0] is lib.find('Пикник на обочине'))
#потому что результат метода ссылаются на одно и тоже и поэтому при сравнение выводит истину

#Счётчик объектов
#В классе Task из classes.py попробуй вместо ручного вычисления максимального id использовать общий счётчик класса next_id = 1,
#который растёт при создании каждой задачи.
#Подумай, что сломается, когда задачи загружаются из JSON уже со своими id (подсказка: счётчик нужно сдвинуть вперёд).
#Это сложная мысль, не расстраивайся, если не получится: достаточно попробовать и описать в комментарии, что пошло не так.
class Task:
    next_id = 1
    def __init__(self,title,done=False):
        self.id = Task.next_id
        self.title = title
        self.done = done
        Task.next_id += 1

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
#сломается то ссылается и счетчик собьетсо и будет показывать не то что нужно