from app import app

def test_home_page():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"DevOps E2E Demo App" in response.data

def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_version_api():
    response = app.test_client().get("/api/version")
    assert response.status_code == 200
    assert response.json["app"] == "devops-e2e-demo"
