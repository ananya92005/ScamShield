export default function ResultCard({ result }) {
  if (!result) {
    return (
      <section className="card result-card empty-state">
        <h2>No analysis yet</h2>
        <p>Submit a job post to generate a fraud score, flags, and an explanation.</p>
      </section>
    );
  }

  return (
    <section className="card result-card">
      <div className="result-header">
        <div>
          <h2>{result.company_name}</h2>
          <p className="muted">{result.email}</p>
        </div>
        <div className={`risk-pill risk-${result.risk_level.toLowerCase()}`}>{result.risk_level}</div>
      </div>
      <div className="score-value">{result.fraud_score}%</div>
      <div className="signal-grid">
        <div>
          <span className="signal-label">ML</span>
          <strong>{Math.round((result.ml_score || 0) * 100)}%</strong>
        </div>
        <div>
          <span className="signal-label">Rules</span>
          <strong>{Math.round((result.rule_score || 0) * 100)}%</strong>
        </div>
        <div>
          <span className="signal-label">Domain</span>
          <strong>{Math.round((result.domain_score || 0) * 100)}%</strong>
        </div>
      </div>
      <p>{result.explanation}</p>
      <div className="flags">
        {(result.flags || []).length ? (
          result.flags.map((flag) => (
            <span key={flag} className="flag-chip">
              {flag}
            </span>
          ))
        ) : (
          <span className="flag-chip safe">No major flags</span>
        )}
      </div>
    </section>
  );
}
