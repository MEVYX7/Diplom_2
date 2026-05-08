import allure
import pytest

from data.data import REQUIRED_USER_FIELDS
from helpers.user_helpers import assert_error, assert_success, payload_without_required_field


@allure.feature("Создание пользователя")
class TestUserCreation:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, api_client, unique_user_payload):
        response = api_client.register_user(unique_user_payload)
        body = response.json()
        access_token = body.get("accessToken")
        try:
            assert_success(response, expected_status=200)
            assert body.get("user", {}).get("email") == unique_user_payload["email"]
            assert "accessToken" in body
        finally:
            if access_token:
                api_client.delete_user(access_token)

    @allure.title("Создание уже зарегистрированного пользователя")
    def test_create_existing_user(self, api_client, created_user):
        response = api_client.register_user(created_user["payload"])

        assert_error(response, expected_status=403)
        assert response.json().get("message") == "User already exists"

    @allure.title("Создание пользователя без одного обязательного поля")
    @allure.description("Проверка для отсутствующих полей: email, password и name.")
    @pytest.mark.parametrize("field_name", REQUIRED_USER_FIELDS)
    def test_create_user_without_required_field(self, api_client, field_name):
        payload = payload_without_required_field(field_name)
        response = api_client.register_user(payload)

        assert_error(response, expected_status=403)
        assert response.json().get("message") == "Email, password and name are required fields"
