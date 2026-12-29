from fastapi.testclient import TestClient

from flowpilot.main import app, workflows

client = TestClient(app)


def setup_function() -> None:
    workflows.clear()


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_workflow() -> None:
    response = client.post(
        "/workflows",
        json={"name": "Example workflow", "actions": [{"type": "log", "message": "hello"}]},
    )
    assert response.status_code == 201
    workflow = response.json()
    assert workflow["name"] == "Example workflow"
    assert workflow["id"]

    listed = client.get("/workflows")
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_run_workflow() -> None:
    created = client.post(
        "/workflows",
        json={"name": "Run me", "actions": [{"type": "log", "message": "hello"}]},
    ).json()

    response = client.post(f"/workflows/{created['id']}/run")
    assert response.status_code == 200
    assert response.json()["results"][0]["message"] == "hello"


def test_missing_workflow_returns_404() -> None:
    response = client.get("/workflows/missing")
    assert response.status_code == 404
