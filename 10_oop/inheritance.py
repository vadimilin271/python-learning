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

#isinstance
#Используя классы из прошлого задания, выведи isinstance(manager, Manager), isinstance(manager, Employee),
#isinstance(manager, Developer), issubclass(Manager, Employee) и type(manager) == Employee.
#В комментарии объясни, почему последний вариант даёт False, а isinstance с Employee даёт True.
#Потом пройди по списку сотрудников и посчитай, сколько в нём менеджеров (через isinstance).
manager = (Manager('Максим', 30000, 3000))
print(isinstance(manager, Manager))
print(isinstance(manager, Employee))
print(isinstance(manager, Developer))
print(issubclass(Manager, Employee))
print(type(manager) == Employee)
#последний вариант даёт False, потому что manager сравнивет именно с классом Manager и не смотрит на наследование, а в isinstance с Employee даёт True, потому что уже в отличие от type() уже видит что Manager наследник и смотрит уже что наследовал Manager
managers = 0
for manager in employees:
    if isinstance(manager, Manager):
        managers+=1
print(managers)

#Банк
#Возьми класс BankAccount из classes.py (скопируй в новый файл, он будет родителем). Не дублируя его код, сделай два наследника и пиши по одному, проверяя каждый:
#SavingsAccount(owner, balance=0, rate=5) с дополнительным методом add_interest(), который начисляет проценты на текущий баланс. __str__ расширяет родительский через super().__str__() и добавляет , ставка 5%.
#CreditAccount(owner, balance=0, limit=1000), у которого withdraw() переопределён: можно снимать, пока баланс не станет меньше -limit, иначе ValueError("Превышен кредитный лимит"). Сумма не больше нуля по-прежнему запрещена. Подсказка: не копируй проверки целиком, подумай, какие вызовы super() тебе подойдут, а какие нет.
#Проверь каждый класс в try/except ValueError. Затем создай список из трёх счетов разных типов, в цикле попробуй снять с каждого 1500 и выведи результат или ошибку. В комментарии опиши, что ты не пришлось переписывать благодаря наследованию.
#Если задание выходит большим, раздели его на два захода: сначала SavingsAccount, на следующий день CreditAccount. Ты не обязан делать всё за один раз.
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

class SavingsAccount(BankAccount):
    def __init__(self,owner,balance=0,rate=5):
        super().__init__(owner,balance)
        self.rate = rate
    def add_interest(self):
        self.balance += self.balance * self.rate / 100
        return self.balance
    def __str__(self):
        return f"{super().__str__()}, ставка {self.rate}%"

class CreditAccount(BankAccount):
    def __init__(self,owner, balance=0, limit=1000):
        super().__init__(owner, balance)
        self.limit = limit
    def withdraw(self, amount):
        if amount <= 0:
            super().withdraw(amount)
        elif self.balance - amount < -self.limit:
            raise ValueError("Превышен кредитный лимит")
        self.balance -= amount
        return self.balance

try:
    account = BankAccount('Vadim', 1000)
    account.deposit(500)
    account.withdraw(200)
    print(account)
except ValueError as e:
    print(f'Ошибка {e}')

try:
    save = SavingsAccount('Vadim', 1000)
    save.deposit(500)
    save.withdraw(200)
    save.add_interest()
    print(save)
except ValueError as e:
    print(f'Ошибка {e}')

try:
    credit = CreditAccount('Vadim', 1000)
    credit.deposit(500)
    credit.withdraw(200)
    credit.withdraw(300)
    print(credit)
except ValueError as e:
    print(f'Ошибка {e}')

accounts = [ BankAccount("Вера", 2000), SavingsAccount("Глеб", 1600, rate=5), CreditAccount("Дима", 200, limit=1000),]

for account in accounts:
    try:
        account.withdraw(1500)
        print(f'Успешно: {account}')
    except ValueError as e:
        print(f'Ошибка ({account}): {e}')

#в наследниках не пришлось писать заного deposit() и owner,balance.в SavingsAccount с помощью super расширили текс.В CreditAccount не пришлось писать ,то что в родителе

#PriorityTask
#Возьми Task из classes.py и создай PriorityTask(Task) с дополнительным атрибутом priority (от 1 до 3, иначе ValueError).
#Его to_dict() должен вызвать super().to_dict() и добавить ключ priority, а __str__ показывать приоритет, например [ ] 2. Выучить ООП (приоритет 1).
#Подумай, что нужно изменить в TaskManager.load(), чтобы он правильно воссоздавал и обычные, и приоритетные задачи из JSON.
#Если не получится, опиши в комментарии, где именно возникает проблема.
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

class PriorityTask(Task):
    def __init__(self,id,title,done=False,priority=1):
        super().__init__(id, title, done)
        if priority not in (1, 2, 3):
            raise ValueError("Приоритет должен быть от 1 до 3")
        self.priority = priority

    def to_dict(self):
        to_dict = super().to_dict()
        to_dict.update({"priority": self.priority})
        return to_dict

    def __str__(self):
        return f"{super().__str__()} (приоритет {self.priority})"

class TaskManager:
    def __init__(self, filename):
        self.filename = filename
        self.tasks = []

    def load(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                self.tasks = []
                for item in data:
                    if 'priority' in item:
                        task = PriorityTask(item['id'], item['title'], item['done'],item['priority'])
                    else:
                        task = Task(item['id'], item['title'], item['done'])
                    self.tasks.append(task)
        except FileNotFoundError as e:
            print(f'Файл не загружен.Ошибка: {e}')
            self.tasks = []
        except json.JSONDecodeError as e:
            print(f'Список пуст.Ошибка: {e}')
            self.tasks = []