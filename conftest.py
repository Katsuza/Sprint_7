import pytest
from api.courier_client import CourierClient
from user_generator import generate_courier_payload


@pytest.fixture
def courier():
    client = CourierClient()
    payload = generate_courier_payload()

    create_response = client.create_courier(payload)
    assert create_response.status_code == 201

    login_response = client.login_courier({
        "login": payload["login"],
        "password": payload["password"]
    })

    courier_id = login_response.json()["id"]

    yield {
        "login": payload["login"],
        "password": payload["password"],
        "id": courier_id
    }

    client.delete_courier(courier_id)
