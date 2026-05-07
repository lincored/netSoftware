import requests
import pytest


BASE_URL = "http://localhost:8080"


def test_api_gateway_devices():
    # Проверяем, что /api/devices возвращает 200 и ожидаемый JSON
    response = requests.get(f"{BASE_URL}/api/devices")
    assert response.status_code == 200, f"Ожидался 200, но получили {response.status_code}: {response.text}"

    data = response.json()
    assert "service" in data, "В ответе должен быть ключ 'service'"
    assert data["service"] == "devices"
    assert "data" in data, "В ответе должен быть ключ 'data'"
    assert isinstance(data["data"], list), "data должен быть списком"
