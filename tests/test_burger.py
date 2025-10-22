import pytest
from praktikum.burger import Burger

class TestBurger:

    # проверка выбора булочки
    def test_set_buns_sets_bun_successfully(self, mock_bun):
    
        burger = Burger()

        burger.set_buns(mock_bun)
    
        assert burger.bun == mock_bun

    # проверка добавления одного ингредиента
    @pytest.mark.parametrize("ingredient_fixture", ["mock_ingredient_sauce", "mock_ingredient_filling",])
    def test_add_ingredient_successfully(self, ingredient_fixture, request):

        burger = Burger()
        ingredient = request.getfixturevalue(ingredient_fixture)
    
        burger.add_ingredient(ingredient)
    
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient

    # проверка добавления двух ингредиентов
    def test_add_two_ingredients_successfully(self, mock_ingredient_sauce, mock_ingredient_filling):
        burger = Burger()

        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
    
        assert len(burger.ingredients) == 2
        assert burger.ingredients == [mock_ingredient_sauce, mock_ingredient_filling]

    # проверка удаления одного из двух ингредиентов
    def test_remove_one_of_two_ingredients_successfully(self, mock_ingredient_sauce, mock_ingredient_filling):
        burger = Burger()

        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)

        burger.remove_ingredient(0)

        assert burger.ingredients == [mock_ingredient_filling]

    # проверка удаления единственного ингредиента 
    @pytest.mark.parametrize("ingredient_fixture", ["mock_ingredient_sauce", "mock_ingredient_filling",])
    def test_remove_the_only_ingredient_successfully(self, request, ingredient_fixture):
        burger = Burger()
        ingredient = request.getfixturevalue(ingredient_fixture)

        burger.add_ingredient(ingredient)
        burger.remove_ingredient(0)

        assert burger.ingredients == []

    # проверка перемещения двух ингредиентов
    def test_move_ingredients_successfully(self, mock_ingredient_sauce, mock_ingredient_filling):
        burger = Burger()
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
    
        burger.move_ingredient(0, 1)
    
        assert burger.ingredients == [mock_ingredient_filling, mock_ingredient_sauce]

    # проверка, что перемещение единственного ингредиента ничего не изменит

    @pytest.mark.parametrize("initial_index,new_index", [(0, 0), (0, 1),])
    def test_move_ingredient_single_ingredient_no_changes(self, initial_index, new_index, mock_ingredient_sauce):
        burger = Burger()
        burger.add_ingredient(mock_ingredient_sauce)
    
        burger.move_ingredient(initial_index, new_index)
    
        assert burger.ingredients == [mock_ingredient_sauce]

    # проверка расчёта цены со всеми ингредиентами

    def test_get_price_success(self, mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
        burger = Burger()
    
        burger.set_buns(mock_bun)
    
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
    
        expected_price = mock_bun.get_price() * 2 + mock_ingredient_sauce.get_price() + mock_ingredient_filling.get_price()
    
        actual_price = burger.get_price()
    
        assert actual_price == expected_price

    # проверка расчёта цены только с булочкой

    def test_get_price_only_bun_success(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
    
        expected_price = mock_bun.get_price() * 2
        assert burger.get_price() == expected_price

    # проверка расчёта цены с одним из ингредиентов
    @pytest.mark.parametrize("ingredient_fixture", ["mock_ingredient_sauce", "mock_ingredient_filling",])
    def test_get_price_bun_and_one_ingredient(self, request, mock_bun, ingredient_fixture):
        burger = Burger()
        burger.set_buns(mock_bun)
        ingredient = request.getfixturevalue(ingredient_fixture)
        burger.add_ingredient(ingredient)
    
        expected_price = mock_bun.get_price() * 2 + ingredient.get_price()
        assert burger.get_price() == expected_price

    # проверка чека с одним из ингредиентов:

    @pytest.mark.parametrize("ingredient_fixture", ["mock_ingredient_sauce", "mock_ingredient_filling",])
    def test_get_receipt_bun_and_one_ingredient_success(self, request, mock_bun, ingredient_fixture):
        burger = Burger()
        burger.set_buns(mock_bun)
        ingredient = request.getfixturevalue(ingredient_fixture)
        burger.add_ingredient(ingredient)

        expected_lines = [
            f"(==== {mock_bun.get_name()} ====)",
            f"= {str(ingredient.get_type()).lower()} {ingredient.get_name()} =",
            f"(==== {mock_bun.get_name()} ====)\n",
            f"Price: {mock_bun.get_price() * 2 + ingredient.get_price()}",
        ]
        expected_receipt = "\n".join(expected_lines)

        assert burger.get_receipt() == expected_receipt

    # проверка чека со всеми ингредиентами
    def test_get_receipt_bun_and_two_ingredients_success(self, mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)

        expected_lines = [
            f"(==== {mock_bun.get_name()} ====)",
            f"= {str(mock_ingredient_sauce.get_type()).lower()} {mock_ingredient_sauce.get_name()} =",
            f"= {str(mock_ingredient_filling.get_type()).lower()} {mock_ingredient_filling.get_name()} =",
            f"(==== {mock_bun.get_name()} ====)\n",
            f"Price: {mock_bun.get_price() * 2 + mock_ingredient_sauce.get_price() + mock_ingredient_filling.get_price()}",
        ]
        expected_receipt = "\n".join(expected_lines)

        assert burger.get_receipt() == expected_receipt
