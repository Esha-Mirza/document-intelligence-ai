from .base import call_llm_json


def run(text: str) -> dict:
    prompt = f"""You are a senior analyst producing an executive summary of a document for a busy reader.

Respond with ONLY valid JSON, no prose, no markdown code fences, in exactly this shape:
{{
  "overview": "a tight 2-3 sentence executive overview of the document",
  "key_points": ["short factual point", "short factual point"]
}}

Include 3 to 5 key_points. Each must be a single short factual sentence (max
15 words) pulled directly from the document — a date, figure, party name, or
commitment. Do not invent details that aren't in the text.

Document:
{text[:3000]}"""

    data, raw = call_llm_json(prompt, num_predict=550)

    if isinstance(data, dict) and "overview" in data:
        data.setdefault("key_points", [])
        return data

    # Model didn't return valid JSON — degrade gracefully instead of breaking the UI.
    return {"overview": raw or "N/A", "key_points": []}
