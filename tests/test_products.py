from utils.config import BASE_URL
from utils.helpers import get_request


def test_get_all_products():
    response = get_request(f"{BASE_URL}/products")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0


def test_get_single_product():
    response = get_request(f"{BASE_URL}/products/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "title" in data
    assert "price" in data


def test_invalid_product():
    response = get_request(f"{BASE_URL}/products/9999")

    assert response.status_code in [200, 404]