#Животные
#Создай класс Animal(name) с методом speak(), который печатает <имя> издаёт звук. Создай Dog и Cat, которые переопределяют speak(), и Bird, который ничего не переопределяет.
#Создай по одному объекту и вызови speak() у каждого. Перед запуском запиши в комментарии, что выведет Bird.
class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        print(f'{self.name} издаёт звук')

class Dog(Animal):
    def speak(self):
        print(f'{self.name} Гав!')

class Cat(Animal):
    def speak(self):
        print(f'{self.name} Мяу!')

class Bird(Animal):
    pass

Dog('Дружок').speak()
Cat('Мурка').speak()
Bird('Кеша').speak()
#я думаю что Bird ничего не выводит , так как мы никакую функцию ему не дали а написли pass, я оказался не прав, и как я понял если нету функции , если нету функции то он берет родителскйю функцию

#super и __init__
#Создай Vehicle(brand, year) с методом info(), который печатает Toyota, 2020. Создай Car(Vehicle) с дополнительным атрибутом doors.
#В __init__ используй super().__init__(...), а info() пусть вызывает super().info() и затем печатает Дверей: 4.
#Затем временно удали строку super().__init__(...), запусти, прочитай ошибку и запиши в комментарии, что произошло и почему. Верни строку обратно.
class Vehicle:
    def __init__(self,brand,year):
        self.brand = brand
        self.year = year

    def info(self):
        print(f'{self.brand}, {self.year}')

class Car(Vehicle):
    def __init__ (self,brand,year,doors):
        self.doors = doors
        super().__init__(brand,year)

    def info(self):
        super().info()
        print(f'Дверей: {self.doors}')

Car('Toyota', 2020, 4).info()
#AttributeError: 'Car' object has no attribute 'brand' наследник Car не имеет объект brand и логика ломается программа падает

#Сотрудники
#Создай Employee(name, salary) с методом get_pay(), который возвращает salary, и __str__, который возвращает Имя: Вадим, роль: Сотрудник. Создай два наследника:
#Manager с дополнительным атрибутом bonus. Его get_pay() возвращает зарплату плюс премию.
#Developer с атрибутом language. Его с возвращает зарплату плюс 10%.
#Каждый наследник расширяет __str__ через super().__str__() и дописывает свою информацию. Создай список из трёх сотрудников разных типов, в цикле выведи каждого и его выплату, затем общую сумму.
#В комментарии объясни, почему цикл не пришлось усложнять условиями на тип.
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def get_pay(self):
        return self.salary
    def __str__(self):
        return f'Имя: {self.name}, роль: Сотрудник'

class Manager(Employee):
    def __init__(self,name,salary,bonus):
        self.bonus = bonus
        super().__init__(name,salary)
    def get_pay(self):
         return super().get_pay() + self.bonus
    def __str__(self):
        return f'{super().__str__()}, роль: Менеджер, бонус: {self.bonus}'

class Developer(Employee):
    def __init__(self,name,salary,language):
        self.language = language
        super().__init__(name, salary)
    def get_pay(self):
        return super().get_pay() * 1.1
    def __str__(self):
        return f'{super().__str__()}, роль: Developer, язык: {self.language}'

employees = [Employee('Вадим',40000),Manager('Максим',30000,3000),Developer('Рома',35000,'Python')]
summ = 0
for employee in employees:
    print(f'{employee}, выплата: {employee.get_pay()}')
    summ += employee.get_pay()
print(f'Общая сумма: {summ} руб.')