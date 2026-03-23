import ast
from parsers.ast_parser import parse_code

class CodeAgent:
    async def analyze(self, code: str, language: str):
        if language == "python":
            return self._analyze_python(code)
        return {"language": language, "functions": [], "loops": [], "variables": [], "complexity": "O(n)"}

    def _analyze_python(self, code: str):
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return {"language": "python", "functions": [], "loops": [], "variables": [], "complexity": "O(1)", "error": str(e)}

        analysis = parse_code(tree)
        complexity = self._estimate_complexity(tree, analysis)

        return {
            "language": "python",
            "functions": analysis["functions"],
            "loops": analysis["loops"],
            "variables": analysis["variables"],
            "classes": analysis.get("classes", []),
            "has_recursion": analysis.get("has_recursion", False),
            "nested_loop_depth": analysis.get("nested_loop_depth", 0),
            "complexity": complexity,
            "raw_tree": tree
        }

    def _estimate_complexity(self, tree, analysis):
        depth = analysis.get("nested_loop_depth", 0)
        if analysis.get("has_recursion"):
            return "O(log n)" if self._looks_like_divide_conquer(tree) else "O(n)"
        if depth >= 2:
            return "O(n²)"
        if depth == 1:
            return "O(n)"
        return "O(1)"

    def _looks_like_divide_conquer(self, tree):
        # Heuristic: if mid = (left + right) // 2 pattern exists
        src = ast.unparse(tree)
        return "left" in src and "right" in src and "mid" in src
