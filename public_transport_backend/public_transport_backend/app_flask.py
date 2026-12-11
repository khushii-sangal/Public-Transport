from flask import Flask, jsonify, request
from database import init_db, get_db
from services import predict_passengers, save_prediction, get_dashboard_summary

app = Flask(__name__)
init_db()

@app.get("/")
def root():
    return jsonify({
        "project": "Public Transport Passenger Prediction",
        "status": "running"
    })

@app.get("/health")
def health():
    return jsonify({"status": "healthy"})

@app.post("/api/predict")
def predict():
    try:
        data = request.get_json(force=True)
        result = predict_passengers(data)
        with get_db() as conn:
            prediction_id = save_prediction(conn, data, result)
        result["prediction_id"] = prediction_id
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.get("/api/predictions")
def predictions():
    limit = min(int(request.args.get("limit", 20)), 500)
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM predictions ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return jsonify([dict(row) for row in rows])

@app.get("/api/dashboard")
def dashboard():
    with get_db() as conn:
        return jsonify(get_dashboard_summary(conn))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
