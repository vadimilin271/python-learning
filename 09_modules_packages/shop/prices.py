#prices.py: apply_discount(price, percent) возвращает цену со скидкой, add_tax(price, rate=20) возвращает цену с налогом.
def apply_discount(price, percent):
    return price * (1 - percent / 100)

def add_tax(price, rate=20):
    return price * (1 + rate / 100)