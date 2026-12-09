print("Модуль shop_utils загружен")
#Итоговая цена
def calculate_total(price, quantity, discount=0):
    return price*quantity * (1 - discount / 100)

#Оценка через return
def get_grade(score):
    if 0 <= score <= 59:
        return 'Failed'
    elif 60 <= score <= 74:
        return'Average'
    elif 75 <= score <= 89:
        return'Good'
    elif 90 <= score <= 100:
        return'Excellent'
    else:
        return'Invalid score'

#Чётное или нет
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False

if __name__ == "__main__":
    print(calculate_total(1900, 2))
    score = [95, 80, 65, 30, 120]
    for i in score:
        print(get_grade(i))
    my_list = [1, 4, 7, 10, 15]
    for i in my_list:
        print(f"Число {i} чётное: {is_even(i)}")