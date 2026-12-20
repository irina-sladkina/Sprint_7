import time

import pytest
import allure
import requests

from api.courier_api import CourierAPI
from api.order_api import OrderAPI
from helpers import generate_courier_data


def request_with_retry(method, *args):
    for attempt in range(3):
        try:
            response = method(*args)

            if response.status_code not in (502, 503, 504):
                return response

            if attempt == 2:
                return response

        except (requests.Timeout, requests.ConnectionError):
            if attempt == 2:
                raise

        time.sleep(2)


@pytest.fixture
def courier_data():
    data = generate_courier_data()

    yield data

    with allure.step("Очистка данных курьера"):
        response = request_with_retry(
            CourierAPI.login_courier,
            {
                "login": data["login"],
                "password": data["password"]
            }
        )

        if response.status_code == 404:
            return

        assert response.status_code == 200, response.text

        courier_id = response.json()["id"]

        delete_response = request_with_retry(
            CourierAPI.delete_courier,
            courier_id
        )

        if delete_response.status_code == 404:
            return

        assert delete_response.status_code == 200
        assert delete_response.json() == {"ok": True}


@pytest.fixture
def registered_courier(courier_data):
    response = CourierAPI.create_courier(courier_data)

    assert response.status_code == 201
    assert response.json() == {"ok": True}

    return courier_data


@pytest.fixture
def order_tracks():
    tracks = []

    yield tracks

    with allure.step("Отмена тестовых заказов"):
        for track in tracks:
            response = OrderAPI.cancel_order(track)

            assert response.status_code == 200
            assert response.json() == {"ok": True}