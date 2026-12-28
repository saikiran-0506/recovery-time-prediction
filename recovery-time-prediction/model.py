"""Train and compare regression models on the synthetic data."""
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from generate_data import make_data

# name: (min, max)
FEATURES = {
    "age": (18, 80),
    "bmi": (16, 42),
    "severity": (1, 5),
    "comorbidities": (0, 3),
    "physio_sessions": (0, 5),
}

def train():
    df = make_data()
    X, y = df[list(FEATURES)], df["recovery_days"]
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    models = {
        "linear_regression": LinearRegression(),
        "random_forest": RandomForestRegressor(n_estimators=100, random_state=42),
    }
    metrics = {}
    for name, m in models.items():
        m.fit(X_train, y_train)
        pred = m.predict(X_val)
        metrics[name] = {
            "mae": round(float(mean_absolute_error(y_val, pred)), 2),
            "r2": round(float(r2_score(y_val, pred)), 3),
        }
    best = min(metrics, key=lambda k: metrics[k]["mae"])
    return models[best], best, metrics
