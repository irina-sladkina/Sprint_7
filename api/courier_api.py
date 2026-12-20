import requests
import allure

from urls import BASE_URL, CREATE_COURIER, LOGIN_COURIER, DELETE_COURIER


class CourierAPI:

    @staticmethod
    @allure.step("Создание курьера")
    def create_courier(data):
        return requests.post(
            BASE_URL + CREATE_COURIER,
            json=data,
            timeout=40
        )

    @staticmethod
    @allure.step("Авторизация курьера")
    def login_courier(data):
        return requests.post(
            BASE_URL + LOGIN_COURIER,
            json=data,
            timeout=40
        )

    @staticmethod
    @allure.step("Удаление курьера")
    def delete_courier(courier_id):
        return requests.delete(
            BASE_URL + DELETE_COURIER + str(courier_id),
            timeout=40
        )