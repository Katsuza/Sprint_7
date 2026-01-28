from api.base_client import BaseClient


class OrderClient(BaseClient):

    def create_order(self, payload):
        return self.post("/api/v1/orders", payload)

    def get_orders_list(self, params=None):
        return self.get("/api/v1/orders", params=params)
