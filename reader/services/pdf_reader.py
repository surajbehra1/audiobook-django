from PyPDF2 import PdfReader

def get_pdf_reader(pdf_path):
    return PdfReader(pdf_path)

def get_total_pages(pdf_path):
    reader = PdfReader(pdf_path)
    return len(reader.pages)

def extract_page_text(pdf_path, page_number):
    reader = PdfReader(pdf_path)

    if page_number < 0 or page_number >= len(reader.pages):
        return None

    page = reader.pages[page_number]
    return page.extract_text()
