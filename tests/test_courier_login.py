import pytest
import allure
from api.courier_client import CourierClient


@allure.feature("Тестирование ручки Логин курьера")
class TestCourierLogin:

    @allure.title("Успешный вход при вводе существующего логина и пароля")
    def test_login_success(self, courier):
        client = CourierClient()

        payload = {
            "login": courier["login"],
            "password": courier["password"]
        }

        response = client.login_courier(payload)

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @pytest.mark.parametrize("field", ["login", "password"])
    @allure.title("Получение ошибки при попытке входа без обязательного поля в теле запроса")
    def test_login_missing_required_fields_returns_error(self, field, courier):
        client = CourierClient()

        payload = {
            "login": courier["login"],
            "password": courier["password"]
        }

        payload.pop(field)

        response = client.login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @pytest.mark.parametrize("field", ["login", "password"])
    @allure.title("Получение ошибки при попытке входа c пустым полем в теле запроса")
    def test_login_empty_required_fields_returns_error(self, field, courier):
        client = CourierClient()

        payload = {
            "login": courier["login"],
            "password": courier["password"]
        }

        payload[field] = ""

        response = client.login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Получение ошибки при отправке запроса с неправильным паролем")
    def test_login_with_wrong_password_returns_error(self, courier):
        client = CourierClient()
        payload = {
            "login": courier["login"],
            "password": "wrong_password_1231"
        }

        response = client.login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Получение ошибки при отправке запроса с неправильным логином")
    def test_login_with_wrong_login_returns_error(self, courier):
        client = CourierClient()
        payload = {
            "login": "wrong_login_1231",
            "password": courier["password"]
        }

        response = client.login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Получение ошибки при вводе данных несуществующего пользователя")
    def test_login_non_existing_user_returns_error(self):
        client = CourierClient()
        payload = {
            "login": "not_existing_user_123",
            "password": "not_existing_pass_123"
        }

        response = client.login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
