# CodeFlow — Agentic AI Code Explainer

> Paste any Python code → get a flow diagram, dry run trace, RAG-powered explanation, and improvement suggestions — all in one shot.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        React Frontend                           │
│   CodeEditor │ FlowDiagram (D3) │ DryRunTable │ ExplanationPanel│
└──────────────────────────┬──────────────────────────────────────┘
                           │  POST /analyze
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                     FastAPI Backend                             │
│                                                                 │
│   ┌─────────────────────────────────────────────────────────┐   │
│   │                  Orchestrator Agent                     │   │
│   │   Receives code → routes to all agents in parallel      │   │
│   └──────┬──────────┬──────────┬──────────┬─────────────────┘   │
│          │          │          │          │                     │
│          ▼          ▼          ▼          ▼                     │
│   ┌──────────┐ ┌────────┐ ┌───────┐ ┌──────────────────────┐   │
│   │  Code    │ │  Exec  │ │ Diag  │ │   Teaching Agent     │   │
│   │  Agent   │ │ Agent  │ │ Agent │ │  (RAG + Gemini)      │   │
│   │          │ │        │ │       │ │                      │   │
│   │ AST parse│ │Dry run │ │ Flow  │ │  ┌────────────────┐  │   │
│   │ Complexity│ │ trace  │ │ nodes │ │  │  RAG Pipeline  │  │   │
│   │ Detection│ │ steps  │ │ edges │ │  │  FAISS + Gemini │  │   │
│   └──────────┘ └────────┘ └───────┘ │  │  Embeddings    │  │   │
│                                     │  └────────────────┘  │   │
│                                     └──────────────────────┘   │
│                                                                 │
│   ┌─────────────────────────────────────────────────────────┐   │
│   │                    Supabase DB                          │   │
│   │         code_sessions │ diagrams │ explanations         │   │
│   └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Agents

| Agent | Role |
|---|---|
| Orchestrator | Receives code, calls all agents, merges results |
| Code Agent | AST parsing — detects functions, loops, classes, recursion, complexity |
| Execution Agent | Simulates runtime — produces step-by-step variable trace |
| Diagram Agent | Converts AST → nodes/edges for D3 flow diagram |
| Teaching Agent | RAG retrieval + Gemini 2.0 Flash → rich explanation + improvements |

---

## RAG Pipeline

```
User Code
    ↓
Build semantic query (code + detected concepts)
    ↓
FAISS similarity search (k=3) over 37 knowledge docs
    ↓
Retrieve: functions, loops, recursion, complexity concepts
    ↓
Inject into Gemini prompt as context
    ↓
Gemini 2.0 Flash → syllabus-based explanation
```

Knowledge base covers: functions, loops, recursion, data structures, OOP, sorting algorithms, complexity analysis, best practices.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React + Vite, Monaco Editor, D3.js |
| Backend | Python, FastAPI |
| AI / LLM | Google Gemini 2.0 Flash |
| Embeddings | Gemini Embedding (`gemini-embedding-001`) |
| Vector DB | FAISS (in-memory) |
| Database | Supabase (PostgreSQL) |

---

## Analysis Modes

| Mode | Description |
|---|---|
| Normal | Plain English explanation with concepts |
| Interview | Explains as a candidate answering an interviewer |
| Reverse | Describes behavior so a student can reconstruct the code |

---

## Project Structure

```
├── frontend/
│   └── src/
│       ├── components/     # CodeEditor, FlowDiagram, DryRunTable, ExplanationPanel
│       ├── pages/          # Dashboard, Playground, History
│       └── services/       # api.js
│
└── backend/
    ├── main.py
    ├── routes/             # analyze.py, history.py
    ├── agents/             # orchestrator, code, execution, diagram, teaching
    ├── rag/                # embedder.py, retriever.py, documents/
    ├── parsers/            # ast_parser.py
    ├── diagrams/           # generator.py
    └── database/           # supabase_client.py
```

---

## Quick Start

**Backend**
```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

**Environment** — create `backend/.env`:
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
GEMINI_API_KEY=your-gemini-key
```

---

## API

| Method | Endpoint | Description |
|---|---|---|
| POST | `/analyze` | Analyze code — returns explanation, dry run, diagram, complexity |
| GET | `/history` | Fetch saved analysis sessions |

**POST /analyze body:**
```json
{
  "code": "def add(a, b): return a + b",
  "language": "python",
  "mode": "normal"
}
```

---

## Database Schema (Supabase)

```sql
code_sessions  (id, code_text, language, created_at)
diagrams       (session_id, diagram_json)
explanations   (session_id, summary_text, dry_run_json, complexity, improvements)
```
