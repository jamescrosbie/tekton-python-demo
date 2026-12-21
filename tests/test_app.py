import pytest

from app import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_index_says_hello(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Hello from tekton-python-demo"


def test_health_is_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_failing():
    assert False 