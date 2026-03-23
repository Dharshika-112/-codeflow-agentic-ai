export default function ExplanationPanel({ explanation, complexity, improvements }) {
  if (!explanation) return null;

  return (
    <div className="card">
      <div className="card-header">
        <span className="card-title"><span className="icon">🧠</span> Explanation</span>
        {complexity && (
          <span style={{ fontSize: 11, color: 'var(--text-muted)' }}>
            {complexity.time} · {complexity.space}
          </span>
        )}
      </div>

      <p className="explanation-text">{explanation}</p>

      {complexity && (
        <div className="complexity-row">
          <div className="complexity-badge">
            <span className="label">Time</span>
            <span className="value">{complexity.time}</span>
          </div>
          <div className="complexity-badge">
            <span className="label">Space</span>
            <span className="value">{complexity.space}</span>
          </div>
        </div>
      )}

      {improvements?.length > 0 && (
        <div className="improvements-list">
          <div style={{ fontSize: 11, fontWeight: 600, color: 'var(--text-secondary)', marginBottom: 4, textTransform: 'uppercase', letterSpacing: '0.5px' }}>
            Suggestions
          </div>
          {improvements.map((imp, i) => (
            <div key={i} className="improvement-item">{imp}</div>
          ))}
        </div>
      )}
    </div>
  );
}
