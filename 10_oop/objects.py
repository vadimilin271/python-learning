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