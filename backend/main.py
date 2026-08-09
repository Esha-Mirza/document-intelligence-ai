from fastapi import FastAPI, UploadFile, File
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.document_parser import process_uploaded_file
from agents import summary_agent, redflag_agent, decision_agent

app = FastAPI(title="Document Intelligence", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Document Intelligence API"}

# backend/main.py
@app.post("/analyze/")
async def analyze_document(file: UploadFile = File(...)):
    try:
        # Extract text
        file_bytes = await file.read()
        text = process_uploaded_file(file_bytes, file.content_type)
        
        if "Error" in text or "Unsupported" in text:
            return {"error": text}
        
        # Run agents
        summary = summary_agent.run(text)
        redflags = redflag_agent.run(text)
        decisions = decision_agent.run(text)
        
        return {
            "summary": summary,
            "redflags": redflags,
            "decisions": decisions
        }
    except Exception as e:
        return {"error": str(e)}