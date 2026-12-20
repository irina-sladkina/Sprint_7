from datetime import date, timedelta


ORDER_DATA = {
    "firstName": "Irina",
    "lastName": "Test",
    "address": "Москва, улица Ленина, 10",
    "metroStation": 4,
    "phone": "+79990000000",
    "rentTime": 2,
    "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
    "comment": "Тестовый заказ Sprint_7"
}

ORDER_COLORS = [
    ["BLACK"],
    ["GREY"],
    ["BLACK", "GREY"],
    []
]

COURIER_CREATED = {"ok": True}

COURIER_ALREADY_EXISTS = "Этот логин уже используется"
COURIER_MISSING_DATA = "Недостаточно данных для создания учетной записи"
LOGIN_MISSING_DATA = "Недостаточно данных для входа"
COURIER_NOT_FOUND = "Учетная запись не найдена"