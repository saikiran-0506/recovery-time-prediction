import math

import pandas as pd
from flask import Flask, jsonify, render_template, request

from model import FEATURES, train

app = Flask(__name__)
model, model_name, metrics = train()

def validate(data):
    if not isinstance(data, dict):
        return None, "Send a JSON object."
    row = {}
    for name, (low, high) in FEATURES.items():
        try:
            value = float(data[name])
        except (KeyError, TypeError, ValueError):
            return None, f"'{name}' must be a number."
        if not math.isfinite(value) or not low <= value <= high:
            return None, f"'{name}' must be between {low} and {high}."
        row[name] = value
    return row, None

def predict_days(row):
    return round(float(model.predict(pd.DataFrame([row]))[0]), 1)

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/predict")
def predict():
    row, error = validate(request.get_json(silent=True))
    if error:
        return jsonify(error=error), 400
    # How the estimate changes with severity, other inputs fixed (for the chart)
    by_severity = [predict_days({**row, "severity": s}) for s in range(1, 6)]
    return jsonify(recovery_days=predict_days(row), by_severity=by_severity)

@app.get("/api/metrics")
def get_metrics():
    return jsonify(selected=model_name, models=metrics)

if __name__ == "__main__":
    app.run()
