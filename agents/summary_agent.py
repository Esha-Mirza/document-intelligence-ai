from .base import call_llm

def run(text: str) -> str:
    prompt = f"Summarize this document in 3-4 sentences:\n{text[:2000]}"
    return call_llm(prompt)