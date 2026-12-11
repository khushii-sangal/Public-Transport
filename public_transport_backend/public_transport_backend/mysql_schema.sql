CREATE DATABASE IF NOT EXISTS transport_db;
USE transport_db;

CREATE TABLE IF NOT EXISTS predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    line_id VARCHAR(100),
    stop_id VARCHAR(100),
    stop_position DOUBLE,
    trip_direction VARCHAR(50),
    vehicle_seats DOUBLE,
    trip_departure_hour DOUBLE,
    trip_arrival_hour DOUBLE,
    arrival_hour DOUBLE,
    departure_hour DOUBLE,
    year INT,
    month INT,
    day_of_month INT,
    week_of_year INT,
    day_of_week VARCHAR(30),
    is_weekend VARCHAR(10),
    is_peak_hour VARCHAR(10),
    predicted_passengers DOUBLE,
    predicted_load_factor DOUBLE,
    crowd_level VARCHAR(30),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
