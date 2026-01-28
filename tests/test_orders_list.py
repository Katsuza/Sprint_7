import pytest
import allure
from api.order_client import OrderClient


@allure.feature("Тестирование ручки на получение списка заказов")
class TestOrdersList:

    @allure.title("Проверка успешного получения списка заказов")
    def test_get_orders_list_returns_orders(self):
        client = OrderClient()
        response = client.get_orders_list()

        assert response.status_code == 200
        assert "orders" in response.json()

    @allure.title("Успешное получение списка заказов с указанием id курьера")
    def test_get_orders_with_valid_courier_id_returns_list(self, courier):
        client = OrderClient()
        response = client.get_orders_list(params={"courierId": courier["id"]})

        assert response.status_code == 200
        assert "orders" in response.json()

    @allure.title("Проверка получения ошибки при отправке запроса с несуществующим id курьера")
    def test_get_orders_list_with_non_existing_id_returns_error(self):
        client = OrderClient()
        response = client.get_orders_list(params={"courierId": 0})

        assert response.status_code == 404
        assert response.json()["message"] == "Курьер с идентификатором 0 не найден"