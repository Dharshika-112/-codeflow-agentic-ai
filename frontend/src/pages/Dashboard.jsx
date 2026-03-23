import { useState } from 'react';
import CodeEditor from '../components/CodeEditor';
import FlowDiagram from '../components/FlowDiagram';
import DryRunTable from '../components/DryRunTable';
import ExplanationPanel from '../components/ExplanationPanel';
import ComplexityGraph from '../components/ComplexityGraph';
import { analyzeCode } from '../services/api';

export default function Dashboard() {
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [mode, setMode] = useState('normal');
  const [toast, setToast] = useState(null);

  const showToast = (msg, type = 'success') => {
    setToast({ msg, type });
    setTimeout(() => setToast(null), 3000);
  };

  const handleAnalyze = async ({ code, language }) => {
    setLoading(true);
    setError(null);
    try {
      const result = await analyzeCode({ code, language, mode });
      setAnalysis(result);
      showToast('Analysis complete', 'success');
    } catch (err) {
      const msg = err.response?.data?.detail || err.message || 'Analysis failed';
      setError(msg);
      showToast(msg, 'error');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="page-title">CodeFlow AI</div>
      <div className="page-subtitle">Paste code → get explanation, flow diagram, dry run & improvements</div>

      <div className="main-layout">
        <div className="left-col">
          <CodeEditor onAnalyze={handleAnalyze} loading={loading} mode={mode} onModeChange={setMode} />
        </div>

        <div className="right-col">
          {!analysis && !loading && (
            <div className="card">
              <div className="empty-state">
                <div className="empty-icon">⬡</div>
                <h3>Ready to analyze</h3>
                <p>Paste your code on the left and click Analyze Code to get started.</p>
              </div>
            </div>
          )}

          {loading && (
            <div className="card">
              <div className="loading-state">
                <div className="spinner" />
                <span>Running AI agents...</span>
              </div>
            </div>
          )}

          {error && !loading && (
            <div className="card">
              <div className="card-body" style={{ color: 'var(--red)', fontSize: 13 }}>
                ⚠ {error}
              </div>
            </div>
          )}

          {analysis && !loading && (
            <>
              <ExplanationPanel
                explanation={analysis.explanation}
                complexity={analysis.complexity}
                improvements={analysis.improvements}
              />
              <ComplexityGraph complexity={analysis.complexity} />
              <FlowDiagram diagram={analysis.diagram} />
              <DryRunTable dryRun={analysis.dry_run} />
            </>
          )}
        </div>
      </div>

      {toast && (
        <div className={`toast ${toast.type}`}>
          {toast.type === 'success' ? '✓' : '⚠'} {toast.msg}
        </div>
      )}
    </div>
  );
}
