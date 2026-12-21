from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"The Universe loves, guides and blesses me." in response.data
    assert b"I am a successful AWS DevOps Engineer" in response.data
    assert b"I am wealthy, muscular, healthy, confident and peaceful." in response.data
    assert b"I share love, build wealth" in response.data
    assert b"I am respected, admired" in response.data

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}