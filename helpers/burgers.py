
from helpers.buns import random_bun
from helpers.ingredients import *

from burger import Burger


def buns_only_burger():
    burger = Burger()
    burger.set_buns(random_bun())
    return burger


def burger_with_sauce_and_filling():
    burger = Burger()
    burger.set_buns(random_bun())
    burger.add_ingredient(new_filling())
    burger.add_ingredient(new_sauce())
    return burger
