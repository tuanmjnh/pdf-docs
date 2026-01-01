from pdf2docx import Converter

pdf_file = "input/ChuongV.pdf"       # Đường dẫn file PDF
docx_file = "output/Chuong_V_layout.docx"

cv = Converter(pdf_file)
cv.convert(docx_file, start=0, end=None)  # start/end: có thể giới hạn trang
cv.close()

print("✅ Đã chuyển xong:", docx_file)
