import allure

from data.data import INVALID_INGREDIENT_HASH
from helpers.user_helpers import assert_error, assert_success


@allure.feature("Создание заказа")
class TestOrderCreation:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_authorized(self, api_client, auth_access_token, valid_ingredient_ids):
        response = api_client.create_order(valid_ingredient_ids, access_token=auth_access_token)
        assert_success(response, expected_status=200)
        assert "number" in response.json().get("order", {})

    @allure.title("Создание заказа без авторизации")
    def test_create_order_unauthorized(self, api_client, valid_ingredient_ids):
        response = api_client.create_order(valid_ingredient_ids)
        assert_success(response, expected_status=200)
        assert "number" in response.json().get("order", {})

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, api_client, valid_ingredient_ids):
        response = api_client.create_order(valid_ingredient_ids)
        assert_success(response, expected_status=200)
        body = response.json()
        assert len(body.get("name", "")) > 0

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, api_client):
        response = api_client.create_order([])
        assert_error(response, expected_status=400)
        assert response.json().get("message") == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, api_client):
        response = api_client.create_order(INVALID_INGREDIENT_HASH)
        assert response.status_code == 500
