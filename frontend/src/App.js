
import React, { useState } from "react";
import Input from "./components/Input";
import ItineraryCard from "./components/ItineraryCard";

function App() {
  const [itinerary, setItinerary] = useState(null);
  const [budget, setBudget] = useState("");
  const [days, setDays] = useState("");
  const [destination, setDestination] = useState("");

  const handleItinerary = (data, formData) => {
    setItinerary(data);
    setBudget(formData.budget);
    setDays(formData.days);
    setDestination(formData.dest);
  };

  const renderBudgetNote = (note) => {
    if (!note) return null;

    if (typeof note === "string") {
      return <p>{note}</p>;
    }

    if (typeof note === "object" && !Array.isArray(note)) {
      return (
        <div>
          {note.breakdown && (
            <p>
              <strong>Budget breakdown:</strong> {note.breakdown}
            </p>
          )}

          {note.tips && (
            <p>
              <strong>Budget tips:</strong>{" "}
              {Array.isArray(note.tips)
                ? note.tips.join(" • ")
                : note.tips}
            </p>
          )}
        </div>
      );
    }

    return null;
  };

  return (
    <div
      className="App"
      style={{
        maxWidth: "900px",
        margin: "auto",
        padding: "24px",
        fontFamily: "Arial, sans-serif"
      }}
    >
      <h1>AI Buddy Travel</h1>

      <p>
        Generate a personalized travel itinerary based on your
        destination, number of days and budget.
      </p>

      <Input onItineraryGenerated={handleItinerary} />

      {itinerary && (
        <div style={{ marginTop: "30px" }}>
          <h2>
            {days}-Day Itinerary for {destination}
          </h2>

          <p>
            Budget: ₹
            {Number(budget).toLocaleString("en-IN")}
          </p>

          {Array.isArray(itinerary.days) &&
            itinerary.days.map((day, index) => (
              <ItineraryCard
                key={day.day || index}
                day={day}
              />
            ))}

          <hr />

          <h3>
            Estimated total: ₹
            {Number(
              itinerary.total_estimated_cost || 0
            ).toLocaleString("en-IN")}
          </h3>

          {renderBudgetNote(itinerary.budget_note)}

          <small>
            Costs are AI-generated estimates, not verified live prices.
          </small>
        </div>
      )}
    </div>
  );
}

export default App;
