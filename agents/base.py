import requests
import json

MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434/api/generate"


def call_llm(prompt: str, num_predict: int = 350) -> str:
    """Call the local Ollama model.

    Two real bugs fixed here vs. the original:
    1. Ollama ignores a top-level "max_tokens" field — the generation length
       must be set via options.num_predict. The old code set max_tokens,
       which Ollama silently ignored, so every call ran to the model's full
       default length. That was the single biggest cause of slow analysis.
    2. Ollama unloads a model from memory after a few minutes idle, so back
       -to-back calls (summary, then red flags, then decisions) could each
       pay a fresh model-load cost. keep_alive keeps it warm between calls.
    """
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "keep_alive": "10m",
                "options": {
                    "num_predict": num_predict,
                    "temperature": 0.35,
                },
            },
            timeout=120,
        )
        return response.json()["response"].strip()
    except Exception as e:
        return f"Error: {str(e)}"


def call_llm_json(prompt: str, num_predict: int = 400):
    """Call the LLM expecting a JSON value back, and parse it defensively.

    Small local models often wrap JSON in stray prose or code fences even
    when told not to, so we locate the outermost [...] or {...} block
    ourselves rather than trusting json.loads on the raw response.

    Returns (parsed_value_or_None, raw_text).
    """
    raw = call_llm(prompt, num_predict=num_predict)
    if raw.startswith("Error"):
        return None, raw

    starts = [i for i in (raw.find("["), raw.find("{")) if i != -1]
    if not starts:
        return None, raw
    start = min(starts)
    end = max(raw.rfind("]"), raw.rfind("}"))
    if end == -1 or end < start:
        return None, raw

    snippet = raw[start:end + 1]
    try:
        return json.loads(snippet), raw
    except json.JSONDecodeError:
        return None, raw
