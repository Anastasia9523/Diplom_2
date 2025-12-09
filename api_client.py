import requests
import allure
from data import BASE_URL


class ApiClient:

    @allure.step("Создать пользователя")
    def register(self, email=None, password=None, name=None):
        url = f"{BASE_URL}/auth/register/"
        payload = {}

        if email is not None:
            payload["email"] = email
        if password is not None:
            payload["password"] = password
        if name is not None:
            payload["name"] = name

        return requests.post(url, json=payload)

    @allure.step("Авторизация пользователя: {email}")
    def login(self, email, password):
        url = f"{BASE_URL}/auth/login/"
        payload = {
            "email": email,
            "password": password
        }
        return requests.post(url, json=payload)

    @allure.step("Создать заказ")
    def create_order(self, ingredients, token=None):
        url = f"{BASE_URL}/orders/"
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        payload = {"ingredients": ingredients}
        return requests.post(url, json=payload, headers=headers)

    @allure.step("Получить список ингредиентов")
    def get_ingredients(self):
        url = f"{BASE_URL}/ingredients/"
        return requests.get(url)
