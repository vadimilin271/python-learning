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
#Вот исправленая версия
class A:
    def __init__(self):
        pass
    def hello(self):
        print(f"Привет")
A().hello()
#В случай 2 в функции __init__ нету self. перед name
#Вот исправленая версия
class B:
    def __init__(self, name):
        self.name = name
b = B("Max")
print(b.name)
#В случай 3 таже ситуация что в случае 2 , толко ошибка уже в функции в show(), нету self. перед name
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

