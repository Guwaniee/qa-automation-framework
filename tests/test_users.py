from utils.config import BASE_URL
from utils.helpers import get_request


def test_get_all_users():
    response = get_request(f"{BASE_URL}/users")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0


def test_get_single_user():
    response = get_request(f"{BASE_URL}/users/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "email" in data