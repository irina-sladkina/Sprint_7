import pytest
import allure

from api.courier_api import CourierAPI
from data import (
    COURIER_CREATED,
    COURIER_ALREADY_EXISTS,
    COURIER_MISSING_DATA
)


@allure.epic("API Яндекс Самокат")
@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, courier_data):
        response = CourierAPI.create_courier(courier_data)

        assert response.status_code == 201
        assert response.json() == COURIER_CREATED

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier(self, registered_courier):
        response = CourierAPI.create_courier(registered_courier)

        assert response.status_code == 409
        assert response.json()["code"] == 409
        assert COURIER_ALREADY_EXISTS in response.json()["message"]

    @allure.title("Создание курьера с существующим логином")
    def test_create_courier_existing_login(self, registered_courier):
        data = registered_courier.copy()
        data["password"] += "new"
        data["firstName"] += "new"

        response = CourierAPI.create_courier(data)

        assert response.status_code == 409
        assert response.json()["code"] == 409
        assert COURIER_ALREADY_EXISTS in response.json()["message"]

    @allure.title("Создание курьера без обязательного поля: {field}")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_missing_field(self, courier_data, field):
        data = courier_data.copy()
        del data[field]

        response = CourierAPI.create_courier(data)

        assert response.status_code == 400
        assert response.json()["code"] == 400
        assert response.json()["message"] == COURIER_MISSING_DATA