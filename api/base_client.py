import requests


class BaseClient:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"

    def post(self, url, payload=None):
        return requests.post(self.BASE_URL + url, json=payload)

    def get(self, url, params=None):
        return requests.get(self.BASE_URL + url, params=params)

    def delete(self, url):
        return requests.delete(self.BASE_URL + url)
