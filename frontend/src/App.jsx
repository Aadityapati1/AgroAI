
import { useState } from "react";
import Chatbot from "./Chatbot";
import "./App.css";

function App() {
  const [formData, setFormData] = useState({
    N: "",
    P: "",
    K: "",
    temperature: "",
    humidity: "",
    ph: "",
    rainfall: "",
  });

  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    setLoading(true);
    setResult(null);
    setError("");

    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(
          Object.fromEntries(
            Object.entries(formData).map(([key, value]) => [
              key,
              Number(value),
            ])
          )
        ),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail?.[0]?.msg || "Prediction failed.");
      }

      setResult(data);

    } catch (err) {
      setError(err.message || "Unable to connect to AgroAI server.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">

      {/* Navigation */}
      <nav className="navbar">
        <h2>🌱 AgroAI</h2>
        <span>Smart Agriculture Assistant</span>
      </nav>

      {/* Hero Section */}
      <header className="hero">
        <h1>Grow Smarter with AgroAI</h1>
        <p>
          AI-powered crop recommendations using soil nutrients
          and weather conditions.
        </p>
      </header>

      {/* Crop Recommendation Section */}
      <main className="container">
        <section className="form-card">

          <h2>Crop Recommendation</h2>
          <p>Enter your soil and environmental details below.</p>

          <form onSubmit={handleSubmit}>

            <div className="form-grid">

              {[
                ["N", "Nitrogen (N)", "e.g. 90"],
                ["P", "Phosphorus (P)", "e.g. 42"],
                ["K", "Potassium (K)", "e.g. 43"],
                ["temperature", "Temperature (°C)", "e.g. 20.87"],
                ["humidity", "Humidity (%)", "e.g. 82"],
                ["ph", "Soil pH", "e.g. 6.5"],
                ["rainfall", "Rainfall (mm)", "e.g. 202.93"],
              ].map(([name, label, placeholder]) => (

                <div className="form-group" key={name}>

                  <label htmlFor={name}>{label}</label>

                  <input
                    id={name}
                    name={name}
                    type="number"
                    step="any"
                    placeholder={placeholder}
                    value={formData[name]}
                    onChange={handleChange}
                    required
                  />

                </div>
              ))}

            </div>

            <button
              type="submit"
              className="predict-btn"
              disabled={loading}
            >
              {loading
                ? "Analyzing..."
                : "Get Crop Recommendation →"}
            </button>

          </form>

          {/* Prediction Result */}
          {result && (
            <div className="message">

              <h3>Recommended Crop</h3>

              <h2>
                🌾{" "}
                {result.recommended_crop.charAt(0).toUpperCase() +
                  result.recommended_crop.slice(1)}
              </h2>

              <p>
                Model Prediction Probability:{" "}
                <strong>
                  {result.prediction_probability}%
                </strong>
              </p>

            </div>
          )}

          {error && (
            <p className="message">{error}</p>
          )}

        </section>
      </main>

      {/* Agricultural RAG Chatbot */}
      <Chatbot />

      {/* Footer */}
      <footer>
        <p>
          © 2026 AgroAI | Intelligent Agriculture Platform
        </p>
      </footer>

    </div>
  );
}

export default App;
