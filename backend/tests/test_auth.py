from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_login_returns_tokens() -> None:
    response = client.post(
        '/api/v1/auth/login',
        json={'username': 'owner', 'password': 'welcome123'},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload['access_token']
    assert payload['refresh_token']
    assert payload['user']['role'] == 'Owner'


def test_me_requires_valid_token() -> None:
    response = client.get('/api/v1/auth/me', headers={'Authorization': 'Bearer invalid'})
    assert response.status_code == 401
