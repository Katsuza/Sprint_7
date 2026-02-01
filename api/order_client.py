from api.base_client import BaseClient
import allure


class OrderClient(BaseClient):

    @allure.step("Создать заказ")
    def create_order(self, payload):
        return self.post("/api/v1/orders", payload)

    @allure.step("Получить список заказов")
    def get_orders_list(self, params=None):
        return self.get("/api/v1/orders", params=params)
