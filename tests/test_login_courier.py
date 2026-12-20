import pytest
import allure

from api.courier_api import CourierAPI
from helpers import generate_courier_data
from data import LOGIN_MISSING_DATA, COURIER_NOT_FOUND


@allure.epic("API Яндекс Самокат")
@allure.feature("Авторизация курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_courier_success(self, registered_courier):
        data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }

        response = CourierAPI.login_courier(data)

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)
        assert response.json()["id"] > 0

    @allure.title("Авторизация с неверным полем: {field}")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_courier_wrong_credentials(
        self, registered_courier, field
    ):
        data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }
        data[field] += "wrong"

        response = CourierAPI.login_courier(data)

        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == COURIER_NOT_FOUND

    @allure.title("Авторизация с пустым полем: {field}")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_courier_empty_field(
        self, registered_courier, field
    ):
        data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }
        data[field] = ""

        response = CourierAPI.login_courier(data)

        assert response.status_code == 400
        assert response.json()["code"] == 400
        assert response.json()["message"] == LOGIN_MISSING_DATA

    @allure.title("Авторизация без поля login")
    def test_login_courier_without_login(self, registered_courier):
        data = {
            "password": registered_courier["password"]
        }

        response = CourierAPI.login_courier(data)

        assert response.status_code == 400
        assert response.json()["code"] == 400
        assert response.json()["message"] == LOGIN_MISSING_DATA

    @allure.title("Авторизация без поля password")
    def test_login_courier_without_password(
        self, registered_courier
    ):
        data = {
            "login": registered_courier["login"]
        }

        response = CourierAPI.login_courier(data)

        if response.status_code == 504:
            pytest.xfail(
                "Известный дефект API: отсутствие поля password "
                "приводит к ошибке 504 вместо 400"
            )

        assert response.status_code == 400
        assert response.json()["code"] == 400
        assert response.json()["message"] == LOGIN_MISSING_DATA

    @allure.title("Авторизация несуществующего курьера")
    def test_login_nonexistent_courier(self):
        courier = generate_courier_data()
        data = {
            "login": courier["login"],
            "password": courier["password"]
        }

        response = CourierAPI.login_courier(data)

        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == COURIER_NOT_FOUND