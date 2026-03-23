import ast
import copy

class ExecutionAgent:
    async def execute(self, code: str, language: str, analysis: dict):
        if language == "python":
            return self._trace_python(code)
        return []

    def _trace_python(self, code: str):
        steps = []
        step_num = [0]

        class Tracer(ast.NodeVisitor):
            def __init__(self):
                self.env = {}
                self.call_stack = []

            def visit_Assign(self, node):
                try:
                    value_src = ast.unparse(node.value)
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            # Evaluate simple literals and expressions
                            evaluated = self._safe_eval(value_src, self.env)
                            self.env[target.id] = evaluated
                            step_num[0] += 1
                            steps.append({
                                "step": step_num[0],
                                "line": node.lineno,
                                "action": f"{target.id} = {evaluated}",
                                "variables": copy.copy(self.env)
                            })
                except Exception:
                    pass
                self.generic_visit(node)

            def visit_For(self, node):
                try:
                    iter_src = ast.unparse(node.iter)
                    iter_val = self._safe_eval(iter_src, self.env)
                    if iter_val and hasattr(iter_val, '__iter__'):
                        target_name = ast.unparse(node.target)
                        for i, val in enumerate(list(iter_val)[:5]):  # cap at 5 iterations
                            self.env[target_name] = val
                            step_num[0] += 1
                            steps.append({
                                "step": step_num[0],
                                "line": node.lineno,
                                "action": f"loop iteration {i+1}: {target_name} = {val}",
                                "variables": copy.copy(self.env)
                            })
                            for child in node.body:
                                self.visit(child)
                        return
                except Exception:
                    pass
                self.generic_visit(node)

            def visit_FunctionDef(self, node):
                step_num[0] += 1
                steps.append({
                    "step": step_num[0],
                    "line": node.lineno,
                    "action": f"define function: {node.name}({', '.join(a.arg for a in node.args.args)})",
                    "variables": copy.copy(self.env)
                })
                # Don't recurse into function body during top-level trace

            def visit_ClassDef(self, node):
                step_num[0] += 1
                steps.append({
                    "step": step_num[0],
                    "line": node.lineno,
                    "action": f"define class: {node.name}",
                    "variables": copy.copy(self.env)
                })

            def visit_Expr(self, node):
                if isinstance(node.value, ast.Call):
                    try:
                        call_src = ast.unparse(node.value)
                        step_num[0] += 1
                        steps.append({
                            "step": step_num[0],
                            "line": node.lineno,
                            "action": f"call: {call_src}",
                            "variables": copy.copy(self.env)
                        })
                    except Exception:
                        pass

            def _safe_eval(self, expr, env):
                try:
                    return eval(expr, {"__builtins__": {"range": range, "len": len, "print": print}}, env)
                except Exception:
                    return expr

        try:
            tree = ast.parse(code)
            tracer = Tracer()
            tracer.visit(tree)
        except Exception as e:
            steps.append({"step": 1, "line": 1, "action": f"Parse error: {e}", "variables": {}})

        return steps[:20]  # cap at 20 steps for UI
