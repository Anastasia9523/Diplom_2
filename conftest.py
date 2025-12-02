import pytest
from api_client import ApiClient
from helpers import random_string


@pytest.fixture
def api():
    return ApiClient()


@pytest.fixture
def new_user(api):
    
    email = f"{random_string()}@example.com"
    password = "Password123"
    name = "TestUser"

    response = api.register(email, password, name)
    token = response.json().get("accessToken")

    return {
        "email": email,
        "password": password,
        "name": name,
        "token": token
    }
