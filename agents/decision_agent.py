from .base import call_llm

def run(text: str) -> str:
    prompt = f"Extract decisions, action items, and commitments from this document:\n{text[:2000]}"
    return call_llm(prompt)