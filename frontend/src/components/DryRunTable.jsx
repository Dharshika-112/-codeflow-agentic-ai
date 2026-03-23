export default function DryRunTable({ dryRun }) {
  if (!dryRun || dryRun.length === 0) return null;

  return (
    <div className="card">
      <div className="card-header">
        <span className="card-title"><span className="icon">▶</span> Dry Run Trace</span>
        <span style={{ fontSize: 11, color: 'var(--text-muted)' }}>{dryRun.length} steps</span>
      </div>
      <div className="dry-run-table">
        <table>
          <thead>
            <tr>
              <th>Step</th>
              <th>Line</th>
              <th>Action</th>
              <th>Variables</th>
            </tr>
          </thead>
          <tbody>
            {dryRun.map((step, idx) => (
              <tr key={idx}>
                <td><span className="step-badge">{step.step}</span></td>
                <td><span className="line-num">:{step.line}</span></td>
                <td><span className="action-text">{step.action}</span></td>
                <td>
                  <div className="vars-cell">
                    {Object.entries(step.variables || {}).map(([k, v]) => (
                      <span key={k} className="var-chip">
                        {k}={typeof v === 'object' ? JSON.stringify(v).slice(0, 20) : String(v).slice(0, 20)}
                      </span>
                    ))}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
