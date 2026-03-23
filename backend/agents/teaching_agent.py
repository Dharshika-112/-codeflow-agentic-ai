"""
Teaching Agent — uses RAG + Gemini to generate rich, context-aware explanations.

Flow:
  code + analysis
      ↓
  RAG retriever → FAISS search → top-3 relevant concepts
      ↓
  Build prompt: context + code + analysis metadata
      ↓
  Gemini 2.0 Flash → structured explanation + improvements
"""
import os
from google import genai
from rag.retriever import retrieve_context

class TeachingAgent:
    def __init__(self):
        self._client = None

    def _get_client(self):
        if self._client is None:
            self._client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        return self._client

    async def explain(self, code: str, analysis: dict, dry_run: list, mode: str = "normal"):
        complexity = self._analyze_complexity(analysis)

        # ── Step 1: RAG — retrieve relevant concepts from knowledge base ──
        rag_context = retrieve_context(code, analysis)

        try:
            client = self._get_client()
            prompt = self._build_prompt(code, analysis, complexity, mode, rag_context)
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )
            raw = response.text.strip()
            explanation, improvements = self._parse_response(raw)
        except Exception as e:
            print(f"[TeachingAgent ERROR] {type(e).__name__}: {e}")
            explanation = self._static_explanation(analysis, rag_context)
            improvements = self._fallback_improvements(analysis)

        return {
            "text": explanation,
            "complexity": complexity,
            "improvements": improvements,
            "rag_used": bool(rag_context)
        }

    def _build_prompt(self, code, analysis, complexity, mode, rag_context):
        functions = ", ".join(analysis.get("functions", [])) or "none"
        loops = ", ".join(analysis.get("loops", [])) or "none"
        classes = ", ".join(analysis.get("classes", [])) or "none"
        has_recursion = analysis.get("has_recursion", False)

        if mode == "interview":
            style = (
                "Explain this code as if you are a candidate answering an interviewer. "
                "Cover: what it does, time/space complexity, edge cases, and possible optimizations."
            )
        elif mode == "reverse":
            style = (
                "Describe this code's behavior in enough detail that a student "
                "could reconstruct it from scratch without seeing the code."
            )
        else:
            style = (
                "Explain this code in plain English. Cover its purpose, "
                "how it works step by step, and the key programming concepts it uses."
            )

        rag_section = ""
        if rag_context:
            rag_section = f"""
RELEVANT PROGRAMMING CONCEPTS (use these to enrich your explanation):
{rag_context}
"""

        return f"""You are an expert programming tutor. {style}
{rag_section}
Use the concepts above to give a deeper, syllabus-based explanation — not just what the code does, but WHY it works and what concepts it demonstrates.

Respond in EXACTLY this format:

EXPLANATION:
<2-4 sentences that explain the code using the relevant concepts above>

IMPROVEMENTS:
- <specific improvement 1 based on actual code>
- <specific improvement 2 based on actual code>
- <specific improvement 3 based on actual code>

Code metadata:
- Functions: {functions}
- Classes: {classes}
- Loops: {loops}
- Recursion: {has_recursion}
- Time complexity: {complexity['time']}
- Space complexity: {complexity['space']}

Code:
```python
{code}
```"""

    def _parse_response(self, raw: str):
        if "EXPLANATION:" in raw and "IMPROVEMENTS:" in raw:
            parts = raw.split("IMPROVEMENTS:")
            explanation = parts[0].replace("EXPLANATION:", "").strip()
            lines = parts[1].strip().split("\n")
            improvements = [
                l.lstrip("-•* 0123456789.").strip()
                for l in lines if l.strip()
            ]
            return explanation, [i for i in improvements if i][:5]
        return raw, self._fallback_improvements({})

    def _analyze_complexity(self, analysis: dict):
        return {
            "time": analysis.get("complexity", "O(1)"),
            "space": "O(n)" if analysis.get("classes") or analysis.get("has_recursion") else "O(1)"
        }

    def _static_explanation(self, analysis: dict, rag_context: str = ""):
        parts = []
        if analysis.get("classes"):
            parts.append(f"Defines class(es): {', '.join(analysis['classes'])}.")
        if analysis.get("functions"):
            parts.append(f"Contains function(s): {', '.join(analysis['functions'])}.")
        if analysis.get("loops"):
            parts.append(f"Uses {len(analysis['loops'])} loop(s) to iterate over data.")
        if analysis.get("has_recursion"):
            parts.append("Uses recursion — a function that calls itself.")
        if rag_context:
            parts.append(f"Related concepts: {rag_context.split(chr(10))[0].lstrip('- ')}")
        return " ".join(parts) or "Code analysis complete."

    def _fallback_improvements(self, analysis: dict):
        tips = []
        if analysis.get("has_recursion"):
            tips.append("Add a base case guard to prevent stack overflow on large inputs")
        if analysis.get("nested_loop_depth", 0) >= 2:
            tips.append("Optimize nested loops — current O(n²) complexity")
        tips += ["Add type hints to function signatures", "Add docstrings", "Add input validation"]
        return tips[:3]
