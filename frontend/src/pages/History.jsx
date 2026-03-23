import { useEffect, useState } from 'react';
import { getHistory } from '../services/api';
import FlowDiagram from '../components/FlowDiagram';
import ExplanationPanel from '../components/ExplanationPanel';
import DryRunTable from '../components/DryRunTable';

export default function History() {
  const [sessions, setSessions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selected, setSelected] = useState(null);
  const [error, setError] = useState(null);

  const userId = localStorage.getItem('user_id') || 'demo-user';

  useEffect(() => {
    getHistory(userId)
      .then(setSessions)
      .catch(e => setError(e.message))
      .finally(() => setLoading(false));
  }, [userId]);

  return (
    <div className="history-page">
      <div className="page-title">Analysis History</div>
      <div className="page-subtitle">{sessions.length} saved sessions</div>

      {loading && (
        <div className="loading-state"><div className="spinner" /><span>Loading sessions...</span></div>
      )}

      {error && (
        <div className="card" style={{ marginTop: 16 }}>
          <div className="card-body" style={{ color: 'var(--red)', fontSize: 13 }}>⚠ {error}</div>
        </div>
      )}

      {!loading && sessions.length === 0 && !error && (
        <div className="card" style={{ marginTop: 16 }}>
          <div className="empty-state">
            <div className="empty-icon">📂</div>
            <h3>No history yet</h3>
            <p>Analyze some code on the Dashboard and it will appear here.</p>
          </div>
        </div>
      )}

      <div style={{ display: 'grid', gridTemplateColumns: selected ? '320px 1fr' : '1fr', gap: 20, marginTop: 20 }}>
        <div className="session-grid" style={{ gridTemplateColumns: '1fr', alignContent: 'start' }}>
          {sessions.map(session => (
            <div
              key={session.id}
              className="session-card"
              style={selected?.id === session.id ? { borderColor: 'var(--accent)' } : {}}
              onClick={() => setSelected(selected?.id === session.id ? null : session)}
            >
              <div className="session-card-header">
                <span className="lang-badge">{session.language}</span>
                <span className="session-time">
                  {new Date(session.created_at).toLocaleDateString()} {new Date(session.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                </span>
              </div>
              <pre className="code-preview">{session.code_text?.slice(0, 100)}...</pre>
            </div>
          ))}
        </div>

        {selected && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            <div className="card">
              <div className="card-header">
                <span className="card-title">📄 Code</span>
                <span className="lang-badge">{selected.language}</span>
              </div>
              <pre style={{ padding: 16, fontSize: 12, fontFamily: 'monospace', color: 'var(--text-secondary)', overflowX: 'auto', background: 'var(--bg-secondary)', maxHeight: 300 }}>
                {selected.code_text}
              </pre>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
