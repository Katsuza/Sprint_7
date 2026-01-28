import pytest
import allure
from api.courier_client import CourierClient
from user_generator import generate_courier_payload


@allure.feature("Тестирование ручки Создание курьера")
class TestCourierCreate:

    @allure.title("Успешное создание курьера при отправке корректных данных")
    def test_create_courier_success(self):
        client = CourierClient()
        payload = generate_courier_payload()

        response = client.create_courier(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Получение ошибки при попытке создать курьера с использованием занятого логина")
    def test_create_duplicate_courier_returns_error(self):
        client = CourierClient()

        payload = generate_courier_payload()
        create_response = client.create_courier(payload)
        assert create_response.status_code == 201

        duplicate_response = client.create_courier(payload)

        assert duplicate_response.status_code == 409
        assert duplicate_response.json()["message"] == "Этот логин уже используется"

    @pytest.mark.parametrize("field", ["login", "password", "firstName"])
    @allure.title("Получение ошибки при отправке запроса с пустым обязательным полем")
    def test_create_courier_empty_required_fields_returns_error(self, field):
        client = CourierClient()
        payload = generate_courier_payload()

        payload[field] = ""

        response = client.create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @pytest.mark.parametrize("field", ["login", "password", "firstName"])
    @allure.title("Получение ошибки при отправке запроса без обязательного поля")
    def test_create_courier_missing_required_fields_returns_error(self, field):
        client = CourierClient()
        payload = generate_courier_payload()

        payload.pop(field)

        response = client.create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
