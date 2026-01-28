import pytest
import allure
from api.order_client import OrderClient


@allure.feature("Тестирование ручки Создание заказа")
class TestOrderCreate:

    @pytest.mark.parametrize("colors", [
        ["BLACK"],               
        ["GREY"],                
        ["BLACK", "GREY"],       
        None
    ])
    @allure.title("Проверка успешного создания заказа с разными опциями цвета")
    def test_create_order_with_various_colors(self, colors):
        client = OrderClient()

        payload = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2025-06-06",
            "comment": "Believe it!"
        }

        if colors is not None:
            payload["color"] = colors

        response = client.create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
