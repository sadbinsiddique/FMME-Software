from uuid import uuid4


def test_health_check(client) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_user(client) -> None:
    email = f"user-{uuid4()}@example.com"
    response = client.post(
        "/users/",
        json={"email": email, "username": "user1", "password": "secret123"},
    )
    assert response.status_code == 201
    payload = response.json()
    assert payload["email"] == email
    assert payload["username"] == "user1"
    assert "id" in payload


def test_login_user(client) -> None:
    email = f"user-{uuid4()}@example.com"
    client.post(
        "/users/",
        json={"email": email, "username": "user1", "password": "secret123"},
    )

    response = client.post(
        "/auth/login",
        json={"email": email, "password": "secret123"},
    )
    assert response.status_code == 200
    payload = response.json()
    assert "access_token" in payload
    assert payload["token_type"] == "bearer"
