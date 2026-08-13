from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_and_list_emotions() -> None:
    create_response = client.post(
        "/emotions", json={"label": "Happy", "intensity": 88}
    )

    assert create_response.status_code == 200
    payload = create_response.json()
    assert payload["label"] == "Happy"
    assert payload["intensity"] == 88
    assert isinstance(payload["id"], int)

    list_response = client.get("/emotions")
    assert list_response.status_code == 200
    assert any(item["id"] == payload["id"] for item in list_response.json())


def test_reject_blank_label() -> None:
    response = client.post("/emotions", json={"label": "   ", "intensity": 40})

    assert response.status_code == 422
