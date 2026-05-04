def test_health_endpoints(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["api"] is True


def test_register_and_login(client):
    payload = {
        "email": "admin@example.com",
        "password": "test-password",
        "full_name": "Admin User",
        "role": "admin",
    }
    register_response = client.post("/api/auth/register", json=payload)
    assert register_response.status_code == 200
    assert register_response.json()["email"] == payload["email"]
    assert register_response.json()["role"] == payload["role"]

    login_response = client.post(
        "/api/auth/login",
        data={"username": payload["email"], "password": payload["password"]},
    )
    assert login_response.status_code == 200
    assert "access_token" in login_response.json()
