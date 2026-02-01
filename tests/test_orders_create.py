import pytest
import allure
from api.order_client import OrderClient
from data.order_payloads import ORDER_CREATE_PAYLOADS


@allure.feature("Тестирование ручки Создание заказа")
class TestOrderCreate:

    @pytest.mark.parametrize("payload", ORDER_CREATE_PAYLOADS)
    @allure.title("Проверка успешного создания заказа с разными опциями цвета")
    def test_create_order_with_various_colors(self, payload):
        client = OrderClient()

        with allure.step("Отправить запрос на создание заказа"):
            response = client.create_order(payload)

        with allure.step("Проверить успешный ответ и наличие трека внутри"):
            assert response.status_code == 201
            assert "track" in response.json()
            assert isinstance(response.json()["track"], int)
