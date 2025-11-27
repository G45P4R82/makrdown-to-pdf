from flask import Flask, render_template, request, send_file, make_response
import markdown
from xhtml2pdf import pisa
from io import BytesIO

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_pdf', methods=['POST'])
def generate_pdf():
    md_content = request.form.get('markdown_content', '')
    html_content = markdown.markdown(md_content)
    
    # Create a PDF
    pdf_buffer = BytesIO()
    
    # Simple styling for the PDF to look decent
    pdf_style = """
    <style>
        @page { size: A4; margin: 2cm; }
        body { font-family: Helvetica, sans-serif; font-size: 12pt; }
        h1 { font-size: 24pt; color: #333; }
        h2 { font-size: 18pt; color: #666; }
        code { font-family: Courier, monospace; background-color: #f5f5f5; padding: 2px; }
        pre { background-color: #f5f5f5; padding: 10px; border: 1px solid #ddd; }
    </style>
    """
    
    full_html = f"<html><head>{pdf_style}</head><body>{html_content}</body></html>"
    
    pisa_status = pisa.CreatePDF(full_html, dest=pdf_buffer)
    
    if pisa_status.err:
        return "Error creating PDF", 500
        
    pdf_buffer.seek(0)
    
    response = make_response(pdf_buffer.read())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'attachment; filename=document.pdf'
    
    return response

if __name__ == '__main__':
    app.run(debug=True)
