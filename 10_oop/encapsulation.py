#Разминка (повторение, необязательно, но рекомендую)
#В отдельном файле или внизу этого без всяких подсказок напиши с нуля BankAccount и CreditAccount с переопределённым withdraw (лимит -1000).
#Если получилось быстро, отлично. Если застрял, отметь где, и разберём, это ценнее, чем скопированный готовый код.
class BankAccount:
    def __init__(self,owner, balance= 0):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount): #проверяем сумма пополнеия положительная ли
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        else:
            self.balance+=amount #ложим на баланс

    def withdraw(self, amount): #проверяем и снимаем денги со баланса
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        elif self.balance < amount:
            raise ValueError("Недостаточно средств")
        else:
            self.balance -= amount #вычитаем из баланса

    def __str__(self): #выводим текст
        return f"Счёт {self.owner}: {self.balance:.2f} руб."

class CreditAccount(BankAccount): #создаем класс чтобы давать в кредит
    def __init__(self, owner, balance=0, limit=1000):
        super().__init__(owner, balance) #берем у родительей данные , чтобы не переписывать
        self.limit = limit #добовляем лимит кредита

    def withdraw(self, amount):
        if amount <= 0:
            super().withdraw(amount)    #если число меньше то проискходит проверка с числом которую мы задали наследнику
        elif self.balance - amount < -self.limit:   # проверяем если баланс при вычитании числа (который мы дали) ниже чем лимит (который мы дали)
            raise ValueError("Превышен кредитный лимит")
        else:
            self.balance -= amount  #если все нормально и проверку прошли то даем креедит
            return self.balance #и возрощаем полученый результат после выдачи кредита

#старался делать сам,не получилось сделать быстро, подглядывал с прошлого задания, но я вникал, смотрел и разбирал и понял что делает кажая функция

#Соглашение
#Создай класс Wallet с публичным owner и защищённым _money. Покажи, что снаружи можно и прочитать, и изменить _money.
#В комментарии объясни: почему Python это разрешает и что на самом деле означает _.
#Добавь методы add(amount) и get_money(), а в основном коде пользуйся только ими.
class Wallet:
    def __init__(self,owner,money):
        self.owner = owner
        self._money = money

    def __str__(self) -> str:
        return f"""==Кошелек==
Владелец-{self.owner}
Деньги: {self._money} руб."""
    def add(self,amount):
        self.amount = amount
        if amount < 0:
            raise ValueError('Сумма должна быть положительной')
        else:
            self._money+=amount
            return self._money
    def get_money(self):
        return f'{self._money} руб.'

"""my_wallet =Wallet('Вадим',7000)
print(my_wallet)
my_wallet._money = 4000
print(my_wallet)"""#это я сделал чтобы постмотреть и до 2 методов и не знаю нужно оставлять или нет
#Python это разрешает, потому что по факту пайтон ничего не запрещает и нет у него запретов, и на самом деле это чисто между программистами и нижние подчерткование дают знак(_ защищённый: «не трогай снаружи»)
my_wallet =Wallet('Вадим',1000)
my_wallet.add(200)
print(my_wallet.get_money())

#Подмена имён
#В классе Safe сделай приватный атрибут __code = "0000".
#Попробуй вывести его снаружи (запиши ошибку в комментарий), выведи safe.__dict__ и найди переименованный атрибут.
#Достань значение через _Safe__code. В комментарии объясни, почему так делать нельзя, а __ всё равно полезно.
class Safe:
    def __init__(self):
        self.__code = "0000"

safe = Safe()
"""print(safe.__code)"""
#AttributeError: 'Safe' object has no attribute '__code'
print(safe.__dict__ )
#{'_Safe__code': '0000'}
print(safe._Safe__code)
#0000
#делать нельзя, потому что это может сломать класс при дальнейшей работе.__ полезно ведь, если будет наследник с такой же переменой ,то Python может запутатся и перезеаписатся

#Только для чтения
#Создай класс Circle(radius) с вычисляемыми свойствами diameter и area (через @property, math.pi).
#Измени radius и убедись, что area пересчитывается сам. Затем попробуй circle.area = 100 в try/except AttributeError и выведи сообщение.
#В комментарии объясни, чем это удобнее, чем хранить area в __init__.
from math import pi
class Circle:
    def __init__(self,radius):
        self.radius = radius

    @property
    def diameter(self):
        return 2*self.radius
    @property
    def area(self):
        return pi * (self.radius**2)

circle = Circle(3)
print(circle.area)
circle.radius = 10
print(circle.area)
try:
    circle.area = 100
except AttributeError as e:
    print(f'Ошибка: {e}')
#Ошибка: property 'area' of 'Circle' object has no setter
#это удобно, ротому что ничего не надо менять при дальнейшей работе с классом и это как защита от случайных перезаписей

#Setter с проверкой
#Создай Person(name, age) со свойством age и setter, как в теории (возраст от 0 до 150, иначе ValueError).
#Проверь четыре случая: нормальное создание, создание с возрастом -5, изменение возраста на допустимое, изменение на 200.
#Затем замени в __init__ self.age = age на self._age = age, повтори случай с -5 и объясни в комментарии, что изменилось и почему. Верни как было.
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    @property
    def age(self):
            return self._age

    @age.setter
    def age(self, value):
            if not 0 <= value <= 150:
                raise ValueError("Недопустимый возраст")
            self._age = value

case = Person('Vadim',18)
try:
    print(f'нормальное создание: {case.age}')
except ValueError as e:
    print(f'Ошибка: {e}')
try:
    case = Person('Vadim', -5)
    print(f'создание с возрастом -5: {case.age}')
except ValueError as e:
    print(f'Ошибка: {e}')
try:
    case.age = 67
    print(f'изменение возраста на допустимое: {case.age}')
except ValueError as e:
    print(f'Ошибка: {e}')
try:
    case.age = 200
    print(f'изменение на 200: {case.age}')
except ValueError as e:
    print(f'Ошибка: {e}')

#с self.age = age выходит как надо(Ошибка: Недопустимый возраст), а c self._age = age вышло создание с возрастом -5: -5 и скорее всего это, потому что она просто обращается к первой функции и не обращаеься к  @age.setter, вернул это число и потом она передается и выводится

#Температура
#Создай Temperature(celsius), который хранит значение в _celsius. Свойства:
#celsius с setter: нельзя ниже -273.15 (ValueError).
#fahrenheit с getter и setter: при чтении переводит _celsius в градусы Фаренгейта (c * 9 / 5 + 32), при записи переводит обратно и сохраняет в _celsius.
#Проверь: создай 25°C и выведи Фаренгейты. Затем присвой fahrenheit = 212 и выведи celsius. Затем присвой celsius = -300 внутри try/except.
class Temperature:
    def __init__(self,celsius):
        self.celsius = celsius
    @property
    def celsius(self):
        return self._celsius
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError('нельзя ниже -273.15 градусов')
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius  * 9 / 5 + 32
    @fahrenheit.setter
    def fahrenheit(self,value):
        self.celsius = (value -32) * (5/9)

degree = Temperature(25)
print(f'градусов Фаренгейта: {degree.fahrenheit}')
degree.fahrenheit = 212
print(f"градусов Цельсия: {degree.celsius}")
try:
    celsius = Temperature(-300)
    degree.celsius = -300
    print(degree.celsius)
except ValueError as e:
    print(e)

#Защищённый банковский счёт
#Перепиши BankAccount из inheritance.py в новом файле. Можно в два захода (А и Б).
#Часть А.

#Хранит _balance (защищённый), публичного balance нет.
#Свойство balance только для чтения.
#Свойство owner только для чтения (приватного не делай, достаточно _owner и property).
#Приватный список __history, в который deposit и withdraw записывают строки вида "deposit 500" и "withdraw 200".
#Свойство history возвращает копию списка.
#deposit и withdraw как раньше (с ValueError), но работают с self._balance.

#Проверь в try/except: account.balance = 5 (должно быть AttributeError), account.owner = "Hacker", а потом account.history.append("hack") и выведи account.history: в нём не должно быть строки hack.
#В комментарии объясни, что произошло бы, если бы свойство возвращало сам список (а не копию) и откуда ты знаешь это из прошлой темы.
class BankAccount:
    def __init__(self,owner,balance= 0):
        self._owner = owner
        self._balance = balance
        self.__history = []

    @property
    def owner(self):
        return self._owner
    @property
    def balance(self):
        return self._balance

    @property
    def history(self):
        return self.__history.copy()

    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        else:
            self._balance += amount
        return self.__history.append(f'"deposit {amount}"')

    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        elif self._balance < amount:
            raise ValueError("Недостаточно средств")
        else:
            self._balance -= amount
        return self.__history.append(f'"withdraw {amount}"')

account = BankAccount('Вадим',1)
try:
    account.balance = 5
except AttributeError as e:
    print(f'Ошибка {e}')
try:
    account.owner = "Hacker"
except AttributeError as e:
    print(f'Ошибка {e}')

try:
    account.history.append("hack")
except AttributeError as e:
    print(f'Ошибка {e}')

print(f"account.history:{account.history}")
#скорее всего сохранилась строки hack, потому что .copy() создает точную копию и туда все сохраняется ,а если бы оригинал , то все сохранялось и я не помню откуды я это знаю , может когдп изучал методы списка

#Часть Б.
#Создай CreditAccount(BankAccount) с лимитом, переопределив withdraw через self._balance и super(), как в прошлом задании.
#Историю операций не копируй: работай через родительские методы.
#Эксперимент: временно измени в родителе _balance на __balance везде и запусти CreditAccount. Прочитай ошибку, запиши в комментарии, почему наследник не видит приватный атрибут, и верни _balance обратно.
#Итог: в комментарии напиши, почему для данных, нужных наследникам, лучше _, чем __.
class CreditAccount(BankAccount):
    def __init__(self,owner,balance= 0,limit=1000):
        super().__init__(owner,balance)
        self.limit = limit
    def withdraw(self,amount):
        if self._balance - amount < -self.limit:
            raise ValueError("Превышен кредитный лимит")
        self._balance+=self.limit
        try:
            super().withdraw(amount)
        finally:
            self._balance -= self.limit
        return self._balance

credit = CreditAccount('Вадим',1000)
print(credit.withdraw(200))
#AttributeError: 'CreditAccount' object has no attribute '_balance'. Did you mean: 'balance'?
#потому что приватный атрибут(__) уже сам Пайтон сам не дает , он прясет переменую и Пайтон не может натйи переменую в дочернем классе
#для данных , нужных наследникам, лучше _, чем __, потому что пайтон не видить у наследника переменую и для самих прошрамистов тоже проще видят _ и понимают , что нужно быть акуратней , но можно и работать с наследниками

#Товар с ценой
#Создай Product(name, price), у которого price это property: setter не принимает цену <= 0.
#Добавь метод apply_discount(percent), который меняет цену через setter.
#Проверь, что скидка в 100% и больше даёт ValueError, и объясни в комментарии, почему проверка работает автоматически, без отдельного кода в методе.
class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self._price
    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Сумма должна быть положительной")
        else:
            self._price = value

    def apply_discount(self,percent):
        self.price *= 1 - percent / 100
        return self.price

percents = Product('Вадим',100)
try:
    print(percents.apply_discount(100))
except ValueError as e:
    print(f'Ошибка {e}')

try:
    print(percents.apply_discount(120))
except ValueError as e:
    print(f'Ошибка {e}')
#потому что функция apply_discount работает с функцией price в которой происходит проверка и если все верно, то значение передается в self.price и в apply_discount уже работает с ним