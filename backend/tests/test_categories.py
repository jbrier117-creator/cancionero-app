def test_category_admin_routes(client):
    admin_payload = {
        "email": "admin2@example.com",
        "password": "adminpass",
        "full_name": "Admin Two",
        "role": "admin",
    }
    client.post("/api/auth/register", json=admin_payload)
    login_response = client.post(
        "/api/auth/login",
        data={"username": admin_payload["email"], "password": admin_payload["password"]},
    )
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post("/api/categories", json={"name": "Praise"}, headers=headers)
    assert create_response.status_code == 200
    assert create_response.json()["name"] == "Praise"

    list_response = client.get("/api/categories")
    assert list_response.status_code == 200
    assert any(category["name"] == "Praise" for category in list_response.json())
