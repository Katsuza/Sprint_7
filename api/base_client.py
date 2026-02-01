import requests
import allure


class BaseClient:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"

    @allure.step("POST {url}")
    def post(self, url, payload=None):
        return requests.post(self.BASE_URL + url, json=payload)

    @allure.step("POST {url}")
    def get(self, url, params=None):
        return requests.get(self.BASE_URL + url, params=params)

    @allure.step("DELETE {url}")
    def delete(self, url):
        return requests.delete(self.BASE_URL + url)
