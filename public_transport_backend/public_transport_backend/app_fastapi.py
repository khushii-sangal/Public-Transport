from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from database import init_db, get_db
from schemas import PredictionRequest, PredictionResponse
from services import (
    predict_passengers,
    save_prediction,
    get_dashboard_summary,
    load_ml_model
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    
    print("Database initialize ho raha hai...")
    init_db()

    print("ML Model memory mein load ho raha hai...")
    try:
       
        app.state.model = load_ml_model("models/passenger_model.joblib")
        print("Server aur Model ready hai!")
    except Exception as e:
        print(f"Model load karne mein error aaya: {e}")
        app.state.model = None

    yield

    
    print("Application shutdown ho rahi hai...")


app = FastAPI(
    title="Public Transport Passenger Prediction API",
    version="1.0.0",
    description="Backend for passenger-demand prediction and crowd classification.",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "project": "Public Transport Passenger Prediction",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest, request: Request):
    try:
        model_bundle = getattr(request.app.state, "model", None)
        
       
        result = predict_passengers(payload.model_dump(), model_bundle=model_bundle)
        
        with get_db() as conn:
            prediction_id = save_prediction(conn, payload.model_dump(), result)
            
        result["prediction_id"] = prediction_id
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/predictions")
def predictions(limit: int = Query(20, ge=1, le=500)):
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM predictions ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [dict(row) for row in rows]


@app.get("/api/dashboard")
def dashboard():
    with get_db() as conn:
        return get_dashboard_summary(conn)