import io
from flask import Flask, render_template, request, send_file
from fpdf import FPDF

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/export', methods=['POST'])
def export():
    content = request.form.get('content', '').strip()[:5000]
    if not content:
        return "Text khali hai!", 400

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    safe_text = content.encode('latin-1', 'replace').decode('latin-1')
    pdf.multi_cell(0, 10, txt=safe_text)

    buf = io.BytesIO()
    pdf_bytes = pdf.output(dest='S').encode('latin-1')
    buf.write(pdf_bytes)
    buf.seek(0)
    return send_file(buf, download_name="book.pdf", as_attachment=True, mimetype='application/pdf')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
