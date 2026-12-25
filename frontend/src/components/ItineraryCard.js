
import React, { useEffect, useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:5000";

function ItineraryCard({ day }) {
  const [imageUrl, setImageUrl] = useState(null);
  const [loadingImage, setLoadingImage] = useState(false);
  const [imageError, setImageError] = useState("");

  useEffect(() => {
    return () => {
      if (imageUrl) {
        URL.revokeObjectURL(imageUrl);
      }
    };
  }, [imageUrl]);

  const handleGenerateImage = async () => {
    setLoadingImage(true);
    setImageError("");

    try {
      const response = await axios.post(
        `${API_URL}/generate-image`,
        {
          prompt:
            day.image_prompt ||
            `${day.title}, realistic travel photography`
        },
        {
          responseType: "blob",
          timeout: 180000
        }
      );

      if (!response.data.type.startsWith("image/")) {
        const errorText = await response.data.text();

        let message = "Invalid image response from server.";

        try {
          const errorData = JSON.parse(errorText);
          message = errorData.error || message;
        } catch {
          // Keep the default error message.
        }

        throw new Error(message);
      }

      const newUrl = URL.createObjectURL(response.data);

      setImageUrl((oldUrl) => {
        if (oldUrl) {
          URL.revokeObjectURL(oldUrl);
        }

        return newUrl;
      });

    } catch (err) {
      console.error("Image generation failed:", err);

      let message =
        err.response?.data?.error ||
        err.message ||
        "Could not generate this image.";

      if (err.response?.data instanceof Blob) {
        try {
          const errorText = await err.response.data.text();
          const errorData = JSON.parse(errorText);
          message = errorData.error || message;
        } catch {
          // Retain the existing error message.
        }
      }

      setImageError(message);

    } finally {
      setLoadingImage(false);
    }
  };

  return (
    <div
      style={{
        border: "1px solid #ddd",
        borderRadius: "10px",
        padding: "20px",
        marginBottom: "20px"
      }}
    >
      <h3>
        Day {day.day}: {day.title}
      </h3>

      {imageUrl && (
        <img
          src={imageUrl}
          alt={day.title}
          style={{
            width: "100%",
            maxHeight: "350px",
            objectFit: "cover",
            borderRadius: "8px",
            marginBottom: "10px"
          }}
        />
      )}

      {loadingImage && (
        <p>
          Generating your travel image. Please wait...
        </p>
      )}

      <button
        onClick={handleGenerateImage}
        disabled={loadingImage}
        style={{ marginBottom: "15px" }}
      >
        {loadingImage
          ? "Generating image..."
          : imageUrl
            ? "Regenerate image"
            : "Generate day image"}
      </button>

      {imageError && (
        <p style={{ color: "red" }}>
          {imageError}
        </p>
      )}

      <h4>Activities</h4>

      {Array.isArray(day.activities) &&
        day.activities.map((activity, index) => (
          <div key={index} style={{ marginBottom: "12px" }}>
            <strong>{activity.time}</strong>
            <p><strong>{activity.place}</strong></p>
            <p>{activity.description}</p>
          </div>
        ))}

      <h4>Local food</h4>
      <p>{day.food}</p>

      <h4>Estimated daily cost</h4>
      <p>
        ₹{Number(day.estimated_cost || 0).toLocaleString("en-IN")}
      </p>
    </div>
  );
}

export default ItineraryCard;
