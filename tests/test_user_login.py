import allure


@allure.feature("Вход пользователя")
class TestUserLogin:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, api, new_user):
        email = new_user["email"]
        password = new_user["password"]

        r = api.login(email, password)

        assert r.status_code == 200
        body = r.json()
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body
        assert body["user"]["email"].lower() == email.lower()

    @allure.title("Вход с неверным логином и паролем")
    def test_login_wrong_data(self, api):
        r = api.login("wrong@mail.com", "badpassword")

        assert r.status_code == 401
        body = r.json()
        assert body["success"] is False
        assert body["message"] == "email or password are incorrect"
