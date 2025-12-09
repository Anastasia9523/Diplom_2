import allure


@allure.feature("Создание заказа")
class TestOrderCreation:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_authorized(self, api, new_user):
        ingredients = api.get_ingredients().json()["data"]
        ids = [ingredients[0]["_id"], ingredients[1]["_id"]]

        r = api.create_order(ids, token=new_user["token"])

        assert r.status_code == 200
        body = r.json()
        assert body["success"] is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_not_auth(self, api):
        ingredients = api.get_ingredients().json()["data"]
        ids = [ingredients[0]["_id"]]

        r = api.create_order(ids)

        # фактическое поведение сервера — заказ создаётся успешно
        assert r.status_code == 200
        assert r.json()["success"] is True


    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, api, new_user):
        ingredients = api.get_ingredients().json()["data"]
        ids = [ingredients[0]["_id"], ingredients[2]["_id"]]

        r = api.create_order(ids, token=new_user["token"])

        assert r.status_code == 200
        assert r.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients(self, api, new_user):
        r = api.create_order([], token=new_user["token"])

        assert r.status_code == 400
        assert r.json()["success"] is False
        assert r.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_hash(self, api, new_user):
        r = api.create_order(["BAD_INGREDIENT_HASH"], token=new_user["token"])

        assert r.status_code == 500
