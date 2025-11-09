import pytest
from unittest.mock import Mock 

from burger import Burger

from helpers.burgers import buns_only_burger, burger_with_sauce_and_filling
from helpers.buns import random_bun
from helpers.ingredients import random_ingredient
from data.mocks_burger import BURGERS_TO_CHECK


class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        new_bun = random_bun()
        burger.set_buns(new_bun)
        assert burger.bun == new_bun

    def test_add_ingredient(self):
        burger = buns_only_burger()
        ingredients_amount = len(burger.ingredients)
        burger.add_ingredient(random_ingredient())
        assert len(burger.ingredients) == ingredients_amount + 1

    def test_remove_ingredient(self):
        burger = burger_with_sauce_and_filling()
        ingredients_amount = len(burger.ingredients)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == ingredients_amount - 1

    def test_move_ingredient(self):
        burger = burger_with_sauce_and_filling()
        first_ingredient = burger.ingredients[0]
        second_ingredient = burger.ingredients[1]
        burger.move_ingredient(1, 0)
        assert (burger.ingredients[0] == second_ingredient) and (burger.ingredients[1] == first_ingredient)

    @pytest.mark.parametrize('burger', BURGERS_TO_CHECK)
    def test_get_price(self, burger):
        mock_bun = Mock()
        mock_bun.get_price.return_value = burger["buns"]["price"]
        
        new_burger = Burger()
        new_burger.set_buns(mock_bun)

        for ingredient in burger["ingredients"]:
            mock_ingredient = Mock()
            mock_ingredient.get_price.return_value = ingredient["price"]
            new_burger.add_ingredient(mock_ingredient)

        assert new_burger.get_price() == burger["price"]

    @pytest.mark.parametrize('burger', BURGERS_TO_CHECK)
    def test_get_receipt(self, burger):
        mock_bun = Mock()
        mock_bun.get_price.return_value = burger["buns"]["price"]
        mock_bun.get_name.return_value = burger["buns"]["name"]

        new_burger = Burger()
        new_burger.set_buns(mock_bun)

        for ingredient in burger["ingredients"]:
            mock_ingredient = Mock()
            mock_ingredient.get_price.return_value = ingredient["price"]
            mock_ingredient.get_name.return_value = ingredient["name"]
            mock_ingredient.get_type.return_value = ingredient["type"]
            new_burger.add_ingredient(mock_ingredient)

        receipt = new_burger.get_receipt()

        bun_in_receipt = burger["buns"]["name"] in receipt
        price_in_receipt = str(burger["price"]) in receipt
        assert bun_in_receipt and price_in_receipt
