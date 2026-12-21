import fitz  # PyMuPDF

def extract_pages(pdf_bytes, filename):
    """Return a list of {file, page, text}, one entry per page."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages = []
    for i, page in enumerate(doc, start=1):     # start=1 so page numbers match the PDF
        pages.append({"file": filename, "page": i, "text": page.get_text()})
    return pages
