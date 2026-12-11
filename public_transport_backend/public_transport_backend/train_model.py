from pathlib import Path
import pandas as pd
import joblib
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline

DATA_DIR = Path("data")
MODEL_DIR = Path("models")
DATA_DIR.mkdir(exist_ok=True)
MODEL_DIR.mkdir(exist_ok=True)

FEATURES = [
    "line_id", "stop_id", "stop_position", "trip_direction",
    "vehicle_seats", "trip_departure_hour", "trip_arrival_hour",
    "arrival_hour", "departure_hour", "year", "month", "day_of_month",
    "week_of_year", "day_of_week", "is_weekend", "is_peak_hour"
]
TARGET = "passengers"

CATEGORICAL_FEATURES = [
    "line_id", "stop_id", "trip_direction",
    "day_of_week", "is_weekend", "is_peak_hour"
]

def create_demo_dataset(n=1500):
    """Fallback so the backend can run even when the original CSV is absent."""
    rng = np.random.default_rng(42)

    hours = rng.integers(5, 23, n)
    seats = rng.choice([40, 50, 60, 80, 100, 120], n)
    weekend = rng.choice(["Yes", "No"], n, p=[0.28, 0.72])
    peak = np.where(
        ((hours >= 7) & (hours <= 10)) | ((hours >= 17) & (hours <= 20)),
        "Yes", "No"
    )

    base = seats * 0.30
    peak_bonus = np.where(peak == "Yes", seats * 0.35, 0)
    weekend_adjust = np.where(weekend == "Yes", -seats * 0.08, 0)
    noise = rng.normal(0, seats * 0.08, n)
    passengers = np.clip(base + peak_bonus + weekend_adjust + noise, 0, seats * 1.25)

    day_names = np.array(
        ["Monday", "Tuesday", "Wednesday", "Thursday",
         "Friday", "Saturday", "Sunday"]
    )

    df = pd.DataFrame({
        "line_id": rng.choice(["L1", "L2", "L3", "L4", "L5"], n),
        "stop_id": rng.choice(["S1", "S2", "S3", "S4", "S5", "S6", "S7"], n),
        "stop_position": rng.integers(1, 15, n),
        "trip_direction": rng.choice(["Forward", "Reverse"], n),
        "vehicle_seats": seats.astype(float),
        "trip_departure_hour": hours.astype(float),
        "trip_arrival_hour": np.minimum(hours + rng.integers(0, 3, n), 23).astype(float),
        "arrival_hour": hours.astype(float),
        "departure_hour": hours.astype(float),
        "year": np.full(n, 2026),
        "month": rng.integers(1, 13, n),
        "day_of_month": rng.integers(1, 29, n),
        "week_of_year": rng.integers(1, 53, n),
        "day_of_week": day_names[rng.integers(0, 7, n)],
        "is_weekend": weekend,
        "is_peak_hour": peak,
        "passengers": passengers
    })
    return df

def load_dataset():
    candidates = [
        DATA_DIR / "cleaned_public_transport_dataset (3).csv",
        DATA_DIR / "transport_dataset.csv",
    ]

    csv_path = next((p for p in candidates if p.exists()), None)

    if csv_path is None:
        print("WARNING: Original CSV not found.")
        print("Creating a demo training dataset so the backend can run.")
        print("For final project accuracy, put the original CSV in data/ and run this again.")
        return create_demo_dataset(), True

    raw = pd.read_csv(csv_path, header=None)

    if raw.shape[1] == 1:
        df = raw.iloc[:, 0].astype(str).str.split(",", expand=True)
        df.columns = df.iloc[0]
        df = df.iloc[1:].reset_index(drop=True)
    else:
        df = raw.copy()

    missing = [c for c in FEATURES + [TARGET] if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing columns: {missing}")

    return df, False

df, is_demo = load_dataset()

X = df[FEATURES].copy()
y = pd.to_numeric(df[TARGET], errors="coerce")

valid = y.notna()
X = X.loc[valid].copy()
y = y.loc[valid].copy()

for col in FEATURES:
    if col not in CATEGORICAL_FEATURES:
        X[col] = pd.to_numeric(X[col], errors="coerce")

X = X.fillna(0)

encoder = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore", sparse_output=False),
            CATEGORICAL_FEATURES
        )
    ],
    remainder="passthrough"
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

model = RandomForestRegressor(
    n_estimators=50,
    max_depth=10,
    random_state=42,
    n_jobs=-1
)

pipeline = Pipeline([
    ("encoder", encoder),
    ("model", model)
])

pipeline.fit(X_train, y_train)

model_path = MODEL_DIR / "passenger_model.joblib"

joblib.dump(
    {
        "model": pipeline,
        "features": FEATURES,
        "demo_model": is_demo
    },
    model_path
)

print()
print("=" * 55)
print("MODEL TRAINING SUCCESSFUL")
print("=" * 55)
print(f"Training rows : {len(X_train)}")
print(f"Testing rows  : {len(X_test)}")
print(f"Model type    : Random Forest Regressor")
print(f"Demo model    : {is_demo}")
print(f"Saved to      : {model_path}")
print("=" * 55)
print()
print("Next command:")
print("uvicorn app_fastapi:app --reload")
