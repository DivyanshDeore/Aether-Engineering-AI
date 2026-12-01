"""Agent loop scaffold; connect to the competition-approved model/tool API."""
import os
from typing import Any

class AgentHarness:
    def __init__(self):
        self.model_name = os.getenv("MODEL_NAME", "google-cloud/gemini-3.8-flash")
        self.max_steps = int(os.getenv("MAX_STEPS", "8"))

    async def run_task(self, task: dict[str, Any]) -> dict[str, Any]:
        """Return a structured response. Replace this baseline with real reasoning/tools."""
        prompt = task.get("prompt") or task.get("question") or str(task)
        # This scaffold intentionally avoids pretending to have solved a task.
        # Integrate the official model client and tool interface here.
        return {
            "status": "needs_model_integration",
            "model": self.model_name,
            "steps": 0,
            "answer": (
                "Agent scaffold received the task but no model provider is configured. "
                "Configure the approved model client and implement tool execution."
            ),
            "task_summary": str(prompt)[:500],
        }
