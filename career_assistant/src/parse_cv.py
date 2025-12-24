import fitz  # PyMuPDF
from src.parse_job import extract_skills_from_text

def extract_text_from_pdf(pdf_stream):
    """
    Extracts text from a PDF file stream (bytes).
    """
    try:
        doc = fitz.open(stream=pdf_stream, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

def parse_cv(pdf_stream):
    """
    Parses a CV PDF stream and extracts skills.
    Returns:
        text: Full text of CV
        skills: Dict of {Skill: Category}
    """
    text = extract_text_from_pdf(pdf_stream)
    skills = extract_skills_from_text(text)
    return text, skills
