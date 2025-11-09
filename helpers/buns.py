from bun import Bun
import random

NAMES = ['Белая пышечка', 'Черный бородинский', 'С кунжутом и точка', 'Можно без булки']


def random_bun_with_name_and_price():
    name = random.choice(NAMES)
    price = random.randint(5,15) + random.random()
    some_bun = Bun(name, price)
    return name, price, some_bun


def random_bun():
    name, price, some_bun = random_bun_with_name_and_price()
    return some_bun
