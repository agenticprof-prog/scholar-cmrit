
from pypdf import PdfReader
def extract_text(pdf):
    reader=PdfReader(pdf)
    return ''.join([(p.extract_text() or '') for p in reader.pages])
