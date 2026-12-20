import allure

from api.order_api import OrderAPI


@allure.epic("API Яндекс Самокат")
@allure.feature("Получение списка заказов")
class TestOrderList:

    @allure.title("Успешное получение списка заказов")
    def test_get_orders_list(self):
        response = OrderAPI.get_orders()

        assert response.status_code == 200

        response_body = response.json()

        assert "orders" in response_body
        assert isinstance(response_body["orders"], list)