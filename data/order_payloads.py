VALID_ORDER_BASE = {
    "firstName": "Ivan",
    "lastName": "Ivanov",
    "address": "Moscow",
    "metroStation": "4",
    "phone": "+79999999999",
    "rentTime": 5,
    "deliveryDate": "2025-12-01",
    "comment": "Believe it!"
}

ORDER_WITH_BLACK_COLOR = {
    **VALID_ORDER_BASE,
    "color": ["BLACK"]
}

ORDER_WITH_GREY_COLOR = {
    **VALID_ORDER_BASE,
    "color": ["GREY"]
}

ORDER_WITH_BOTH_COLORS = {
    **VALID_ORDER_BASE,
    "color": ["BLACK", "GREY"]
}

ORDER_WITHOUT_COLOR = {
    **VALID_ORDER_BASE
}

ORDER_CREATE_PAYLOADS = [
    ORDER_WITH_BLACK_COLOR,
    ORDER_WITH_GREY_COLOR,
    ORDER_WITH_BOTH_COLORS,
    ORDER_WITHOUT_COLOR
]
