import allure

from data.data import INVALID_LOGIN_PAYLOAD
from helpers.user_helpers import assert_error, assert_success


@allure.feature("Логин пользователя")
class TestUserLogin:
    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, api_client, created_user):
        credentials = {
            "email": created_user["payload"]["email"],
            "password": created_user["payload"]["password"],
        }

        response = api_client.login_user(credentials)

        assert_success(response, expected_status=200)
        body = response.json()
        assert "accessToken" in body
        assert body.get("user", {}).get("email") == created_user["payload"]["email"]

    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_invalid_credentials(self, api_client):
        response = api_client.login_user(INVALID_LOGIN_PAYLOAD)

        assert_error(response, expected_status=401)
        assert response.json().get("message") == "email or password are incorrect"
