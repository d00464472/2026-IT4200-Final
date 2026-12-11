def test_bug_pokemon(client):
    response = client.get("/pokemon/bug")
    data = response.get_json()
    assert response.status_code == 200
    assert data["count"] > 0
    assert len(data["pokemon"]) == data["count"]


def test_bug_pokemon_types(client):
    pokemon = client.get("/pokemon/bug").get_json()["pokemon"]
    for entry in pokemon:
        assert "Bug" in entry["types"]


def test_bug_pokemon_matches_filter(client):
    bug = client.get("/pokemon/bug").get_json()
    filtered = client.get("/pokemon?type=bug").get_json()
    assert bug == filtered


def test_health_status(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_json(client):
    response = client.get("/health")
    assert response.is_json
    assert response.get_json()["status"] == "healthy"
