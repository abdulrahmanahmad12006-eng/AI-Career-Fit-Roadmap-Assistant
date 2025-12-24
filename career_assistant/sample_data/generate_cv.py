from fpdf import FPDF
import os

def create_cv():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="John Doe", ln=1, align="C")
    pdf.cell(200, 10, txt="Python Developer", ln=1, align="C")
    pdf.ln(10)
    pdf.cell(200, 10, txt="Experience:", ln=1)
    pdf.multi_cell(0, 10, txt="I have 3 years of experience working with Python and SQL. I have built data pipelines using Pandas and NumPy. I am familiar with Git and Linux.")
    pdf.ln(5)
    pdf.cell(200, 10, txt="Projects:", ln=1)
    pdf.multi_cell(0, 10, txt="Built a chatbot using OpenAI API. Deployed a web app using Flask and Docker.")
    
    output_path = os.path.join(os.path.dirname(__file__), "sample_cv.pdf")
    pdf.output(output_path)
    print(f"Created {output_path}")

if __name__ == "__main__":
    create_cv()
