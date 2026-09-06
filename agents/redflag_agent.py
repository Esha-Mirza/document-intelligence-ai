from .base import call_llm_json


def run(text: str) -> list:
    prompt = f"""You are a risk and compliance analyst reviewing a document for concrete red flags:
risks, liabilities, missing protections, unusual terms, or compliance concerns.

Respond with ONLY valid JSON, no prose, no markdown code fences, as an array of
1 to 4 objects in exactly this shape:
[
  {{"severity": "High", "issue": "short title of the risk (max 8 words)", "detail": "ONE short sentence, max 20 words, explaining why it matters"}}
]

severity must be exactly "High", "Medium", or "Low". Base every issue on
something actually present in the document — do not invent clauses or figures
that aren't there. If there are genuinely no notable risks, return [].
Keep detail brief — one sentence, not a paragraph.

Document:
{text[:3000]}"""

    data, raw = call_llm_json(prompt, num_predict=600)

    if isinstance(data, list):
        return data

    # Model didn't return valid JSON — degrade gracefully instead of breaking the UI.
    return [{"severity": "Medium", "issue": "Unstructured findings", "detail": raw or "N/A"}]
