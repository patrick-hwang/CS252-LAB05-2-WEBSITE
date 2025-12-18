import { useState } from "react";
import "./styles.css";
import Map from "./Map";
import Login from "./components/Login";
import AIFeatures from "./AIFeatures";

// Use proxy by default; if VITE_API_URL is set, prefix requests with it
const API_URL = (import.meta.env.VITE_API_URL && import.meta.env.VITE_API_URL.trim()) || "";

export default function App() {
  const [showBox, setShowBox] = useState(true);
  const [destination, setDestination] = useState("");
  const [center, setCenter] = useState([51.505, -0.09]);
  const [places, setPlaces] = useState([]);
  const [weather, setWeather] = useState(null);
  const [transInput, setTransInput] = useState("");
  const [transOutput, setTransOutput] = useState("");

  const fetchWeather = async (lat, lon) => {
    try {
      const response = await fetch(`${API_URL}/api/weather?lat=${lat}&lon=${lon}`);
      const data = await response.json();
      if (data.temp !== undefined) {
        setWeather(data);
      } else {
        console.error("Weather API error:", data.error);
      }
    } catch (error) {
      console.error("Fetching weather error:", error);
    }
  };

  const fetchPlaces = async (center) => {
    const [lat, lng] = center;
    try {
      const response = await fetch(`${API_URL}/api/places?lat=${lat}&lng=${lng}`);
      const data = await response.json();
      if (Array.isArray(data)) {
        setPlaces(data);
      } else {
        console.error("Places API error:", data.error);
      }
    } catch (error) {
      console.error("Fetching places error:", error);
    }
  };

  const geocodeDestination = async (dest) => {
    try {
      const response = await fetch(`${API_URL}/api/geocode?dest=${encodeURIComponent(dest)}`);
      const data = await response.json();
      if (data.lat && data.lon) {
        const newCenter = [parseFloat(data.lat), parseFloat(data.lon)];
        console.log("Geocoded coordinates:", newCenter);
        setCenter(newCenter);
        fetchPlaces(newCenter);
        fetchWeather(data.lat, data.lon);
        // Only close input box after successful geocoding
        setShowBox(false);
      } else {
        console.error("Geocoding error:", data.error);
      }
    } catch (error) {
      console.error("Geocoding error:", error);
    }
  };

  const handleOk = () => {
    if (destination.trim()) {
      geocodeDestination(destination);
    }
  };

  const toggleBox = () => {
    setShowBox(!showBox);
  };

  const handleTranslate = async () => {
    if (transInput.trim()) {
      try {
        const response = await fetch(
          `${API_URL}/api/translate?text=${encodeURIComponent(transInput)}&target_lang=vi`,
          { method: "POST" }
        );
        const data = await response.json();
        if (data.translated) {
          setTransOutput(data.translated);
        } else {
          console.error("Translation error:", data.error);
        }
      } catch (error) {
        console.error("Translation error:", error);
      }
    }
  };

  return (
    <div className="App">
      <div className={`map-wrapper ${showBox ? "blurred" : ""}`}>
        <Map center={center} places={places} />
      </div>
      <Login />
      <div className={`destination-box ${showBox ? "open" : "closed"}`} onClick={toggleBox}>
        <div className="box-content">
          <input
            type="text"
            placeholder="Enter destination"
            value={destination}
            onChange={(e) => setDestination(e.target.value)}
            onKeyDown={(e) => { if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); handleOk(); } }}
            onClick={(e) => e.stopPropagation()}
          />
          <button onClick={(e) => { e.stopPropagation(); handleOk(); }}>OK</button>
        </div>
      </div>
      {weather && !showBox && (
        <div className="weather-info">
          <h3>Current Weather in {weather.city}</h3>
          <img src={`http://openweathermap.org/img/wn/${weather.icon}.png`} alt={weather.description} />
          <p>{weather.temp}°C, {weather.description}</p>
        </div>
      )}
      <div className="translation-box">
        <input
          type="text"
          placeholder="Enter English text to translate"
          value={transInput}
          onChange={(e) => setTransInput(e.target.value)}
        />
        <button onClick={handleTranslate}>Translate to Vietnamese</button>
        {transOutput && <p>{transOutput}</p>}
      </div>
      <AIFeatures />
    </div>
  );
}