import pytest
import allure

from api.order_api import OrderAPI
from data import ORDER_DATA, ORDER_COLORS


@allure.epic("API Яндекс Самокат")
@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с цветом: {colors}")
    @pytest.mark.parametrize(
        "colors",
        ORDER_COLORS,
        ids=["black", "grey", "both_colors", "without_color"]
    )
    def test_create_order_with_colors(self, colors, order_tracks):
        data = ORDER_DATA.copy()

        if colors:
            data["color"] = colors

        response = OrderAPI.create_order(data)

        assert response.status_code == 201

        response_body = response.json()

        assert "track" in response_body

        track = response_body["track"]
        order_tracks.append(track)

        assert isinstance(track, int)
        assert track > 0