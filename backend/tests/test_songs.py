def test_song_crud_with_auth(client):
    register_payload = {
        "email": "user@example.com",
        "password": "securepass",
        "full_name": "Test User",
        "role": "user",
    }
    client.post("/api/auth/register", json=register_payload)

    auth_response = client.post(
        "/api/auth/login",
        data={"username": register_payload["email"], "password": register_payload["password"]},
    )
    assert auth_response.status_code == 200
    token = auth_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    song_payload = {
        "title": "Canción de prueba",
        "artist": "Autor",
        "lyrics": "Letra de prueba.",
        "category": "Worship",
    }
    create_response = client.post("/api/songs", json=song_payload, headers=headers)
    assert create_response.status_code == 200
    assert create_response.json()["title"] == song_payload["title"]

    list_response = client.get("/api/songs")
    assert list_response.status_code == 200
    assert any(song["title"] == song_payload["title"] for song in list_response.json())
