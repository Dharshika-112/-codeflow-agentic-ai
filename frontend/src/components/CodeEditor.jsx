import { Editor } from '@monaco-editor/react';
import { useState } from 'react';

const SAMPLES = {
  python: `def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

result = binary_search([2, 5, 8, 12, 16, 23], 12)
print(result)`,
  javascript: `function bubbleSort(arr) {
  for (let i = 0; i < arr.length; i++) {
    for (let j = 0; j < arr.length - i - 1; j++) {
      if (arr[j] > arr[j + 1]) {
        [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
      }
    }
  }
  return arr;
}`,
};

export default function CodeEditor({ onAnalyze, loading, mode, onModeChange }) {
  const [code, setCode] = useState(SAMPLES.python);
  const [language, setLanguage] = useState('python');

  const handleLangChange = (e) => {
    const lang = e.target.value;
    setLanguage(lang);
    setCode(SAMPLES[lang] || '');
  };

  return (
    <div className="card">
      <div className="editor-toolbar">
        <div className="editor-toolbar-left">
          <select value={language} onChange={handleLangChange}>
            <option value="python">Python</option>
            <option value="javascript">JavaScript</option>
            <option value="java">Java</option>
            <option value="cpp">C++</option>
          </select>
          <div className="mode-tabs">
            {['normal', 'interview', 'reverse'].map(m => (
              <button
                key={m}
                className={`mode-tab ${mode === m ? 'active' : ''}`}
                onClick={() => onModeChange(m)}
              >
                {m === 'normal' ? '🔍 Analyze' : m === 'interview' ? '🎤 Interview' : '🔄 Reverse'}
              </button>
            ))}
          </div>
        </div>
        <div className="editor-toolbar-right">
          <button className="btn-ghost" onClick={() => setCode('')}>Clear</button>
          <button
            className="analyze-btn"
            onClick={() => onAnalyze({ code, language })}
            disabled={loading || !code.trim()}
          >
            {loading ? '⏳ Analyzing...' : '▶ Analyze Code'}
          </button>
        </div>
      </div>
      {loading && <div className="loading-bar" />}
      <Editor
        height="420px"
        language={language}
        value={code}
        onChange={setCode}
        theme="vs-dark"
        options={{
          minimap: { enabled: false },
          fontSize: 13,
          lineHeight: 22,
          padding: { top: 12 },
          scrollBeyondLastLine: false,
          fontFamily: "'Fira Code', 'Cascadia Code', monospace",
          fontLigatures: true,
        }}
      />
    </div>
  );
}
