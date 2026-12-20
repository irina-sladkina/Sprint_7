import requests
import allure

from urls import BASE_URL, CREATE_ORDER, GET_ORDERS, CANCEL_ORDER


class OrderAPI:

    @staticmethod
    @allure.step("Создание заказа")
    def create_order(data):
        return requests.post(
            BASE_URL + CREATE_ORDER,
            json=data,
            timeout=40
        )

    @staticmethod
    @allure.step("Получение списка заказов")
    def get_orders():
        return requests.get(
            BASE_URL + GET_ORDERS,
            timeout=40
        )

    @staticmethod
    @allure.step("Отмена заказа")
    def cancel_order(track):
        return requests.put(
            BASE_URL + CANCEL_ORDER,
            params={"track": track},
            timeout=40
        )