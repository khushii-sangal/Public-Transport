import { useState } from "react";
import "./App.css";

function App() {
  const [formData, setFormData] = useState({
    line_id: "",
    stop_id: "",
    stop_position: 1,
    trip_direction: "Forward",
    vehicle_seats: 40,
    trip_departure_hour: 8,
    trip_arrival_hour: 9,
    arrival_hour: 8,
    departure_hour: 8,
    year: 2026,
    month: 1,
    day_of_month: 1,
    week_of_year: 1,
    day_of_week: "Monday",
    is_weekend: "No",
    is_peak_hour: "Yes",
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (e) => {
    const { name, value } = e.target;

    const numberFields = [
      "stop_position",
      "vehicle_seats",
      "trip_departure_hour",
      "trip_arrival_hour",
      "arrival_hour",
      "departure_hour",
      "year",
      "month",
      "day_of_month",
      "week_of_year",
    ];

    setFormData({
      ...formData,
      [name]: numberFields.includes(name) ? Number(value) : value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Prediction failed");
      }

      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="navbar">
        <div className="logo">
          🚆 <span>TransitPredict</span>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          Backend Connected
        </div>
      </header>

      <main className="container">
        <section className="hero">
          <div>
            <p className="eyebrow">AI-POWERED TRANSPORT ANALYTICS</p>
            <h1>Public Transport<br />Passenger Prediction</h1>
            <p className="hero-text">
              Predict passenger demand and identify crowd levels
              using machine learning.
            </p>
          </div>

          <div className="hero-icon">
            🚍
          </div>
        </section>

        <section className="content-grid">
          <div className="card">
            <div className="card-header">
              <div>
                <h2>Passenger Prediction</h2>
                <p>Enter trip information to generate a prediction.</p>
              </div>
            </div>

            <form onSubmit={handleSubmit}>
              <h3>Route Information</h3>

              <div className="form-grid">
                <div className="form-group">
                  <label>Line ID</label>
                  <input
                    type="text"
                    name="line_id"
                    placeholder="e.g. L01"
                    value={formData.line_id}
                    onChange={handleChange}
                    required
                  />
                </div>

                <div className="form-group">
                  <label>Stop ID</label>
                  <input
                    type="text"
                    name="stop_id"
                    placeholder="e.g. ST01"
                    value={formData.stop_id}
                    onChange={handleChange}
                    required
                  />
                </div>

                <div className="form-group">
                  <label>Stop Position</label>
                  <input
                    type="number"
                    name="stop_position"
                    value={formData.stop_position}
                    onChange={handleChange}
                    min="1"
                  />
                </div>

                <div className="form-group">
                  <label>Trip Direction</label>
                  <select
                    name="trip_direction"
                    value={formData.trip_direction}
                    onChange={handleChange}
                  >
                    <option>Forward</option>
                    <option>Reverse</option>
                  </select>
                </div>

                <div className="form-group">
                  <label>Vehicle Seats</label>
                  <input
                    type="number"
                    name="vehicle_seats"
                    value={formData.vehicle_seats}
                    onChange={handleChange}
                    min="1"
                  />
                </div>
              </div>

              <h3>Trip Timing</h3>

              <div className="form-grid">
                <div className="form-group">
                  <label>Trip Departure Hour</label>
                  <input
                    type="number"
                    name="trip_departure_hour"
                    value={formData.trip_departure_hour}
                    onChange={handleChange}
                    min="0"
                    max="23"
                  />
                </div>

                <div className="form-group">
                  <label>Trip Arrival Hour</label>
                  <input
                    type="number"
                    name="trip_arrival_hour"
                    value={formData.trip_arrival_hour}
                    onChange={handleChange}
                    min="0"
                    max="23"
                  />
                </div>

                <div className="form-group">
                  <label>Arrival Hour</label>
                  <input
                    type="number"
                    name="arrival_hour"
                    value={formData.arrival_hour}
                    onChange={handleChange}
                    min="0"
                    max="23"
                  />
                </div>

                <div className="form-group">
                  <label>Departure Hour</label>
                  <input
                    type="number"
                    name="departure_hour"
                    value={formData.departure_hour}
                    onChange={handleChange}
                    min="0"
                    max="23"
                  />
                </div>
              </div>

              <h3>Date Information</h3>

              <div className="form-grid">
                <div className="form-group">
                  <label>Year</label>
                  <input
                    type="number"
                    name="year"
                    value={formData.year}
                    onChange={handleChange}
                  />
                </div>

                <div className="form-group">
                  <label>Month</label>
                  <input
                    type="number"
                    name="month"
                    value={formData.month}
                    onChange={handleChange}
                    min="1"
                    max="12"
                  />
                </div>

                <div className="form-group">
                  <label>Day of Month</label>
                  <input
                    type="number"
                    name="day_of_month"
                    value={formData.day_of_month}
                    onChange={handleChange}
                    min="1"
                    max="31"
                  />
                </div>

                <div className="form-group">
                  <label>Week of Year</label>
                  <input
                    type="number"
                    name="week_of_year"
                    value={formData.week_of_year}
                    onChange={handleChange}
                    min="1"
                    max="53"
                  />
                </div>

                <div className="form-group">
                  <label>Day of Week</label>
                  <select
                    name="day_of_week"
                    value={formData.day_of_week}
                    onChange={handleChange}
                  >
                    <option>Monday</option>
                    <option>Tuesday</option>
                    <option>Wednesday</option>
                    <option>Thursday</option>
                    <option>Friday</option>
                    <option>Saturday</option>
                    <option>Sunday</option>
                  </select>
                </div>

                <div className="form-group">
                  <label>Weekend</label>
                  <select
                    name="is_weekend"
                    value={formData.is_weekend}
                    onChange={handleChange}
                  >
                    <option>No</option>
                    <option>Yes</option>
                  </select>
                </div>

                <div className="form-group">
                  <label>Peak Hour</label>
                  <select
                    name="is_peak_hour"
                    value={formData.is_peak_hour}
                    onChange={handleChange}
                  >
                    <option>Yes</option>
                    <option>No</option>
                  </select>
                </div>
              </div>

              <button type="submit" className="predict-btn" disabled={loading}>
                {loading ? "Predicting..." : "🚀 Predict Passenger Demand"}
              </button>
            </form>
          </div>

          <div className="result-card">
            <div className="result-header">
              <h2>Prediction Result</h2>
              <span>AI MODEL</span>
            </div>

            {!result && !error && (
              <div className="empty-result">
                <div className="big-icon">📊</div>
                <h3>No prediction yet</h3>
                <p>
                  Fill in the trip details and click the prediction
                  button to see the result.
                </p>
              </div>
            )}

            {error && (
              <div className="error-box">
                <strong>Prediction Error</strong>
                <p>{error}</p>
              </div>
            )}

            {result && (
              <div className="result-content">
                <div className="prediction-box">
                  <p>Prediction Response</p>

                  {Object.entries(result).map(([key, value]) => (
                    <div className="result-row" key={key}>
                      <span>{key.replaceAll("_", " ")}</span>
                      <strong>{String(value)}</strong>
                    </div>
                  ))}
                </div>

                <div className="success-message">
                  ✓ Prediction generated successfully
                </div>
              </div>
            )}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;