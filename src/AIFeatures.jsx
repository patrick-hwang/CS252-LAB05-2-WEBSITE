import { useState } from "react";
import "./AIFeatures.css";

export default function AIFeatures() {
  const [sentiment, setSentiment] = useState("");
  const [sentimentResult, setSentimentResult] = useState(null);
  const [entities, setEntities] = useState("");
  const [entitiesResult, setEntitiesResult] = useState(null);
  const [translateText, setTranslateText] = useState("");
  const [translateResult, setTranslateResult] = useState(null);
  const [targetLang, setTargetLang] = useState("es");
  const [loading, setLoading] = useState(false);

  const API_URL = import.meta.env.VITE_API_URL || "https://jubilant-umbrella-4jw6w9p5j545h7749-5001.app.github.dev";

  const analyzeSentiment = async () => {
    if (!sentiment.trim()) return;
    setLoading(true);
    try {
      const response = await fetch(
        `${API_URL}/api/sentiment?text=${encodeURIComponent(sentiment)}`,
        { method: "POST" }
      );
      const data = await response.json();
      setSentimentResult(data);
    } catch (error) {
      console.error("Sentiment analysis error:", error);
      alert("Error analyzing sentiment");
    } finally {
      setLoading(false);
    }
  };

  const extractEntities = async () => {
    if (!entities.trim()) return;
    setLoading(true);
    try {
      const response = await fetch(
        `${API_URL}/api/ner?text=${encodeURIComponent(entities)}`,
        { method: "POST" }
      );
      const data = await response.json();
      setEntitiesResult(data);
    } catch (error) {
      console.error("NER error:", error);
      alert("Error extracting entities");
    } finally {
      setLoading(false);
    }
  };

  const translateContent = async () => {
    if (!translateText.trim()) return;
    setLoading(true);
    try {
      const response = await fetch(
        `${API_URL}/api/translate?text=${encodeURIComponent(
          translateText
        )}&target_lang=${targetLang}`,
        { method: "POST" }
      );
      const data = await response.json();
      setTranslateResult(data);
    } catch (error) {
      console.error("Translation error:", error);
      alert("Error translating text");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="ai-features">
      <h2>🤖 AI Features</h2>

      {/* Sentiment Analysis */}
      <div className="feature-section">
        <h3>😊 Sentiment Analysis</h3>
        <div className="input-group">
          <input
            type="text"
            placeholder="Enter text to analyze sentiment..."
            value={sentiment}
            onChange={(e) => setSentiment(e.target.value)}
            onKeyPress={(e) => e.key === "Enter" && analyzeSentiment()}
          />
          <button onClick={analyzeSentiment} disabled={loading}>
            {loading ? "Analyzing..." : "Analyze"}
          </button>
        </div>
        {sentimentResult && (
          <div className={`result sentiment-${sentimentResult.label.toLowerCase()}`}>
            <p>
              <strong>Sentiment:</strong> {sentimentResult.label}
            </p>
            <p>
              <strong>Confidence:</strong> {(sentimentResult.score * 100).toFixed(2)}%
            </p>
          </div>
        )}
      </div>

      {/* Named Entity Recognition */}
      <div className="feature-section">
        <h3>🏷️ Named Entity Recognition</h3>
        <div className="input-group">
          <input
            type="text"
            placeholder="Enter text to extract entities..."
            value={entities}
            onChange={(e) => setEntities(e.target.value)}
            onKeyPress={(e) => e.key === "Enter" && extractEntities()}
          />
          <button onClick={extractEntities} disabled={loading}>
            {loading ? "Extracting..." : "Extract"}
          </button>
        </div>
        {entitiesResult && (
          <div className="result">
            <p>
              <strong>Found Entities:</strong>
            </p>
            <ul>
              {Object.entries(entitiesResult.entities).map(([type, values]) => (
                <li key={type}>
                  <strong>{type}:</strong> {values.join(", ")}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      {/* Translation */}
      <div className="feature-section">
        <h3>🌍 Translation</h3>
        <div className="input-group">
          <input
            type="text"
            placeholder="Enter text to translate..."
            value={translateText}
            onChange={(e) => setTranslateText(e.target.value)}
          />
          <select value={targetLang} onChange={(e) => setTargetLang(e.target.value)}>
            <option value="es">Spanish</option>
            <option value="fr">French</option>
            <option value="de">German</option>
            <option value="zh-CN">Chinese (Simplified)</option>
            <option value="ja">Japanese</option>
            <option value="vi">Vietnamese</option>
            <option value="pt">Portuguese</option>
            <option value="ru">Russian</option>
          </select>
          <button onClick={translateContent} disabled={loading}>
            {loading ? "Translating..." : "Translate"}
          </button>
        </div>
        {translateResult && (
          <div className="result">
            <p>
              <strong>Original:</strong> {translateResult.original}
            </p>
            <p>
              <strong>Translated ({targetLang}):</strong> {translateResult.translated}
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
