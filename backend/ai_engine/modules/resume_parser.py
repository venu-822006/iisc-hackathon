import io
from fastapi import UploadFile

async def parse_resume(file: UploadFile) -> str:
    \"\"\"
    Extracts text from an uploaded resume file (.pdf, .docx, .txt).
    \"\"\"
    content = await file.read()
    filename = file.filename.lower()
    
    if filename.endswith(".txt"):
        return content.decode("utf-8", errors="ignore")
        
    elif filename.endswith(".pdf"):
        try:
            import PyPDF2
            reader = PyPDF2.PdfReader(io.BytesIO(content))
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except ImportError:
            return "PyPDF2 not installed. Could not parse PDF."
            
    elif filename.endswith(".docx"):
        try:
            import docx
            doc = docx.Document(io.BytesIO(content))
            return "\n".join([p.text for p in doc.paragraphs])
        except ImportError:
            return "python-docx not installed. Could not parse DOCX."
            
    else:
        raise ValueError("Unsupported file format. Please upload .pdf, .docx, or .txt")
