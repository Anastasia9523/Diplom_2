import allure
from helpers import random_string


@allure.feature("Регистрация пользователя")
class TestUserCreation:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, api):
        email = f"{random_string()}@example.com"
        password = "Nastuxa25"
        name = "Nastuxa"

        r = api.register(email, password, name)

        assert r.status_code == 200
        body = r.json()
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, api):
        email = f"{random_string()}@example.com"
        password = "Nastuxa25"

        api.register(email, password, "User1")
        second = api.register(email, password, "User2")

        assert second.status_code == 403
        assert second.json()["message"] == "User already exists"

    @allure.title("Создание пользователя с пропущенными обязательными полями")
    def test_create_user_missing_fields(self, api):

        payloads = [
            {"password": "pass123", "name": "User"},
            {"email": "a@b.com", "name": "User"},
            {"email": "a@b.com", "password": "pass123"},
        ]

        for payload in payloads:
            r = api.register(**payload)

            assert r.status_code == 403
            assert r.json()["message"] == "Email, password and name are required fields"
