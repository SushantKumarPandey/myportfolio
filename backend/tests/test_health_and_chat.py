import os

os.environ.setdefault("DATABASE_URL", "sqlite:///./test_portfolio.db")

from fastapi.testclient import TestClient  # noqa: E402

from app.db.seed import seed  # noqa: E402
from app.main import app  # noqa: E402

seed()
client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_projects_seeded():
    r = client.get("/api/projects")
    assert r.status_code == 200
    slugs = {p["slug"] for p in r.json()}
    assert {"echodash", "paraphraser-rephrasefluxki", "fin-learn"} <= slugs


def test_chat_answers_from_seed():
    r = client.post("/api/chat", json={"message": "Tell me about EchoDash"})
    assert r.status_code == 200
    assert "EchoDash" in r.json()["answer"]
    assert "echodash" in r.json()["sources"]
