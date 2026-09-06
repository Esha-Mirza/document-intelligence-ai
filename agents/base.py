import requests
import json

MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434/api/generate"


def call_llm(prompt: str, num_predict: int = 350) -> str:
    """Call the local Ollama model.

    Three real bugs fixed here vs. the original:
    1. Ollama ignores a top-level "max_tokens" field — the generation length
       must be set via options.num_predict. The old code set max_tokens,
       which Ollama silently ignored, so every call ran to the model's full
       default length. That was the single biggest cause of slow analysis.
    2. Ollama unloads a model from memory after a few minutes idle, so back
       -to-back calls (summary, then red flags, then decisions) could each
       pay a fresh model-load cost. keep_alive keeps it warm between calls.
    3. Ollama (CPU, single model instance) generally runs one generation at
       a time — sending 3 requests concurrently doesn't make it generate 3
       at once, it queues 2 of them. A queued request's own timeout clock
       starts the moment it's sent, not when generation actually begins, so
       a short 120s timeout could expire while a call was still waiting in
       line behind the other two. 300s gives enough headroom to survive
       that queuing on a typical CPU box.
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
            timeout=300,
        )
        return response.json()["response"].strip()
    except Exception as e:
        return f"Error: {str(e)}"


def _repair_truncated_json(snippet: str):
    """Best-effort recovery for a JSON value (object OR array) that num_predict
    cut off before it finished generating.

    This handles two shapes we've hit in practice:
    - An array of objects truncated mid-object (decisions/red flags) — we cut
      back to the last object that closed cleanly and close the array there.
    - An object truncated after a complete nested array but before the
      object's own closing brace (summary's {overview, key_points: [...]})
      — everything up to that point is valid, it just needs the outer
      brace(s) appended.

    General approach: walk the text tracking which containers are still
    open. Every time a container closes, or a bare string element inside an
    array finishes, that's a "safe" point to cut — record it along with
    whatever containers are still open at that moment. At the end, take the
    last safe point and close out whatever's still open there.
    """
    if not snippet or snippet[0] not in "[{":
        return None

    stack = []       # currently-open containers, in the order opened
    safe_cuts = []   # (index_after_this_point, stack_snapshot_at_this_point)
    in_string = False
    escape = False

    for i, ch in enumerate(snippet):
        if in_string:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_string = False
                # A bare string element just closed — if we're directly
                # inside an array (not a dict value about to need more),
                # this is a safe place to cut.
                if stack and stack[-1] == "[":
                    safe_cuts.append((i + 1, list(stack)))
            continue

        if ch == '"':
            in_string = True
        elif ch in "[{":
            stack.append(ch)
        elif ch in "]}":
            if stack:
                stack.pop()
            safe_cuts.append((i + 1, list(stack)))

    if not safe_cuts:
        return None

    idx, remaining = safe_cuts[-1]
    closers = "".join("}" if c == "{" else "]" for c in reversed(remaining))
    return snippet[:idx] + closers


def call_llm_json(prompt: str, num_predict: int = 500):
    """Call the LLM expecting a JSON value back, and parse it defensively.

    Small local models often wrap JSON in stray prose or code fences even
    when told not to, so we locate the outermost [...] or {...} block
    ourselves rather than trusting json.loads on the raw response. If the
    response was cut off by num_predict before finishing — whether that's
    an array or an object — we recover everything that generated cleanly
    instead of throwing the whole response away.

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

    snippet = raw[start:end + 1] if end != -1 and end >= start else raw[start:]

    try:
        return json.loads(snippet), raw
    except json.JSONDecodeError:
        pass

    repaired = _repair_truncated_json(snippet)
    if repaired:
        try:
            return json.loads(repaired), raw
        except json.JSONDecodeError:
            pass

    return None, raw
