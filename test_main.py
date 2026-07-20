from fastapi.testclient import TestClient
from main import app, is_valid_url, generate_short_code

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "URL Shortener API is running"}


def test_is_valid_url():
    # assert a valid URL returns True
    assert is_valid_url("https://www.example.com") is True
    # assert an invalid URL returns False
    assert is_valid_url("invalid-url") is False


def test_generate_short_code():
    # assert the code length is 6
    assert len(generate_short_code()) == 6
    # assert the code only contains letters/digits
    assert generate_short_code().isalnum() is True


def test_shorten_url_valid():
    # send a POST request to /shorten with a valid URL
    response = client.post("/shorten", json={"url": "https://www.example.com"})
    # assert status_code is 200
    assert response.status_code == 200
    # assert "short_code" is in the response JSON
    assert "short_code" in response.json()


def test_shorten_url_invalid():
    # send a POST request to /shorten with an invalid URL
    response = client.post("/shorten", json={"url": "invalid-url"})
    # assert status_code is 400
    assert response.status_code == 400


def test_expand_url_not_found():
    # send a GET request to a fake short_code
    response = client.get("/fakecode")
    # assert status_code is 404
    assert response.status_code == 404