from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    line_id: str
    stop_id: str
    stop_position: float = 1
    trip_direction: str = "Forward"
    vehicle_seats: float = Field(gt=0)
    trip_departure_hour: float = 8
    trip_arrival_hour: float = 9
    arrival_hour: float = 8
    departure_hour: float = 8
    year: int = 2026
    month: int = 1
    day_of_month: int = 1
    week_of_year: int = 1
    day_of_week: str = "Monday"
    is_weekend: str = "No"
    is_peak_hour: str = "Yes"

class PredictionResponse(BaseModel):
    prediction_id: int | None = None
    predicted_passengers: float
    predicted_load_factor: float
    crowd_level: str
