from ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE

KETCHUNESE = {
    "name": "Кетчунез полковника Сандерса",
    "price": 70,
    "type": INGREDIENT_TYPE_SAUCE
}

BEST_FILLING = {
    "name": "Котлетка с пюрешкой",
    "price": 200,
    "type": INGREDIENT_TYPE_FILLING
}

BUN = {
    "name": 'Булочка с кунжутом',
    "price": 100
}

EMPTY_BURGER = {
    "buns": BUN,
    "ingredients" : [],
    "price": 200
}

FILLED_BURGER = {
    "buns": BUN,
    "ingredients" : [BEST_FILLING, KETCHUNESE],
    "price": 470
}

BURGERS_TO_CHECK = [EMPTY_BURGER, FILLED_BURGER]
