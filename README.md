<div align="center">

<h1 align="center">Cognivue</h1>

### See Beyond the Document

**An AI-powered multi-agent system that uncovers important insights, risks, decisions, and actions hidden within unstructured documents.**

<p>
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/LLaMA%202-LLM-8A2BE2?style=for-the-badge" alt="LLaMA 2">
  <img src="https://img.shields.io/badge/Ollama-Local%20AI-black?style=for-the-badge" alt="Ollama">
  <img src="https://img.shields.io/badge/Multi--Agent-AI-FF6F00?style=for-the-badge" alt="Multi-Agent AI">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Local%20Processing-Privacy--Focused-2E7D32?style=for-the-badge" alt="Privacy-Focused">
</p>

</div>

---

## Overview

**Cognivue** is a multi-agent AI system designed to transform unstructured documents into structured, actionable intelligence.

Important information is often buried inside lengthy reports, project documents, meeting notes, proposals, and business files. Finding the information that actually matters can require significant time and manual effort.

Cognivue approaches document understanding through a team of specialized AI agents. Instead of relying on a single general-purpose analysis, each agent focuses on a specific intelligence task:

* **Summarization** — Understand what the document is about.
* **Red Flag Detection** — Identify risks, concerns, and potential issues.
* **Decision Extraction** — Discover decisions, commitments, and action items.

The system supports **PDF, DOCX, and TXT** documents and uses **LLaMA 2 through Ollama** for local AI inference.

---

## Why Cognivue?

Documents contain more than information — they contain context, decisions, risks, and signals that may be difficult to identify through manual review.

Cognivue turns this unstructured information into a structured intelligence workflow.

```text
                         ┌─────────────────────┐
                         │      Document       │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   Text Extraction   │
                         │   PDF / DOCX / TXT   │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   Multi-Agent AI    │
                         └──────────┬──────────┘
                                    │
                 ┌──────────────────┼──────────────────┐
                 ▼                  ▼                  ▼
          ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
          │   Summary   │    │  Red Flags  │    │  Decisions  │
          │    Agent    │    │   Detector  │    │   Extractor │
          └──────┬──────┘    └──────┬──────┘    └──────┬──────┘
                 │                  │                  │
                 └──────────────────┼──────────────────┘
                                    ▼
                         ┌─────────────────────┐
                         │ Actionable Insights │
                         └─────────────────────┘
```

---

## Key Features

### Multi-Agent Document Intelligence

Cognivue uses specialized AI agents to analyze documents from multiple perspectives.

Each agent has a focused responsibility, making the overall analysis more structured and useful.

### Intelligent Summarization

The Summary Agent generates concise summaries that capture the main purpose, context, and important information within a document.

### Red Flag Detection

The Red Flag Detector identifies potential issues that may require attention, including:

* Risks
* Delays
* Budget concerns
* Resource constraints
* Operational problems
* Other warning signals

It can also provide recommendations based on detected issues.

### Decision & Action Extraction

The Decision Extractor identifies important outcomes hidden inside unstructured content, including:

* Decisions
* Action items
* Commitments
* Assigned tasks
* Follow-up activities

### Multi-Format Support

Cognivue supports commonly used document formats:

* PDF
* DOCX
* TXT

### Local AI Processing

Cognivue uses **Ollama** to run LLaMA 2 locally, allowing document analysis without requiring a cloud-based LLM API.

### Privacy-Focused Architecture

Documents can remain within the local environment during AI processing, reducing exposure of potentially sensitive information to third-party AI services.

### Persistent Storage

The application uses **TinyDB** for lightweight local data storage and persistence.

### Interactive Interface

A Streamlit-based frontend provides a simple workflow for uploading documents, selecting analysis topics, and reviewing generated insights.

### Exportable Results

Generated analysis can be downloaded for documentation, sharing, or further processing.

---

## AI Agents

Cognivue currently uses three specialized agents.

| Agent              | Purpose                   | Output                     |
| ------------------ | ------------------------- | -------------------------- |
| Summary Agent      | Understand the document   | Concise summary            |
| Red Flag Detector  | Identify potential issues | Risks and recommendations  |
| Decision Extractor | Identify outcomes         | Decisions and action items |

### Summary Agent

The Summary Agent focuses on the overall meaning and context of the document.

It extracts the most important information and converts it into a concise summary.

### Red Flag Detector

The Red Flag Detector searches for information that may require attention.

It can identify potential risks, operational concerns, delays, resource issues, and other warning signals.

### Decision Extractor

The Decision Extractor focuses on identifying concrete outcomes from the document.

It extracts decisions, commitments, assigned tasks, and follow-up actions.

---

## Architecture

```text
                         ┌──────────────────────┐
                         │         User         │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │     Streamlit UI     │
                         │       Frontend       │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │   Document Parser    │
                         │                      │
                         │ PDF │ DOCX │ TXT     │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │    FastAPI Backend   │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │    Agent Pipeline    │
                         └──────────┬───────────┘
                                    │
                  ┌─────────────────┼─────────────────┐
                  ▼                 ▼                 ▼
          ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
          │    Summary   │  │  Red Flag    │  │   Decision   │
          │    Agent     │  │   Detector   │  │   Extractor  │
          └──────┬───────┘  └──────┬───────┘  └──────┬───────┘
                 │                 │                 │
                 └─────────────────┼─────────────────┘
                                   ▼
                         ┌──────────────────────┐
                         │       Ollama         │
                         │      LLaMA 2         │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │  Structured Insights │
                         └──────────────────────┘
```

---

## How It Works

Cognivue follows a multi-stage document intelligence pipeline.

### 1. Upload

The user uploads a PDF, DOCX, or TXT document through the Streamlit interface.

### 2. Text Extraction

The application extracts readable text using the appropriate document parser.

### 3. Agent Processing

The extracted content is passed to the specialized AI agents.

### 4. Local LLM Inference

Each agent uses the locally hosted LLaMA 2 model through Ollama to perform its assigned analysis.

### 5. Intelligence Extraction

The agents generate:

* Document summaries
* Potential risks
* Recommendations
* Decisions
* Action items

### 6. Results

The generated insights are presented through the Streamlit interface and can be downloaded for later use.

---

## Technology Stack

| Technology  | Purpose                      |
| ----------- | ---------------------------- |
| Python      | Core application development |
| LLaMA 2     | Local language model         |
| Ollama      | Local LLM runtime            |
| FastAPI     | Backend API                  |
| Uvicorn     | ASGI server                  |
| Streamlit   | Interactive frontend         |
| PyPDF2      | PDF text extraction          |
| python-docx | DOCX text extraction         |
| TinyDB      | Local data persistence       |
| Requests    | HTTP communication           |

---

## Supported Documents

| Format        | Extension | Processing             |
| ------------- | --------- | ---------------------- |
| PDF           | `.pdf`    | PyPDF2                 |
| Word Document | `.docx`   | python-docx            |
| Text File     | `.txt`    | Native text processing |

---

## Project Structure

```text
document-intelligence-ai/
│
├── agents/
│   ├── __init__.py
│   ├── base.py
│   ├── document_agent.py
│   └── research_agent.py
│
├── backend/
│   └── main.py
│
├── data/
│
├── frontend/
│   └── app.py
│
├── utils/
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Getting Started

### Prerequisites

Before running Cognivue, make sure you have:

* Python 3.8+
* Git
* Ollama
* LLaMA 2
* 8 GB+ RAM recommended
* Sufficient storage for local model inference

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Esha-Mirza/document-intelligence-ai.git
cd document-intelligence-ai
```

### Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Ollama

Download the LLaMA 2 model:

```bash
ollama pull llama2
```

Start Ollama:

```bash
ollama serve
```

Verify the model installation:

```bash
ollama list
```

The `llama2` model should appear in the list.

---

## Run Cognivue

Cognivue uses three primary services:

* Ollama
* FastAPI
* Streamlit

### Start Ollama

Open a terminal and run:

```bash
ollama serve
```

### Start the Backend

Open a second terminal:

```bash
uvicorn backend.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

### Start the Frontend

Open another terminal:

```bash
streamlit run frontend/app.py
```

The Streamlit interface will be available at:

```text
http://localhost:8501
```

Open the frontend URL in your browser to begin analyzing documents.

---

## Usage

### Step 1 — Open Cognivue

Navigate to:

```text
http://localhost:8501
```

### Step 2 — Create or Select a Topic

Choose an existing topic or create a new analysis topic.

### Step 3 — Upload a Document

Upload a supported:

* PDF
* DOCX
* TXT

document.

### Step 4 — Run Analysis

Start the analysis workflow and allow the specialized agents to process the document.

### Step 5 — Review Insights

Cognivue presents the generated:

* Summary
* Red flags
* Recommendations
* Decisions
* Action items

### Step 6 — Export

Download the generated analysis for further use.

---

## Example

### Input

```text
PROJECT STATUS REPORT

Project: AI Implementation
Date: January 15, 2024

Summary:
The AI project is currently in Phase 2.
The data collection phase has been completed and
model development is now underway.

Risks:
- Budget overruns expected
- Delays in data processing

Decisions:
- Hire two additional data scientists
- Extend project timeline by 2 weeks
```

### Summary Agent

```text
The AI project is currently in Phase 2, with data collection completed and model development underway. Budget overruns and data processing delays are the primary risks. Two additional data scientists will be hired, and the project timeline will be extended by two weeks.
```

### Red Flag Detector

```text
Risks:
- Budget overruns expected
- Delays in data processing

Recommendations:
- Review current budget allocation
- Optimize the data processing workflow
- Evaluate additional resources
```

### Decision Extractor

```text
Decisions:
1. Hire two additional data scientists.
2. Extend the project timeline by two weeks.
3. Review budget allocation.
```

---

## API

Cognivue exposes its document analysis functionality through FastAPI.

### Analyze Document

```http
POST /analyze/
```

### Request

```json
{
  "text": "Document text content..."
}
```

### Response

```json
{
  "summary": "Document summary...",
  "red_flags": "Identified risks and recommendations...",
  "decisions": "Extracted decisions and action items..."
}
```

The API layer makes it possible to integrate Cognivue's document intelligence capabilities into other applications, dashboards, or automated workflows.

---

## Local AI & Privacy

Cognivue follows a **local-first AI architecture**.

Instead of requiring a cloud-hosted LLM API, the application uses Ollama to run LLaMA 2 locally.

This approach provides:

* Local document processing
* No mandatory external LLM API
* Reduced dependency on cloud inference
* No per-request cloud inference charges
* Greater control over document data
* Better suitability for privacy-sensitive workflows

> Local processing does not guarantee complete security. Appropriate security controls should still be applied when working with confidential or sensitive documents.

---

## Use Cases

Cognivue can be adapted for a wide range of document intelligence workflows:

* Business document analysis
* Project status reports
* Meeting notes
* Research documents
* Internal reports
* Risk identification
* Decision tracking
* Action-item extraction
* Document summarization
* Operational intelligence
* Enterprise document analysis
* AI-powered knowledge workflows

---

## Roadmap

* [ ] OCR support for scanned documents
* [ ] Advanced document classification
* [ ] Multi-document analysis
* [ ] Cross-document comparison
* [ ] Citation and source tracking
* [ ] Advanced risk scoring
* [ ] Custom AI agent creation
* [ ] Agent orchestration
* [ ] Persistent document history
* [ ] Search across analyzed documents
* [ ] Document embeddings
* [ ] Semantic search
* [ ] RAG-based document querying
* [ ] Advanced export formats
* [ ] Additional local LLM support
* [ ] Improved agent memory
* [ ] Custom analysis workflows

---

## Troubleshooting

### Ollama Connection Error

Make sure Ollama is running:

```bash
ollama serve
```

### LLaMA 2 Model Not Found

Download the model:

```bash
ollama pull llama2
```

### Backend Connection Error

Make sure FastAPI is running:

```bash
uvicorn backend.main:app --reload
```

### Missing Dependencies

Reinstall the project dependencies:

```bash
pip install -r requirements.txt
```

### Slow Inference

Local LLM performance depends on your available CPU, GPU, and RAM.

If LLaMA 2 is too slow for your hardware, consider using a smaller model supported by Ollama and update the model configuration accordingly.

---

## Disclaimer

Cognivue is intended for **educational, research, and prototyping purposes**.

AI-generated summaries, risk assessments, recommendations, and extracted decisions may contain inaccuracies. Important information should always be verified against the original document before being used for business, legal, financial, or operational decisions.

---

## License

This project is licensed under the **MIT License**.

---

## Acknowledgments

Built with:

* Python
* LLaMA 2
* Ollama
* FastAPI
* Streamlit
* PyPDF2
* python-docx
* TinyDB

---

## Author

**Esha Mirza**

**GitHub:** [Esha-Mirza](https://github.com/Esha-Mirza)


---

<div align="center">

**Cognivue — See Beyond the Document.**

</div>
