from pathlib import Path
import pandas as pd
from database import init_db, get_db


RESULT_FILE = Path("data/final_passenger_predictions.xls")

def seed():
    if not RESULT_FILE.exists():
        print("No result file found. Skipping seed.")
        return

    df = pd.read_csv(RESULT_FILE)
    init_db()

    with get_db() as conn:
        for _, r in df.iterrows():
            conn.execute("""
                INSERT INTO predictions
                (vehicle_seats, predicted_passengers, predicted_load_factor, crowd_level)
                VALUES (?, ?, ?, ?)
            """, (
                float(r["vehicle_seats"]),
                float(r["Predicted_Passengers"]),
                float(r["Predicted_Load_Factor"]),
                str(r["Predicted_Crowd_Level"])
            ))
        conn.commit()
    print(f"Inserted {len(df)} existing prediction rows.")

if __name__ == "__main__":
    seed()
