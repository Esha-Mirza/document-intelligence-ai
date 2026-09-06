from .base import call_llm_json


def run(text: str) -> list:
    prompt = f"""You are a strategic advisor extracting concrete decisions, action items, and
commitments from a document, ranked by how urgent or important they are.

Respond with ONLY valid JSON, no prose, no markdown code fences, as an array of
1 to 4 objects in exactly this shape, ORDERED from highest to lowest priority:
[
  {{"priority": "High", "action": "short imperative action title (max 8 words)", "detail": "ONE short sentence, max 20 words, with owner or deadline if mentioned"}}
]

priority must be exactly "High", "Medium", or "Low". Base every action on
something actually stated or implied in the document. Keep detail brief —
one sentence, not a paragraph.

Document:
{text[:3000]}"""

    data, raw = call_llm_json(prompt, num_predict=600)

    if isinstance(data, list):
        return data

    # Model didn't return valid JSON — degrade gracefully instead of breaking the UI.
    return [{"priority": "Medium", "action": "Unstructured findings", "detail": raw or "N/A"}]
