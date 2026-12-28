"""Create a SYNTHETIC dataset. These are not real patient records."""
import numpy as np
import pandas as pd

def make_data(n=1200, seed=42):
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({
        "age": rng.integers(18, 81, n),
        "bmi": rng.normal(26, 4, n).clip(16, 42).round(1),
        "severity": rng.integers(1, 6, n),
        "comorbidities": rng.integers(0, 4, n),
        "physio_sessions": rng.integers(0, 6, n),
    })
    df["recovery_days"] = (
        5 + 0.15 * df.age + 0.3 * (df.bmi - 22).abs() + 6 * df.severity
        + 4 * df.comorbidities - 1.5 * df.physio_sessions + rng.normal(0, 3, n)
    ).clip(lower=1).round().astype(int)
    return df

if __name__ == "__main__":
    make_data().to_csv("data/synthetic_recovery.csv", index=False)
    print("Wrote data/synthetic_recovery.csv")
