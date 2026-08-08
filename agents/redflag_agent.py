from .base import call_llm

def run(text: str) -> str:
    prompt = f"Identify risks, red flags, and concerns in this document:\n{text[:2000]}"
    return call_llm(prompt)