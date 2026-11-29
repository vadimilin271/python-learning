#Деление на ноль
#Создай функцию divide(a, b), которая возвращает a / b.
#Вызови divide(10, 0) и прочитай ошибку, затем закомментируй.
#Оберни вызов в try/except, чтобы при делении на ноль выводилось Деление на ноль невозможно, а программа не падала.
#Добавь в конец print("Программа продолжает работу").
def divide(a, b):
    return a / b
#divide(10, 0)
#ZeroDivisionError: division by zero
try:
    divide(10,0)
except ZeroDivisionError:
    print("Деление на ноль невозможно")

print("Программа продолжает работу")
#Ввод числа
#Спроси через input() возраст и преврати в int.
#Если пользователь ввёл не число, выведи Введите число, а не текст.
#Проверь два раза: с 25 и с abc.
try:
    num = int(input("Введите возраст:"))
except ValueError:
    print("Введите число, а не текст")
#Разные ошибки
#Дано:
#numbers = [10, 20, 30]
#user = {"name": "Alex"}
#Напиши четыре отдельных блока try/except, каждый с конкретным исключением:
#numbers[5] (IndexError).
#user["email"] (KeyError).
#int("12.5") (ValueError).
#"5" + 5 (TypeError).
#В двух из них выведи текст ошибки через as e, в остальных свой текст.
numbers = [10, 20, 30]
user = {"name": "Alex"}
try:
    numbers[5]
except IndexError:
    print("Тут нет столько количество цифр")

try:
    user["email"]
except KeyError as e:
    print(f"Тут нет этого ключа: {e}")

try:
    int("12.5")
except ValueError:
    print("Пиши число")

try:
    "5" + 5
except TypeError as e:
    print(f"Не то писал: {e}")
#else и finally
#Создай функцию safe_divide(a, b), в которой:
#В try выполняется деление.
#В except ZeroDivisionError выводится сообщение о делении на ноль.
#В except TypeError выводится сообщение о неверном типе.
#В else выводится результат.
#В finally выводится Операция завершена.
#Вызови для (10, 2), (5, 0) и ("a", 2). Перед запуском запиши в комментарии, что выведется в каждом случае.
def safe_divide(a,b):
    try:
         result = a / b
    except ZeroDivisionError as e:
        print(f"Делить на ноль нельзя/ {e}")
    except TypeError as e:
        print(f"Неверный тип/ {e}")
    else:
        print(result)
    finally:
            print("Операция завершена")
safe_divide(10,2) #тут будет 5.0
safe_divide(5,0)#тут сработает провруа и выведт Делить на ноль нельзя/ и ошибку
safe_divide("a",2)#тут тоже проверка и выйдет Неверный тип/ и ошибка и везде выйдет Операция завершена
#Ввод до правильного значения
#Напиши цикл while True, который просит ввести число от 1 до 100:
#Если пользователь ввёл не число, выведи Это не число, попробуй снова (ValueError) и повтори запрос.
#Если число вне диапазона, выведи Число вне диапазона и повтори запрос.
#Если всё верно, выведи Принято: <число> и выйди из цикла через break.
#Проверь тремя попытками: abc, 150, 42.
while True:
    try:
        number = int(input("Введите число от 1 до 100: "))
        if 0 >= number or number > 100:
            print("Число вне диапазон")
        else:
            print(f"Принято: {number}")
            break
    except ValueError as e:
        print(f"Это не число, попробуй снова ({e})")
#Свои ошибки (raise)
#Создай функцию withdraw(balance, amount):
#Если amount <= 0, вызывает ValueError("Сумма должна быть положительной").
#Если amount > balance, вызывает ValueError("Недостаточно средств").
#Иначе возвращает новый баланс.
#Вызови три раза внутри try/except ValueError as e: с нормальной суммой, с отрицательной и со слишком большой. Для каждого случая выводи либо новый баланс, либо текст ошибки.
def withdraw(balance,amount):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        elif amount > balance:
            raise ValueError("Недостаточно средств")
        else:
            return balance-amount
try:
    print(withdraw(1000,500))
except ValueError as e:
    print(e)
try:
    print(withdraw(1000,-100))
except ValueError as e:
    print(e)
try:
    print(withdraw(1000, 5000))
except ValueError as e:
    print(e)

