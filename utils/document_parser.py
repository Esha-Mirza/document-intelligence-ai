import PyPDF2
import docx
import tempfile
import os

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text from PDF file"""
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name
    
    text = ""
    with open(tmp_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    
    os.unlink(tmp_path)
    return text.strip()

def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extract text from DOCX file"""
    with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name
    
    doc = docx.Document(tmp_path)
    text = "\n".join([p.text for p in doc.paragraphs])
    
    os.unlink(tmp_path)
    return text.strip()

def extract_text_from_txt(file_bytes: bytes) -> str:
    """Extract text from TXT file"""
    return file_bytes.decode('utf-8').strip()

def process_uploaded_file(file) -> str:
    """Process uploaded file and extract text"""
    file_bytes = file.getvalue()
    file_type = file.type
    
    if file_type == "application/pdf":
        return extract_text_from_pdf(file_bytes)
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_text_from_docx(file_bytes)
    elif file_type == "text/plain":
        return extract_text_from_txt(file_bytes)
    else:
        return f"Unsupported file type: {file_type}"