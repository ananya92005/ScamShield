import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import AnalyzeForm from "../components/AnalyzeForm";
import ResultCard from "../components/ResultCard";
import { api } from "../services/api";

export default function DashboardPage() {
  const [history, setHistory] = useState([]);
  const [currentResult, setCurrentResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    api
      .getJobChecks()
      .then(setHistory)
      .catch(() => {
        localStorage.removeItem("accessToken");
        localStorage.removeItem("refreshToken");
        localStorage.removeItem("user");
        navigate("/login");
      });
  }, [navigate]);

  async function handleAnalyze(payload) {
    setLoading(true);
    setError("");
    try {
      const result = await api.analyzeJob(payload);
      setCurrentResult(result);
      setHistory((current) => [result, ...current]);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  function logout() {
    localStorage.clear();
    navigate("/login");
  }

  return (
    <main className="dashboard-shell">
      <header className="topbar">
        <div>
          <p className="eyebrow">ScamShield</p>
          <h1>AI-Based Fake Job & Scam Detection</h1>
        </div>
        <button className="ghost-button" onClick={logout}>
          Logout
        </button>
      </header>

      {error ? <p className="error-text">{error}</p> : null}

      <section className="dashboard-grid">
        <AnalyzeForm onAnalyze={handleAnalyze} loading={loading} />
        <ResultCard result={currentResult} />
      </section>

      <section className="card history-card">
        <h2>Recent Checks</h2>
        <div className="history-list">
          {history.length ? (
            history.map((item) => (
              <article key={item.id} className="history-item">
                <div>
                  <strong>{item.company_name}</strong>
                  <p className="muted">{item.result_label}</p>
                </div>
                <div className={`risk-pill risk-${item.risk_level.toLowerCase()}`}>{item.fraud_score}%</div>
              </article>
            ))
          ) : (
            <p className="muted">No history yet.</p>
          )}
        </div>
      </section>
    </main>
  );
}
