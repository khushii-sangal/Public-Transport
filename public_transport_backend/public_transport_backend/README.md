# Public Transport Passenger Prediction — Backend

This backend is prepared for **Member 3: Backend & Database**.

## Your responsibilities covered

- Database design
- Store transport/prediction data
- REST APIs
- Passenger prediction endpoint
- Crowd classification
- Connect ML model to backend
- SQLite by default
- MySQL option included
- FastAPI primary API
- Flask alternative API

## Project structure

```text
public_transport_backend/
│
├── app_fastapi.py
├── app_flask.py
├── database.py
├── schemas.py
├── services.py
├── train_model.py
├── seed_results.py
├── mysql_schema.sql
├── requirements.txt
├── .env.example
├── data/
└── models/
```

## 1. Install

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 2. Add the original dataset

Put the original cleaned CSV used by the ML notebook inside `data/`:

```text
data/cleaned_public_transport_dataset (3).csv
```

Then train the model:

```bash
python train_model.py
```

This creates:

```text
models/passenger_model.joblib
```

## 3. Start FastAPI

```bash
uvicorn app_fastapi:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

## 4. API endpoints

### GET /
Backend status.

### GET /health
Health check.

### POST /api/predict
Predict passenger count and crowd level.

Example JSON:

```json
{
  "line_id": "L1",
  "stop_id": "S10",
  "stop_position": 3,
  "trip_direction": "Forward",
  "vehicle_seats": 100,
  "trip_departure_hour": 8,
  "trip_arrival_hour": 9,
  "arrival_hour": 8,
  "departure_hour": 8,
  "year": 2026,
  "month": 9,
  "day_of_month": 6,
  "week_of_year": 36,
  "day_of_week": "Sunday",
  "is_weekend": "Yes",
  "is_peak_hour": "No"
}
```

Response:

```json
{
  "prediction_id": 1,
  "predicted_passengers": 42.31,
  "predicted_load_factor": 0.4231,
  "crowd_level": "Medium"
}
```

### GET /api/predictions?limit=20
Returns saved predictions.

### GET /api/dashboard
Returns summary statistics for the frontend dashboard.

## 5. Crowd classification

The logic follows the supplied ML notebook:

- `< 0.30` → Low
- `0.30–<0.70` → Medium
- `0.70–<1.00` → High
- `>= 1.00` → Overcrowded

Load factor:

```text
predicted_passengers / vehicle_seats
```

## 6. SQLite

SQLite works automatically. No MySQL setup is required.

The database file is:

```text
transport.db
```

## 7. MySQL

Create the database/table using:

```text
mysql_schema.sql
```

Then set environment variables:

```text
DB_TYPE=mysql
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=transport_db
```

## 8. Flask alternative

Run:

```bash
python app_flask.py
```

Flask API runs on:

```text
http://127.0.0.1:5000
```

## Important

The supplied notebook contains a few execution-order issues (`target` is assigned after it is used and `X_train_encoded` is referenced before creation). This backend uses the same selected features and Random Forest configuration but puts preprocessing into a single scikit-learn Pipeline so the API can safely use the trained encoder + model together.
