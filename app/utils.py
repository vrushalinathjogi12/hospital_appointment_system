from fpdf import FPDF
from datetime import datetime

def generate_pdf(summary, filename="daily_report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Hospital Daily OPD Summary - {datetime.now().strftime('%Y-%m-%d')}", ln=True, align="C")
    pdf.ln(10)
    pdf.set_font("Arial", size=10)

    # Table headers
    pdf.cell(20, 10, "Token", 1)
    pdf.cell(50, 10, "Name", 1)
    pdf.cell(40, 10, "Doctor", 1)
    pdf.cell(50, 10, "Department", 1)
    pdf.cell(30, 10, "Status", 1)
    pdf.ln()

    for p in summary:
        pdf.cell(20, 10, str(p["token"]), 1)
        pdf.cell(50, 10, p["name"], 1)
        pdf.cell(40, 10, p["doctor"], 1)
        pdf.cell(50, 10, p["department"], 1)
        pdf.cell(30, 10, p["status"], 1)
        pdf.ln()

    pdf.output(filename)
    return filename
