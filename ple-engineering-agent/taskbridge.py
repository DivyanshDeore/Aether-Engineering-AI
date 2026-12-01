"""Small protocol-normalization helpers for the PLE adapter scaffold."""
from typing import Any

def extract_task(message: dict[str, Any]) -> str:
    for key in ("prompt", "question", "task", "input"):
        value = message.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""

def make_result(answer: Any, *, status: str = "ok", metadata: dict | None = None) -> dict:
    result = {"status": status, "answer": answer}
    if metadata:
        result["metadata"] = metadata
    return result
