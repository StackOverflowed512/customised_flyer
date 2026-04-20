import json
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

def create_pdf(filename, preset):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2.0, height - 100, preset['company_name'])
    
    # Industry
    c.setFont("Helvetica", 16)
    c.drawCentredString(width/2.0, height - 130, f"Industry: {preset['industry']}")
    
    # Contact
    c.setFont("Helvetica-Oblique", 12)
    c.drawCentredString(width/2.0, height - 150, f"Contact: {preset['ceo_email']}")
    
    # Separator
    c.line(50, height - 170, width - 50, height - 170)
    
    # Offerings Header
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 200, f"Our {preset.get('offerings_label', 'Offerings')}:")
    
    y = height - 230
    c.setFont("Helvetica", 12)
    
    for item in preset.get('sample_data', []):
        c.setFont("Helvetica-Bold", 12)
        c.drawString(70, y, item['name'])
        c.setFont("Helvetica", 12)
        c.drawRightString(width - 70, y, item['price'])
        y -= 20
        c.setFont("Helvetica-Oblique", 10)
        c.drawString(90, y, item['details'])
        y -= 30
        
        if y < 100:  # Page break roughly
            c.showPage()
            y = height - 100
            c.setFont("Helvetica", 12)

    # Footer/About
    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Company Mission:")
    y -= 20
    c.setFont("Helvetica", 10)
    mission_text = f"Providing world-class {preset['industry'].lower()} solutions to our valued clients."
    c.drawString(70, y, mission_text)
    
    c.save()

def main():
    preset_path = os.path.join("data", "domain_presets.json")
    output_dir = os.path.join("data", "test_knowledge_base")
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    with open(preset_path, "r") as f:
        presets = json.load(f)
        
    for preset in presets:
        pdf_name = f"{preset['id']}_brochure.pdf"
        file_path = os.path.join(output_dir, pdf_name)
        print(f"Generating {file_path}...")
        create_pdf(file_path, preset)
    
    print("Done! All PDFs generated in data/test_knowledge_base/")

if __name__ == "__main__":
    main()
