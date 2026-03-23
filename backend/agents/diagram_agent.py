from diagrams.generator import generate_diagram

class DiagramAgent:
    async def generate(self, code: str, analysis: dict):
        try:
            graph = generate_diagram(code)
        except Exception as e:
            graph = {
                "nodes": [
                    {"id": "START", "label": "Start", "type": "start", "color": "#4CAF50", "step": 1},
                    {"id": "END",   "label": "End",   "type": "end",   "color": "#F44336", "step": 2}
                ],
                "edges": [{"from": "START", "to": "END", "label": ""}]
            }

        return {"type": "graph", "nodes": graph["nodes"], "edges": graph["edges"]}
