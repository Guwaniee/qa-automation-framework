from utils.config import BASE_URL
from utils.helpers import get_request


def test_get_all_carts():
    response = get_request(f"{BASE_URL}/carts")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)


def test_get_single_cart():
    response = get_request(f"{BASE_URL}/carts/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1