from app import app

GOOD = {"age": 35, "bmi": 24, "severity": 3, "comorbidities": 0, "physio_sessions": 2}

def test_predict():
    res = app.test_client().post("/api/predict", json=GOOD)
    assert res.status_code == 200
    days = res.get_json()["by_severity"]
    assert days[4] > days[0]

def test_rejects_bad_input():
    client = app.test_client()
    for bad in ({**GOOD, "age": 500}, {**GOOD, "bmi": "nan"}, {}, []):
        assert client.post("/api/predict", json=bad).status_code == 400
