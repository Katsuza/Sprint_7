from api.base_client import BaseClient


class CourierClient(BaseClient):

    def create_courier(self, payload):
        return self.post("/api/v1/courier", payload)

    def login_courier(self, payload):
        return self.post("/api/v1/courier/login", payload)

    def delete_courier(self, courier_id):
        return self.delete(f"/api/v1/courier/{courier_id}")
