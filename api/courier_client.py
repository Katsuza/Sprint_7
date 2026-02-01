from api.base_client import BaseClient
import allure


class CourierClient(BaseClient):

    @allure.step("Создать курьера")
    def create_courier(self, payload):
        return self.post("/api/v1/courier", payload)

    @allure.step("Залогиниться курьером")
    def login_courier(self, payload):
        return self.post("/api/v1/courier/login", payload)

    @allure.step("Удалить курьера")
    def delete_courier(self, courier_id):
        return self.delete(f"/api/v1/courier/{courier_id}")
