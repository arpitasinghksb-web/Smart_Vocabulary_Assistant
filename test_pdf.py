from Src.pdf_reader import extract_text_from_pdf

pdf_path = "Data/sample_research_paper.pdf"

text = extract_text_from_pdf(pdf_path)

print(text[:1000])