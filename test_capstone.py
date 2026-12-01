from fastapi.testclient import TestClient
from api import app
from pipeline import run_pipeline

client = TestClient(app)


def test_pipeline_outputs(tmp_path):
    kpis = run_pipeline(
        db_path=str(tmp_path / "test.db"),
        xlsx_path=str(tmp_path / "test.xlsx"),
        chart_path=str(tmp_path / "test.png"),
    )
    assert kpis["rows"] == 244
    assert kpis["top_day"] == "Sat"
    assert (tmp_path / "test.xlsx").exists()
    assert (tmp_path / "test.png").exists()


def test_api_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}
