from helpers.buns import random_bun_with_name_and_price


class TestBun:

    def test_get_name(self):
        name, price, bun = random_bun_with_name_and_price()
        assert bun.get_name() == name

    def test_get_price(self):
        name, price, bun = random_bun_with_name_and_price()
        assert bun.get_price() == price
