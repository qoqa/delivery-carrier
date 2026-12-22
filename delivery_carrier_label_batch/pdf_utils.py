# Copyright 2013-2019 Camptocamp SA
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl)
from io import BytesIO

from pypdf import PdfReader, PdfWriter


def assemble_pdf(pdf_list):
    """
    Assemble a list of pdf
    """
    # Even though we are using pypdf we can't merge whole documents
    # as this issue still exists in mostly used wkhtmltohpdf reports version
    # http://code.google.com/p/wkhtmltopdf/issues/detail?id=635
    # merger = PdfFileMerger()
    # merger.append(fileobj=StringIO(invoice_pdf))
    # merger.append(fileobj=StringIO(bvr_pdf))

    # with tempfile.TemporaryFile() as merged_pdf:
    #     merger.write(merged_pdf)
    #     return merged_pdf.read(), 'pdf'

    output = PdfWriter()
    for pdf in pdf_list:
        if not pdf:
            continue
        reader = PdfReader(BytesIO(pdf))

        for page in reader.pages:
            output.add_page(page)
    s = BytesIO()
    output.write(s)
    return s.getvalue()
