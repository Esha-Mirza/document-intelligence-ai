<div align="center">

#  Cognivue

### *Three autonomous agents read your document. You get the findings.*

Upload a PDF, Word doc, or text file and get back a structured executive summary, a severity-ranked list of red flags, and a priority-ranked list of decisions — powered by a local LLM via Ollama, with zero data leaving your machine.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Ollama](https://img.shields.io/badge/Ollama-llama3.2%3A3b-2C2C2C?logo=ollama&logoColor=white)](https://ollama.com/)
[![Local First](https://img.shields.io/badge/Data-100%25%20Local-4C8577)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---


## Demo

<div align="center">

<img width="1917" height="858" alt="Image" src="https://github.com/user-attachments/assets/bbd6790f-74d4-41ff-a8a6-85973db03231" />

<img width="1917" height="867" alt="Image" src="https://github.com/user-attachments/assets/81094ed4-4321-4673-98c6-fd6cb57c4525" />

<img width="1917" height="871" alt="Image" src="https://github.com/user-attachments/assets/d15348ed-9f6b-4563-a1b0-92a86e31c325" />

<img width="1377" height="707" alt="Image" src="https://github.com/user-attachments/assets/9d607a1d-39e0-49e5-adaa-c8534432b6d7" />


</div>


## Overview

Document Intelligence is a multi-agent document analysis tool. It takes a raw document and runs three independent, purpose-built agents against it **in parallel**:

| Agent | Role | Output |
|---|---|---|
| 🟡 **Summary Agent** | Extracts an executive overview and key facts | `overview` + ranked `key_points` |
| 🔴 **Red Flag Agent** | Flags risks, liabilities, and compliance concerns | Severity-tagged findings (`High` / `Medium` / `Low`) |
| 🟢 **Decision Agent** | Extracts action items and commitments | Priority-ranked actions (`High` / `Medium` / `Low`) |

Everything runs through a local Ollama model — no document content is ever sent to a third-party API.

## Features

- **Multi-format ingestion** — `.pdf`, `.docx`, and `.txt` supported out of the box
- **Structured, not just prose** — every agent returns typed JSON (severity levels, priority ranks, short titles + detail) instead of a wall of text
- **Parallel agent execution** — all three agents run concurrently instead of sequentially
- **Resilient parsing** — a truncated or malformed model response degrades gracefully to partial results instead of a broken UI
- **Fully local inference** — runs against Ollama on your own machine; no external API keys required
- **Responsive UI** — usable from a full desktop layout down to a phone-width screen

## Tech Stack

- **Backend:** Flask, Python
- **LLM runtime:** [Ollama](https://ollama.com/) running `llama3.2:3b`
- **Document parsing:** PyPDF2, python-docx
- **Frontend:** vanilla HTML / CSS / JavaScript (no build step required)


## Getting Started

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally, with the model pulled:
  ```bash
  ollama pull llama3.2:3b
  ```

### Installation

```bash
git clone https://github.com/Esha-Mirza/document-intelligence-ai.git
cd document-intelligence-ai
pip install -r requirements.txt
```

### Run

```bash
python app.py
```

Then open **http://localhost:8000** in your browser. Make sure Ollama is running (`ollama serve`) before analyzing a document.

## Project Structure

```
document-intelligence-ai/
├── app.py                     # Flask app — routes + request handling
├── requirements.txt
├── agents/
│   ├── base.py                 # Ollama client + JSON parsing/repair
│   ├── summary_agent.py        # Executive overview + key points
│   ├── redflag_agent.py        # Risk & compliance detection
│   └── decision_agent.py       # Prioritized action extraction
├── utils/
│   └── document_parser.py      # PDF / DOCX / TXT text extraction
├── templates/
│   └── index.html
└── static/
    ├── css/style.css
    └── js/script.js
```

## How It Works

1. A document is uploaded through the browser and posted to `/analyze`.
2. `utils/document_parser.py` extracts plain text from the PDF, DOCX, or TXT file.
3. The three agents run concurrently, each sending a structured-JSON prompt to the local Ollama model.
4. Responses are parsed defensively — if a model response is cut short, complete items are recovered rather than discarding the whole result.
5. The frontend renders the structured results as ranked, color-coded cards.

## Roadmap

- [ ] Streaming responses so results appear as each agent finishes
- [ ] Support for additional document formats
- [ ] Configurable agent set (add/remove agents per use case)

## Contributing

Issues and pull requests are welcome. If you spot a bug or have an idea for a new agent, feel free to open an issue.

## License

Distributed under the MIT License. See `LICENSE` for details.

---

<div align="center">

**Cognivue - Document Intelligence**

*Read less. Know more.*

</div>