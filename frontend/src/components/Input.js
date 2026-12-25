
import React, { useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:5000";

function Input({ onItineraryGenerated }) {
  const [budget, setBudget] = useState("");
  const [days, setDays] = useState("");
  const [destination, setDestination] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");

    const numericBudget = Number(budget);
    const numericDays = Number(days);

    if (!destination.trim() || !budget || !days) {
      setError("Please fill in all the fields.");
      return;
    }

    if (!Number.isFinite(numericBudget) || numericBudget <= 0) {
      setError("Please enter a valid budget greater than zero.");
      return;
    }

    if (
      !Number.isInteger(numericDays) ||
      numericDays < 1 ||
      numericDays > 14
    ) {
      setError("Number of days must be between 1 and 14.");
      return;
    }

    setLoading(true);

    try {
      const response = await axios.post(`${API_URL}/`, {
        dest: destination.trim(),
        days: numericDays,
        budget: numericBudget
      }, {
        timeout: 150000
      });

      if (!response.data?.success || !response.data?.itinerary) {
        throw new Error("Invalid itinerary response from server.");
      }

      onItineraryGenerated(response.data.itinerary, {
        budget: numericBudget,
        days: numericDays,
        dest: destination.trim()
      });

    } catch (err) {
      console.error("Itinerary generation failed:", err);

      setError(
        err.response?.data?.error ||
        err.message ||
        "Could not generate the itinerary. Please try again."
      );

    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <div style={{ marginBottom: "15px" }}>
        <label>Budget (INR)</label>
        <br />
        <input
          type="number"
          min="1"
          step="any"
          value={budget}
          onChange={(e) => setBudget(e.target.value)}
          placeholder="Enter your budget"
          required
        />
      </div>

      <div style={{ marginBottom: "15px" }}>
        <label>Number of days</label>
        <br />
        <input
          type="number"
          min="1"
          max="14"
          step="1"
          value={days}
          onChange={(e) => setDays(e.target.value)}
          placeholder="Enter number of days"
          required
        />
      </div>

      <div style={{ marginBottom: "15px" }}>
        <label>Destination</label>
        <br />
        <input
          type="text"
          value={destination}
          onChange={(e) => setDestination(e.target.value)}
          placeholder="Enter destination"
          required
        />
      </div>

      <button type="submit" disabled={loading}>
        {loading ? "Generating itinerary..." : "Generate itinerary"}
      </button>

      {loading && (
        <p>Please wait while AI prepares your travel plan...</p>
      )}

      {error && (
        <p style={{ color: "red" }}>
          {error}
        </p>
      )}
    </form>
  );
}

export default Input;
