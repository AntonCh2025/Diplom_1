import random

from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

FILLING_NAMES = ['Котлетка', 'Сырок', 'Огурчик', 'Помидорчик']
SAUCE_NAMES = ['Кетчуп', 'Майонез', 'Кетчунез', 'Горчица']


def new_filling():
    name = random.choice(FILLING_NAMES)
    price = random.randint(10, 20) + random.random()
    filling = Ingredient(ingredient_type=INGREDIENT_TYPE_FILLING, name=name, price=price)

    return name, price, INGREDIENT_TYPE_FILLING, filling


def new_sauce():
    name = random.choice(SAUCE_NAMES)
    price = random.randint(5, 10) + random.random()
    sauce = Ingredient(ingredient_type=INGREDIENT_TYPE_SAUCE, name=name, price=price)

    return name, price, INGREDIENT_TYPE_SAUCE, sauce


def random_ingredient_with_name_price_type():
    if random.randint(0, 100) // 2 == 0:
        return new_sauce()
    else:
        return new_filling()


def random_ingredient(return_with=''):

    name, price, ingredient_type, ingredient = random_ingredient_with_name_price_type()
    if return_with == 'PRICE':
        return price, ingredient
    elif return_with == 'NAME':
        return name, ingredient
    elif return_with == 'TYPE':
        return ingredient_type, ingredient
    elif return_with == 'ALL':
        return name, price, ingredient_type, ingredient
    else:
        return ingredient

