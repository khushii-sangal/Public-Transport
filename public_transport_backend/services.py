from pathlib import Path
import joblib
import pandas as pd

FEATURES = [
    "line_id", "stop_id", "stop_position", "trip_direction",
    "vehicle_seats", "trip_departure_hour", "trip_arrival_hour",
    "arrival_hour", "departure_hour", "year", "month", "day_of_month",
    "week_of_year", "day_of_week", "is_weekend", "is_peak_hour"
]

MODEL_PATH = Path("models/passenger_model.joblib")


def load_ml_model(model_path: Path = MODEL_PATH):
    """Model bundle load karta hai"""
    if not Path(model_path).exists():
        raise FileNotFoundError(
            f"ML model not found at {model_path}. Run: python train_model.py "
            "after placing the original transport CSV in data/."
        )
    return joblib.load(model_path)


def crowd_level(load_factor: float) -> str:
    if load_factor < 0.30:
        return "Low"
    elif load_factor < 0.70:
        return "Medium"
    elif load_factor < 1.00:
        return "High"
    return "Overcrowded"


def predict_passengers(data: dict, model_bundle: dict = None) -> dict:

    if model_bundle is None:
        model_bundle = load_ml_model(MODEL_PATH)

    model = model_bundle["model"]
    X = pd.DataFrame([{f: data[f] for f in FEATURES}])
    prediction = max(0.0, float(model.predict(X)[0]))
    seats = float(data["vehicle_seats"])
    load_factor = prediction / seats if seats > 0 else 0.0

    return {
        "predicted_passengers": round(prediction, 2),
        "predicted_load_factor": round(load_factor, 4),
        "crowd_level": crowd_level(load_factor),
    }


def save_prediction(conn, data: dict, result: dict) -> int:
    columns = FEATURES + [
        "predicted_passengers", "predicted_load_factor", "crowd_level"
    ]
    values = [data[f] for f in FEATURES] + [
        result["predicted_passengers"],
        result["predicted_load_factor"],
        result["crowd_level"],
    ]
    placeholders = ",".join(["?"] * len(columns))
    cur = conn.cursor()
    cur.execute(
        f"INSERT INTO predictions ({','.join(columns)}) VALUES ({placeholders})",
        values
    )
    conn.commit()
    return cur.lastrowid


def get_dashboard_summary(conn) -> dict:
    row = conn.execute("""
        SELECT
            COUNT(*) AS total_predictions,
            ROUND(AVG(predicted_passengers), 2) AS avg_passengers,
            ROUND(MAX(predicted_passengers), 2) AS max_passengers,
            SUM(CASE WHEN crowd_level='Overcrowded' THEN 1 ELSE 0 END) AS overcrowded,
            SUM(CASE WHEN crowd_level='High' THEN 1 ELSE 0 END) AS high,
            SUM(CASE WHEN crowd_level='Medium' THEN 1 ELSE 0 END) AS medium,
            SUM(CASE WHEN crowd_level='Low' THEN 1 ELSE 0 END) AS low
        FROM predictions
    """).fetchone()
    return dict(row) if row else {}