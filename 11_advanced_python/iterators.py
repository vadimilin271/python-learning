#next вручную
#Из списка трёх городов получи итератор и выведи все элементы через next().
#Вызови next() четвёртый раз, поймай StopIteration и выведи своё сообщение.
from collections.abc import Iterable

cities = ['Москва','Санкт-Петербург','Казань']
city = iter(cities)

print(f'1 Город: {next(city)}')
print(f'2 Город: {next(city)}')
print(f'3 Город: {next(city)}')
try:
    print(f'4 Город: {next(city)}')
except StopIteration:
    print(f'Нету 4-ого города')
#for без for
#Перебери строку "Python" через while True, iter(), next() и try/except StopIteration.
try:
    string = "Python"
    string_iter = iter(string)
    while True:
        print(f'буква: {next(string_iter)}')
except StopIteration:
    print('больше нет букв!')
#Предскажи результат
#Сначала напиши предсказание в комментарии, потом запусти и объясни расхождения:
#numbers = [1, 2, 3]
#it = iter(numbers)
#print(next(it))
#print(list(it))
#print(list(it))
#print(list(numbers))
#я думаю , что выводит:
#1
#[1, 2, 3]
#[1, 2, 3]
#[[1, 2, 3]]
numbers = [1, 2, 3]
it = iter(numbers)
print(next(it))
print(list(it))
print(list(it))
print(list(numbers))
#я думал что next не отбирает число , а толко выводит по вызову , а оказвается он берет первое значение и возвращает переменую и получается он взял и вывел первое по next
#затем выводится оставшие числа , затем пустой спиок потому что не осталось чисел , а затем вывели новый полный список

#Обратный отсчёт
#Создай итератор Countdown(start): для Countdown(5) выдаёт 5, 4, 3, 2, 1.
#Пройди по одному объекту два раза и объясни, почему второй раз пусто.
class  Countdown:
    def __init__(self,start):
        self.current = 1
        self.start = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.start < self.current:
            raise StopIteration
        value = self.start
        self.start -= self.current
        return value

countdown = Countdown(5)
print(f'Обратный отсчёт от 5 до 1: ')
for n in countdown:
    print(f'{n}')
for n in countdown:
    print(f'{n}')
#пусто потому что при первом переборе итератор сохранил счетчик до 0 в 2 переборе из за проверки StopIteration не вывелась ошибка из за условия

#Чётные числа
#Создай итератор EvenNumbers(limit), который выдаёт чётные числа от 2 до limit. Список заранее не создавай.
class EvenNumbers:
    def __init__(self, limit):
        self.current = 2
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        value = self.current
        self.current += 2
        return value

even_numbers = EvenNumbers(10)
print(f'Четные числа:')
for n in even_numbers:
    print(f'{n}')

#Перебираемая библиотека
#Возьми Library и Book из objects.py.
#Напиши класс LibraryIterator(books) с __next__, который выдаёт только книги в наличии.
#В Library добавь __iter__, возвращающий новый LibraryIterator.
#Проверь, что for book in library: работает два раза подряд, и объясни в комментарии, почему здесь, в отличие от Countdown, второй проход не пустой.
class Book:
    def __init__(self,title,author,year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def __str__(self):
        return f'Название: {self.title}, автор: {self.author}, год: {self.year}, в наличии: {self.is_available}'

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
                
    def __iter__(self):
        return LibraryIterator(self.books)

class LibraryIterator:
    def __init__(self,books):
        self.books = books
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        while True:
            if self.index >= len(self.books):
                raise StopIteration
            book = self.books[self.index]
            self.index += 1
            if book.is_available:
                return book
#и объясни в комментарии, почему здесь, в отличие от Countdown, второй проход не пустой.
book_1 = Book('Мастер и Маргарита','Михаил Булгаков',1967)
book_2 = Book('Преступление и наказание','Фёдор Достоевский',1866)
book_3 = Book('Пикник на обочине','Аркадий и Борис Стругацкие',1972)
book_4 = Book('Герой нашего времени','Михаил Лермонтов',1840)
library = Library('Городская библиотека')
library.add_book(book_1)
library.add_book(book_2)
library.add_book(book_3)
library.add_book(book_4)
for book in library:
    print(book)
for book in library:
    print(book)
#потому что мы делаем работу в классе LibraryIterator , но вызываем в Library и создается новый объект и отличие от Countdown в тос что в Countdown испозуется тоже объект поэтому с ним работает , а в  Library с новыми

#Бонус: открой users.txt, пропусти первую строку через next(file) и выведи остальные циклом for.
with open('../08_exceptions_files/txt_file/users.txt','r',encoding='utf-8') as file:
    next(file)
    for f in file:
        print(f)