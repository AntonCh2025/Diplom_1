from helpers.ingredients import random_ingredient


class TestIngredient:

    def test_get_price(self):
        price, ingredient = random_ingredient(return_with='PRICE')
        assert ingredient.get_price() == price

    def test_get_name(self):
        name, ingredient = random_ingredient(return_with='NAME')
        assert ingredient.get_name() == name

    def test_get_type(self):
        ingredient_type, ingredient = random_ingredient(return_with='TYPE')
        assert ingredient.get_type() == ingredient_type
