#text.py: format_price(price) возвращает строку вида 1200.00 руб..
def format_price(price):
    return f"{price:.2f} руб."
#В text.py добавь format_price_with_tax(price),
#которая берёт add_tax из prices.py через from .prices import add_tax и возвращает отформатированную цену с налогом.
from .prices import add_tax
def format_price_with_tax(price):
    return f"{add_tax(price):.2f} руб."