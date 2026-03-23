from .code_agent import CodeAgent
from .execution_agent import ExecutionAgent
from .diagram_agent import DiagramAgent
from .teaching_agent import TeachingAgent

class Orchestrator:
    def __init__(self):
        self.code_agent = CodeAgent()
        self.execution_agent = ExecutionAgent()
        self.diagram_agent = DiagramAgent()
        self.teaching_agent = TeachingAgent()

    async def analyze(self, code: str, language: str, mode: str = "normal"):
        code_analysis = await self.code_agent.analyze(code, language)
        dry_run = await self.execution_agent.execute(code, language, code_analysis)
        diagram = await self.diagram_agent.generate(code, code_analysis)
        explanation = await self.teaching_agent.explain(code, code_analysis, dry_run, mode)

        return {
            "explanation": explanation["text"],
            "dry_run": dry_run,
            "diagram": diagram,
            "complexity": explanation["complexity"],
            "improvements": explanation["improvements"],
            "language": language,
            "mode": mode,
        }
