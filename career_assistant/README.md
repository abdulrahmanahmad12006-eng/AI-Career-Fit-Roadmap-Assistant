# AI Career Fit & Roadmap Assistant

A local, desktop-friendly web app that helps you tailor your CV to Job Descriptions and generates a personalized learning roadmap.

## Features
- **Job Description Analysis**: Extracts key skills and requirements.
- **CV Analysis**: Parses your PDF CV to find your current skills.
- **Match Score**: Calculates how well you fit the job.
- **Gap Analysis**: Identifies missing skills categorized by domain (Programming, AI, Cloud, etc.).
- **Personalized Roadmap**: Suggests learning paths and projects for missing skills.
- **Privacy First**: Runs 100% locally. No data leaves your machine.

## Installation

1. **Clone/Download** this repository.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Download Spacy Model**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

## Usage

1. Run the app:
   ```bash
   streamlit run app.py
   ```
2. Open your browser (usually http://localhost:8501).
3. Upload your CV (PDF) and paste a Job Description.
4. Click **Analyze** to get your report.

## Tech Stack
- Python
- Streamlit
- Spacy (NLP)
- PyMuPDF (PDF Parsing)
- Pandas
